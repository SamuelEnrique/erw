"""Chain 1010, Part 2, item ECO-07: California's CO2 rate before 12 December 2023 is not mended, and the pages say so.

Energy Research Warehouse (ERW). The rate is rebuilt from 12 December 2023 to 15 December 2025 over CAISO's own
generation. Before that day it is still EIA's CO2 over EIA's generation, which stood about 2,000 MW under CAISO's own
supply, so the series reads higher before the day than after it and the fall at the day is not real. Every page that
says the rate was rebuilt now says that too (site/lib/caisoJoin.ts, caisoRebuiltWords), and the method note gives the
figures.

Two parts of the list's sentence were not reproduced and are not printed: "from about June 2022" (EIA's gas equals
CAISO's own to 11 December 2023, and the gap in generation is there from January 2021 at least) and "about 12 percent"
(9.8 to 10.4 percent by the span taken). The second class works the note's figures out again from the tables.

    python -m unittest tests.test_c1010_eco07 -v
"""

import os
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EM = chr(0x2014)
TABLES = os.environ.get("ERW_AUDIT_TABLES", "")
SENTENCE = "The rate of generation before 12 December 2023 is not mended: it reads too high, so the fall at that date is not real"
AFTER = "2024-01-01T08:00:00Z"  # the end of 31 December 2023, Pacific: the first days of the rebuilt span are read to here
SPANS = (("the year to 11 December 2023", "2022-12-12T08:00:00Z"), ("June 2022 to 11 December 2023", "2022-06-01T07:00:00Z"), ("January 2021 to 11 December 2023", "2021-01-01T08:00:00Z"))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheWords(unittest.TestCase):
    def test_every_page_that_says_the_rate_was_rebuilt_says_the_days_before_are_not(self):
        if not shutil.which("node") or not os.path.isdir(os.path.join(ROOT, "site", "node_modules")):
            self.skipTest("node or the site's packages are not on this machine")
        lib = Path(ROOT, "site", "lib", "caisoJoin.ts").as_uri()
        code = f'const A = await import("{lib}"); process.stdout.write(A.caisoRebuiltWords());'
        r = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", code], capture_output=True, text=True,
                           encoding="utf-8", cwd=os.path.join(ROOT, "site"), timeout=120)
        if r.returncode and "Cannot find package" in r.stderr:
            self.skipTest("the site's packages are not installed")
        self.assertEqual(r.returncode, 0, r.stderr[-800:])
        self.assertEqual(r.stdout, "From 12 December 2023 to 15 December 2025 California's CO2 rate is ERW's own computation, not a figure EIA printed: CAISO's own gas generation "
                                   "at EIA's CO2 per MWh of gas, because EIA's file for those days counted geothermal and biomass plants and battery charging as gas. " + SENTENCE)
        # the day is the constant's, not typed a second time
        self.assertIn("The rate of generation before ${pacificDay(Date.parse(CAISO_REBUILT_FROM))} is not mended", src("site", "lib", "caisoJoin.ts"))
        for p in (("components", "CaisoBreakNote.tsx"), ("components", "grid", "Emissions.tsx"), ("components", "mix", "views.tsx"),
                  ("app", "cost-of-power", "LoadAnswers.tsx"), ("app", "prices", "compare", "page.tsx")):
            self.assertIn("caisoRebuiltWords()", src("site", *p), p)

    def test_the_method_note_says_it_with_its_figures(self):
        note = " ".join(src("docs", "methods", "eia930_caiso_break.md").split())
        self.assertIn(SENTENCE + ".", note)
        self.assertIn("(chain 1010, 29 December 2026)", note)
        for words in ("EIA's gas is CAISO's own to within half a percent", "about 2,000 MW", "from January 2021 at least", "Not reproduced, and so not on the pages"):
            self.assertIn(words, note)
        for p in (("docs", "methods", "eia930_caiso_break.md"), ("site", "lib", "caisoJoin.ts")):
            self.assertNotIn(EM, src(*p), p)


@unittest.skipUnless(TABLES and all(os.path.exists(os.path.join(TABLES, n + ".csv")) for n in ("eia930_all_emissions", "carbon_intensity_hourly", "caiso_fuel_supply_history")),
                     "the ERW's tables are not held here (set ERW_AUDIT_TABLES to their folder)")
class TheFiguresFromTheTables(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import pandas as pd
        sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
        import caiso_join as cj
        e = cj.eia_hours(TABLES)
        e = e[(e.index >= "2021-01-01T08:00:00Z") & (e.index < AFTER)]
        p = os.path.join(TABLES, "caiso_fuel_supply_history.csv")
        f = pd.read_csv(p, skiprows=cj._header_rows(p), usecols=["variable", "ts_utc", "value"])
        f = f[(f["ts_utc"] >= "2021-01-01T08:00:00Z") & (f["ts_utc"] < AFTER)]
        w = f.pivot(index="ts_utc", columns="variable", values="value").dropna(subset=cj.ALL)
        w["own_generation_mwh"] = w[cj.OWN].sum(axis=1)
        j = e.join(w[["natural_gas_mw", "own_generation_mwh"]], how="inner").dropna(subset=["co2_emissions_natural_gas", "co2_emissions_generated", "natural_gas_mw", "net_generation_mwh"])
        j["mended_co2"] = j["co2_emissions_generated"] - j["co2_emissions_natural_gas"] + cj.F_GAS * j["natural_gas_mw"]
        cls.j, cls.late, cls.f_gas = j[j.index < cj.REBUILT_FROM], j[j.index >= cj.REBUILT_FROM], cj.F_GAS

    @staticmethod
    def rates(g):
        """EIA's rate of generation as held, and the same CO2 with CAISO's gas over CAISO's own generation, kg CO2 per MWh."""
        return 1000 * g["co2_emissions_generated"].sum() / g["net_generation_mwh"].sum(), 1000 * g["mended_co2"].sum() / g["own_generation_mwh"].sum()

    def test_the_fall_at_the_date_is_the_change_of_footing(self):
        note = " ".join(src("docs", "methods", "eia930_caiso_break.md").split())
        held, own = self.rates(self.j[self.j.index >= "2023-12-01T08:00:00Z"])
        _, rebuilt = self.rates(self.late)
        self.assertIn(f"{held:.1f} kg CO2 per MWh on 1 to 11 December 2023 as held, {own:.1f} over CAISO's own generation, and {rebuilt:.1f} on 12 to 31 December 2023 as rebuilt", note)
        self.assertGreater(held - rebuilt, 15)
        self.assertLess(abs(own - rebuilt), 3)

    def test_by_month_the_gap_runs_from_six_to_fourteen_percent(self):
        note = " ".join(src("docs", "methods", "eia930_caiso_break.md").split())
        months = self.j[self.j.index < "2023-12"]  # whole UTC months, January 2021 to November 2023
        over = months.groupby(months.index.str.slice(0, 7)).apply(lambda g: 100 * (self.rates(g)[0] / self.rates(g)[1] - 1))
        self.assertIn(f"from {over.min():.1f} to {over.max():.1f} percent by the month", note)

    def test_the_rate_reads_about_a_tenth_too_high_and_the_gas_is_not_the_cause(self):
        note = " ".join(src("docs", "methods", "eia930_caiso_break.md").split())
        for label, start in SPANS:
            g = self.j[self.j.index >= start]
            eia = 1000 * g["co2_emissions_generated"].sum() / g["net_generation_mwh"].sum()
            own = 1000 * g["mended_co2"].sum() / g["own_generation_mwh"].sum()
            over = 100 * (eia / own - 1)
            self.assertTrue(8 < over < 12, (label, over))
            self.assertIn(f"{over:.1f} percent over {label}", note)
            gas = g["co2_emissions_natural_gas"].sum() / self.f_gas / g["natural_gas_mw"].sum()
            self.assertLess(abs(gas - 1), 0.005, label)
            gap = g["own_generation_mwh"].mean() - g["net_generation_mwh"].mean()
            self.assertTrue(1800 < gap < 2300, (label, gap))


if __name__ == "__main__":
    unittest.main()
