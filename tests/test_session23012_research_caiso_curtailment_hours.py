"""Chain 910 (session 23012): the Research answer caiso_curtailment_hours, written for the thirty's b06.

In how many clock hours of a year CAISO was curtailing solar, wind or both, and the MWh curtailed in those hours
(warehouse/analysis/research/q_caiso_curtailment_hours.py). Pinned here: the pick for three wordings and for the
questions it must not answer (no table needed), and, on a small made-up table written into a temporary folder, the
numbers, the whole-period rule and the Python file that reprints them. No table of the warehouse, no network and no model
is used: RESEARCH_GENERAL is set to off for each test and put back after it.
"""
import datetime as dt
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_caiso_curtailment_hours as mod  # noqa: E402
import q_curtailment_year  # noqa: E402

B06 = "In how many hours of 2025 was CAISO curtailing solar, and how many MWh did it curtail in those hours?"
WORDINGS = [B06, "How many hours in 2025 did CAISO curtail solar, and how much energy was curtailed in those hours?",
            "Count the hours of 2025 with solar curtailment in California, and the MWh curtailed in them."]
HEADER = ["Energy Research Warehouse (ERW): CAISO wind and solar curtailment at the finest interval CAISO publishes, by reason (a made-up copy for a test)",
          "Shape: series (docs/datastandard.md v0). Entity caiso:ISO. freq PT5M (MW), PT1H (MWh), P1D (MWh): one day row for every day covered.",
          "Retrieved: 20261204T182855Z (UTC) by a test",
          "Source: caiso:production_curtailments (made up)"]
COLUMNS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")
# every figure below is made up. Five-minute MW rows of 2020 (variable, start in UTC, MW):
FIVE_MINUTE = ([("curtailed_solar_local_mw", f"2020-06-01T19:{m:02d}:00Z", "12") for m in range(0, 60, 5)]      # one whole hour at 12 MW: 12 MWh, local
               + [("curtailed_solar_system_mw", f"2020-06-01T20:{m:02d}:00Z", "6") for m in (0, 5, 10)]      # three intervals at 6 MW: 1.5 MWh, system
               + [("curtailed_solar_mw", "2020-06-02T19:00:00Z", "0.06"),      # one interval, no reason published: 0.005 MWh
                  ("curtailed_solar_local_mw", "2021-01-01T07:55:00Z", "24"),      # 23:55 on 31 December 2020, Pacific standard time: in 2020, 2 MWh
                  ("curtailed_solar_local_mw", "2020-01-01T07:55:00Z", "1200"),      # 23:55 on 31 December 2019, Pacific standard time: not in 2020
                  ("curtailed_wind_local_mw", "2020-06-01T19:00:00Z", "12"),      # 1 MWh of wind in the hour solar holds 12
                  ("curtailed_wind_system_mw", "2020-03-01T10:00:00Z", "24")])      # 2 MWh of wind in an hour with no solar
# hourly MWh rows, as CAISO's daily report gives them from 2026 (placed here in February 2019 so that no real month is imitated)
HOURLY = [("curtailed_solar_econ_local_mwh", "2019-02-10T20:00:00Z", "3.5"), ("curtailed_solar_ss_system_mwh", "2019-02-10T20:00:00Z", "0.5"),
          ("curtailed_solar_oi_system_mwh", "2019-02-11T21:00:00Z", "0.000128")]


def days(first, last):
    d = dt.date.fromisoformat(first)
    while d <= dt.date.fromisoformat(last):
        yield d.isoformat()
        d += dt.timedelta(days=1)


def write_table(folder):
    held = list(days("2020-01-01", "2020-12-31")) + list(days("2019-02-01", "2019-02-28")) + list(days("2019-06-01", "2019-06-30"))
    with open(os.path.join(folder, "caiso_curtailment_intervals.csv"), "w", encoding="utf-8", newline="\n") as f:
        for line in HEADER:
            f.write("# " + line + "\n")
        f.write(",".join(COLUMNS) + "\n")

        def row(variable, ts, value, unit, freq):
            r = dict.fromkeys(COLUMNS, "")
            r.update({"entity": "caiso:ISO", "variable": variable, "ts_utc": ts, "value": value, "unit": unit, "freq": freq, "geo": "US-CA",
                      "source": "made-up", "retrieved_at": "2026-10-04T10:36:17Z"})
            f.write(",".join(r[c] for c in COLUMNS) + "\n")
        for d in held:
            for fuel in ("solar", "wind"):
                row(f"curtailed_{fuel}_day_mwh", d + "T00:00:00Z", "0", "MWh", "P1D")
        for variable, ts, value in FIVE_MINUTE:
            row(variable, ts, value, "MW", "PT5M")
        for variable, ts, value in HOURLY:
            row(variable, ts, value, "MWh", "PT1H")


class CaisoCurtailmentHours(unittest.TestCase):
    def setUp(self):
        p = mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"})
        p.start()
        self.addCleanup(p.stop)

    def test_three_wordings_go_to_the_module(self):
        for q in WORDINGS:
            m, why = engine.pick(q)
            self.assertIsNotNone(m, (q, why))
            self.assertEqual(m.NAME, "caiso_curtailment_hours", q)

    def test_the_yearly_card_keeps_its_questions(self):
        for q in (q_curtailment_year.EXAMPLE, "How much solar did CAISO curtail in April 2025, in MWh?",
                  "How many MWh of wind did the Southwest Power Pool curtail in 2024?"):
            m, _ = engine.pick(q)
            self.assertEqual(m.NAME, "curtailment_year", q)

    def test_a_held_grid_another_grid_and_a_price_are_refused_before_any_table(self):
        for place in ("New York", "MISO", "New England"):
            m, why = engine.pick(B06.replace("CAISO", place))
            self.assertIsNone(m, place)
            self.assertEqual(why[0], "held", place)
        m, why = engine.pick(B06.replace("CAISO", "ERCOT"))      # ERCOT publishes no curtailment figure: no written answer takes it
        self.assertIsNone(m)
        m, why = engine.pick("In how many hours of 2025 was CAISO curtailing solar while prices were negative?")
        self.assertIsNone(m)
        self.assertEqual(why[0], "measure")
        m, why = engine.pick("In how many hours of 2025 was CAISO curtailing solar at 5 pm?")      # an hour of the day is not the year's count
        self.assertTrue(m is None or m.NAME != "caiso_curtailment_hours")

    def test_the_question_is_read_or_refused_by_name(self):
        self.assertEqual(mod.read_question(B06), (["solar"], None, ("year", 2025)))
        self.assertEqual(mod.read_question("In how many hours of June 2025 was CAISO curtailing wind?"), (["wind"], None, ("month", "2025-06")))
        self.assertEqual(mod.read_question("In how many hours of 2026 so far was CAISO curtailing wind or solar?"), (["solar", "wind"], None, ("ytd", 2026)))
        fuels, thr, per = mod.read_question("In how many hours of 2025 was CAISO curtailing more than 2,000 MWh of solar?")
        self.assertEqual((thr["mwh"], thr["at_least"], per), (2000.0, 0, ("year", 2025)))      # the threshold's 2,000 is not read as a year
        fuels, thr, per = mod.read_question("In how many hours of 2025 was CAISO curtailing at least 1.5 GW of solar?")
        self.assertEqual((thr["mwh"], thr["at_least"], thr["power"]), (1500.0, 1, True))
        for q, word in ((B06.replace("CAISO", "SPP"), "by day, not by hour"),
                        ("In how many hours of 2025 was CAISO curtailing solar for local congestion?", "every reason together"),
                        ("In how many hours of 2025 was CAISO curtailing less than 100 MWh of solar?", "below a threshold"),
                        ("In how many hours of 2025 was CAISO curtailing solar, and what was the longest run of consecutive hours?", "a run of hours"),
                        ("In how many hours of 2025 was CAISO curtailing solar that batteries could have stored?", "more than the count"),
                        ("In how many hours of 2024 and 2025 was CAISO curtailing solar?", "more than one year"),
                        ("In how many hours of June was CAISO curtailing solar?", "without its year")):
            with self.assertRaises(mod.NoData) as e:
                mod.read_question(q)
            self.assertIn(word, str(e.exception), q)

    def test_the_pacific_days_a_span_of_standard_time_touches(self):
        june = mod.pacific_days(dt.datetime(2019, 6, 1), dt.datetime(2019, 7, 1))
        self.assertEqual((june[0], june[-1], len(june)), ("2019-06-01", "2019-07-01", 31))      # 23:00 standard time on 30 June is 1 July by the clock
        year = mod.pacific_days(dt.datetime(2020, 1, 1), dt.datetime(2021, 1, 1))
        self.assertEqual((year[0], year[-1], len(year)), ("2020-01-01", "2020-12-31", 366))

    def test_the_numbers_on_a_made_up_table_and_the_python_file(self):
        with tempfile.TemporaryDirectory() as d:
            write_table(d)
            card = engine.answer(B06.replace("2025", "2020"), in_dir=d, out_dir=os.path.join(d, "out"), checks=True, log=lambda *_: None)
            self.assertEqual(card["id"], "caiso_curtailment_hours", card.get("refusal"))
            n = card["numbers"]
            self.assertEqual((n["hours"], n["hours_any"], n["hours_in_period"], n["hours_over_1_mwh"], n["hours_at_most_001_mwh"]), (4, 4, 8784, 3, 1))
            self.assertAlmostEqual(n["mwh"], 12 + 1.5 + 0.005 + 2, places=6)
            self.assertAlmostEqual(n["share_hours_pct"], 4 / 8784 * 100, places=5)
            self.assertAlmostEqual(n["local_mwh"], 14.0, places=6)
            self.assertAlmostEqual(n["system_mwh"], 1.5, places=6)
            self.assertAlmostEqual(n["unspecified_mwh"], 0.005, places=6)
            self.assertEqual(n["top_hour_pst"], "2020-06-01 11:00")
            self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])
            printed = {x["key"] for x in card["reproduced"]["python"]}
            self.assertFalse({k for k, v in n.items() if isinstance(v, (int, float))} - printed)
            self.assertIn("Pacific standard time", card["subtitle"])
            self.assertIn("4 clock hours of 2020", card["subtitle"])
            self.assertIn("every reason is counted together", card["why"])
            self.assertIn("UTC-8", card["why"])
            self.assertEqual(card["rows"][-1]["hour_pst"], "2020-12-31 23:00")      # the last hour of the standard-time year, 07:00 UTC on 1 January
            self.assertEqual(sum(card["chart"]["series"][0]["values"]), 4)
            self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])

    def test_a_threshold_both_fuels_and_no_period_named(self):
        with tempfile.TemporaryDirectory() as d:
            write_table(d)
            rows, meta = mod.compute(d, "In how many hours of 2020 was CAISO curtailing more than 1 MWh of solar?")
            n = mod.numbers(rows)
            self.assertEqual((n["hours"], n["hours_any"]), (3, 4))
            self.assertAlmostEqual(n["mwh"], 15.5, places=6)
            self.assertIn("more than 1 MWh of solar in 3 clock hours", mod.card(rows, meta, n)["subtitle"])
            n = mod.numbers(mod.compute(d, "In how many hours of 2020 was CAISO curtailing at least 12 MW of solar?")[0])
            self.assertEqual(n["hours"], 1)
            n = mod.numbers(mod.compute(d, "In how many hours of 2020 was CAISO curtailing more than 12 MWh of solar?")[0])
            self.assertEqual((n["hours"], n["mwh"]), (0, 0))
            rows, meta = mod.compute(d, "In how many hours was CAISO curtailing wind or solar?")      # no period: the latest whole year held, 2020
            n = mod.numbers(rows)
            self.assertEqual(meta["label"], "2020")
            self.assertEqual(n["hours"], 5)
            self.assertAlmostEqual(n["solar_mwh"], 15.505, places=6)
            self.assertAlmostEqual(n["wind_mwh"], 3.0, places=6)
            self.assertAlmostEqual(n["mwh"], 18.505, places=6)

    def test_a_period_is_whole_or_it_is_not_answered(self):
        with tempfile.TemporaryDirectory() as d:
            write_table(d)
            rows, meta = mod.compute(d, "In how many hours of February 2019 was CAISO curtailing solar?")      # hourly rows, every day held
            n = mod.numbers(rows)
            self.assertEqual((n["hours"], n["hours_in_period"], n["hours_at_most_001_mwh"]), (2, 672, 1))
            self.assertAlmostEqual(n["mwh"], 4.000128, places=6)
            self.assertAlmostEqual(n["local_mwh"], 3.5, places=6)
            for q, word in (("In how many hours of June 2019 was CAISO curtailing solar?", "June 2019"),      # 1 July, which its last hour touches, is not held
                            ("In how many hours of 2019 was CAISO curtailing solar?", "not held for every day of 2019"),
                            ("In how many hours of 2021 was CAISO curtailing solar?", "not held for every day of 2021"),
                            ("In how many hours of 2021 so far was CAISO curtailing solar?", "no whole month of 2021")):
                with self.assertRaises(mod.NoData) as e:
                    mod.compute(d, q)
                self.assertIn(word, str(e.exception), q)

    def test_the_do_file_keeps_the_owner_s_rules(self):
        text = mod.stata(9)
        self.assertNotIn("///", text)
        self.assertIn("replace force", text)
        self.assertIn("varnames(10) rowrange(11)", text)


if __name__ == "__main__":
    unittest.main()
