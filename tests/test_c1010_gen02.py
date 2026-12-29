"""Chain 1010, the GENERATORS group of Part 2 (GEN-02, 03, 07, 08, 09, 11, 15, 16, 17, 18, 19, 20): twelve sentences on
"What a generator earns" (/cost-of-power/seller), one test each.

Energy Research Warehouse (ERW). The owner's list of chain 1010 asks for twelve sentences on the generator tab, each
drawn and outside a closed fold unless a hover is named, and every ERW figure computed from the page's rows or file, not
typed. GEN-05 (Lazard's costs read again) is not done, so the figures are computed on the page's costs as they stand.

  site/scripts/test-c1010-gen02.mjs draws the page without a build (node; skipped where node or the site's packages are
  absent) and checks each sentence, working its figures out again from the page's own model and files. It is run once
  here, and each item's test reads its own result.

  The published figures (the market monitor's USD 21 and 19, NREL's USD 24.66 and its USD 33 production credit) are
  typed in site/lib/seller/said.ts, each with the link the repository already cites it by. One figure has no source in
  the repository (the 1.75 times of GEN-08): its slot is empty, and the page prints it only when it is filled.

    python -m unittest tests.test_c1010_gen02 -v
"""

import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class Drawn(unittest.TestCase):
    out = None
    why = ""

    @classmethod
    def setUpClass(cls):
        if not shutil.which("node") or not os.path.isdir(os.path.join(SITE, "node_modules")):
            cls.why = "node or the site's packages are not on this machine"
            return
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/test-c1010-gen02.mjs"],
                           cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=900)
        line = next((ln for ln in reversed(r.stdout.splitlines()) if ln.startswith("{")), None)
        if line is None:
            raise AssertionError(f"the node test printed no result (exit {r.returncode}): {r.stderr[-3000:]}")
        cls.out = json.loads(line)

    def item(self, key):
        if self.out is None:
            raise unittest.SkipTest(self.why)
        self.assertEqual(self.out.get(key), "ok", f"{key}: {self.out.get(key)}")

    def test_gen02_the_market_monitors_price_beside_the_hub_price(self):
        self.item("GEN-02")

    def test_gen03_no_tax_credit_and_the_coverage_with_one(self):
        self.item("GEN-03")

    def test_gen07_what_the_fixed_cost_leaves_out(self):
        self.item("GEN-07")

    def test_gen08_sixty_percent_is_a_convention(self):
        self.item("GEN-08")

    def test_gen09_the_contract_price_is_the_first_years(self):
        self.item("GEN-09")

    def test_gen11_the_npv_repeats_twelve_months(self):
        self.item("GEN-11")

    def test_gen15_the_grid_total_and_the_list_of_plants(self):
        self.item("GEN-15")

    def test_gen16_the_batterys_own_cost(self):
        self.item("GEN-16")

    def test_gen17_the_california_peaker_and_resource_adequacy(self):
        self.item("GEN-17")

    def test_gen18_few_contracts_run_this_long(self):
        self.item("GEN-18")

    def test_gen19_property_written_off_in_the_first_year(self):
        self.item("GEN-19")

    def test_gen20_a_plant_is_paid_at_its_node(self):
        self.item("GEN-20")

    def test_no_em_dash_is_drawn(self):
        self.item("plain")


class TheFiles(unittest.TestCase):
    def test_gen02_the_crosscheck_names_the_market_monitors_chart(self):
        rows = [ln for ln in src("docs", "methods", "crosschecks", "generator.md").splitlines() if "(`l12_kw`)" in ln]
        self.assertEqual(len(rows), 1)
        row = rows[0]
        self.assertNotIn("No published counterpart", row)
        self.assertIn("Figure 15", row)
        self.assertIn("$21 per MWh", row)
        self.assertIn("$19 per MWh", row)
        self.assertIn("potomaceconomics.com", row)

    def test_gen15_the_file_holds_spp_solar_and_california(self):
        d = json.loads(src("site", "data", "seller_fleet_check.json"))
        for grid, asset in (("ercot", "solar"), ("spp", "solar"), ("caiso", "solar"), ("caiso", "wind")):
            ws = d["cases"][grid][asset]["windows"]
            self.assertGreaterEqual(len(ws), 1, (grid, asset))
            for w in ws:
                self.assertGreater(w["plants"], 0)
                self.assertTrue(1000 < w["mwh"] / w["mw"] < 4500, (grid, asset, w))
        self.assertLess(os.path.getsize(os.path.join(SITE, "data", "seller_fleet_check.json")), 100_000)

    def test_gen19_both_hovers_say_it(self):
        say = "Property acquired after 19 January 2025 may be written off whole in the first year. This page does not."
        self.assertIn(say, src("site", "lib", "seller", "finance.ts"))
        self.assertIn(say, src("site", "lib", "battery", "finance.ts"))

    def test_the_published_figures_carry_their_links(self):
        said = src("site", "lib", "seller", "said.ts")
        self.assertIn("https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf", said)
        self.assertIn("https://atb.nlr.gov/electricity/2025/utility-scale_pv", said)
        self.assertIn("https://atb.nlr.gov/electricity/2025/financial_cases_&_methods", said)
        self.assertRegex(said, r"MERCHANT_COVER: Record<string, MerchantCover \| null> = \{ solar: null \}")

    def test_no_em_dash_in_the_files(self):
        for p in (("site", "lib", "seller", "said.ts"), ("site", "lib", "seller", "fleetcheck.ts"), ("site", "app", "cost-of-power", "seller", "page.tsx"),
                  ("site", "app", "cost-of-power", "seller", "SellerScenarios.tsx"), ("site", "app", "cost-of-power", "seller", "model.ts"),
                  ("site", "lib", "seller", "finance.ts"), ("site", "lib", "battery", "finance.ts"), ("docs", "methods", "crosschecks", "generator.md"),
                  ("site", "scripts", "test-c1010-gen02.mjs"), ("warehouse", "derived", "seller_fleet_check.py")):
            self.assertNotIn(EM, src(*p), p)


if __name__ == "__main__":
    unittest.main()
