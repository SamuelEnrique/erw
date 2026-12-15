"""Chain 910 (session 23154): MWh bought from utilities, read as the retail sales (the fourteenth thirty's pc01, "How many million MWh did US
industrial customers buy from utilities in 2025, against 2023?", given no answer: it names neither electricity nor power, and "buy" was
read as asking for a price).

On MADE-UP copies of eia_retail_electricity_prices and eia_retail_sales_monthly written here: the US, industrial, every month of 2021 at USD
80 per MWh on 100 MWh and of 2023 at USD 90 on 125 MWh, 10 customer accounts a month. So 1,200 MWh in 2021 and 1,500 in 2023, 300 apart. No
warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_retail_power as q  # noqa: E402


def tables(folder):
    price, sales = [], []
    for year, p, s in (("2021", 80.0, 100.0), ("2023", 90.0, 125.0)):
        for m in range(1, 13):
            t = f"{year}-{m:02d}-01T00:00:00Z"
            price.append(f"eia:retail_price:US:IND,retail_price,{t},{p},2024-02-02T00:00:00Z")
            sales.append(f"eia:retail_sales:US:IND,retail_sales,{t},{s},2024-02-02T00:00:00Z")
            sales.append(f"eia:customers:US:IND,customers,{t},10,2024-02-02T00:00:00Z")
    for name, lines in (("eia_retail_electricity_prices", price), ("eia_retail_sales_monthly", sales)):
        with open(os.path.join(folder, name + ".csv"), "w", encoding="utf-8", newline="\n") as f:
            f.write("# MADE UP for a test (chain 910, session 23154)\n# Retrieved: 20240202T000000Z (UTC) by a test fixture\n"
                    "entity,variable,ts_utc,value,retrieved_at\n" + "\n".join(lines) + "\n")


class Bought(unittest.TestCase):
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

    def test_pc01_wording(self):
        card = self.ask("How many million MWh did US industrial customers buy from utilities in 2023, against 2021?")
        self.assertEqual(card.get("id"), "retail_power", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["y2023_sales_mwh"], n["y2021_sales_mwh"], n["sides_apart"]), (1500.0, 1200.0, 300.0))
        self.assertTrue(card["subtitle"].startswith("In 2023, 1,500 MWh of electricity was sold to industrial customers in the US"), card["subtitle"])

    def test_the_measure_read(self):
        self.assertEqual(q.read_question("How many million MWh did US industrial customers buy from utilities in 2023?")[3], "sales")
        self.assertEqual(q.read_question("How much electricity did industrial customers in Ohio purchase in 2023?")[3], "sales")
        self.assertEqual(q.read_question("What did US industrial customers pay for electricity in 2023?")[3], "price")
        self.assertEqual(q.read_question("How many industrial electricity customers did the US have in 2023?")[3], "customers")


if __name__ == "__main__":
    unittest.main()
