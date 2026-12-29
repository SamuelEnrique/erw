"""Chain 1010, item LIB-07 (session 49101): "Public" counts the tables whose verdict is public, and the ones that wait
are named beside it.

Energy Research Warehouse (ERW). STATUS.md's row "Public", which /start, /about and /data print, counted every table
the coverage list flags public. The license record (docs/licenses.md, "Every table") gives each table one verdict:
public, internal or unsettled, and an unsettled table waits for a publisher's written permission or for the
publisher's terms to be read; the ERW does not redistribute it until then. So the row counted as public some tables
that are not.

Now warehouse/metadata/build_status.py counts "Public" by the verdict, adds a row for the tables that wait, and writes
the sentence "N more wait for a publisher's permission and are not shown" with N counted; the site's bundle reads the
row and the counts part prints the sentence. Every figure is counted here from the repository's own files; none is
typed in this test.

    python -m unittest tests.test_c1010_lib07 -v
"""

import csv
import os
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
sys.path.insert(0, os.path.join(ROOT, "package", "src"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "metadata"))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def coverage():
    with open(os.path.join(ROOT, "warehouse", "metadata", "coverage.csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def verdicts():
    from erw import licenses
    return {r["table"]: r for r in licenses.build(Path(ROOT))}


class TheBuildersRows(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try:
            import pandas as pd
            import build_status
        except Exception as e:                      # a machine without the warehouse's packages
            raise unittest.SkipTest(f"build_status could not be imported: {e}")
        cov = pd.read_csv(os.path.join(ROOT, "warehouse", "metadata", "coverage.csv"), dtype=str, keep_default_na=False)
        cov["n_rows"] = cov["n_rows"].astype(int)
        cls.lines = build_status.table_rows(cov, build_status.table_verdicts())
        cls.text = "\n".join(cls.lines)
        cls.cov, cls.lic = coverage(), verdicts()

    def row(self, label):
        m = re.search(rf"^\| {re.escape(label)} \| ([0-9,]+) \| ([0-9,]+) \|$", self.text, re.M)
        self.assertIsNotNone(m, label)
        return int(m.group(1).replace(",", "")), int(m.group(2).replace(",", ""))

    def counted(self, want):
        rows = [r for r in self.cov if want(r, self.lic.get(r["table"], {}))]
        return len(rows), sum(int(r["n_rows"]) for r in rows)

    def test_public_is_counted_by_the_verdict(self):
        self.assertEqual(self.row("Public"), self.counted(lambda r, v: v.get("verdict") == "public"))
        flagged = self.counted(lambda r, v: r["license"] == "public")
        self.assertLess(self.row("Public")[0], flagged[0], "the flag counts more tables than the verdict does")

    def test_the_tables_that_wait_have_a_row_and_the_sentence(self):
        wait = self.counted(lambda r, v: r["license"] == "public" and v.get("verdict") != "public")
        self.assertEqual(self.row("Waiting, not shown"), wait)
        self.assertGreater(wait[0], 0)
        self.assertIn(f"{wait[0]} more wait for a publisher's permission and are not shown", self.text)
        unread = self.counted(lambda r, v: r["license"] == "public" and v.get("verdict") != "public" and v.get("status") != "license needed")[0]
        if unread:
            self.assertIn(f"({unread} of them for the publisher's terms to be read)", self.text)

    def test_the_three_rows_make_the_whole(self):
        parts = [self.row(x) for x in ("Public", "Waiting, not shown", "Internal (never shown publicly)")]
        self.assertEqual(self.row("All"), (sum(p[0] for p in parts), sum(p[1] for p in parts)))
        self.assertEqual(self.row("All")[0], len(self.cov))

    def test_the_license_records_own_summary_agrees(self):
        m = re.search(r"(\d+) public, (\d+) internal, (\d+) unsettled", src("docs", "licenses.md"))
        self.assertEqual((self.row("Public")[0], self.row("Internal (never shown publicly)")[0], self.row("Waiting, not shown")[0]),
                         tuple(int(x) for x in m.groups()))


class TheSite(unittest.TestCase):
    def test_the_bundle_reads_the_row_and_the_part_prints_the_sentence(self):
        bc = src("site", "scripts", "build-content.mjs")
        self.assertIn('import { parseStatus } from "./warehouse-status.mjs";', bc)
        part = src("site", "components", "look", "WarehouseCounts.tsx")
        self.assertIn("more wait for a publisher&apos;s permission and are not shown", part)
        self.assertIn("status.waiting", part)
        self.assertNotRegex(part, r"\b59\b|\b557\b|\b616\b", "no count is typed in the part")
        self.assertIn("waiting?:", part)

    def test_node(self):
        node = shutil.which("node")
        if not node or not os.path.isdir(os.path.join(SITE, "node_modules")):
            self.skipTest("node or the site's packages are absent: node --import ./scripts/tsx-register.mjs scripts/test-c1010-lib07.mjs")
        r = subprocess.run([node, "--import", "./scripts/tsx-register.mjs", "scripts/test-c1010-lib07.mjs"], cwd=SITE,
                           capture_output=True, text=True, timeout=300)
        self.assertEqual(r.returncode, 0, (r.stdout + r.stderr)[-1500:])
        self.assertIn("ok", r.stdout)


if __name__ == "__main__":
    unittest.main()
