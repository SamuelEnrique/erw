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
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRIVATE = os.path.join(ROOT, "package", "src", "erw", "private")
FILES = ["test_private_intake.py", "test_private_seal.py", "test_private_run.py", "test_private_load.py",
         "test_private_meter.py", "test_private_madeup.py", "test_private_pull.py", "test_private_seal_sweep.py",
         "test_private_seal_network.py", "test_private_large.py",   # since chain 906 (the large-load run)
         "test_private_revenue.py"]                                  # since chain 906 (the battery revenue run)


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
        try:
            # a test that waits for ever writes where it stands after two minutes, and the run is ended at fifteen
            r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
                                "-o", "faulthandler_timeout=120"]
                               + [os.path.join(ROOT, "package", "tests", f) for f in FILES],
                               cwd=ROOT, env=env, capture_output=True, text=True, timeout=900)
        except subprocess.TimeoutExpired as exc:
            said = "".join(part.decode("utf-8", "replace") if isinstance(part, bytes) else (part or "")
                           for part in (exc.stdout, exc.stderr))
            self.fail("the package's tests did not end in 900 seconds. The last they wrote:\n" + said[-6000:])
        self.assertEqual(r.returncode, 0, (r.stdout + r.stderr)[-6000:])
        counted = re.search(r"(\d+) passed", r.stdout)
        self.assertIsNotNone(counted, r.stdout[-2000:])
        self.assertGreaterEqual(int(counted.group(1)), 330)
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
        large = src("package", "src", "erw", "private", "large.py")
        self.assertIn("with sealed(ws.root):", large.split("def run_large(", 1)[1].split("\ndef ", 1)[0])
        revenue = src("package", "src", "erw", "private", "revenue.py")
        self.assertIn("with sealed(ws.root):", revenue.split("def run_revenue(", 1)[1].split("\ndef ", 1)[0])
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


# What erw.private writes at the top of a typed table and of an answer, and in a run's manifest. A tracked data file
# that holds one is a reader's own rows or figures in the repository.
PRIVATE_MARKS = ("# PRIVATE. A reader's own rows", "# License: private",
                 "PRIVATE. This folder holds the reader's own figures", '"license": "private"')
DATA_FILES = ("*.csv", "*.tsv", "*.txt", "*.json")


def private_files(folder):
    """The tracked data files of a git folder that hold a mark of erw.private's, or rows whose x_license is private.
    None when the folder is not a clone or git is not there."""
    def grep(*args):
        try:
            done = subprocess.run(["git", "-C", folder, "grep", "-l", "-I", "-F", *args, "--", *DATA_FILES],
                                  capture_output=True, text=True, encoding="utf-8", timeout=600)
        except (OSError, subprocess.TimeoutExpired):
            return None
        return None if done.returncode > 1 else [x for x in done.stdout.splitlines() if x]

    marked = grep(*[a for m in PRIVATE_MARKS for a in ("-e", m)])
    licensed = grep("-e", "x_license")
    if marked is None or licensed is None:
        return None
    found = set(marked)
    for name in licensed:
        if not name.endswith((".csv", ".tsv")):
            continue
        with open(os.path.join(folder, name), encoding="utf-8", errors="replace") as f:
            rows = [x.rstrip("\r\n") for x in f if not x.startswith("#")][:50]
        if not rows:
            continue
        sep = "\t" if name.endswith(".tsv") else ","
        head = [c.strip().strip('"') for c in rows[0].split(sep)]
        if "x_license" not in head:
            continue
        at = head.index("x_license")
        for row in rows[1:]:
            cells = row.split(sep)
            if len(cells) > at and cells[at].strip().strip('"') == "private":
                found.add(name)
                break
    return sorted(found)


class NothingPrivateInTheRepository(unittest.TestCase):
    def test_no_tracked_data_file_is_a_typed_private_table_or_a_private_answer(self):
        found = private_files(ROOT)
        if found is None:
            self.skipTest("not a clone, or git is not on this machine")
        self.assertEqual(found, [], "a reader's own rows or figures are in the repository: take the file out of "
                                    "the commit (and out of the branch's history) before anything lands")

    def test_the_marks_looked_for_are_the_ones_the_package_writes_and_the_search_finds_them(self):
        intake = src("package", "src", "erw", "private", "intake.py")
        self.assertIn('f"# PRIVATE. A reader\'s own rows, typed on this machine by erw.private', intake)
        self.assertIn('f"# License: {LICENSE}.', intake)
        self.assertIn('LICENSE = "private"', src("package", "src", "erw", "private", "workspace.py"))
        run = src("package", "src", "erw", "private", "run.py")
        self.assertIn('PRIVATE_LINE = "PRIVATE. This folder holds the reader\'s own figures.', run)
        for name in ("run.py", "load.py", "meter.py", "large.py", "revenue.py"):
            self.assertIn('"license": LICENSE', src("package", "src", "erw", "private", name), name)
        # a clone made here, holding the forms a workspace's files take: every one is found, and a plain file is not.
        # The rows are made up by this test: invented numbers, not data.
        with tempfile.TemporaryDirectory() as tmp:
            def git(*args):
                return subprocess.run(["git", "-C", tmp, *args], capture_output=True, text=True, encoding="utf-8")

            try:
                made = git("init", "-q")
            except OSError:
                self.skipTest("git is not on this machine")
            if made.returncode:
                self.skipTest("git could not make a repository in a temporary folder")
            files = {
                "typed.csv": "# PRIVATE. A reader's own rows, typed on this machine by erw.private (made up)\n"
                             "entity,variable,ts_utc,value\nmine:a,energy_use,2026-01-01T00:00:00Z,1\n",
                "second_line.csv": "# made up by a test\n# License: private. Not ERW data.\nentity,value\nmine:a,1\n",
                "runs/one/answer.txt": "ERW private run: made up by a test\nPRIVATE. This folder holds the reader's "
                                       "own figures. License: private. Not ERW data.\n",
                "runs/one/run.json": '{\n "run": "bills",\n "license": "private"\n}\n',
                "runs/one/inputs_private.csv": "entity,variable,value,x_license\nmine:a,bill_amount,1.0,private\n",
                "plain.csv": "# a public table, made up by a test\nentity,variable,value,x_license\na,b,1,public\n",
                "codebook.csv": "name,meaning\nx_license,the license of a row; private in a reader's own table\n",
                "note.md": "A typed table begins `# PRIVATE. A reader's own rows` and says `# License: private`.\n",
            }
            for name, text in files.items():
                path = os.path.join(tmp, *name.split("/"))
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "w", encoding="utf-8", newline="\n") as f:
                    f.write(text)
            git("add", "-A")
            self.assertEqual(private_files(tmp), ["runs/one/answer.txt", "runs/one/inputs_private.csv",
                                                  "runs/one/run.json", "second_line.csv", "typed.csv"])

    def test_every_file_of_the_fixture_folder_says_it_is_a_fixture(self):
        folder = os.path.join(ROOT, "package", "tests", "fixtures", "private")
        names = sorted(os.listdir(folder))
        self.assertGreaterEqual(len(names), 8)
        for name in names:
            if os.path.isdir(os.path.join(folder, name)):
                continue
            self.assertTrue(name.startswith("fixture_") or name in ("make_fixtures.py", "make_fixtures_large.py",
                                                                    "make_fixtures_revenue.py"), name)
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
