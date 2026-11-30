"""Session 11200 (chain 760), done-line request 591: the impact study never computes with a held grid's own prices.

The card's default control was NYISO's New York City real-time price (held for a license since 21 October 2026): its
daily values, averages and line reached the page file, two pictures and the CSV a visitor could open. A series from a
held grid's price table is now refused with the hold as its reason; the default control is SPP South Hub's day-ahead
price; the committed card, its CSV and the catalogue name no NYISO price. EIA-930 demand of a held grid's region is EIA's
and stays a choice.
"""
import csv
import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "findings"))
import impact_study as im  # noqa: E402

HELD = {"NYISO", "ISO-NE", "MISO"}


class AHeldGridsPricesAreNotComputedWith(unittest.TestCase):
    def test_the_reason_names_the_hold(self):
        self.assertTrue(im.held_reason("nyiso_nyc_rt", HELD).startswith("license needed: NYISO's own terms"))
        self.assertEqual(im.held_reason("nyiso_nyc_rt", set()), "")
        self.assertEqual(im.held_reason("demand_nyiso", HELD), "")      # EIA-930: EIA's, not NYISO's
        self.assertEqual(im.held_reason("ercot_north_rt", HELD), "")
        self.assertEqual(im.held_reason("henry_hub", HELD), "")

    def test_a_held_control_is_refused_before_any_table_is_read(self):
        old = im.held_reason
        im.held_reason = lambda k, held=None: old(k, HELD)
        try:
            rows, meta = im.compute({"series": "ercot_north_rt", "control": "nyiso_nyc_rt", "event": "uri_2021", "window": 14},
                                    in_dir=os.path.join(ROOT, "no-such-folder"))
            self.assertEqual(rows, [])
            self.assertTrue(meta["refusal"].startswith("license needed:"))
            self.assertNotIn("nyiso", str(im.default_control("ercot_north_rt")))
        finally:
            im.held_reason = old

    def test_the_default_control_is_not_a_held_grids(self):
        self.assertEqual(im.INPUTS["control"]["default"], "spp_south_da")
        self.assertEqual(im.held_reason("spp_south_da", HELD), "")

    def test_the_committed_card_and_its_files_name_no_nyiso_price(self):
        with open(os.path.join(ROOT, "site", "data", "findings", "impact_study.json"), encoding="utf-8") as fh:
            card = fh.read()
        self.assertNotIn("NYISO", card)
        self.assertNotIn("N.Y.C.", card)
        with open(os.path.join(ROOT, "site", "public", "findings", "erw_2026_impact_event_control.csv"), encoding="utf-8") as fh:
            self.assertNotIn("NYISO", fh.read())
        with open(os.path.join(ROOT, "site", "data", "findings", "catalogue.json"), encoding="utf-8") as fh:
            cat = json.load(fh)
        (imp,) = [c for c in cat if c["id"] == "impact_study"]
        self.assertEqual(imp["inputs"]["control"]["default"], "spp_south_da")


if __name__ == "__main__":
    unittest.main()
