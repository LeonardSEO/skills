#!/usr/bin/env node
import { spawnSync } from 'node:child_process';

function run(command, ...args) {
  const result = spawnSync(command, args, {
    stdio: 'inherit',
    shell: process.platform === 'win32',
  });
  if (result.error) {
    console.error(`Cannot run ${command}: ${result.error.message}`);
    process.exit(1);
  }
  if (result.status !== 0) process.exit(result.status ?? 1);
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
  const { detectAgents, installSkills } = await import('skills');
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
  const agents = ['codex', 'claude'].filter(command =>
    spawnSync(command, ['--version'], { stdio: 'ignore', shell: process.platform === 'win32' }).status === 0
  );
  if (!agents.length) {
    console.error('No supported agent CLI found on PATH. Install or update your agent CLI first.');
    process.exit(1);
  }
  for (const agent of agents) {
    console.log(`Installing plugins for ${agent}...`);
    for (const [name, repo] of selected) {
      if (agent === 'claude') {
        run(agent, 'plugin', 'install', name, '--marketplace', repo);
      } else {
        const pstack = name === 'pstack';
        run(agent, 'plugin', 'marketplace', 'add', pstack ? 'LeonardSEO/pstack-for-codex' : repo);
        run(agent, 'plugin', 'add', pstack ? 'pstack-for-codex@leonardseo-pstack' : `${name}@${name}`);
      }
    }
  }
}
