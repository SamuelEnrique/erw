"""Session 12212 (the hostile read of 4 December 2026, row D-A4 of docs/state/landing_request_window1.md): SPP's
1 and 2 November 2026 had no hour in carbon_intensity_hourly, because the emissions connector wrote a UTC day only
when CO2 generated and CO2 consumed both had all 24 hours. EIA's SWPP workbook has CO2 generated in all 48 hours and
CO2 consumed in only some. Since session 12212 each CO2 variable's day is judged on its own.

The fixture below is synthetic, built in the test to exercise the rule (three UTC days of one BA, values made up for
the test and never written anywhere); no warehouse table, raw file or publisher is read."""
import os
import sys
import unittest

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import eia930_emissions as em  # noqa: E402

DAYS = ["2026-10-31", "2026-11-01", "2026-11-02"]
SHORT_DAY = "2026-11-01"
# the hours of SHORT_DAY with no CO2 consumed, imported or exported (as SPP's 1 November: 5 of 24 held)
SHORT_HOURS = set(range(5, 24))
TRADE = ["co2_emissions_consumed", "co2_emissions_imported", "co2_emissions_exported"]


def fixture():
    """One BA's extract (em.EXTRACT_COLS) over three full UTC days; on SHORT_DAY the trade columns are empty in 19
    hours, every other cell holds a number."""
    rows = []
    for d, day in enumerate(DAYS):
        for h in range(24):
            r = {"ts_utc": f"{day}T{h:02d}:00:00Z", "demand_mwh": 30000.0 + h, "net_generation_mwh": 31000.0 + h}
            for i, var in enumerate(em.COLUMNS.values()):
                r[var] = 1000.0 * (i + 1) + 100.0 * d + h
            if day == SHORT_DAY and h in SHORT_HOURS:
                for var in TRADE:
                    r[var] = float("nan")
            rows.append(r)
    return pd.DataFrame(rows, columns=em.EXTRACT_COLS)


def build(x, variables=None):
    gaps = []
    rows = em.complete_rows("swpp", x, variables or list(em.COLUMNS.values()), "https://example.invalid/SWPP.xlsx",
                            "2026-12-04T00:00:00Z", gaps)
    return rows, gaps


def hours(rows, var, day):
    return [r for r in rows if r[1] == var and r[2].startswith(day)]


class EachMeasureOnItsOwn(unittest.TestCase):
    def setUp(self):
        self.x = fixture()
        self.rows, self.gaps = build(self.x)

    def test_a_day_short_of_consumed_keeps_its_generated_hours(self):
        got = hours(self.rows, "co2_emissions_generated", SHORT_DAY)
        self.assertEqual(len(got), 24)
        want = self.x[self.x["ts_utc"].str.startswith(SHORT_DAY)]
        self.assertEqual([r[2] for r in got], list(want["ts_utc"]))
        self.assertEqual([r[3] for r in got], [repr(float(v)) for v in want["co2_emissions_generated"]])

    def test_the_short_measures_are_left_out_that_day_and_nothing_is_filled(self):
        for var in TRADE:
            self.assertEqual(hours(self.rows, var, SHORT_DAY), [], var)
        for var in ["co2_emissions_coal", "co2_emissions_natural_gas", "co2_emissions_oil", "co2_emissions_other"]:
            self.assertEqual(len(hours(self.rows, var, SHORT_DAY)), 24, var)

    def test_a_complete_day_is_unchanged(self):
        """Every variable of a complete day: 24 rows, EIA's value as written, the row's other fields as before."""
        for day in ["2026-10-31", "2026-11-02"]:
            want = self.x[self.x["ts_utc"].str.startswith(day)]
            for var in em.COLUMNS.values():
                got = hours(self.rows, var, day)
                self.assertEqual(
                    got,
                    [("eia930:SWPP", var, t, repr(float(v)), "tCO2", "PT1H", em.BAS_ALL["swpp"][1], "", "", em.SOURCE,
                      "https://example.invalid/SWPP.xlsx", "2026-12-04T00:00:00Z", "", "swpp")
                     for t, v in zip(want["ts_utc"], want[var])], (day, var))
        self.assertEqual(len(self.rows), 24 * (8 * 3 - len(TRADE)))

    def test_complete_days_alone_give_the_same_rows_as_before(self):
        """Without the short day the old rule (the core pair together) and the new give the same rows: 8 x 24 a day."""
        x = self.x[~self.x["ts_utc"].str.startswith(SHORT_DAY)]
        rows, gaps = build(x)
        self.assertEqual(gaps, [])
        self.assertEqual(len(rows), 2 * 8 * 24)
        self.assertEqual(rows, [r for r in self.rows if not r[2].startswith(SHORT_DAY)])

    def test_a_gap_row_names_each_short_variable_alone(self):
        markets = sorted(g["market"] for g in self.gaps)
        self.assertEqual(markets, ["swpp 2026-11-01 consumed", "swpp 2026-11-01 exported", "swpp 2026-11-01 imported"])
        for g in self.gaps:
            self.assertEqual(g["status"], "gap")
            self.assertTrue(g["detail"].startswith("5 of 24 hours with co2_emissions_"), g["detail"])
        self.assertFalse(any("generated" in g["market"] for g in self.gaps))

    def test_the_core_pair_alone_as_more_writes_it(self):
        """--more writes GROUPS[0] only: the short day keeps its generated hours there too."""
        rows, gaps = build(self.x, list(em.GROUPS[0]))
        self.assertEqual(len(hours(rows, "co2_emissions_generated", SHORT_DAY)), 24)
        self.assertEqual(hours(rows, "co2_emissions_consumed", SHORT_DAY), [])
        self.assertEqual([g["market"] for g in gaps], ["swpp 2026-11-01 consumed"])


class TheIntensityFollows(unittest.TestCase):
    def test_carbon_intensity_reads_each_co2_variable_apart(self):
        """carbon_intensity.py builds intensity_generation from co2_emissions_generated alone and judges its days by
        its own hours, so the generated rows the connector now keeps reach carbon_intensity_hourly and _daily."""
        with open(os.path.join(ROOT, "warehouse", "derived", "carbon_intensity.py"), encoding="utf-8") as f:
            c = f.read()
        self.assertIn('"intensity_generation": ("co2_emissions_generated", "net_generation_mwh"', c)
        self.assertIn('e = emis[(emis["ba"] == code) & (emis["variable"] == co2)]', c)
        self.assertIn('g = g[(g["n"] == 24) & ~cut(g["day"], var)]', c)      # session 30078: a whole day, and not one of two sources

    def test_the_status_page_rechecks_a_named_variable_alone(self):
        with open(os.path.join(ROOT, "warehouse", "metadata", "build_status.py"), encoding="utf-8") as f:
            c = f.read()
        self.assertIn('gaps["var"] = [("co2_emissions_" + t[2]) if len(t) >= 3 and "+" not in t[2] else None for t in tok]', c)

    def test_the_method_note_states_the_rule(self):
        with open(os.path.join(ROOT, "docs", "methods", "emissions.md"), encoding="utf-8") as f:
            c = f.read()
        self.assertIn("**Each variable on its own (session 12212):**", c)
        self.assertNotIn("a day is written only when both have all 24 hours", c)


if __name__ == "__main__":
    unittest.main()
