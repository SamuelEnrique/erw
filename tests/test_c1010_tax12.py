"""Chain 1010, items TAX-12 and TAX-22 (lane "sit", session 49101): New Mexico's district rates are those of the
state's table for 1 September 2026 to 31 August 2027.

Energy Research Warehouse (ERW). The rules file held the Taxation and Revenue Department's table for 1 April to
31 August 2026 and said no later table was found. The Department published the next one in October 2026 (the copy
chain 701 kept on 26 November 2026 is the one read here, from disk). Eleven of the 35 district rates differ: the
lowest is 0.6855 percent (it was 0.7105), the highest 1.7247 (it was 1.7249), and 34 of the 35 are different rates
(32 before). The severance, school and conservation rates are the same as before for oil and for gas.

The list's test: suffix 3920 is 0.014652.

TAX-22, the equipment tax: the file said the table's AD VAL column, twice the production rate, "is the equipment tax".
It is the full ad valorem rate; the production tax takes half of it of the taxable value (the column AD /2), and the
equipment tax takes it of the equipment's assessed value. The list's figure for the equipment tax beside the
production tax is not printed: it was not reproduced from a document that could be read.

    python -m unittest tests.test_c1010_tax12 -v
"""

import unittest

from tests.c1010_sev import NEEDS_NODE, draw, rules, src

URL = "https://www.tax.newmexico.gov/businesses/wp-content/uploads/sites/4/2026/10/2026-2027-OG-Ad-ValoremTRT-Effective-09-01-2026-08-31-2027.xlsx"
RIO = "RIO ARRIBA, district 53, suffix 3920"


def districts(product):
    base = rules()["states"]["NM"]["products"][product]["base"]
    return next(b for b in base if b["rate"] == "district")["districts"]


class TheTable(unittest.TestCase):
    def setUp(self):
        self.oil, self.gas = districts("oil"), districts("gas")

    def test_the_35_rates(self):
        for d in (self.oil, self.gas):
            rates = [x["rate"] for x in d["list"]]
            self.assertEqual((len(rates), len(set(rates))), (35, 34))
            self.assertEqual((min(rates), max(rates)), (0.006855, 0.017247))
            self.assertEqual(next(x["rate"] for x in d["list"] if x["label"] == RIO), 0.014652)
        self.assertEqual(self.oil["list"], self.gas["list"])

    def test_the_eleven_that_moved(self):
        got = {x["label"]: x["rate"] for x in self.oil["list"]}
        for label, rate in {"COLFAX, district 03, suffix 0710": 0.011983, "COLFAX, district 11, suffix 720": 0.011953,
                            "EDDY, district 10, suffix 1520": 0.007441, "LEA, district 08, suffix 2520": 0.012429,
                            "LEA EUNICE, district 08, suffix 2521": 0.016254, "LEA, district 16, suffix 2530": 0.01447,
                            "LEA HOBBS, district 16, suffix 2531": 0.017247, RIO: 0.014652,
                            "ROOSEVELT, district 02, suffix 4110": 0.006855, "SANDOVAL, district 20, suffix 4310": 0.013281,
                            "SAN JUAN, district 22, suffix 4540": 0.012574}.items():
            self.assertEqual(got[label], rate, label)
        self.assertEqual(got["CHAVES, district 01, suffix 0510"], 0.010423)          # one of the 24 that did not move

    def test_the_dates_and_the_source(self):
        d = rules()
        s = d["sources"]["nm_trd_rates_2026"]
        self.assertEqual(s["url"], URL)
        self.assertIn("09/01/2026 through 08/31/2027", s["title"])
        nm = d["states"]["NM"]
        self.assertIn("2026-09-01 through 2027-08-31", nm["rates_as_of"])
        self.assertNotIn("no table from September 2026 was found", nm["rates_as_of"])
        self.assertIn("September 1, 2026 through August 31, 2027", nm["basis_note"])
        for p in ("oil", "gas"):
            for b in nm["products"][p]["base"]:
                self.assertEqual(b["effective"], "2026-09-01 to 2027-08-31 (TRD table)", b["id"])

    def test_the_equipment_tax_is_not_called_the_ad_val_column(self):
        for d in (self.oil, self.gas):
            self.assertNotIn("twice it, is the equipment tax", d["note"])
            self.assertIn("the full ad valorem rate", d["note"])
        note = src("docs", "methods", "severance.md")
        self.assertNotIn('Its "AD VAL", twice that, is the equipment tax.', note)
        self.assertIn("a percentage of its value as established under the Ad Valorem Production Tax multiplied by the uniform assessment ratio", note)

    def test_the_words(self):
        self.assertIn("for September 2026 to August 2027", src("site", "app", "severance", "page.tsx"))
        self.assertNotIn("for April to August 2026", src("site", "app", "severance", "page.tsx"))
        self.assertIn("from 0.6855 to 1.7247 percent", src("site", "app", "severance", "Decisions.tsx"))
        self.assertIn("for September 2026 to August 2027", src("site", "app", "severance", "lease", "view.tsx"))
        note = src("docs", "methods", "severance.md")
        self.assertIn("0.6855 to 1.7247 percent (35 county, district and suffix rows)", note)
        self.assertIn("09/01/2026 through 08/31/2027", note)
        self.assertNotIn(chr(0x2014), note)


@NEEDS_NODE
class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.o = draw({
            "compute": {"rio": dict(state="NM", product="oil", volume=1000, price=80, adval=1.4652)},
            "calc": {"rio": dict(state="NM", product="oil", volume=1000, price=80, district=RIO),
                     "none": dict(state="NM", product="oil", volume=1000, price=80)},
        })

    def test_no_error(self):
        self.assertEqual(self.o["errors"], {})

    def test_suffix_3920_owes_at_its_rate(self):
        line = next(b for b in self.o["compute"]["rio"]["base"] if b["id"] == "nm_adval")
        self.assertAlmostEqual(line["tax"], 1172.16, places=6)                     # 1.4652 percent of 80,000
        w = self.o["calc"]["rio"]["words"]
        self.assertIn("$1,172.16", w)
        self.assertIn("1.4652%", w)

    def test_with_no_district_the_range_is_the_new_tables(self):
        w = self.o["calc"]["none"]["words"]
        self.assertIn("0.6855% to 1.7247% by district", w)
        self.assertNotIn("0.7105% to", w)          # the range of the table before (0.7105 is still one district's own rate)


if __name__ == "__main__":
    unittest.main()
