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
  run('npx', '-y', 'skills', 'add', 'LeonardSEO/skills', '--all');
  // Select only the two rstack skills. --all would also replace our copy of unslop.
  run('npx', '-y', 'skills', 'add', 'michaelshimeles/rstack',
    '--skill', 'evidence-driven-testing', 'new-feature', '--agent', '*', '-y');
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
