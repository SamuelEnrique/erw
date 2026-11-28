"""Session 11200 (chain 760, part E): the nightly commit's rebase resolves the generated metadata row by row.

A temporary repository: main and the data machine's commit both rewrite coverage.csv (different rows, and one row on
both sides with different runs); the rebase stops; scripts/resolve_metadata.py keeps each table's row from the side
with the later last_run, stages the file, and the rebase continues. A conflict in any other file is left (exit 1).
"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEADER = "table,iso,market,n_nodes,interval,ts_min,ts_max,n_rows,source_report,last_run,validator_status,license,sector,derived,tier\n"


def row(t, n, run):
    return f"{t},,,,,,,{n},,{run},pass,public,power,no,source\n"


class TheResolver(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.d, "scripts"))
        os.makedirs(os.path.join(self.d, "warehouse", "metadata"))
        shutil.copy(os.path.join(ROOT, "scripts", "resolve_metadata.py"), os.path.join(self.d, "scripts"))
        self.g("init", "-q", "-b", "main")
        self.g("config", "user.email", "t@example.org")
        self.g("config", "user.name", "t")
        self.write("warehouse/metadata/coverage.csv", HEADER + row("a", 1, "2026-11-01") + row("b", 1, "2026-11-01"))
        self.write("other.txt", "x\n")
        self.g("add", "-A")
        self.g("commit", "-q", "-m", "base")

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def g(self, *args, check=True):
        return subprocess.run(["git", *args], cwd=self.d, capture_output=True, text=True, check=check)

    def write(self, path, text):
        with open(os.path.join(self.d, path), "w", encoding="utf-8", newline="") as fh:
            fh.write(text)

    def read(self, path):
        with open(os.path.join(self.d, path), encoding="utf-8") as fh:
            return fh.read()

    def resolver(self):
        return subprocess.run([sys.executable, os.path.join(self.d, "scripts", "resolve_metadata.py")], cwd=self.d,
                              capture_output=True, text=True)

    def test_later_run_wins_and_the_rebase_goes_on(self):
        self.g("checkout", "-q", "-b", "dm")
        self.write("warehouse/metadata/coverage.csv", HEADER + row("a", 5, "2026-11-28") + row("b", 1, "2026-11-01"))
        self.g("commit", "-qam", "data machine")
        self.g("checkout", "-q", "main")
        self.write("warehouse/metadata/coverage.csv", HEADER + row("a", 3, "2026-11-27") + row("b", 9, "2026-11-28"))
        self.g("commit", "-qam", "landing")
        self.g("checkout", "-q", "dm")
        self.assertNotEqual(self.g("rebase", "main", check=False).returncode, 0)
        r = self.resolver()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        env = dict(os.environ, GIT_EDITOR="true")
        self.assertEqual(subprocess.run(["git", "rebase", "--continue"], cwd=self.d, env=env, capture_output=True).returncode, 0)
        text = self.read("warehouse/metadata/coverage.csv")
        self.assertIn(row("a", 5, "2026-11-28"), text)   # the data machine's later run
        self.assertIn(row("b", 9, "2026-11-28"), text)   # main's later run
        self.assertNotIn("<<<<<<<", text)

    def test_another_file_is_left(self):
        self.g("checkout", "-q", "-b", "dm")
        self.write("other.txt", "dm\n")
        self.g("commit", "-qam", "data machine")
        self.g("checkout", "-q", "main")
        self.write("other.txt", "main\n")
        self.g("commit", "-qam", "landing")
        self.g("checkout", "-q", "dm")
        self.assertNotEqual(self.g("rebase", "main", check=False).returncode, 0)
        self.assertEqual(self.resolver().returncode, 1)
        self.g("rebase", "--abort")


if __name__ == "__main__":
    unittest.main()
