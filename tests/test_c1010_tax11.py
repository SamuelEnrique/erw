"""Chain 1010, item TAX-11 (lane "sit", session 49101): the Texas certified prices run to November 2026, and a check
fails when the list is over two months old.

Energy Research Warehouse (ERW). A Texas low-producing credit follows the Comptroller's certified average price of the
report period. The rules file's two lists ended at August 2026, read on 30 September. The Comptroller's two pages,
read on 29 December 2026, publish three more months:

    gas   September 1.23, October 1.24, November 1.36 per Mcf: each "Eligible for 100 Percent Credit"
    oil   September 48.59, October 50.29, November 53.83 per barrel: each "Not Eligible for Credit"

The December 2026 rows stand only inside an HTML comment on the pages: they are not published and are not added.

The check on the list's age is TheListIsNotOld below: it reads today's date, and fails once the latest report period
held is more than two calendar months before the month of the day (in February 2027 if November 2026 is still the
latest). The mend is to read the Comptroller's two pages and add the months they publish.

    python -m unittest tests.test_c1010_tax11 -v
"""

import datetime
import unittest

from tests.c1010_sev import NEEDS_NODE, draw, rules, src

NEW = {
    "tx_lp_gas": [("2026-11", 1.36, "Eligible for 100 Percent Credit"), ("2026-10", 1.24, "Eligible for 100 Percent Credit"),
                  ("2026-09", 1.23, "Eligible for 100 Percent Credit")],
    "tx_lp_oil": [("2026-11", 53.83, "Not Eligible for Credit"), ("2026-10", 50.29, "Not Eligible for Credit"),
                  ("2026-09", 48.59, "Not Eligible for Credit")],
}


def certified():
    tx = rules()["states"]["TX"]["products"]
    return {o["id"]: o["certified"] for p in tx.values() for o in p["options"] if o.get("certified")}


def months_old(latest, today):
    """Whole calendar months from a report period (YYYY-MM) to the month of a day."""
    return (today.year - int(latest[:4])) * 12 + today.month - int(latest[5:7])


class TheLists(unittest.TestCase):
    def setUp(self):
        self.c = certified()

    def test_the_three_months_are_there(self):
        self.assertEqual(set(self.c), set(NEW))
        for oid, rows in NEW.items():
            got = [(p["period"], p["price"], p["eligibility"]) for p in self.c[oid]["prices"][:3]]
            self.assertEqual(got, rows, oid)
            self.assertEqual(self.c[oid]["as_of"], "2026-11", oid)

    def test_no_december_row_and_no_gap(self):
        for oid, c in self.c.items():
            periods = [p["period"] for p in c["prices"]]
            self.assertNotIn("2026-12", periods, oid)
            self.assertEqual(periods, sorted(periods, reverse=True), oid)
            self.assertEqual(len(periods), len(set(periods)), oid)
            first, last = periods[-1], periods[0]
            span = (int(last[:4]) - int(first[:4])) * 12 + int(last[5:7]) - int(first[5:7]) + 1
            self.assertEqual(len(periods), span, f"{oid}: a month is missing between {first} and {last}")
            self.assertIn("29 December 2026", c["note"], oid)

    def test_the_choices_fold_names_the_latest_month(self):
        d = src("site", "app", "severance", "Decisions.tsx")
        self.assertIn("November 2026: gas USD 1.36 per Mcf (100 percent credit), oil USD 53.83 per barrel (no credit)", d)
        self.assertNotIn("August 2026: gas USD 1.36", d)
        self.assertIn("read 29 December 2026", d)

    def test_the_method_says_it(self):
        note = src("docs", "methods", "severance.md")
        self.assertIn("January 2025 to November 2026", note)
        self.assertIn("The latest, November 2026, is gas $1.36 per Mcf (100 percent credit) and oil $53.83 per barrel (no credit)", note)
        self.assertNotIn(chr(0x2014), note)


class TheListIsNotOld(unittest.TestCase):
    """The check the item asks for. It reads the clock: it is meant to fail when nobody has added the new months."""

    def test_the_rule(self):
        self.assertEqual(months_old("2026-11", datetime.date(2026, 12, 29)), 1)
        self.assertEqual(months_old("2026-11", datetime.date(2027, 1, 31)), 2)
        self.assertEqual(months_old("2026-11", datetime.date(2027, 2, 1)), 3)
        self.assertEqual(months_old("2026-08", datetime.date(2026, 12, 29)), 4)

    def test_each_list_is_at_most_two_months_old_today(self):
        today = datetime.datetime.now(datetime.timezone.utc).date()
        for oid, c in certified().items():
            latest = c["prices"][0]["period"]
            self.assertEqual(c["as_of"], latest, oid)
            self.assertLessEqual(
                months_old(latest, today), 2,
                f"{oid}: the certified price list ends at {latest} and today is {today}. Read the Comptroller's low-producing "
                "oil leases and gas wells pages and add the report periods they publish to site/data/severance_rules.json "
                "(skip a row that stands only inside an HTML comment), then the prices named in site/app/severance/Decisions.tsx")


@NEEDS_NODE
class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.o = draw({
            "compute": {
                "gas_sep": dict(state="TX", product="gas", volume=10000, price=3, option=dict(id="tx_lp_gas", period="2026-09")),
                "gas_nov": dict(state="TX", product="gas", volume=10000, price=3, option=dict(id="tx_lp_gas", period="2026-11")),
                "oil_nov": dict(state="TX", product="oil", volume=1000, price=70, credit=dict(id="tx_lp_oil", period="2026-11")),
            },
            "calc": {"gas": dict(state="TX", product="gas", volume=10000, price=3, option="tx_lp_gas")},
        })

    def test_no_error(self):
        self.assertEqual(self.o["errors"], {})

    def test_the_credit_of_the_new_months(self):
        c = self.o["compute"]
        self.assertEqual(c["gas_sep"]["baseTotal"], 2250)
        self.assertEqual(c["gas_sep"]["withTotal"], 0)
        self.assertIn("certified price $1.23 for 2026-09", c["gas_sep"]["applied"][0]["effect"])
        self.assertEqual(c["gas_nov"]["withTotal"], 0)
        self.assertEqual(c["oil_nov"]["withTotal"], 3220)                          # 4.6 percent of 70,000: no credit at 53.83
        self.assertIn("certified price $53.83 for 2026-11", c["oil_nov"]["applied"][0]["effect"])

    def test_the_calculator_opens_the_credit_on_november(self):
        w = self.o["calc"]["gas"]["words"]
        self.assertIn("Report period 2026-11: certified $1.36 (Eligible for 100 Percent Credit)", w)
        self.assertIn("Report period 2026-09: certified $1.23", w)
        self.assertIn("a 100 percent credit (certified price $1.36 for 2026-11, 2005 dollars)", w)
        self.assertNotIn("2026-12", w)


if __name__ == "__main__":
    unittest.main()
