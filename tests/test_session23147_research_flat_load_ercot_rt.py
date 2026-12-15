"""Chain 910 (session 23147): a flat load at one of ERCOT's hubs, and its real-time bill beside its day-ahead bill over the same hours (the
fourteenth thirty's pb04, "For a flat 100 MW load at ERCOT's North hub through 2025, how far apart were its day-ahead and real-time energy
bills in dollars, and how many tons of CO2 did it carry at the grid's average rate?", refused for asking real time; and "ERCOT's North hub"
was priced at the hub average without saying so).

Pinned on MADE-UP tables written here, 2019 on the UTC clock. ercot_all_hub_prices_history: the North hub day-ahead 20 in every hour and
real-time 18, 18, 22 and 26 in each hour's four intervals (a mean of 21); the hub average day-ahead 30 and real-time 29; the West hub
day-ahead 25 and real-time 25, one interval of the first hour missing. carbon_intensity_hourly: ERCO 400 kg per MWh in every hour. CAISO's
hubs and rate are written so that a CAISO question reaches compute. No warehouse table, no network, no model.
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
TS = [(dt.datetime(YEAR, 1, 1) + dt.timedelta(hours=i)) for i in range(8760)]
READ = "2020-02-02T02:02:02Z"
Z = "%Y-%m-%dT%H:%M:%SZ"


def write(folder, table, cols, rows):
    with open(os.path.join(folder, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23147): every value invented\n# Retrieved: 20200202T020202Z (UTC) by a test\n")
        f.write(",".join(cols) + "\n")
        for r in rows:
            f.write(",".join(str(x) for x in r) + "\n")


def tables(folder):
    rows = []
    for i, t in enumerate(TS):
        for node, da, rts in (("HB_NORTH", 20, (18, 18, 22, 26)), ("HB_HUBAVG", 30, (29, 29, 29, 29)), ("HB_WEST", 25, (25, 25, 25, 25))):
            rows.append((t.strftime(Z), da, "ercot_dam", node, YEAR, READ))
            for k, v in enumerate(rts):
                if node == "HB_WEST" and i == 0 and k == 3:
                    continue
                rows.append(((t + dt.timedelta(minutes=15 * k)).strftime(Z), v, "ercot_rtm", node, YEAR, READ))
    write(folder, "ercot_all_hub_prices_history", ["ts_utc", "value", "market", "node", "year", "retrieved_at"], rows)
    write(folder, "iso_hub_prices_history", ["ts_utc", "value", "market", "node", "retrieved_at"],
          [(t.strftime(Z), 30, "caiso_dam", "TH_SP15_GEN-APND", READ) for t in TS] + [(t.strftime(Z), 40, "caiso_dam", "TH_NP15_GEN-APND", READ) for t in TS])
    write(folder, "iso_dam_hub_prices", ["ts_utc", "value", "market", "node", "retrieved_at"], [])
    write(folder, "carbon_intensity_hourly", ["entity", "variable", "ts_utc", "value", "retrieved_at"],
          [("eia930:ERCO", "intensity_demand", t.strftime(Z), 400, READ) for t in TS] + [("eia930:CISO", "intensity_demand", t.strftime(Z), 200, READ) for t in TS])


class ErcotRealTime(unittest.TestCase):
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

    def test_pb04_wording(self):
        card = self.ask(f"For a flat 100 MW load at ERCOT's North hub through {YEAR}, how far apart were its day-ahead and real-time energy bills in "
                        "dollars, and how many tons of CO2 did it carry at the grid's average rate?")
        self.assertEqual(card.get("id"), "flat_load_dollars_tons", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["ercot_usd"], n["ercot_usd_rt"], n["usd_rt_less_dam"], n["ercot_t"]), (17520000.0, 18396000.0, 876000.0, 350400.0))
        self.assertEqual(card["subtitle"], f"A flat 100 MW load in {YEAR}, at day-ahead prices: ERCOT at its North hub USD 17.5 million and 350,400 t "
                                           "of CO2, over the 8,760 hours it holds (100.0% of the period's 8,760). At real-time prices over the same "
                                           "hours it paid USD 18.4 million, USD 0.88 million more than day-ahead (USD 21.00 per MWh against 20.00)")
        self.assertIn("ERCOT's North hub (HB_NORTH) alone, the hub the question names", card["why"])

    def test_the_hub_average_when_no_hub_is_named_and_day_ahead_alone_at_a_hub(self):
        n = self.ask(f"What would a flat 100 MW load in ERCOT have paid for real-time energy in {YEAR}?")["numbers"]
        self.assertEqual((n["ercot_usd"], n["ercot_usd_rt"]), (26280000.0, 25404000.0))
        card = self.ask(f"For a flat 100 MW load at ERCOT's North hub through {YEAR}, what was its day-ahead energy bill?")
        self.assertTrue(card["subtitle"].startswith(f"A flat 100 MW load in {YEAR}, at day-ahead prices: ERCOT at its North hub USD 17.5 million"),
                        card["subtitle"])
        self.assertNotIn("ercot_usd_rt", card["numbers"])

    def test_what_stays_refused(self):
        self.assertIn("1 of the 8,760 hours the day-ahead answer counts lack one of their four real-time 15-minute intervals at West hub",
                      self.ask(f"What did a flat 100 MW load at ERCOT's West hub pay in {YEAR} at real-time prices?").get("refusal") or "")
        self.assertIn("reads no real-time price", self.ask(f"What did a flat 100 MW load pay for real-time energy in CAISO in {YEAR}?").get("refusal") or "")
        self.assertIn("more than one of ERCOT's hubs",
                      self.ask(f"What did a flat 100 MW load pay for day-ahead energy at ERCOT's North hub and West hub in {YEAR}?").get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
