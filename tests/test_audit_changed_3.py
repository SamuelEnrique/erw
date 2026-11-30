"""Session 11412 (chain 770, part E, the changes since the audits, /impact finding 3, words only): the method note and
the replication's case say what the code does for the three new plant types.

docs/methods/forecast.md is internal (never on the page). Before: section 1 listed four technologies; section 2's capital
cost row gave every cost as 2023 dollars from tables 1-13, 1-16, 1-5 and 1-11 (coal's is Table 1-1; biopower's is the
AEO2020 study's 2019 dollars, eia_capex.json); section 3 said JEDI's dollars are "wind 2017, the others 2010" (coal 2011,
biopower 2012, the trough 2009, jedi_costs.json); section 14 named Texas, California, Tennessee and New Mexico as the
states whose gas rules coal does not take, and left out Washington and West Virginia, whose gas rules it does not take
either (property_rules.json). The replication's case biopower_nd_ga was described as "B in Georgia at the reader's 1.2
percent over 30 years": Georgia's valuation is held for biopower, so the page hides the reader's rate there
(forecastui.ts statuteHeld) and the B figures are Georgia's valuation (first operating year USD 2,343,400 = 4,990.97 x
50,000 x 0.95 x 0.40 x 24.712 / 1,000). No figure moves.
"""
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class NoteSaysWhatTheCodeDoes(unittest.TestCase):
    def setUp(self):
        self.note = read("docs", "methods", "forecast.md")

    def test_dollar_years_follow_the_files(self):
        jc = json.loads(read("site", "data", "forecast", "jedi_costs.json"))["technologies"]
        self.assertEqual((jc["coal"]["dollar_year"], jc["biopower"]["dollar_year"], jc["csp_trough"]["dollar_year"]), (2011, 2012, 2009))
        self.assertIn("wind 2017, coal 2011, biopower 2012, the CSP trough 2009, the others 2010", self.note)
        ec = json.loads(read("site", "data", "forecast", "eia_capex.json"))["technologies"]
        self.assertEqual(ec["biopower"]["dollar_year"], 2019)
        self.assertIn("Table 1-1", ec["coal"]["table"])
        self.assertIn("(biopower: the AEO2020 study's 2019 dollars times index(2025) / index(2019))", self.note)
        self.assertIn("1-11 and, for coal, 1-1; for biopower the AEO2020 study's Appendix A, Table 1 13", self.note)

    def test_the_states_left_out_are_all_named(self):
        P = json.loads(read("site", "data", "forecast", "property_rules.json"))["states"]
        gas = {s for s, v in P.items() for r in v["rules"] if "natural_gas" in r["technologies"] and r["kind"] != "note"}
        coal = {s for s, v in P.items() for r in v["rules"] if "coal" in r["technologies"] and r["kind"] != "note"}
        self.assertEqual(sorted(gas - coal), ["nd"])   # since chain 795 (29 November 2026) the other six' words are read to reach coal
        self.assertIn('North Dakota, whose capacity and production taxes are for sources "other than coal or wind"', self.note)
        self.assertIn("technology (land-based wind, utility PV, natural gas combined cycle, geothermal; since session 10822 also coal, biopower and the CSP trough", self.note)

    def test_the_georgia_case_is_described_as_drawn(self):
        P = json.loads(read("site", "data", "forecast", "property_rules.json"))["states"]
        ga = next(r for r in P["ga"]["rules"] if r["id"] == "ga_property")
        self.assertIn("biopower", ga["technologies"])
        self.assertEqual(ga["kind"], "valuation")
        figs = json.loads(read("replication", "impact", "page_figures.json"))
        case = next(c for c in figs["cases"] if c["id"] == "biopower_nd_ga")
        self.assertIn("its 40 percent valuation, so the reader's 1.2 percent over 30 years in the address is not offered and not used", case["what"])
        y1 = next(f for f in figs["figures"] if f["case"] == "biopower_nd_ga" and f["scenario"] == "b" and f["figure"] == "y1:property")
        self.assertAlmostEqual(y1["page"], 4990.97 * 50000 * 0.95 * 0.40 * 24.712 / 1000, places=4)
        self.assertNotIn("Georgia at the reader's 1.2 percent", read("site", "scripts", "impact-figures.mjs"))
        self.assertNotIn("B Georgia at the reader's 1.2 percent", self.note)


if __name__ == "__main__":
    unittest.main()
