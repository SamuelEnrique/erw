"""Chain 910 (session 23073): the Research answer demand_growth_years, written for the eighth thirty's jd04 ("How fast did electricity
demand grow in ERCOT from 2023 to 2025?", picked by no answer). It reads the ERW's demand-growth table (eia930_demand_growth,
avg_demand_mw by whole year) and gives the change between two years in MW, percent and per year compounded. Pinned on a MADE-UP copy of
the table (a pattern, not data), against arithmetic done in the test. No model is called.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_demand_growth as mod  # noqa: E402
from research_common import NoData  # noqa: E402

COLUMNS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage,x_at".split(",")
# made up: ERCOT 40,000 MW in 2019 and 1,000 MW more each year; CAISO 20,000 flat; the Lower 48 400,000 and 10,000 more each year
MEANS = {"eia930:ERCO": lambda y: 40000 + 1000 * (y - 2019), "eia930:CISO": lambda y: 20000, "eia930:US48": lambda y: 400000 + 10000 * (y - 2019),
         "eia930:MISO": lambda y: 70000}      # a held grid's row: never read


def write(folder):
    with open(os.path.join(folder, "eia930_demand_growth.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23073): demand growth\n# Retrieved: 20261106T002559Z (UTC) by a test\n")
        f.write(",".join(COLUMNS) + "\n")
        for ent, fn in MEANS.items():
            for y in range(2019, 2026):
                hours = 8784 if y % 4 == 0 else 8760
                for var, val, unit in (("avg_demand_mw", fn(y), "MW"), ("hours_used", hours - (24 if y == 2025 else 0), "count"),
                                       ("hours_in_year", hours, "count")):
                    f.write(f"{ent},{var},{y}-01-01T00:00:00Z,{val},{unit},P1Y,,,,erw:demand_growth,,2026-10-04T17:15:46Z,,\n")
            f.write(f"{ent},ytd_avg_demand_mw,2026-01-01T00:00:00Z,99999,MW,P1Y,,,,erw:demand_growth,,2026-10-04T17:15:46Z,,\n")      # not read


def pick(q):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        return getattr(engine.pick(q)[0], "NAME", None)


class ThePick(unittest.TestCase):
    def test_growth_comes_here_and_the_peak_answer_keeps_its_own(self):
        self.assertEqual(pick("How fast did electricity demand grow in ERCOT from 2023 to 2025?"), "demand_growth_years")
        self.assertEqual(pick("How much did electricity demand in the United States grow over the last five years?"), "demand_growth_years")
        self.assertEqual(pick("What was the highest hourly demand on ERCOT in 2025, and on which day?"), "peak_demand_year")


class TheAnswer(unittest.TestCase):
    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write(d)
            card = engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
        self.assertEqual(card["id"], "demand_growth_years", card.get("refusal"))
        return card, card["numbers"]

    def test_two_years(self):
        card, n = self.ask("How fast did electricity demand grow in ERCOT from 2023 to 2025?")
        self.assertEqual((n["ercot_2023_mw"], n["ercot_2024_mw"], n["ercot_2025_mw"]), (44000.0, 45000.0, 46000.0))
        self.assertEqual(n["ercot_change_mw"], 2000.0)
        self.assertEqual(n["ercot_change_pct"], round((46000 / 44000 - 1) * 100, 4))
        self.assertEqual(n["ercot_per_year_pct"], round(((46000 / 44000) ** 0.5 - 1) * 100, 4))
        per_year = f"{((46000 / 44000) ** 0.5 - 1) * 100:.2f}"
        self.assertTrue(card["subtitle"].startswith("ERCOT's average hourly demand grew from 44,000 MW in 2023 to 46,000 MW in 2025, 4.5% up, "
                                                    f"{per_year}% a year compounded"), card["subtitle"])
        self.assertIn("ERCOT used 8,736 of 2025's 8,760 hours", card["why"])
        self.assertTrue(card["reproduced"]["python_all_matched"])

    def test_no_year_is_the_latest_against_the_year_before(self):
        card, n = self.ask("How has CAISO's electricity demand changed?")
        self.assertEqual((n["first_year"], n["last_year"], n["caiso_change_pct"]), (2024, 2025, 0.0))
        self.assertIn("held from 20,000 MW in 2024 to 20,000 MW in 2025", card["subtitle"])

    def test_the_lower_48_since_a_year(self):
        _card, n = self.ask("How much has demand in the United States grown since 2019?")
        self.assertEqual((n["first_year"], n["last_year"], n["us48_change_mw"]), (2019, 2025, 60000.0))

    def test_refused_by_name(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d:
            write(d)
            for q, said in (("How much did ERCOT's peak demand grow from 2023 to 2025?", "the peak"),
                            ("How much has ERCOT's demand grown so far this year?", "part of a year"),
                            ("How much did ERCOT's demand grow from 2023 to 2026?", "not a whole year"),
                            ("How much did ERCOT's demand grow from 2015 to 2025?", "before the table's first whole year"),
                            ("How much did ERCOT's weather-adjusted demand grow from 2023 to 2025?", "weather"),
                            ("How much did ERCOT's demand grow in July 2025?", "names a month")):
                with self.assertRaises(NoData, msg=q) as e:
                    mod.compute(d, q)
                self.assertIn(said, str(e.exception), q)


if __name__ == "__main__":
    unittest.main()
