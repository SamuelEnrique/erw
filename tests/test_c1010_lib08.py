"""Chain 1010, OWNER item LIB-08 (session 49101), the part that deletes nothing: the README no longer says "never",
and no further table that is not public may join the files git tracks.

Energy Research Warehouse (ERW). README.md said internal tables "are never shown on the site or redistributed". Seven
tables whose verdict is not public are files of this repository (warehouse/output): the two news tables and five
datacenter tables. The owner's list asks to take them out of the files git tracks; the chain's rule for the night was
"Delete no file that git tracks", so that step waits for Samuel, and the README says what is so until it is made.

  1. the README does not say "never", and says that seven such tables are files of the repository;
  2. the tables git tracks in warehouse/output whose verdict is not public are among the seven the list names: none
     has been added. (When the owner's step is made, the test of the list stands: every table git tracks there has the
     verdict public. This test then still passes, and its second sentence can go.)

    python -m unittest tests.test_c1010_lib08 -v
"""

import os
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "package", "src"))
SEVEN = {"news_stories", "datacenter_projects_evidence", "news_index", "datacenter_projects", "datacenter_facilities",
         "datacenter_operator_sites", "datacenter_queue_positions"}


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheReadme(unittest.TestCase):
    def test_it_does_not_say_never(self):
        rule = src("README.md").split("## License rule")[1].split("\n## ")[0]
        self.assertNotIn("never shown on the site or redistributed", rule)
        self.assertNotIn("never", rule)
        self.assertIn("Seven tables that are not public are still files of this repository", rule)
        self.assertIn("its history will hold them after that", rule)
        self.assertIn("Every table is `public` or `internal`.", rule)          # what the paragraph had


class TheFilesGitTracks(unittest.TestCase):
    def test_no_table_that_is_not_public_has_joined_them(self):
        git = shutil.which("git")
        if not git or not os.path.exists(os.path.join(ROOT, ".git")):
            self.skipTest("not a git checkout")
        r = subprocess.run([git, "ls-files", "warehouse/output"], cwd=ROOT, capture_output=True, text=True)
        if r.returncode != 0:
            self.skipTest("git ls-files did not run")
        from erw import licenses
        lic = {x["table"]: x["verdict"] for x in licenses.build(Path(ROOT))}
        tracked = {os.path.basename(f)[:-4] for f in r.stdout.split() if f.endswith(".csv") and f.count("/") == 2}
        self.assertTrue(tracked, "no table is tracked in warehouse/output")
        not_public = {t for t in tracked if lic.get(t) != "public"}
        self.assertLessEqual(not_public, SEVEN, sorted(not_public - SEVEN))


if __name__ == "__main__":
    unittest.main()
