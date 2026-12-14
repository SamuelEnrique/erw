"""Session 24003 (chain 915, 14 December 2026): the private data path's proof, run by the gate.

Energy Research Warehouse (ERW). The erw package's private path (package/src/erw/private/) keeps a reader's own
files on the reader's machine. Its tests are pytest files under package/tests, which the gate's suite does not
collect (it collects tests/ alone, and the daily run's "package tests" step names test_erw.py only). This file runs
them from here, so that a change that lets a private run open a connection, or write outside its workspace, stops a
landing.

No network, no model, no build. Every file the package's tests read is a fixture: invented, named fixture_...

    python -m unittest tests.test_session24003_private -v
"""

import ast
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRIVATE = os.path.join(ROOT, "package", "src", "erw", "private")
FILES = ["test_private_intake.py", "test_private_seal.py", "test_private_run.py", "test_private_load.py",
         "test_private_meter.py", "test_private_madeup.py", "test_private_pull.py"]


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class ThePackagesOwnTests(unittest.TestCase):
    def test_the_package_files_pass_on_this_checkouts_code(self):
        try:
            import pytest  # noqa: F401
        except ImportError:
            self.skipTest("pytest is not installed (requirements.txt names it)")
        env = dict(os.environ)
        # this checkout's package first, whatever copy the interpreter has installed
        env["PYTHONPATH"] = os.path.join(ROOT, "package", "src") + os.pathsep + env.get("PYTHONPATH", "")
        env.pop("ERW_PRIVATE_DIR", None)
        r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"]
                           + [os.path.join(ROOT, "package", "tests", f) for f in FILES],
                           cwd=ROOT, env=env, capture_output=True, text=True, timeout=900)
        self.assertEqual(r.returncode, 0, (r.stdout + r.stderr)[-6000:])
        counted = re.search(r"(\d+) passed", r.stdout)
        self.assertIsNotNone(counted, r.stdout[-2000:])
        self.assertGreaterEqual(int(counted.group(1)), 168)
        self.assertNotIn("failed", r.stdout.splitlines()[-1])


class TheSource(unittest.TestCase):
    """Read from the files, with nothing imported: the two walls a later change must not take down."""

    def test_only_the_pull_imports_the_packages_readers(self):
        for name in sorted(os.listdir(PRIVATE)):
            if not name.endswith(".py"):
                continue
            tree = ast.parse(src("package", "src", "erw", "private", name))
            for node in ast.walk(tree):
                names = []
                if isinstance(node, ast.Import):
                    names = [a.name for a in node.names]
                elif isinstance(node, ast.ImportFrom) and not node.level:
                    names = [node.module]
                elif isinstance(node, ast.ImportFrom) and node.level > 1:
                    # two dots reach erw itself: only the own-file check, which opens no connection
                    self.assertIn(node.module or "", ("", "ownfile"), name)
                    if not node.module:
                        self.assertEqual([a.name for a in node.names], ["ownfile"], name)
                for n in names:
                    top = n.split(".")[0]
                    if top == "erw":
                        self.assertEqual(name, "public.py", f"{name} imports erw")
                    self.assertNotIn(top, ("socket", "urllib", "http", "requests", "subprocess", "ftplib", "smtplib"),
                                     f"{name} imports {n}")

    def test_both_runs_open_inside_the_seal_and_the_pull_refuses_one(self):
        run = src("package", "src", "erw", "private", "run.py")
        for name in ("run_bills", "run_battery"):
            body = run.split(f"def {name}(", 1)[1].split("\ndef ", 1)[0]
            self.assertIn("with sealed(ws.root):", body, name)
        load = src("package", "src", "erw", "private", "load.py")
        self.assertIn("with sealed(ws.root):", load.split("def run_load(", 1)[1].split("\ndef ", 1)[0])
        meter = src("package", "src", "erw", "private", "meter.py")
        self.assertIn("with sealed(ws.root):", meter.split("def run_meter(", 1)[1].split("\ndef ", 1)[0])
        public = src("package", "src", "erw", "private", "public.py")
        head = public.split("def pull(", 1)[1].split("import erw", 1)[0]
        self.assertIn("if is_sealed():", head)
        self.assertNotIn("ws.private", public)

    def test_a_workspace_is_refused_inside_a_repository_and_a_synced_folder(self):
        ws = src("package", "src", "erw", "private", "workspace.py")
        self.assertIn('REPOSITORY_MARKS = (".git", ".hg", ".svn")', ws)
        for word in ("onedrive", "dropbox", "google drive", "icloud drive"):
            self.assertIn(f'"{word}"', ws)
        for call in ("def create", "def open"):
            body = ws.split(call, 1)[1].split("\n    @classmethod", 1)[0].split("\n    def ", 1)[0]
            self.assertIn("refuse_place(", body, call)


class NothingPrivateInTheRepository(unittest.TestCase):
    def test_every_file_of_the_fixture_folder_says_it_is_a_fixture(self):
        folder = os.path.join(ROOT, "package", "tests", "fixtures", "private")
        names = sorted(os.listdir(folder))
        self.assertGreaterEqual(len(names), 8)
        for name in names:
            if os.path.isdir(os.path.join(folder, name)):
                continue
            self.assertTrue(name.startswith("fixture_") or name == "make_fixtures.py", name)
            text = src("package", "tests", "fixtures", "private", name)
            self.assertIn("FIXTURE", text.splitlines()[0] if name.endswith(".csv") else text, name)

    def test_the_documents_say_where_a_private_figure_may_not_go(self):
        how = src("docs", "private_data.md")
        self.assertIn("No real bill, name, address or account number goes into the repository, a commit message, a log",
                      how)
        for d in (("docs", "private_data.md"), ("docs", "methods", "private_data.md"),
                  ("docs", "methods", "private_data_battery.md")):
            text = src(*d)
            self.assertNotIn(chr(0x2014), text, d)
            self.assertNotIn(chr(0x2013), text, d)

    def test_the_paths_note_names_no_page_a_reviewer_may_not_open(self):
        # every note of docs/methods is a page unless site/lib/reviewer.ts shuts it by its name (ruling of 4 December)
        note = src("docs", "methods", "private_data.md")
        self.assertEqual(sorted(set(re.findall(r"batter\w*|storage|shoulder|seller|game\w*", note, re.I))), [])
        never = re.search(r"export const NEVER = /(.*)/i;", src("site", "lib", "reviewer.ts")).group(1)
        self.assertTrue(never.startswith("batter|"))
        self.assertTrue(re.search("batter", "/data/methods/private_data_battery"))


if __name__ == "__main__":
    unittest.main()
