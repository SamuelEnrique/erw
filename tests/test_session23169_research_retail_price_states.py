"""Chain 910 (session 23169): the states ranked by their average retail electricity price for one sector (the fifteenth thirty's qf02, "Which
state had the lowest average industrial electricity price in 2025, and what was it in cents per kWh?", taken by no answer).

On MADE-UP copies of eia_retail_electricity_prices and eia_retail_sales_monthly written here, the industrial sector, 2019: every state (the
fifty and DC, in the answer's own order by code) at 60 + its place in that order USD per MWh and 1,000 MWh in every month, so Alaska (AK, the
first) is 60 and Wyoming (WY, the last) 110; New Mexico at 40 from January to June on 3,000 MWh a month and 80 from July to December on 1,000,
so its year is (40 x 3,000 x 6 + 80 x 1,000 x 6) / 24,000 = 50 USD per MWh, 5.00 cents per kWh (a plain mean of the months would be 6.00); the
US at 70. So New Mexico is the lowest at 5.00, Alaska second at 6.00, Wyoming the highest at 11.00, the US 7.00. Puerto Rico at 10 USD per MWh is
not in the ranking. No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_retail_price_states as q  # noqa: E402

COLS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")


def price_sales(place, month):
    if place == "NM":
        return (40.0, 3000.0) if month <= 6 else (80.0, 1000.0)
    if place == "US":
        return 70.0, 50000.0
    if place == "PR":
        return 10.0, 1000.0
    return 60.0 + q.STATES.index(place), 1000.0


def write(folder, skip=()):
    for table, variable, unit, k in (("eia_retail_electricity_prices", "retail_price", "USD/MWh", 0), ("eia_retail_sales_monthly", "retail_sales", "MWh", 1)):
        with open(os.path.join(folder, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
            f.write(f"# MADE UP for a test (chain 910, session 23169): {table}, every value invented\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
            f.write(",".join(COLS) + "\n")
            for place in q.STATES + ["US", "PR"]:
                for m in range(1, 13):
                    if (place, m) in skip:
                        continue
                    r = dict.fromkeys(COLS, "")
                    r.update({"entity": f"eia:{variable}:{place}:IND", "variable": variable, "ts_utc": f"2019-{m:02d}-01T00:00:00Z",
                              "value": str(price_sales(place, m)[k]), "unit": unit, "freq": "P1M", "source": "made-up", "retrieved_at": "2026-12-15T12:00:00Z"})
                    f.write(",".join(r[c] for c in COLS) + "\n")


class States(unittest.TestCase):
    def ask(self, question, skip=()):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write(d, skip)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_qf02_wording(self):
        card = self.ask("Which state had the lowest average industrial electricity price in 2019, and what was it in cents per kWh?")
        self.assertEqual(card.get("id"), "retail_price_states", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["states"], n["low1_state"], n["low1_cents_kwh"], n["low2_state"], n["low2_cents_kwh"], n["high1_state"], n["high1_cents_kwh"],
                          n["us_cents_kwh"]), (51, "NM", 5.0, "AK", 6.0, "WY", 11.0, 7.0))
        self.assertTrue(card["subtitle"].startswith("New Mexico had the lowest average industrial retail electricity price in 2019 of the fifty states "
                                                    "and the District of Columbia: 5.00 cents per kWh. Next: Alaska 6.00, Alabama 6.10"), card["subtitle"])

    def test_highest_and_a_rank(self):
        self.assertTrue(self.ask("Which state had the most expensive industrial electricity in 2019?")["subtitle"].startswith("Wyoming had the highest"))
        sub = self.ask("Which state had the second-lowest industrial electricity price in 2019?")["subtitle"]
        self.assertTrue(sub.startswith("Alaska had the second-lowest average industrial retail electricity price in 2019"), sub)

    def test_a_year_not_whole_is_refused_by_name(self):
        card = self.ask("Which state had the lowest average industrial electricity price in 2019?", skip={("WY", 12)})
        self.assertEqual(card.get("id"), "research_refusal")
        self.assertIn("do not hold 2019 whole for every state", card["refusal"])
        self.assertIn("Wyoming", card["refusal"])

    def test_one_state_stays_the_retail_answer(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            got = engine.pick("What did industrial customers pay for electricity in New Mexico in 2019?")
        self.assertEqual(getattr(got[0], "NAME", None), "retail_power", got[1])


if __name__ == "__main__":
    unittest.main()
