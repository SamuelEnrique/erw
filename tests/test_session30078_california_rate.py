"""Session 30078: California's CO2 rate from 12 December 2023 to the join is the ERW's own computation (Samuel's yes of 22 December 2026).

The arithmetic is checked on made-up hours, never on a real figure; the committed file of CAISO's hours is checked for its shape and its
bounds, and, where the warehouse's tables are on the machine, against them.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import caiso_join as cj  # noqa: E402

OUT = os.path.join(ROOT, "warehouse", "output")
EIA = ["net_generation_mwh", "co2_emissions_generated", "co2_emissions_natural_gas", "co2_emissions_imported", "co2_emissions_exported",
       "co2_emissions_consumed"]


def made_up(stamps):
    """EIA's hours: 10,000 MWh and 3,000 t, of them 2,500 t of gas, 1,000 t imported and 400 t exported."""
    x = pd.DataFrame([[10000.0, 3000.0, 2500.0, 1000.0, 400.0, 3600.0]] * len(stamps), columns=EIA)
    x.index = pd.to_datetime(stamps, utc=True)
    return x


def window(folder, stamps, gas=5000.0, own=9000.0):
    path = os.path.join(folder, "w.csv")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("# made-up hours of a test\nts_utc,natural_gas_mw,net_generation_mwh\n" + "".join(f"{s},{gas},{own}\n" for s in stamps))
    return path


class Arithmetic(unittest.TestCase):
    def setUp(self):
        import tempfile
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.stamps = ["2023-12-12T07:00:00Z", "2023-12-12T08:00:00Z", "2024-06-01T12:00:00Z", "2025-12-16T07:00:00Z", "2025-12-16T08:00:00Z"]

    def test_the_window_is_rebuilt_and_nothing_else_moves(self):
        got = cj.rebuilt_hours(made_up(self.stamps), window(self.tmp.name, self.stamps))
        made = 3000 - 2500 + cj.F_GAS * 5000
        self.assertEqual(got["co2_emissions_generated"].round(6).tolist(), [3000.0] + [round(made, 6)] * 3 + [3000.0])
        self.assertEqual(got["net_generation_mwh"].tolist(), [10000.0, 9000.0, 9000.0, 9000.0, 10000.0])
        # the exports leave the pool at the pool's own rate: 400 t of 4,000 is a tenth, and a tenth of the new pool leaves
        self.assertAlmostEqual(got["co2_emissions_consumed"].iloc[1], 0.9 * (made + 1000), places=6)
        self.assertEqual(got["co2_emissions_consumed"].iloc[[0, 4]].tolist(), [3600.0, 3600.0])
        self.assertEqual(got["co2_emissions_natural_gas"].tolist(), [2500.0] * 5)      # EIA's own columns stay EIA's

    def test_an_hour_caiso_does_not_hold_is_blank_never_eias(self):
        got = cj.rebuilt_hours(made_up(self.stamps), window(self.tmp.name, [self.stamps[1]]))
        for c in ("co2_emissions_generated", "co2_emissions_consumed", "net_generation_mwh"):
            self.assertEqual(got[c].isna().tolist(), [False, False, True, True, False], c)

    def test_the_builders_rate(self):
        own = cj.rebuilt_hours(made_up(self.stamps), window(self.tmp.name, self.stamps[:3]))
        j = pd.DataFrame({"ts_utc": self.stamps, "co2": 1.0, "mwh": 2.0})
        gen, use = cj.rebuild_rate(j, "intensity_generation", own), cj.rebuild_rate(j, "intensity_demand", own)
        self.assertEqual(gen["ts_utc"].tolist(), [self.stamps[i] for i in (0, 1, 2, 4)])      # the hour CAISO lacks is left out
        self.assertEqual(gen["mwh"].tolist(), [2.0, 9000.0, 9000.0, 2.0])
        self.assertEqual(use["mwh"].tolist(), [2.0] * 4)                                         # EIA's demand throughout
        self.assertEqual(use["co2"].iloc[[0, 3]].tolist(), [1.0, 1.0])

    def test_the_mark_and_the_mixed_periods(self):
        s = pd.Series(["2023-12-12T07:00:00Z", "2023-12-12T08:00:00Z", "2025-12-16T07:00:00Z", "2025-12-16T08:00:00Z", "2023-12-11", "2023-12-12",
                       "2025-12-16", "2025-12-17", "2023-11", "2023-12", "2025-12", "2026-01"])
        A, B = cj.SOURCE_EIA, cj.SOURCE_JOIN
        self.assertEqual(cj.source_of(s).tolist(), [A, B, B, A, A, B, B, A, A, B, B, A])
        p = pd.Series(["2023-12-12", "2023-12-13", "2023-12", "2024-01"])
        self.assertEqual(cj.mixed(p, "intensity_generation").tolist(), [True, False, True, False])
        self.assertEqual(cj.mixed(p, "intensity_demand").tolist(), [False] * 4)


class TheFile(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.w = pd.read_csv(cj.WINDOW_FILE, skiprows=cj._header_rows(cj.WINDOW_FILE))

    def test_its_hours_lie_in_the_window_once_each_and_hold_a_number(self):
        w = self.w
        self.assertTrue(cj.rebuilt(w["ts_utc"]).all())
        self.assertFalse(w["ts_utc"].duplicated().any())
        self.assertFalse(w.isna().any().any())
        self.assertGreater(len(w), 17000)
        self.assertLessEqual(len(w), 17640)
        self.assertTrue((w["natural_gas_mw"] < w["net_generation_mwh"]).all())

    def test_its_header_names_the_publisher_and_the_report(self):
        with open(cj.WINDOW_FILE, encoding="utf-8") as f:
            head = "".join(f.readline() for _ in range(4))
        for words in ("California ISO, Today's Outlook", "https://www.caiso.com/outlook/history/", "never filled"):
            self.assertIn(words, head)

    @unittest.skipUnless(os.path.exists(os.path.join(OUT, cj.SUPPLY + "_history.csv")), "CAISO's supply is not on this machine")
    def test_it_is_what_the_table_holds(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "w.csv")
            cj.write_window_file(OUT, p)
            again = pd.read_csv(p, skiprows=cj._header_rows(p))
        both = self.w.merge(again, on="ts_utc", suffixes=("", "_t"))
        self.assertEqual(len(both), len(self.w))
        for c in ("natural_gas_mw", "net_generation_mwh"):
            self.assertLess((both[c] - both[c + "_t"]).abs().max(), 0.01, c)


class ThePagesSayIt(unittest.TestCase):
    def read(self, *p):
        with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
            return f.read()

    def test_the_site_holds_the_same_hour_and_the_words(self):
        s = self.read("site", "lib", "caisoJoin.ts")
        self.assertEqual(re.search(r'CAISO_REBUILT_FROM = "([^"]+)"', s).group(1), cj.REBUILT_FROM)
        self.assertIn("ERW's own computation, not a figure EIA printed", s)

    def test_each_page_that_draws_those_days_says_it(self):
        for p in (("components", "CaisoBreakNote.tsx"), ("components", "grid", "Emissions.tsx"), ("components", "mix", "views.tsx"),
                  ("app", "cost-of-power", "LoadAnswers.tsx"), ("app", "prices", "compare", "page.tsx")):
            self.assertRegex(self.read("site", *p), r"\{caisoRebuiltWords\(\)\}", p)

    def test_a_year_counts_a_month_that_holds_nine_tenths_of_its_hours(self):
        if not shutil.which("node"):
            self.skipTest("node is not on this machine")
        lib = Path(ROOT, "site", "lib", "datacenter", "answers.ts").as_uri()
        code = (f'const A = await import("{lib}"); const m = (t, v) => ({{ ts_utc: t + "-01T00:00:00Z", value: v }});'
                'const whole = [m("2024-02", 10), m("2024-04", 20)], over = [m("2024-02", 99), m("2024-03", 30)];'
                'process.stdout.write(JSON.stringify([A.yearlyCarbon(whole), A.yearlyCarbon(whole, over)]));')
        r = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", code], capture_output=True, text=True,
                           encoding="utf-8", cwd=os.path.join(ROOT, "site"), timeout=60)
        if r.returncode and "Cannot find package" in r.stderr:
            self.skipTest("the site's packages are not installed")
        self.assertEqual(r.returncode, 0, r.stderr[-800:])
        self.assertEqual(json.loads(r.stdout), [[{"y": 2024, "kg": 15, "months": 2}], [{"y": 2024, "kg": 20, "months": 3}]])

    def test_the_method_note_and_the_register_say_it(self):
        self.assertIn("## The rebuild (session 30078", self.read("docs", "methods", "eia930_caiso_break.md"))
        self.assertNotIn("not yet corrected in the ERW", self.read("docs", "methods", "eia930_caiso_break.md"))
        self.assertNotIn("remains unknown, and that is", self.read("warehouse", "faults", "faults.yaml").split("eia930_ciso_hours_one_hour_late")[0])


if __name__ == "__main__":
    unittest.main()
