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

const [group, flag, ...extra] = process.argv.slice(2);
if (flag !== '--all' || extra.length || !['skills', 'plugins'].includes(group)) {
  console.error('Usage: npx github:LeonardSEO/skills <skills|plugins> --all');
  process.exit(2);
}

if (group === 'skills') {
  run('npx', '-y', 'skills', 'add', 'LeonardSEO/skills', '--all');
  // Select only the two rstack skills. --all would also replace our copy of unslop.
  run('npx', '-y', 'skills', 'add', 'michaelshimeles/rstack',
    '--skill', 'evidence-driven-testing', 'new-feature', '--agent', '*', '-y');
} else {
  for (const [repo, plugin] of [
    ['LeonardSEO/performance-engineering', 'performance-engineering@performance-engineering'],
    ['DietrichGebert/ponytail', 'ponytail@ponytail'],
    ['LeonardSEO/pstack-for-codex', 'pstack-for-codex@leonardseo-pstack'],
  ]) {
    run('codex', 'plugin', 'marketplace', 'add', repo);
    run('codex', 'plugin', 'add', plugin);
  }
}
