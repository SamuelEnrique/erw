"""Chain 910 (session 23065): a load in a daily window set against the same load in every hour (q_window_against_flat.py), the seventh
thirty's ic03: "What would a 100 MW load that ran only from 10 p.m. to 6 a.m. have paid for day-ahead energy in ERCOT in 2025, against
a load in every hour?" was given the window's dollars alone by flat_load_dollars_tons.

Pinned: the pick (the window against every hour here; a window alone and a flat load where they were); the refusals by name (CO2, a
real-time price, no window); flat_load_dollars_tons refusing a window set against every hour rather than giving the window alone; and a
card on a MADE-UP table (an invented day-ahead price at ERCOT's hub average: 10 plus the hour of the day on Central standard time, so a
window from 10 p.m. to 6 a.m. pays 17.50 per MWh on average and every hour 21.50). No model is called and no real table is read.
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
import q_flat_load_dollars_tons as fl  # noqa: E402
import q_window_against_flat as wa  # noqa: E402
from research_common import NoData  # noqa: E402

IC03 = "What would a 100 MW load that ran only from 10 p.m. to 6 a.m. have paid for day-ahead energy in ERCOT in 2025, against a load in every hour?"
READ = "2020-02-02T02:02:02Z"


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        got = engine.pick(question)[0]
    return getattr(got, "NAME", None)


def write(folder, table, cols, rows):
    with open(os.path.join(folder, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# MADE UP for a test (chain 910, session 23065): {table}\n# Retrieved: 20200202T020202Z (UTC) by a test\n")
        f.write(",".join(cols) + "\n")
        for r in rows:
            f.write(",".join(str(x) for x in r) + "\n")


def tables(folder):
    hours = [dt.datetime(2019, 1, 1) + dt.timedelta(hours=i) for i in range(8760 + 48)]
    write(folder, "ercot_all_hub_prices_history", ["ts_utc", "value", "market", "node", "year", "retrieved_at"],
          [(h.strftime("%Y-%m-%dT%H:00:00Z"), 10 + (h - dt.timedelta(hours=6)).hour, "ercot_dam", "HB_HUBAVG", h.year, READ) for h in hours])
    write(folder, "iso_dam_hub_prices", ["ts_utc", "value", "market", "node", "retrieved_at"], [])


class ThePick(unittest.TestCase):
    def test_the_window_against_every_hour_comes_here(self):
        self.assertEqual(pick(IC03), "window_against_flat")
        self.assertEqual(pick("How much cheaper per MWh was a 50 MW load running only from 10 a.m. to 4 p.m. than a flat 50 MW load in CAISO in 2025?"),
                         "window_against_flat")

    def test_a_window_alone_and_a_flat_load_stay_where_they_were(self):
        self.assertEqual(pick("What would a 100 MW load that ran only from 10 p.m. to 6 a.m. have paid for day-ahead energy in ERCOT in 2025?"),
                         "flat_load_dollars_tons")
        self.assertEqual(pick("What did a flat 100 MW load pay for day-ahead energy in ERCOT in 2025?"), "flat_load_dollars_tons")


class Refusals(unittest.TestCase):
    def test_refused_by_name_before_any_table_is_read(self):
        for q, said in ((IC03.replace("have paid for day-ahead energy", "have carried in tons of CO2"), "asks for CO2"),
                        (IC03.replace("day-ahead", "real-time"), "real time"),
                        ("What would a 100 MW load have paid in ERCOT in 2025, against a load in every hour?", "no daily window")):
            with self.assertRaises(NoData) as e:
                wa.compute(None, q)
            self.assertIn(said, str(e.exception))

    def test_the_load_answer_does_not_give_the_window_alone(self):
        q = "How many tons of CO2 would a 100 MW load running only from 10 p.m. to 6 a.m. in ERCOT in 2025 carry, against a load in every hour?"
        self.assertEqual(pick(q), "flat_load_dollars_tons")
        with self.assertRaises(NoData) as e:
            fl.compute(None, q)
        self.assertIn("window_against_flat", str(e.exception))


class OnAMadeUpTable(unittest.TestCase):
    def test_the_two_readings(self):
        with tempfile.TemporaryDirectory() as tmp:
            tables(tmp)
            rows, meta = wa.compute(tmp, IC03.replace("2025", "2019"))
        n = wa.numbers(rows)
        self.assertEqual((n["ercot_window_hours"], n["ercot_all_hours"]), (2920, 8760))
        self.assertEqual((n["ercot_window_usd_mwh"], n["ercot_all_usd_mwh"]), (17.5, 21.5))
        self.assertEqual((n["ercot_window_usd"], n["ercot_all_usd"]), (5110000.0, 18834000.0))
        self.assertEqual((n["ercot_window_less_all_usd_mwh"], n["ercot_window_vs_all_pct"]), (-4.0, -18.6))
        card = wa.card(rows, meta, n)
        self.assertIn("In 2019, a 100 MW load running only from 10 p.m. to 6 a.m. each day (Central standard time, UTC-6 all year)", card["subtitle"])
        self.assertIn("the window's hours were USD 4.00 per MWh (18.6 percent) cheaper than the average hour", card["subtitle"])
        self.assertIn("the price per MWh is the like figure", card["why"])


if __name__ == "__main__":
    unittest.main()
