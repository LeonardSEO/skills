#!/usr/bin/env node
import { detectAgents } from 'skills';
import { existsSync } from 'node:fs';
import { homedir } from 'node:os';
import { join } from 'node:path';
import { createInterface } from 'node:readline/promises';
import { spawnSync } from 'node:child_process';

function run(command, ...args) {
  const result = spawnSync(command, args, {
    stdio: 'inherit',
    shell: process.platform === 'win32',
  });
  if (result.status === 0) return true;
  console.error(`${command} ${args.join(' ')} failed: ${result.error?.message ?? result.signal ?? result.status}`);
  process.exitCode = 1;
  return false;
}

const plugins = [
  ['performance-engineering', 'LeonardSEO/performance-engineering'],
  ['ponytail', 'DietrichGebert/ponytail'],
  ['pstack', 'cursor/plugins'],
];

const [group, selection, ...extra] = process.argv.slice(2);
const selected = plugins.filter(([name]) => selection === '--all' || selection === name);
if (extra.length || !(group === 'skills' && selection === '--all' || group === 'plugins' && selected.length)) {
  console.error('Usage: npx github:LeonardSEO/skills skills --all');
  console.error('       npx github:LeonardSEO/skills plugins <--all|performance-engineering|ponytail|pstack>');
  process.exit(2);
}

if (group === 'skills') {
  const { installSkills } = await import('skills');
  const { agents } = await detectAgents();
  const targets = agents.filter(agent => agent.globalSkillsDir).map(agent => agent.id);
  if (!targets.length) {
    console.error('No configured agents with global skill support found. Set up an agent first.');
    process.exit(1);
  }

  console.log(`Installing global skills for ${targets.join(', ')}`);
  for (const [source, skills] of [
    ['LeonardSEO/skills'],
    ['michaelshimeles/rstack', ['evidence-driven-testing', 'new-feature']],
  ]) {
    const result = await installSkills(source, { scope: 'global', agents: targets, skills });
    for (const failure of result.failed) {
      console.error(`${failure.agent}/${failure.skill}: ${failure.message}`);
    }
    if (result.failed.length) process.exit(1);
    console.log(`Installed ${new Set(result.installed.map(item => item.skill)).size} skills from ${source}`);
  }
} else {
  const { agents } = await detectAgents({ cwd: homedir() });
  const profiles = new Set(agents.map(agent => agent.id));
  // Oh My Pi has its own profile but no entry in the skills registry.
  if (existsSync(join(homedir(), '.omp'))) profiles.add('omp');

  const ponytail = 'DietrichGebert/ponytail';
  const url = `https://github.com/${ponytail}`;
  const marketplace = [
    ['plugin', 'marketplace', 'add', ponytail],
    ['plugin', 'install', 'ponytail@ponytail'],
  ];
  const ponytailHosts = [
    ['github-copilot', 'copilot', marketplace],
    ['omp', 'omp', marketplace],
    ['pi', 'pi', [['install', `git:github.com/${ponytail}`]]],
    ['opencode', 'opencode', version => [version.startsWith('1.')
      ? ['plugin', '@dietrichgebert/ponytail', '--global', '--pure']
      : ['plugin', 'add', '@dietrichgebert/ponytail']]],
    ['gemini-cli', 'gemini', [['extensions', 'install', url]]],
    ['qwen-code', 'qwen', [['extensions', 'install', `${ponytail}:ponytail`]]],
    ['antigravity-cli', 'agy', [['plugin', 'install', url]]],
    ['hermes-agent', 'hermes', [['plugins', 'install', ponytail, '--enable']]],
    ['devin', 'devin', [['plugins', 'install', ponytail]]],
    ['goose', 'goose', [['plugin', 'install', `${url}.git`]]],
    ['grok', 'grok', [['plugin', 'install', ponytail, '--trust'], ['plugin', 'enable', 'ponytail']]],
  ];

  const hosts = [['codex', 'codex'], ['claude-code', 'claude']];
  if (selected.some(([name]) => name === 'ponytail')) hosts.push(...ponytailHosts);

  let attempted = false;
  for (const [id, cli, commands] of hosts) {
    if (!profiles.has(id)) continue;
    const version = spawnSync(cli, ['--version'], { encoding: 'utf8', shell: process.platform === 'win32' });
    if (version.status !== 0) {
      console.warn(`Skipping ${id}: ${cli} is unavailable on PATH.`);
      continue;
    }
    if (id === 'grok') {
      if (!process.stdin.isTTY) {
        console.warn('Grok requires explicit plugin trust. Run the installer in a terminal to confirm.');
        process.exitCode = 1;
        continue;
      }
      const prompt = createInterface({ input: process.stdin, output: process.stdout });
      const answer = await prompt.question(`Trust and enable ${ponytail} for Grok? Plugins can run code. [y/N] `);
      prompt.close();
      if (!/^y(es)?$/i.test(answer.trim())) continue;
    }
    attempted = true;
    if (commands) {
      console.log(`Installing ponytail for ${id}...`);
      const steps = typeof commands === 'function' ? commands(version.stdout.trim()) : commands;
      for (const args of steps) {
        if (!run(cli, ...args)) break;
      }
      continue;
    }
    for (const [name, repo] of selected) {
      console.log(`Installing ${name} for ${id}...`);
      if (cli === 'claude') {
        run(cli, 'plugin', 'install', name, '--marketplace', repo);
      } else {
        const pstack = name === 'pstack';
        if (run(cli, 'plugin', 'marketplace', 'add', pstack ? 'LeonardSEO/pstack-for-codex' : repo)) {
          run(cli, 'plugin', 'add', pstack ? 'pstack-for-codex@leonardseo-pstack' : `${name}@${name}`);
        }
      }
    }
  }
  if (!attempted) {
    console.error('No supported agent CLI with an active profile accepted the selected plugins.');
    process.exitCode = 1;
  }
}
