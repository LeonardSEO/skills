"""Exercise plugin selection without touching real agent profiles."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


class PluginTests(unittest.TestCase):
    def install(self, agents, selection):
        with tempfile.TemporaryDirectory() as tmp:
            for name in agents:
                cli = Path(tmp) / name
                cli.write_text('#!/bin/sh\n[ "$1" = --version ] || echo "${0##*/} $*"\n')
                cli.chmod(0o755)
            return subprocess.run(
                [shutil.which("node"), "install.mjs", "plugins", selection],
                env={"PATH": tmp}, text=True, capture_output=True,
            )

    def test_selects_each_native_pstack_edition(self):
        for agent, command in [
            ("codex", "codex plugin add pstack-for-codex@leonardseo-pstack"),
            ("claude", "claude plugin install pstack --marketplace cursor/plugins"),
        ]:
            with self.subTest(agent=agent):
                result = self.install([agent], "pstack")
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(command, result.stdout)
                self.assertNotIn("ponytail", result.stdout)

    def test_both_agents(self):
        result = self.install(["codex", "claude"], "--all")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.count("codex plugin add "), 3)
        self.assertEqual(result.stdout.count("claude plugin install "), 3)

    def test_no_cli_fails_clearly(self):
        result = self.install([], "--all")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("No supported agent CLI", result.stderr)
