"""Second audit of the price board, finding 5 (session 11411, docs/reviews/board-model-audit-2026-11-28.md): retail
electricity's rows say in their interval words "a monthly value as the publisher reports it", where EIA-861M reports
cents per kilowatt-hour and the board shows USD/MWh (eia_retail_electricity_prices, x 10, exact); and no word on the
page or in the note says the board's dollars are nominal.

1. The measured fact: the rows' unit and words on the file of 28 November, and the table's conversion as its connector
   writes it. Passes on main (the file part skipped on another file).
2. The fix on this branch, words only (the builder's and the note's): the retail rows carry RETAIL_POWER_BASIS, and the
   note's common rules say the dollars are nominal. It reaches the page at the data machine's next build. Fails on main.
   No figure moves."""
import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DERIVED = os.path.join(ROOT, "warehouse", "derived")
SITE = os.path.join(ROOT, "site")
BUILT = "2026-11-28T03:44:37Z"


def builder():
    if DERIVED not in sys.path:
        sys.path.insert(0, DERIVED)
    import board_page  # noqa: E402
    return board_page


class RetailPowerUnitAndDollars(unittest.TestCase):
    def test_the_rows_are_converted_and_say_as_reported(self):
        with open(os.path.join(ROOT, "warehouse", "connectors", "eia_series.py"), encoding="utf-8") as f:
            src = f.read()
        self.assertTrue("cents per kilowatt-hour" in src or "cents/kWh" in src or "1 cent/kWh = 10 USD/MWh" in src)
        with open(os.path.join(SITE, "data", "board.json"), encoding="utf-8") as f:
            b = json.load(f)
        if b["built"] != BUILT:
            self.skipTest(f"the measured file was built {BUILT}; this one {b['built']}")
        rows = [r for r in b["rows"] if r["group"] == "retailpower" and r.get("status") == "ok"]
        self.assertEqual(len(rows), 248)
        self.assertTrue(all(r["unit"] == "USD/MWh" for r in rows))
        self.assertTrue(all(r["basis"] == "A monthly value as the publisher reports it, dated the first day of its month." for r in rows))
        us = next(r for r in rows if r["id"] == "eia-retail-price-us-all")
        self.assertEqual((us["last"]["t"][:10], us["last"]["v"]), ("2026-09-01", 146.2))   # EIA's 14.62 cents per kWh

    def test_the_builder_and_the_note_say_the_unit_and_the_dollars(self):
        bp = builder()
        self.assertIn("converted from EIA's cents per kilowatt-hour to USD/MWh (x 10, exact)", bp.RETAIL_POWER_BASIS)
        self.assertIn("nominal dollars", bp.RETAIL_POWER_BASIS)
        with open(os.path.join(DERIVED, "board_page.py"), encoding="utf-8") as f:
            src = f.read()
        retail = src.split('b.add("retailpower"', 1)[1].split("\n    #", 1)[0]
        self.assertIn("basis=RETAIL_POWER_BASIS", retail)
        with open(os.path.join(ROOT, "docs", "methods", "price_board.md"), encoding="utf-8") as f:
            note = f.read()
        self.assertIn("Every price on the board is in US dollars of its own day, week or month, as published (nominal)", note)


if __name__ == "__main__":
    unittest.main()
