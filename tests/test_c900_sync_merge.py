"""Chain 900 (session 21002): scripts/sync.py never leaves a merge stopped in the checkout.

13 December 2026: the data machine's sync merged origin/main into its local page-file commit, stopped on conflicts,
and left them there; the day's coverage gate and board page failed on the conflict markers. These tests run the
merge in a scratch repository: a conflict the resolver cannot take is aborted (the checkout clean, main at its own
commit), and a merge without conflicts is committed.
"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import sync  # noqa: E402


def run(cwd, *args):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True).stdout.strip()


class StoppedMerge(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="erw900sync_")
        self.origin = os.path.join(self.tmp, "origin.git")
        self.work = os.path.join(self.tmp, "work")
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", self.origin], check=True)
        subprocess.run(["git", "clone", "-q", self.origin, self.work], check=True, capture_output=True)
        for k, v in (("user.email", "t@example.org"), ("user.name", "t"), ("commit.gpgsign", "false")):
            run(self.work, "config", k, v)
        self.write("board.json", "base\n")
        self.write("other.txt", "base\n")
        run(self.work, "add", "-A")
        run(self.work, "commit", "-q", "-m", "base")
        run(self.work, "push", "-q", "origin", "HEAD:main")
        self.other = os.path.join(self.tmp, "other")
        subprocess.run(["git", "clone", "-q", self.origin, self.other], check=True, capture_output=True)
        for k, v in (("user.email", "t@example.org"), ("user.name", "t"), ("commit.gpgsign", "false")):
            run(self.other, "config", k, v)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def write(self, name, text, where=None):
        with open(os.path.join(where or self.work, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)

    def remote_change(self, name, text):
        self.write(name, text, self.other)
        run(self.other, "commit", "-q", "-am", "remote")
        run(self.other, "push", "-q", "origin", "HEAD:main")
        run(self.work, "fetch", "-q", "origin")

    def test_a_conflict_outside_the_metadata_is_aborted(self):
        self.write("board.json", "local\n")
        run(self.work, "commit", "-q", "-am", "local page files")
        head = run(self.work, "rev-parse", "HEAD")
        self.remote_change("board.json", "remote\n")
        with mock.patch.object(sync, "ROOT", self.work):
            with self.assertRaises(RuntimeError) as e:
                sync.merge_or_abort()
        self.assertIn("aborted", str(e.exception))
        self.assertFalse(os.path.exists(os.path.join(self.work, ".git", "MERGE_HEAD")))
        self.assertEqual(run(self.work, "status", "--porcelain"), "")
        self.assertEqual(run(self.work, "rev-parse", "HEAD"), head)

    def test_a_merge_without_conflicts_is_committed(self):
        self.write("board.json", "local\n")
        run(self.work, "commit", "-q", "-am", "local page files")
        self.remote_change("other.txt", "remote\n")
        with mock.patch.object(sync, "ROOT", self.work):
            sync.merge_or_abort()
        self.assertEqual(run(self.work, "status", "--porcelain"), "")
        self.assertEqual(run(self.work, "rev-list", "--count", "HEAD..origin/main"), "0")


if __name__ == "__main__":
    unittest.main()
