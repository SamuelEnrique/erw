"""Session 22108 (chain 906, lab-desktop window 2, Part D): the titles a run's writer reads for the own series of the
niches the fit check passes.

Energy Research Warehouse (ERW). No model call, no network, no table read. Chain 906 built, for each of the nine niches
that fit, the list of series a run offers its writer (docs/state/c906/ready/). Five niches' own series stood in it with
the warehouse's column names: "rins generated, d3", "registrations ev, United States", "price purchased total, United
States". warehouse/thesis/series.py now gives each a title in the publisher's own words. These tests hold:
  - each of the twelve series has its written title, and title_of gives it;
  - a title holds no warehouse code (no underscore, no table or entity prefix) and says the publisher;
  - no title reads as one about batteries or storage, by the fit check's own rule, so no own series is lost to it;
  - the series the fit check lists as these niches' own all have a written title.
"""

import importlib.util
import os
import re
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def _load(name, *parts):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *parts))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


SR = _load("erw_thesis_series", "warehouse", "thesis", "series.py")
FT = _load("erw_thesis_fit", "warehouse", "thesis", "fit.py")

WRITTEN = {
    ("epa_rfs_rins_monthly", "epa_rfs:d3", "rins_generated"): ("cellulosic biofuel (D3) RINs", "(EPA)"),
    ("carb_lcfs_credit_prices", "carb:lcfs_credit", "credit_price_weekly_avg"): ("Low Carbon Fuel Standard credit price", "(CARB)"),
    ("afdc_vehicle_registrations_annual", "afdc_reg:US", "registrations_ev"): ("electric vehicles (EV, not plug-in hybrids)", "(DOE AFDC)"),
    ("eia_wood_pellets_monthly", "eia_wood_pellets:export:US", "export_price"): ("price of US wood pellet exports", "(EIA)"),
    ("eia_wood_pellets_monthly", "eia_wood_pellets:sales:US-TOTAL", "domestic_price"): ("price of wood pellets sold in the US", "(EIA)"),
    ("eia_wood_pellets_monthly", "eia_wood_pellets:capacity:US-TOTAL", "facilities"): ("wood pellet facilities", "(EIA)"),
    ("eia_uranium_marketing_annual", "eia_uranium:us", "purchased_foreign_origin"): ("foreign-origin uranium bought", "(EIA)"),
    ("eia_uranium_marketing_annual", "eia_uranium:us", "price_purchased_total"): ("weighted-average price of the uranium", "(EIA)"),
    ("eia_uranium_marketing_annual", "eia_uranium:us", "enrichment_foreign_origin"): ("foreign-origin enrichment services bought", "(EIA)"),
    ("eia_uranium_marketing_annual", "eia_uranium:us", "enrichment_price"): ("average price of the enrichment services", "(EIA)"),
    ("eia_capacity_factors_monthly", "eia_epa_cf:geothermal:all", "capacity_factor"): ("US geothermal capacity factor", "(EIA)"),
    ("eia_capacity_factors_monthly", "eia_epa_cf:geothermal:all", "time_adjusted_capacity"): ("US geothermal capacity in operation", "(EIA)"),
}
NICHES = ("rng_transport", "ev_fast_charging", "wood_pellets", "uranium_fuel", "geothermal_power")


class WrittenTitles(unittest.TestCase):
    def test_each_series_has_its_title(self):
        for key, (words, publisher) in WRITTEN.items():
            t = SR.title_of(*key)
            self.assertEqual(t, SR.TITLE_WORDS[key], key)
            self.assertIn(words, t, key)
            self.assertTrue(t.endswith(publisher), (key, t))

    def test_no_code_in_a_title(self):
        for key in WRITTEN:
            t = SR.title_of(*key)
            self.assertNotIn("_", t, t)
            self.assertIsNone(re.search(r"\b(?:eia|epa|afdc|carb)_|:[a-z]", t), t)
            self.assertNotEqual(t, f"{key[2].replace('_', ' ')}, {key[1].split(':', 1)[1]}", t)

    def test_no_title_reads_as_batteries(self):
        for key in WRITTEN:
            t = SR.title_of(*key)
            self.assertIsNone(FT.BATTERY.search(t), t)
            self.assertIsNone(re.search(r"\bbatter(?:y|ies)\b|\bstorage\b", t, re.I), t)

    def test_the_fit_checks_own_series_of_these_niches_have_titles(self):
        seen = 0
        for entry in FT.NICHES:
            if entry["key"] not in NICHES:
                continue
            for rule in entry["own"]:
                if not rule.get("table"):      # an outside series (EIA's API) keeps the title its route gives
                    continue
                key = (rule["table"], rule["entity"].pattern if hasattr(rule["entity"], "pattern") else rule["entity"],
                       rule["variable"].pattern if hasattr(rule["variable"], "pattern") else rule["variable"])
                self.assertIn(key, SR.TITLE_WORDS, (entry["key"], key))
                seen += 1
        self.assertEqual(seen, 14)      # the twelve above and the two EV charging series titled before (chain 905)

    def test_a_title_not_written_is_made_as_before(self):
        self.assertEqual(SR.title_of("epa_rfs_rins_monthly", "epa_rfs:d6", "rins_generated"), "rins generated, d6")


if __name__ == "__main__":
    unittest.main()
