"""Chain 910 (session 23182): a change from one whole year to another, set state against state in percent (the sixteenth thirty's rb03, "Which
rose faster from 2022 to 2025 in percent, the average residential electricity price in Florida or in Georgia?", refused: each state's side
named two years).

On MADE-UP copies of eia_retail_electricity_prices and eia_retail_sales_monthly written here: residential, every month of 2021 and 2023;
Florida at USD 100 per MWh in 2021 and 110 in 2023, Georgia at 100 and 120, each on 50 MWh a month to 5 customer accounts. So Florida's price
rose 10.0% and Georgia's 20.0%, 10.0 percentage points apart, Georgia the larger; and no percent of one percent against the other is given.
No warehouse table, no network, no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

PRICES = {("FL", "2021"): 100.0, ("FL", "2023"): 110.0, ("GA", "2021"): 100.0, ("GA", "2023"): 120.0}


def tables(folder):
    price, sales = [], []
    for (st, year), p in PRICES.items():
        for m in range(1, 13):
            t = f"{year}-{m:02d}-01T00:00:00Z"
            price.append(f"eia:retail_price:{st}:RES,retail_price,{t},{p},2026-12-16T00:00:00Z")
            sales.append(f"eia:retail_sales:{st}:RES,retail_sales,{t},50,2026-12-16T00:00:00Z")
            sales.append(f"eia:customers:{st}:RES,customers,{t},5,2026-12-16T00:00:00Z")
    for name, lines in (("eia_retail_electricity_prices", price), ("eia_retail_sales_monthly", sales)):
        with open(os.path.join(folder, name + ".csv"), "w", encoding="utf-8", newline="\n") as f:
            f.write("# MADE UP for a test (chain 910, session 23182)\n# Retrieved: 20261216T000000Z (UTC) by a test fixture\n"
                    "entity,variable,ts_utc,value,retrieved_at\n" + "\n".join(lines) + "\n")


class ChangeStates(unittest.TestCase):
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

    def test_rb03_wording(self):
        card = self.ask("Which rose faster from 2021 to 2023 in percent, the average residential electricity price in Florida or in Georgia?")
        self.assertEqual(card.get("id"), "retail_power", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["florida_price_cents_kwh_change_pct"], n["georgia_price_cents_kwh_change_pct"], n["sides_apart"]), (10.0, 20.0, 10.0))
        self.assertNotIn("sides_pct", n)
        self.assertEqual(card["subtitle"], "Change in the average retail price paid by residential customers, 2021 to 2023, in percent: Florida 10.0%; "
                                           "Georgia 20.0%. The larger less the smaller: 10.0 percentage points (Georgia the larger)")

    def test_one_state_stays_a_year_card(self):
        n = self.ask("How much did the average residential electricity price in Florida rise from 2021 to 2023?")["numbers"]
        self.assertEqual((n["y2021_price_cents_kwh"], n["y2023_price_cents_kwh"]), (10.0, 11.0))

    def test_a_year_not_whole_is_refused(self):
        card = self.ask("Which rose faster from 2021 to 2022 in percent, the average residential electricity price in Florida or in Georgia?")
        self.assertEqual(card.get("id"), "research_refusal")
        self.assertIn("do not hold 2022 whole", card["refusal"])


if __name__ == "__main__":
    unittest.main()
