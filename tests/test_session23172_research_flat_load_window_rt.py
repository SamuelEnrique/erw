"""Chain 910 (session 23172): a load "drawing only" in a daily window at one of ERCOT's hubs, its real-time bill beside its day-ahead bill over the
window's hours (the fifteenth thirty's qf01, "A 75 MW load in ERCOT drawing only from 8 p.m. to 6 a.m. Central through 2025: what did its
real-time energy cost at the North hub, and its tons of CO2 at the grid's average rate?", taken by no answer: "drawing only" was no word of a
window, and real time in a window was refused).

Pinned on MADE-UP tables written here, the UTC hours of 2019 and the first six of 2020 (the last Central standard-time day of 2019 ends at 06:00
UTC). ercot_all_hub_prices_history: the North hub day-ahead 20 in every hour; real-time 40 in each of the four intervals of the UTC hours 02:00
to 11:00 (Central standard time 20:00 to 05:00, the window) and 10 in every other hour's. carbon_intensity_hourly: ERCO 400 kg per MWh in every
hour. So the window's 3,650 hours of 2019 cost a 75 MW load USD 5,475,000 day-ahead and USD 10,950,000 real time, and carry 109,500 t; a window
read on the UTC clock would mix in hours at 10 and give neither. No warehouse table, no network, no model.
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

YEAR = 2019
TS = [(dt.datetime(YEAR, 1, 1) + dt.timedelta(hours=i)) for i in range(8760 + 6)]
READ = "2020-02-02T02:02:02Z"
Z = "%Y-%m-%dT%H:%M:%SZ"


def write(folder, table, cols, rows):
    with open(os.path.join(folder, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23172): every value invented\n# Retrieved: 20200202T020202Z (UTC) by a test\n")
        f.write(",".join(cols) + "\n")
        for r in rows:
            f.write(",".join(str(x) for x in r) + "\n")


def tables(folder):
    rows = []
    for t in TS:
        rows.append((t.strftime(Z), 20, "ercot_dam", "HB_NORTH", t.year, READ))
        v = 40 if 2 <= t.hour <= 11 else 10
        rows += [((t + dt.timedelta(minutes=15 * k)).strftime(Z), v, "ercot_rtm", "HB_NORTH", t.year, READ) for k in range(4)]
    write(folder, "ercot_all_hub_prices_history", ["ts_utc", "value", "market", "node", "year", "retrieved_at"], rows)
    write(folder, "iso_hub_prices_history", ["ts_utc", "value", "market", "node", "retrieved_at"], [])
    write(folder, "iso_dam_hub_prices", ["ts_utc", "value", "market", "node", "retrieved_at"], [])
    write(folder, "carbon_intensity_hourly", ["entity", "variable", "ts_utc", "value", "retrieved_at"],
          [("eia930:ERCO", "intensity_demand", t.strftime(Z), 400, READ) for t in TS])


class WindowRealTime(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        tables(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_qf01_wording(self):
        card = self.ask(f"A 75 MW load in ERCOT drawing only from 8 p.m. to 6 a.m. Central through {YEAR}: what did its real-time energy cost at "
                        "the North hub, and its tons of CO2 at the grid's average rate?")
        self.assertEqual(card.get("id"), "flat_load_dollars_tons", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["hours"], n["ercot_usd"], n["ercot_usd_rt"], n["usd_rt_less_dam"], n["ercot_t"], n["window_start"], n["window_end"]),
                         (3650, 5475000.0, 10950000.0, 5475000.0, 109500.0, 20, 6))
        self.assertIn("At real-time prices over the same hours it paid USD 10.9 million, USD 5.47 million more than day-ahead (USD 40.00 per MWh "
                      "against 20.00)", card["subtitle"])

    def test_day_ahead_alone_and_the_old_words(self):
        n = self.ask(f"A 75 MW load in ERCOT drawing only from 8 p.m. to 6 a.m. through {YEAR}: what did its day-ahead energy cost at the North hub?")["numbers"]
        self.assertEqual((n["hours"], n["ercot_usd"]), (3650, 5475000.0))
        self.assertNotIn("ercot_usd_rt", n)
        n = self.ask(f"What would a 75 MW load that ran only from 8 p.m. to 6 a.m. have paid for real-time energy at ERCOT's North hub in {YEAR}?")["numbers"]
        self.assertEqual(n["ercot_usd_rt"], 10950000.0)

    def test_what_stays_refused(self):
        for q, said in ((f"Which month of {YEAR} was cheapest at real-time prices for a 75 MW load in ERCOT drawing only from 8 p.m. to 6 a.m.?",
                         "asks for real-time prices by month"),
                        (f"A 75 MW load in ERCOT drawing only at night in {YEAR}: what did its real-time energy cost?", "(at night)")):
            card = self.ask(q)
            self.assertEqual(card.get("id"), "research_refusal", q)
            self.assertIn(said, card["refusal"], q)


if __name__ == "__main__":
    unittest.main()
