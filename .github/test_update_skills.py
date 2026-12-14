import os
import shutil
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import update_skills as sync


class UpdateTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(tmp.name)
        self.pin = "a" * 40
        self.head = "b" * 40
        self.readme = Path("README.md")
        self.readme.write_text(
            "| [demo](demo/SKILL.md) | Example | "
            f"[org/repo](https://github.com/org/repo/tree/{self.pin}/skills/demo) |\n"
        )
        self.old = Path("old-source")
        self.new = Path("new-source")
        for root in (self.old, self.new):
            folder = root / "skills/demo"
            folder.mkdir(parents=True)
            (folder / "SKILL.md").write_text("---\nname: demo\ndescription: Demo\n---\n")
            (root / "LICENSE").write_text("Original terms")
        sync.snapshot(self.old, Path("skills/demo"), Path("demo"))

    def run_sync(self):
        def checkout(path, repo, revision):
            self.assertEqual(repo, "org/repo")
            latest = revision == "HEAD"
            shutil.copytree(self.new if latest else self.old, path, symlinks=True)
            return self.head if latest else self.pin

        with patch.object(sync, "checkout", checkout):
            sync.update(Path("scratch").absolute())

    def test_unrelated_commit_does_not_move_pin(self):
        (self.new / "README.md").write_text("Unrelated")
        self.run_sync()
        self.assertIn(self.pin, self.readme.read_text())

    def test_supporting_file_changes_move_pin(self):
        (self.new / "skills/demo/guide.md").write_text("Updated")
        self.run_sync()
        self.assertEqual(Path("demo/guide.md").read_text(), "Updated")
        self.assertIn(self.head, self.readme.read_text())

    def test_local_changes_survive(self):
        Path("demo/notes.md").write_text("Local")
        (self.new / "skills/demo/guide.md").write_text("Updated")
        with self.assertRaisesRegex(ValueError, "local edits"):
            self.run_sync()
        self.assertEqual(Path("demo/notes.md").read_text(), "Local")

    def test_license_change_stops_update(self):
        (self.new / "LICENSE").write_text("New terms")
        with self.assertRaisesRegex(ValueError, "license"):
            self.run_sync()
        self.assertIn(self.pin, self.readme.read_text())

    def test_link_is_rejected(self):
        (self.new / "skills/demo/alias").symlink_to("SKILL.md")
        with self.assertRaisesRegex(ValueError, "unexpected link"):
            self.run_sync()
