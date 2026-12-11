"""Chain 870, session 17080 (Samuel's part A of 11 December 2026): curtailment below the system level, by place and hour,
for CAISO and SPP, on /curtailment.

CAISO publishes no curtailment by place; its reason (local or system) is the nearest, and the table's total for 1 January to
1 May 2025 agrees with CAISO's own report of 1 May 2025 to the megawatt hour. SPP publishes its balancing authority areas;
the hourly table is not yet matched to SPP's market monitor, so its block is drawn in the internal view only.
"""

import json
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class BelowSystemPage(unittest.TestCase):
    def test_spp_only_in_the_internal_view(self):
        page = read("site", "app", "curtailment", "page.tsx")
        self.assertIn('{c.grid === "spp" && internal ? <SppBelow file={belowJson as unknown as BelowFile} /> : null}', page)
        self.assertIn('{c.grid === "caiso" ? <CaliforniaBelow file={belowJson as unknown as BelowFile} /> : null}', page)

    def test_the_page_says_the_check_and_the_place(self):
        b = read("site", "app", "curtailment", "BelowSystem.tsx")
        self.assertIn("They agree to the megawatt hour.", b)
        self.assertIn("Not yet matched to a published figure, so this stays internal.", b)
        m = read("docs", "methods", "curtailment.md")
        self.assertIn("## Below the system: by place and hour (chain 870, 11 December 2026)", m)
        self.assertIn("Neither CAISO nor SPP publishes curtailment by zone, node or county", m)

    def test_the_check_figures_are_caisos(self):
        s = read("warehouse", "derived", "curtailment_below_system.py")
        self.assertIn("local=1797072 + 632, system=500658, total=2298361", s)
        self.assertIn('SPP_CHECK = dict(mw={"2025": 1382},', s)

    def test_spp_table_stays_internal(self):
        c = read("warehouse", "connectors", "spp_curtailment_hourly.py")
        self.assertIn("ip.set_out_dir(a.out_dir or INTERNAL_DIR)", c)
        self.assertIn('"output", "analysis_internal")', c)
        cov = read("warehouse", "metadata", "coverage.csv")
        self.assertNotIn("\nspp_curtailment_hourly,", cov)

    def test_no_dash(self):
        for p in (("site", "app", "curtailment", "BelowSystem.tsx"), ("warehouse", "derived", "curtailment_below_system.py"),
                  ("warehouse", "connectors", "spp_curtailment_hourly.py"), ("docs", "methods", "curtailment.md"),
                  ("tests", "test_session17080.py")):
            t = read(*p)
            self.assertNotIn(chr(0x2014), t, p)
            self.assertNotIn(chr(0x2013), t, p)


class BelowSystemFile(unittest.TestCase):
    def setUp(self):
        self.f = json.loads(read("site", "data", "curtailment", "below_system.json"))

    def test_caiso_check_holds(self):
        k = self.f["caiso"]["check"]
        self.assertTrue(k["matches"])
        self.assertEqual(round(k["table_local"]), 1797704)
        self.assertEqual(round(k["table_system"]), 500658)
        self.assertEqual(round(k["table_total"]), 2298361)

    def test_twelve_whole_months_and_24_hours(self):
        for g in ("caiso", "spp"):
            b = self.f[g]
            self.assertEqual(len(b["months"]), 12)
            self.assertTrue(all(re.fullmatch(r"\d{4}-\d{2}", m) for m in b["months"]))
            for v in b["by_hour_mwh"].values():
                self.assertEqual(len(v), 24)

    def test_spp_is_internal_and_not_matched(self):
        s = self.f["spp"]
        self.assertTrue(s["internal"])
        self.assertIn("SPP", s["by_month_mwh"])
        self.assertFalse(s["check"]["matches"])


if __name__ == "__main__":
    unittest.main()
