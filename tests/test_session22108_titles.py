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
The sentence a run writes in code from a drawn series (run.py, series_sentence) was built for each ready chart too, and
read: "532,547 MMcf in 1 September 2026", "50 in 1 January 2025", "2.734 pct". These tests also hold:
  - a monthly series' value is written as its month; a series of reports' days keeps its days;
  - a unit written as a code ("pct", "USD/short_ton") is written in words;
  - a table kept for its yearly rows alone gives its series the yearly interval, and its sentence says the year;
  - a table rebuilt from the ERW archive is described to the writer by its own header, not by the restore's note
    (106 of the data machine's 734 tables opened with it on 14 December 2026).
"""

import importlib.util
import os
import re
import shutil
import sys
import tempfile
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
T = _load("erw_test_session169_for_22108", "tests", "test_session169.py")      # its stand-ins load run.py as the thesis tests do
R = T.R

WRITTEN = {
    ("epa_rfs_rins_monthly", "epa_rfs:d3", "rins_generated"): ("cellulosic biofuel (D3) RINs", "(EPA)"),
    ("carb_lcfs_credit_prices", "carb:lcfs_credit", "credit_price_weekly_avg"): ("Low Carbon Fuel Standard credit price", "(CARB)"),
    ("afdc_vehicle_registrations_annual", "afdc_reg:US", "registrations_ev"): ("electric vehicles (EV, not plug-in hybrids)", "(DOE AFDC)"),
    ("eia_wood_pellets_monthly", "eia_wood_pellets:export:US", "export_price"): ("price of US wood pellet exports", "(EIA)"),
    ("eia_wood_pellets_monthly", "eia_wood_pellets:sales:US-TOTAL", "domestic_price"): ("price of wood pellets sold in the US", "(EIA)"),
    ("eia_wood_pellets_monthly", "eia_wood_pellets:capacity:US-TOTAL", "facilities"): ("wood pellet facilities", "(EIA)"),
    ("eia_uranium_supply_annual", "eia_uranium_supply:us", "enrichment_from_russia"): ("enrichment services from Russia", "(EIA)"),
    ("eia_uranium_supply_annual", "eia_uranium_supply:us", "us_production"): ("produced in the United States", "(EIA)"),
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
        # and the pellets sold for export and the utility pellets made, built in chain 975 (session 31002): 12 and 2
        # and what the US makes and Russia sells it, for uranium (session 31013): 2
        # and the weekly price of the D3 credit (session 31019): 1
        # and the customs record of the pellets sent to the United Kingdom, beside the whole (session 31014): 1
        # and the geothermal units started in each year (session 31022): 1
        # and the geothermal capacity that asked for a grid connection (session 31023): 1
        # and what companies paid for federal geothermal leases (session 31024): 1
        self.assertEqual(seen, 21)      # the twelve above, the two EV charging series titled before (chain 905), and
        #                                 geothermal's yearly capacity, drawn when the monthly one stands level (chain 930, C12);
        #                                 less the count of all charging locations, now near, not drawn (chain 930, C13), and
        #                                 less the pellet plants and the price at home, now near (chain 930, C38)

    def test_a_title_not_written_is_made_as_before(self):
        self.assertEqual(SR.title_of("epa_rfs_rins_monthly", "epa_rfs:d6", "rins_generated"), "rins generated, d6")



class SentencesWrittenInCode(unittest.TestCase):
    MONTHLY = {"title": "US LNG exports in the month, all terminals (EIA)", "unit": "MMcf", "freq": "P1M",
               "points": [[f"2025-{m:02d}-01", 400000.0 + m] for m in range(1, 13)] + [[f"2026-{m:02d}-01", 500000.0 + m] for m in range(1, 10)]}

    def test_a_monthly_value_is_written_as_its_month(self):
        self.assertEqual(R.series_sentence(self.MONTHLY),
                         "US LNG exports in the month, all terminals (EIA): 500,009 MMcf in September 2026, against 400,009 in September 2025.")

    def test_a_series_of_reports_days_keeps_its_days(self):
        weekly = {"title": "a weekly price", "unit": "USD/tCO2", "freq": "P1W", "points": [["2026-11-02", 80.0], ["2026-11-09", 87.27]]}
        self.assertEqual(R.series_sentence(weekly),
                         "A weekly price: 87.3 USD/tCO2 in the report of 9 November 2026, against 80 in the report of 2 November 2026.")

    def test_a_unit_written_as_a_code_is_written_in_words(self):
        share = {"title": "share of CAISO's wind and solar output curtailed in the month", "unit": "pct", "freq": "P1M",
                 "points": [["2025-10-01", 4.018], ["2026-10-01", 2.7344]]}
        self.assertEqual(R.series_sentence(share), "Share of CAISO's wind and solar output curtailed in the month: 2.7 percent in "
                                                   "October 2026, against 4.0 in October 2025.")      # chain 975: a percent to one decimal
        price = {"title": "price of US wood pellet exports in the month (EIA)", "unit": "USD/short_ton", "freq": "P1M",
                 "points": [["2025-05-01", 203.4], ["2026-05-01", 205.7]]}
        self.assertEqual(R.series_sentence(price), "Price of US wood pellet exports in the month (EIA): 206 USD/short ton in May 2026, "
                                                   "against 203 in May 2025.")

    def test_the_yearly_rows_of_a_snapshot_table_are_read_as_years(self):
        d = tempfile.mkdtemp()
        try:
            rows = ["entity,variable,ts_utc,value,unit,freq"]
            for y in range(2010, 2027):
                rows.append(f"iso_queue:caiso,withdrawn_count,{y}-01-01T00:00:00Z,{y - 2000},count,P1Y")
            for i in range(9):
                rows.append(f"iso_queue:caiso:gas,active_mw,2026-10-{10 + i}T00:00:00Z,{i},MW,")
            with open(os.path.join(d, "iso_queue_snapshot_summary.csv"), "w", encoding="utf-8") as f:
                f.write("# test table\n" + "\n".join(rows) + "\n")
            e = next(e for e in SR.warehouse_catalog(d) if e["table"] == "iso_queue_snapshot_summary")
            self.assertEqual(e["freq"], "P1Y")
            s = SR.pull(e, SR.Count(None), d)
            self.assertEqual(R.series_sentence(dict(s, title="requests withdrawn from CAISO's interconnection queue in the year")),
                             "Requests withdrawn from CAISO's interconnection queue in the year: 25 in 2025, against 24 in 2024.")
        finally:
            shutil.rmtree(d, ignore_errors=True)



class WhatTheTablesHold(unittest.TestCase):
    def test_a_table_rebuilt_from_the_archive_is_read_by_its_own_header(self):
        old = R.TABLE_DIR
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "restored.csv"), "w", encoding="utf-8") as f:
                f.write("# Rebuilt from the ERW archive by warehouse/restore_tables.py (session 305), as of run 20261204T161524Z-github "
                        "(2026-12-04T16:15:24Z); that run's own header of the table follows\n"
                        "# Energy Research Warehouse (ERW): a test agency's weekly credit price, written for the test (session 132)\n"
                        "# Shape: series (docs/datastandard.md v0). price: the week's average price, USD per credit\n"
                        "entity,variable,ts_utc,value\n")
            R.TABLE_DIR = d
            try:
                self.assertEqual(R.table_about("restored"), "a test agency's weekly credit price, written for the test")
                self.assertEqual(R.table_about("restored", full=True),
                                 "a test agency's weekly credit price, written for the test. price: the week's average price, USD per credit")
            finally:
                R.TABLE_DIR = old


if __name__ == "__main__":
    unittest.main()
