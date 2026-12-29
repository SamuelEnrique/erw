"""Chain 1010, item TAX-10 (lane "sit", session 49101): a Louisiana month is taxed at the rate of its own period.

Energy Research Warehouse (ERW). The lease tool taxed every month of a file at the rates the rules file held for July
2026 to June 2027. Louisiana resets its gas rate each July 1, and the horizontal well shares with it; the inactive and
orphan rates changed again on 1 October 2024, inside a fiscal year. The rules file now holds each by period from July
2022, and the lease tool picks the row that covers the month. A Louisiana gas month no row covers shows no dollars.

The figures are the Department of Revenue's own: its page "What is the severance tax rate for natural gas?" (kept on
26 November 2026 by chain 701, read again from disk) gives all five fiscal years, and the instructions of its two
returns of 7/26 (R-9036i for gas, R-9015i for oil, read on 29 December 2026) give the same gas rates and the oil rates.

The list's test: 10,000 Mcf owe 1,770.00 in March 2023, 2,510.00 in January 2024, 980.00 in January 2025, 1,052.00 in
January 2026 and 1,514.00 in August 2026.

    python -m unittest tests.test_c1010_tax10 -v
"""

import unittest

from tests.c1010_sev import NEEDS_NODE, draw, lease_file, rules, src

GAS = [("2022-07", "2023-06", 0.177), ("2023-07", "2024-06", 0.251), ("2024-07", "2025-06", 0.098), ("2025-07", "2026-06", 0.1052),
       ("2026-07", "2027-06", 0.1514)]
MONTHS = {"2023-03": 1770.00, "2024-01": 2510.00, "2025-01": 980.00, "2026-01": 1052.00, "2026-08": 1514.00}
FAQ = "https://revenue.louisiana.gov/tax-education-and-faqs/faqs/severance-taxes/what-is-the-severance-tax-rate-for-natural-gas/"


def periods(item, key):
    return [(p["from"], p["to"], p[key]) for p in item.get("periods", [])]


class TheRules(unittest.TestCase):
    def setUp(self):
        self.d = rules()
        la = self.d["states"]["LA"]["products"]
        self.gas, self.oil = la["gas"], la["oil"]
        self.opt = {o["id"]: o for p in la.values() for o in p["options"]}

    def test_the_gas_rate_by_fiscal_year(self):
        b = self.gas["base"][0]
        self.assertEqual(periods(b, "rate"), GAS)
        self.assertEqual(b["rate"], 0.1514)                       # the calculator's rate is the latest period's
        self.assertEqual(self.d["sources"][b["periods_cite"]]["url"], FAQ)

    def test_the_inactive_and_orphan_gas_rates_change_inside_fiscal_2025(self):
        self.assertEqual(periods(self.opt["la_gas_inactive"], "rate"),
                         [("2022-07", "2023-06", 0.0885), ("2023-07", "2024-06", 0.1255), ("2024-07", "2024-09", 0.049), ("2024-10", "2025-06", 0.0245),
                          ("2025-07", "2026-06", 0.0263), ("2026-07", "2027-06", 0.03785)])
        self.assertEqual(periods(self.opt["la_gas_orphan"], "rate"),
                         [("2022-07", "2023-06", 0.04425), ("2023-07", "2024-06", 0.06275), ("2024-07", "2024-09", 0.0245), ("2024-10", "2025-06", 0.01225),
                          ("2025-07", "2026-06", 0.01315), ("2026-07", "2027-06", 0.018925)])

    def test_the_horizontal_shares_by_fiscal_year(self):
        # gas: the Department's horizontal rate is 3.54 and 5.02 cents in the first two years, a fifth of the full rate, then nothing
        self.assertEqual(periods(self.opt["la_gas_horizontal"], "pct"),
                         [("2022-07", "2023-06", 80), ("2023-07", "2024-06", 80), ("2024-07", "2025-06", 100), ("2025-07", "2026-06", 100), ("2026-07", "2027-06", 100)])
        # oil: 5.0 percent of value in the first two years (60 percent of 12.5 exempt), then 2.5 (80 percent exempt)
        self.assertEqual(periods(self.opt["la_oil_horizontal"], "pct"),
                         [("2022-07", "2023-06", 60), ("2023-07", "2024-06", 60), ("2024-07", "2025-06", 80), ("2025-07", "2026-06", 80), ("2026-07", "2027-06", 80)])

    def test_the_latest_row_is_the_rule_the_calculator_shows(self):
        for oid, key in (("la_gas_inactive", "rate"), ("la_gas_orphan", "rate"), ("la_gas_horizontal", "pct"), ("la_oil_horizontal", "pct"),
                         ("la_oil_inactive", "rate"), ("la_oil_orphan", "rate")):
            o = self.opt[oid]
            self.assertEqual(o["periods"][-1][key], o[key], oid)

    def test_the_words(self):
        view = src("site", "app", "severance", "lease", "view.tsx")
        self.assertIn("A Louisiana month is taxed at the rates of its own period", view)
        self.assertNotIn("Louisiana&apos;s gas rate and horizontal well shares for July 2026 to", view)
        note = src("docs", "methods", "severance.md")
        self.assertIn("**Which month's rates.**", note)
        self.assertIn("17.7", note)
        self.assertIn("October 2024", note)
        for p in (("site", "app", "severance", "lease", "view.tsx"), ("docs", "methods", "severance.md"), ("site", "lib", "severance.ts"),
                  ("site", "lib", "lease.ts"), ("site", "data", "severance_rules.json")):
            self.assertNotIn(chr(0x2014), src(*p), p[-1])


@NEEDS_NODE
class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        gas = dict(state="LA", well_id="GAS", gas_mcf=10000, gas_price=3, well_type="gas", inactive_months=30)
        hz = dict(state="LA", well_id="HZ", oil_bbl=1000, oil_price=80, gas_mcf=10000, gas_price=3, horizontal="yes", well_type="oil")
        cls.o = draw({
            "compute": dict(
                {m: dict(state="LA", product="gas", volume=10000, price=3, month=m) for m in MONTHS},
                calc=dict(state="LA", product="gas", volume=10000, price=3),
                inactive_sep=dict(state="LA", product="gas", volume=10000, price=3, month="2024-09", option=dict(id="la_gas_inactive")),
                inactive_oct=dict(state="LA", product="gas", volume=10000, price=3, month="2024-10", option=dict(id="la_gas_inactive")),
                orphan_oct=dict(state="LA", product="gas", volume=10000, price=3, month="2024-10", option=dict(id="la_gas_orphan")),
                hz_gas_2023=dict(state="LA", product="gas", volume=10000, price=3, month="2023-03", option=dict(id="la_gas_horizontal")),
                hz_oil_2023=dict(state="LA", product="oil", volume=1000, price=80, month="2023-03", option=dict(id="la_oil_horizontal")),
                hz_oil_2025=dict(state="LA", product="oil", volume=1000, price=80, month="2025-03", option=dict(id="la_oil_horizontal")),
                oil_inactive_sep=dict(state="LA", product="oil", volume=1000, price=80, month="2024-09", option=dict(id="la_oil_inactive")),
                oil_inactive_oct=dict(state="LA", product="oil", volume=1000, price=80, month="2024-10", option=dict(id="la_oil_inactive")),
                before=dict(state="LA", product="gas", volume=10000, price=3, month="2022-06"),
            ),
            "analyze": {
                "gas": lease_file([dict(gas, month=m) for m in list(MONTHS) + ["2022-06", "2027-07"]]),
                "hz": lease_file([dict(hz, month="2023-03", completion_date="2022-09-01"), dict(hz, month="2024-08", completion_date="2022-09-01")]),
            },
            "lease": {"gas": lease_file([dict(gas, month=m) for m in ["2024-01", "2022-06"]])},
        })

    def test_the_lists_five_months(self):
        for m, owed in MONTHS.items():
            self.assertAlmostEqual(self.o["compute"][m]["baseTotal"], owed, places=6, msg=m)
        by = {l["month"]: l for l in self.o["analyze"]["gas"]["lines"]}
        for m, owed in MONTHS.items():
            self.assertAlmostEqual(by[m]["base"], owed, places=6, msg=m)

    def test_the_calculator_keeps_the_rate_in_force(self):
        self.assertAlmostEqual(self.o["compute"]["calc"]["baseTotal"], 1514.00, places=6)

    def test_the_inactive_and_orphan_rates_change_in_october_2024(self):
        c = self.o["compute"]
        self.assertAlmostEqual(c["inactive_sep"]["withTotal"], 490.00, places=6)
        self.assertAlmostEqual(c["inactive_oct"]["withTotal"], 245.00, places=6)
        self.assertAlmostEqual(c["orphan_oct"]["withTotal"], 122.50, places=6)
        self.assertAlmostEqual(c["oil_inactive_sep"]["withTotal"], 5000.00, places=6)     # 6.25 percent of 80,000
        self.assertAlmostEqual(c["oil_inactive_oct"]["withTotal"], 2500.00, places=6)     # 3.125 percent

    def test_the_horizontal_shares_follow_the_month(self):
        c = self.o["compute"]
        self.assertAlmostEqual(c["hz_gas_2023"]["withTotal"], 354.00, places=6)           # 3.54 cents an Mcf
        self.assertAlmostEqual(c["hz_oil_2023"]["withTotal"], 4000.00, places=6)          # 5.0 percent of 80,000
        self.assertAlmostEqual(c["hz_oil_2025"]["withTotal"], 2000.00, places=6)          # 2.5 percent
        lines = {(l["month"], l["product"]): l for l in self.o["analyze"]["hz"]["lines"]}
        flag = lambda k, i: next(f for f in lines[k]["flags"] if f["id"] == i)             # noqa: E731
        self.assertAlmostEqual(flag(("2023-03", "oil"), "la_oil_horizontal")["savings"], 6000.00, places=6)
        self.assertAlmostEqual(flag(("2023-03", "gas"), "la_gas_horizontal")["savings"], 1770.00 - 354.00, places=6)
        self.assertAlmostEqual(flag(("2024-08", "gas"), "la_gas_horizontal")["savings"], 980.00, places=6)

    def test_a_month_no_row_covers_shows_no_dollars(self):
        self.assertIn("compute before", self.o["errors"])
        self.assertIn("not held", self.o["errors"]["compute before"])
        self.assertEqual({k for k in self.o["errors"]}, {"compute before"})
        by = {l["month"]: l for l in self.o["analyze"]["gas"]["lines"]}
        for m in ("2022-06", "2027-07"):
            self.assertIsNone(by[m]["base"], m)
            self.assertIsNone(by[m]["withTicked"], m)
            self.assertEqual(by[m]["flags"], [], m)
        self.assertTrue(any("2022-06" in i["message"] and "July 2022 to June 2027" in i["message"] for i in self.o["analyze"]["gas"]["issues"]))

    def test_the_lease_tool_draws_it(self):
        w = self.o["lease"]["gas"]["words"]
        self.assertIn("$2,510.00", w)
        self.assertIn("no rate for 2022-06 is held", w)


if __name__ == "__main__":
    unittest.main()
