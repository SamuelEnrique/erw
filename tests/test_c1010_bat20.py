"""Chain 1010, item BAT-20: the build-out tab of /storage, ERCOT's view, says "ERCOT's market monitor puts Texas above
17,000 MW and 31,500 MWh at the end of 2025, where EIA lists 13,909 MW and 21,579 MWh. ERCOT counts a battery once it
can be dispatched, EIA once its owner reports it operating."

Energy Research Warehouse (ERW). The monitor's two figures are its report's own words, read in the report on 29 December
2026 ("The installed capacity of ESRs increased to more than 17,000 MW and 31,500 MWh by the end of 2025"), typed once
with the report's address (site/lib/buildout.ts, MONITOR_FLEET). EIA's two are rows of storage_buildout_monthly for
December 2025, drawn with their check keys, not typed.

  site/scripts/test-c1010-bat20.mjs (node, no build; skipped where node or the site's packages are absent) draws the
  sentence from the page's fixture and checks its place in the view;
  where the tables are on the machine (ERW_TABLES_DIR) the two rows are read from the table itself.

    python -m unittest tests.test_c1010_bat20 -v
"""

import csv
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)
TABLES = os.environ.get("ERW_TABLES_DIR", "")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class Bat20(unittest.TestCase):
    def test_the_sentence_is_drawn_from_the_tables_rows(self):
        if not shutil.which("node") or not os.path.isdir(os.path.join(SITE, "node_modules")):
            raise unittest.SkipTest("node or the site's packages are not on this machine")
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/test-c1010-bat20.mjs"],
                           cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=300)
        self.assertEqual(r.returncode, 0, r.stdout[-1500:] + r.stderr[-3000:])
        self.assertIn("ok: EIA 13,909 MW and 21,579 MWh", r.stdout)

    def test_the_monitors_figures_are_typed_once_with_the_report(self):
        lib = src("site", "lib", "buildout.ts")
        self.assertIn("MONITOR_FLEET", lib)
        self.assertIn("https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf", lib)
        parts = src("site", "app", "storage", "buildout", "parts.tsx")
        self.assertIn("ERCOT counts a battery once it can be dispatched, EIA once its owner reports it operating.", parts)
        # EIA's figures are rows, not digits in the code
        for typed in ("13,909", "13909", "21,579", "21579"):
            self.assertNotIn(typed, parts)
            self.assertNotIn(typed, src("site", "app", "storage", "buildout", "view.tsx"))

    def test_the_method_note_says_it(self):
        note = src("docs", "methods", "storage_buildout.md")
        self.assertIn("more than 17,000 MW and 31,500 MWh by the end of 2025", note)
        self.assertIn("13,909", note)

    def test_no_em_dash(self):
        for p in (("site", "lib", "buildout.ts"), ("site", "app", "storage", "buildout", "parts.tsx"), ("site", "app", "storage", "buildout", "view.tsx"),
                  ("site", "scripts", "test-c1010-bat20.mjs"), ("docs", "methods", "storage_buildout.md")):
            self.assertNotIn(EM, src(*p), p)

    def test_on_the_table_itself(self):
        path = os.path.join(TABLES, "storage_buildout_monthly.csv") if TABLES else ""
        if not path or not os.path.exists(path):
            raise unittest.SkipTest("storage_buildout_monthly is not on this machine (ERW_TABLES_DIR)")
        got = {}
        with open(path, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(ln for ln in f if not ln.startswith("#")):
                if r["entity"] == "iso:ercot" and r["ts_utc"][:7] == "2025-12" and r["variable"] in ("battery_operating_mw", "battery_operating_mwh"):
                    got[r["variable"]] = float(r["value"])
        self.assertEqual(round(got["battery_operating_mw"]), 13909)
        self.assertEqual(round(got["battery_operating_mwh"]), 21579)


if __name__ == "__main__":
    unittest.main()
