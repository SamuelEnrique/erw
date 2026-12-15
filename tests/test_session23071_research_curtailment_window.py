"""Chain 910 (session 23071): the Research answer curtailment_window, written for the eighth thirty's ja02 ("In 2024, how much of
CAISO's solar curtailment fell between 10 a.m. and 2 p.m.?", refused until now as naming an hour of the day). Pinned on a MADE-UP copy
of caiso_curtailment_intervals (the rows of session 23012's test, a pattern, not data), against arithmetic done in the test. No table of
the warehouse, no network and no model is used.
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
import q_curtailment_window as mod  # noqa: E402
from research_common import NoData  # noqa: E402

COLUMNS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")
# made up. Five-minute MW rows of 2020 (variable, start in UTC, MW); Pacific standard time is UTC-8
FIVE_MINUTE = ([("curtailed_solar_local_mw", f"2020-06-01T19:{m:02d}:00Z", "12") for m in range(0, 60, 5)]      # 11:00 PST: 12 MWh
               + [("curtailed_solar_system_mw", f"2020-06-01T20:{m:02d}:00Z", "6") for m in (0, 5, 10)]      # 12:00 PST: 1.5 MWh
               + [("curtailed_solar_mw", "2020-06-02T19:00:00Z", "0.06"),      # 11:00 PST: 0.005 MWh
                  ("curtailed_solar_local_mw", "2021-01-01T07:55:00Z", "24"),      # 23:55 on 31 December 2020 PST: 2 MWh, outside the window
                  ("curtailed_solar_local_mw", "2020-01-01T07:55:00Z", "1200"),      # 31 December 2019 PST: not in 2020
                  ("curtailed_wind_local_mw", "2020-06-01T19:00:00Z", "12"),      # 11:00 PST: 1 MWh of wind
                  ("curtailed_wind_system_mw", "2020-03-01T10:00:00Z", "24")])      # 02:00 PST: 2 MWh of wind
SOLAR_WINDOW, SOLAR_ALL = 12 + 1.5 + 0.005, 12 + 1.5 + 0.005 + 2
WIND_WINDOW, WIND_ALL = 1, 1 + 2
JA02 = "In 2020, how much of CAISO's solar curtailment fell between 10 a.m. and 2 p.m.?"


def write_table(folder):
    held, d = [], dt.date(2020, 1, 1)
    while d <= dt.date(2020, 12, 31):
        held.append(d.isoformat())
        d += dt.timedelta(days=1)
    with open(os.path.join(folder, "caiso_curtailment_intervals.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23071): CAISO curtailment\n# Retrieved: 20261204T182855Z (UTC) by a test\n")
        f.write(",".join(COLUMNS) + "\n")

        def row(variable, ts, value, unit, freq):
            r = dict.fromkeys(COLUMNS, "")
            r.update({"entity": "caiso:ISO", "variable": variable, "ts_utc": ts, "value": value, "unit": unit, "freq": freq, "geo": "US-CA",
                      "source": "made-up", "retrieved_at": "2026-10-04T10:36:17Z"})
            f.write(",".join(r[c] for c in COLUMNS) + "\n")
        for day in held:
            for fuel in ("solar", "wind"):
                row(f"curtailed_{fuel}_day_mwh", day + "T00:00:00Z", "0", "MWh", "P1D")
        for variable, ts, value in FIVE_MINUTE:
            row(variable, ts, value, "MW", "PT5M")


def pick(q):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        return getattr(engine.pick(q)[0], "NAME", None)


class ThePick(unittest.TestCase):
    def test_a_window_of_curtailment_comes_here(self):
        self.assertEqual(pick("In 2024, how much of CAISO's solar curtailment fell between 10 a.m. and 2 p.m.?"), "curtailment_window")
        self.assertEqual(pick("What share of CAISO's wind and solar curtailment in 2025 fell from 8 a.m. to 4 p.m.?"), "curtailment_window")

    def test_a_price_in_the_window_does_not(self):
        self.assertNotEqual(pick("In 2024, what was the day-ahead price in the hours CAISO curtailed solar between 10 a.m. and 2 p.m.?"),
                            "curtailment_window")


class TheAnswer(unittest.TestCase):
    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write_table(d)
            card = engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
        self.assertEqual(card["id"], "curtailment_window", card.get("refusal"))
        return card, card["numbers"]

    def test_solar(self):
        card, n = self.ask(JA02)
        self.assertAlmostEqual(n["window_mwh"], SOLAR_WINDOW, places=6)
        self.assertAlmostEqual(n["all_mwh"], SOLAR_ALL, places=6)
        self.assertEqual(n["window_share_pct"], round(SOLAR_WINDOW / SOLAR_ALL * 100, 4))
        self.assertEqual((n["window_hours_a_day"], n["days_in_period"], n["window_hours_in_period"]), (4, 366, 4 * 366))
        self.assertEqual(n["window_hours_with_curtailment"], 3)
        self.assertEqual((n["top_hour_of_day"], n["top_hour_of_day_mwh"]), (11, 12.005))
        self.assertTrue(card["subtitle"].startswith("In 2020, 14 MWh of CAISO's solar curtailment fell from 10:00 to 14:00 Pacific standard time, "
                                                    f"{round(SOLAR_WINDOW / SOLAR_ALL * 100, 1)}% of the 16 MWh it curtailed"), card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"])

    def test_wind_and_solar_through_midnight(self):
        _card, n = self.ask("How much of CAISO's wind and solar curtailment in 2020 fell between 10 p.m. and 3 a.m.?")
        self.assertAlmostEqual(n["window_mwh"], 2 + 2, places=6)      # solar's 23:00 and wind's 02:00
        self.assertAlmostEqual(n["all_mwh"], SOLAR_ALL + WIND_ALL, places=6)
        self.assertAlmostEqual(n["window_solar_mwh"], 2, places=6)
        self.assertAlmostEqual(n["window_wind_mwh"], 2, places=6)
        self.assertEqual(n["window_hours_a_day"], 5)

    def test_refused_by_name(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d:
            write_table(d)
            for q, said in (("In how many hours did CAISO curtail more than 100 MWh of solar between 10 a.m. and 2 p.m. in 2020?", "threshold"),
                            ("How much of CAISO's solar curtailment fell at 11 a.m. in 2020?", "one clock hour"),
                            ("How much of CAISO's solar curtailment in 2019 fell between 10 a.m. and 2 p.m.?", "not held for every day")):
                with self.assertRaises(NoData, msg=q) as e:
                    mod.compute(d, q)
                self.assertIn(said, str(e.exception))


if __name__ == "__main__":
    unittest.main()
