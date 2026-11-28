"""Session 11415 (chain 770, part D), finding 2 of docs/reviews/allgrids-model-audit-2026-11-28.md: a count the site
holds for a license neither sorts the regions table nor reaches its CSV.

The regions section of the All grids tab (https://erw-flame.vercel.app/cost-of-power?view=allgrids#regions) draws a
count of a table the site holds for a license as a blank whatever its file carries. The sort (`rowsShown`) and the
CSV (`tableCsv`) read the file's figure, not the blank: sorted by a held column the rows took the held figures' order,
and the CSV printed them. The builder's first files of 28 November carried the datacenter counts so (data request
584). The fix applies the site's holds to the table before anything reads it; on the files of 28 November no cell is
held by the site alone, so nothing a reader sees moves.

    python -m pytest tests/test_audit_allgrids_2.py
"""
import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")
REACT = os.path.isdir(os.path.join(SITE, "node_modules", "react"))


class AHeldCountNeitherSortsNorDownloads(unittest.TestCase):
    @unittest.skipUnless(NODE and REACT, "node or the site's packages are not installed")
    def test_on_the_fixture_and_the_files(self):
        r = subprocess.run([NODE, "--import", "./scripts/tsx-register.mjs", "scripts/test-audit-allgrids-2.mjs"],
                           capture_output=True, text=True, encoding="utf-8", cwd=SITE, timeout=900)
        self.assertEqual(r.returncode, 0, r.stdout[-3000:] + r.stderr[-1000:])
        self.assertRegex(r.stdout, r"ok: \d+ checks of finding 2")

    def test_the_section_reads_the_held_table(self):
        with open(os.path.join(SITE, "app", "cost-of-power", "RegionsSection.tsx"), encoding="utf-8") as fh:
            code = fh.read()
        self.assertIn("export function shownTable(", code)
        self.assertIn("const table = shownTable(got.table, index);", code)


if __name__ == "__main__":
    unittest.main()
