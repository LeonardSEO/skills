"""Exercise plugin selection without touching real agent profiles."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


class PluginTests(unittest.TestCase):
    def install(self, agents, selection, profiles=None):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp) / 'home'
            home.mkdir()
            for profile in profiles if profiles is not None else agents:
                (home / ('.' + profile)).mkdir(parents=True)
            for name in agents:
                cli = Path(tmp) / name
                cli.write_text('#!/bin/sh\n[ "$1" = --version ] || echo "${0##*/} $*"\n')
                cli.chmod(0o755)
            return subprocess.run(
                [shutil.which("node"), "install.mjs", "plugins", selection],
                env={"PATH": tmp, "HOME": str(home)}, stdin=subprocess.DEVNULL, text=True, capture_output=True,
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

    def test_only_configured_agents_with_compatible_plugins(self):
        result = self.install(["claude", "pi", "omp", "gemini"], "--all",
                              ["pi/agent", "omp", "gemini"])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("pi install git:github.com/DietrichGebert/ponytail", result.stdout)
        self.assertIn("omp plugin install ponytail@ponytail", result.stdout)
        self.assertIn("gemini extensions install https://github.com/DietrichGebert/ponytail", result.stdout)
        self.assertNotIn("claude plugin", result.stdout)
        self.assertNotIn("performance-engineering", result.stdout)
        self.assertNotIn("pstack", result.stdout)

    def test_cli_alone_does_not_create_a_profile(self):
        result = self.install(["claude", "codex"], "--all", [])
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")

    def test_noninteractive_run_does_not_grant_trust(self):
        result = self.install(["grok"], "ponytail")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("requires explicit plugin trust", result.stderr)
        self.assertNotIn("--trust", result.stdout)
