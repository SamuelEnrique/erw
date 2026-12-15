"""Chain 910 (session 23107): Brent and WTI set side by side (the twelfth thirty's ne04, "On average over 2025, how much higher was Brent
than WTI, in dollars per barrel?", refused for naming two spot prices).

Pinned on a MADE-UP copy of eia_fuel_spot_prices written here: 2022, Brent 80 on the 5th and 90 on the 20th of each month and 85 on 28
December (25 trading days, mean 85); WTI 75 on the 5th and 79 on the 20th (24 days, mean 77); a day of each in January 2023, so 2022 is
over. Brent less WTI: USD 8.00 per barrel, each over its own trading days. Brent against Henry Hub stays refused (their units differ); one
crude alone reads as before. No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

COLUMNS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")


def write(folder):
    with open(os.path.join(folder, "eia_fuel_spot_prices.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23107): EIA daily fuel spot prices\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write(",".join(COLUMNS) + "\n")

        def row(entity, day, value, unit):
            r = dict.fromkeys(COLUMNS, "")
            r.update({"entity": entity, "variable": "spot_price", "ts_utc": day + "T00:00:00Z", "value": str(value), "unit": unit, "freq": "P1D",
                      "source": "made-up", "retrieved_at": "2026-12-15T12:00:00Z"})
            f.write(",".join(r[c] for c in COLUMNS) + "\n")
        for m in range(1, 13):
            row("eia:brent", f"2022-{m:02d}-05", 80.0, "USD/bbl")
            row("eia:brent", f"2022-{m:02d}-20", 90.0, "USD/bbl")
            row("eia:wti_cushing", f"2022-{m:02d}-05", 75.0, "USD/bbl")
            row("eia:wti_cushing", f"2022-{m:02d}-20", 79.0, "USD/bbl")
            row("eia:henry_hub", f"2022-{m:02d}-05", 4.0, "USD/MMBtu")
        row("eia:brent", "2022-12-28", 85.0, "USD/bbl")
        for e, v, u in (("eia:brent", 70.0, "USD/bbl"), ("eia:wti_cushing", 65.0, "USD/bbl"), ("eia:henry_hub", 3.0, "USD/MMBtu")):
            row(e, "2023-01-05", v, u)


class TheCrudes(unittest.TestCase):
    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_ne04_brent_less_wti(self):
        for q in ("On average over 2022, how much higher was Brent than WTI, in dollars per barrel?",
                  "Which was dearer in 2022, Brent or WTI, on average?"):
            card = self.ask(q)
            self.assertTrue(card["reproduced"]["python_all_matched"], q)
            self.assertTrue(card["subtitle"].startswith("Mean spot price over the trading days of 2022: Brent USD 85.00 per barrel; WTI USD 77.00 per "
                                                        "barrel. The larger less the smaller: USD 8.00 per barrel (Brent the larger)"), (q, card["subtitle"]))

    def test_a_crude_against_henry_hub_is_refused_and_one_crude_reads_as_before(self):
        card = self.ask("How did Brent compare with Henry Hub gas in 2022?")
        self.assertIn("the question names more than one spot price", card.get("refusal") or "")
        card = self.ask("What was the average Brent crude spot price in 2022?")
        self.assertEqual(card.get("id"), "spot_price_day", card.get("refusal"))
        self.assertTrue(card["subtitle"].startswith("Brent crude averaged USD 85.00 per barrel over the 25 trading days of 2022"), card["subtitle"])


if __name__ == "__main__":
    unittest.main()
