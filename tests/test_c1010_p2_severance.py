"""Chain 1010, Part 2 of the owner's list, the sentences of /severance (lane "sit", session 49101): TAX-02, 03, 07, 08,
17, 18, 19 and 20. One test a sentence: it is drawn by the page's own code, and outside a closed fold unless the list
names a hover or a note.

Energy Research Warehouse (ERW). The page is drawn without a build by site/scripts/c1010-severance-draw.mjs. The hub
prices given to it below are the page's own on 29 December 2026 (the mean of the month's Henry Hub days in
eia_fuel_spot_prices, 7.72 for January 2026 and 3.20 for July 2025, at 1.034 MMBtu per Mcf): the page reads them from the
table when it is drawn, and no hub figure is typed in it. The Comptroller's averages are the rules file's, typed from
its two pages with their link.

    python -m unittest tests.test_c1010_p2_severance -v
"""

import json
import unittest

from tests.c1010_sev import NEEDS_NODE, draw, lease_file, rules, src

HUB = {"2026-01": 7.98248, "2025-07": 3.3088}
TAX02 = ("Texas taxes gas at its value at the well. The Comptroller's statewide averages for January 2026 were USD 4.50 per Mcf for gas wells and "
         "3.77 for casinghead gas, where this page's hub price gives 7.98. In July 2025 the hub price was 5 to 16 percent under them. "
         "Find your county at the Comptroller's page.")
TAX07 = ("Texas gas is taxed on receipts less marketing costs: compression, dehydration, sweetening and delivery (Tax Code Sec. 201.101). "
         "Type a price net of them.")
TAX08 = ("Take the royalties of the United States, Texas and its counties, schools and universities off the volume first. "
         "In Louisiana, the United States' only.")
TAX17 = ("Not here: in Texas, wells back from orphan status, casinghead gas sold after flaring, output with geothermal energy; in Louisiana, "
         "tertiary recovery before payout, produced water injection, reclaimed oil; in New Mexico, stripper, enhanced recovery and workover rates.")
TAX18 = ("Every owner bears the tax on his share, royalty owners included; the purchaser or operator withholds it (Tax Code Secs. 201.205 and "
         "202.156; La. R.S. 47:632 and 47:636). A lease may say otherwise.")
TAX19 = "In New Mexico condensate is taxed as oil: put it in the oil column."
TAX20 = "Louisiana's Mcf is measured at 15.025 pounds per square inch. Multiply a volume measured at 14.65, as in Texas, by 0.975 first."


class TheData(unittest.TestCase):
    def test_the_comptrollers_averages_are_held_with_their_link(self):
        d = rules()
        v = d["states"]["TX"]["well_values"]
        self.assertEqual(d["sources"][v["cite"]]["url"], "https://comptroller.texas.gov/taxes/natural-gas/county-average/")
        self.assertEqual([(m["month"], m["gas_well"], m["casinghead"]) for m in v["months"]], [("2026-01", 4.5, 3.77), ("2025-07", 3.5, 3.94)])
        self.assertTrue(all(m["url"].startswith("https://comptroller.texas.gov/taxes/natural-gas/county-average/") for m in v["months"]))

    def test_the_gas_rows_are_the_cross_checks(self):
        copy = json.loads(src("site", "data", "severance_collections.json"))["texas_gas"]
        rows = json.loads(src("replication", "severance", "crosscheck.json"))["rows"]
        for r in copy:
            x = [c for c in rows if c["what"].startswith("Texas natural gas production tax, fiscal %d:" % r["fiscal_year"])]
            self.assertEqual([(c["ours"], c["theirs"]) for c in x], [(r["ours_usd"], r["collected_usd"])])
        per = json.loads(src("site", "data", "forecast", "gas.json"))["btu_per_cf"] / 1000
        self.assertEqual(["%.1f" % ((r["ours_usd"] * per / r["collected_usd"] - 1) * 100) for r in copy], ["14.7", "50.0"])

    def test_the_pressure_base_is_the_statutes(self):
        p = rules()["states"]["LA"]["products"]["gas"]["pressure_base"]
        self.assertEqual((p["psia"], p["other_psia"], p["cite"]), (15.025, 14.65, "la_rs_47_633"))
        self.assertIn("15.025 pounds per square inch absolute", p["quote"])
        self.assertEqual("%.3f" % (p["other_psia"] / p["psia"]), "0.975")


@NEEDS_NODE
class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.o = draw({
            "hub": HUB,
            "calc": {"tx_gas": dict(state="TX", product="gas", volume=10000, price=3), "tx_oil": dict(state="TX", product="oil"),
                     "la_gas": dict(state="LA", product="gas", volume=10000, price=3), "la_oil": dict(state="LA", product="oil"),
                     "nm_oil": dict(state="NM", product="oil"), "nm_gas": dict(state="NM", product="gas", volume=10000, price=3)},
            "lease": {"empty": "", "nm": lease_file([dict(state="NM", well_id="NM-X", month="2026-08", oil_bbl=100, oil_price=70, condensate_bbl=5)])},
            "page": True, "help": True,
            "wellValues": {"both": HUB, "none": {}, "first": {"2026-01": 7.98248}},
        })

    def test_no_error(self):
        self.assertEqual(self.o["errors"], {})

    def test_tax02_beside_the_texas_gas_price(self):
        c = self.o["calc"]
        self.assertIn(TAX02, c["tx_gas"]["shut"].replace("page .", "page."))      # the link's closing tag reads as a space
        self.assertIn('<a href="https://comptroller.texas.gov/taxes/natural-gas/county-average/">the Comptroller\'s page</a>', c["tx_gas"]["html"].replace("&#x27;", "'"))
        for other in ("tx_oil", "la_gas", "nm_gas"):
            self.assertNotIn("statewide averages", c[other]["words"], other)
        # a month the page does not hold drops its clause: no hub figure is typed
        w = self.o["wellValues"]
        self.assertEqual(w["none"], ["The Comptroller's statewide averages for January 2026 were USD 4.50 per Mcf for gas wells and 3.77 for casinghead gas."])
        self.assertEqual(len(w["first"]), 1)
        self.assertIn("gives 7.98", w["first"][0])
        self.assertEqual(w["both"][1], "In July 2025 the hub price was 5 to 16 percent under them.")

    def test_tax03_the_hover_on_the_base_rate(self):
        tip = self.o["calc"]["tx_oil"]["tips"]["sev-base-collections"]
        self.assertIn("On Texas gas: 7.5 percent of EIA's marketed production at the Henry Hub monthly mean, one Mcf priced as 1.034 MMBtu, is 14.7 percent "
                      "above the whole natural gas production tax collected in fiscal 2025 and 50.0 percent above the whole natural gas production tax "
                      "collected in fiscal 2026.", tip)
        self.assertIn("the Comptroller's figure also holds the condensate tax", tip)
        # the rows of the hover are kept
        self.assertIn("$6,729,074,711 for fiscal 2025 against $5,383,668,225 collected (25.0 percent above)", tip)
        self.assertIn("23.0 percent above for fiscal 2025 and 22.1 percent above for fiscal 2026", tip)
        self.assertNotIn("nor gas", tip)
        self.assertNotIn("about 3 percent", tip)    # the list's figure for crude from oil wells was not reproduced: it is not drawn

    def test_tax07_marketing_costs(self):
        p = self.o["page"]["marketing"]
        self.assertEqual(p["shut"], TAX07)
        page = src("site", "app", "severance", "page.tsx")
        self.assertIn("New Mexico&apos;s royalties and trucking).<MarketingCosts />", page)

    def test_tax08_the_volume_tip(self):
        for case in ("tx_oil", "la_gas", "nm_oil"):
            self.assertIn(TAX08, self.o["calc"][case]["tips"]["sev-volume-share"], case)

    def test_tax17_the_rules_this_page_holds(self):
        self.assertEqual(self.o["page"]["title"], "The rules this page holds, with their sources")
        self.assertEqual(self.o["page"]["notHere"]["shut"], TAX17)
        page = src("site", "app", "severance", "page.tsx")
        self.assertIn("<Section title={RULES_TITLE}>\n        <NotHere />", page.replace("\r\n", "\n"))
        self.assertNotIn('<Section title="Every rule, with its source">', page)

    def test_tax18_the_tip_on_who_pays(self):
        for case in ("tx_oil", "la_gas", "nm_oil"):
            tip = self.o["calc"][case]["tips"]["sev-volume-share"]
            self.assertIn(TAX18, tip, case)
            self.assertNotIn("Who bears the tax, the operator or each owner, is not a rule this page has read.", tip)

    def test_tax19_new_mexico_condensate(self):
        cols = self.o["help"]["columns"]
        self.assertIn(TAX19, cols["condensate_bbl"])
        self.assertIn(TAX19, cols["oil_bbl"])
        self.assertIn(TAX19, self.o["lease"]["empty"]["shut"])                 # the column help is open until a file is loaded
        self.assertIn(TAX19, self.o["calc"]["nm_oil"]["shut"])                 # beside New Mexico on the calculator
        self.assertIn(TAX19, self.o["calc"]["nm_gas"]["shut"])
        self.assertNotIn(TAX19, self.o["calc"]["tx_oil"]["words"])
        self.assertIn("New Mexico condensate is not in the rules file; not computed. " + TAX19[:-1], self.o["lease"]["nm"]["words"])

    def test_tax20_louisianas_mcf(self):
        self.assertIn(TAX20, self.o["calc"]["la_gas"]["shut"])
        self.assertIn("La. R.S. 47:633", self.o["calc"]["la_gas"]["shut"])
        for other in ("la_oil", "tx_gas", "nm_gas"):
            self.assertNotIn("15.025", self.o["calc"][other]["shut"], other)
        self.assertIn(TAX20, self.o["help"]["columns"]["gas_mcf"])


class TheNote(unittest.TestCase):
    def test_the_note_says_what_was_read_and_what_was_not(self):
        note = src("docs", "methods", "severance.md")
        self.assertIn("### The sentences of 29 December 2026", note)
        for s in ("county-average/01-2026.php", "county-average/07-2025.php", "14.7", "not reproduced", "The rules this page holds, with their sources"):
            self.assertIn(s, note)
        self.assertNotIn(chr(0x2014), note)
        self.assertNotIn(chr(0x2013), note)


if __name__ == "__main__":
    unittest.main()
