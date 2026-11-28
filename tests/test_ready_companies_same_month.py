"""Session 11416 (chain 770, part C): the ready branch wip/ready-companies-same-month, for Samuel's ruling on the
changed-since audit's /companies finding 31 (docs/reviews/changed-since-audit-2026-11-28.md; the test that showed it on
main is wip/audit-changed-31, tests/test_audit_changed_31.py, carried here).

The change: the company database is built from EIA-860M's operating and planned inventories of one month, or not at
all. warehouse/derived/companies.py (inventory_months, called by gather) refuses when the two tables' vintage differ;
warehouse/derived/companies_page.py (source_months, called by build) refuses when their source lines name two months.
docs/methods/companies.md says so.

Measured: the page files on main read October 2026's operating and September 2026's planned inventory; the page
builder now refuses that pair, so the files are rebuilt at landing by the desk (data request 84). On those files 61
generators, 5,906.7 MW at 51 companies, are operating and planned MW at once; taking them out, the first 10 by
footprint stay and 7 of the first 50 change places (none leaves). This machine's tables are both of September 2026
(vintage 2026-09): the guards pass and no generator is in both (28,712 operating, 2,361 planned, 0 in both). What the
desk's rebuild on October's pair gives (both months, the listed count, the first 10) is data request 84's answer.
"""
import json
import os
import re
import sys
import unittest

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
D = os.path.join(ROOT, "site", "data", "companies")
OUT = os.environ.get("ERW_OUTPUT_DIR", os.path.join(ROOT, "warehouse", "output"))
for p in (os.path.join(ROOT, "warehouse", "derived"), os.path.join(ROOT, "warehouse", "connectors")):
    if p not in sys.path:
        sys.path.insert(0, p)
import companies as C  # noqa: E402
import companies_page as CP  # noqa: E402


def load(*p):
    with open(os.path.join(D, *p), encoding="utf-8") as f:
        return json.load(f)


def frame(v):
    return pd.DataFrame({"plant_id": ["1"], "generator_id": ["A"], "vintage": [v]})


class TheGuards(unittest.TestCase):
    def test_the_database_builder_refuses_two_months(self):
        self.assertEqual(C.inventory_months(frame("2026-10"), frame("2026-10")), "2026-10")
        with self.assertRaises(RuntimeError) as e:
            C.inventory_months(frame("2026-10"), frame("2026-09"))
        self.assertIn("operating inventory is of 2026-10 and its planned inventory of 2026-09", str(e.exception))
        self.assertEqual(C.inventory_months(pd.DataFrame({"plant_id": ["1"]}), frame("2026-09")), "")

    def test_the_page_builder_refuses_two_months(self):
        line = "eia:860m EIA-860M ... (Inventory of {k} Generators as of {m}; Inventory of {k} Generators as of {m} - Puerto Rico)"
        same = {"eia860m_operating_generators": line.format(k="Operating", m="October 2026"),
                "eia860m_planned_generators": line.format(k="Planned", m="October 2026")}
        self.assertEqual(CP.source_months(same), {"Operating": "October 2026", "Planned": "October 2026"})
        two = dict(same, eia860m_planned_generators=line.format(k="Planned", m="September 2026"))
        with self.assertRaises(RuntimeError):
            CP.source_months(two)
        self.assertEqual(CP.source_months({}), {})

    def test_the_note_says_it(self):
        with open(os.path.join(ROOT, "docs", "methods", "companies.md"), encoding="utf-8") as f:
            self.assertIn("**One month of EIA-860M (session 11416, the changed-since audit's finding 31).**", f.read())


class ThePageFiles(unittest.TestCase):
    """The audit's measure, carried: while the page files mix two months the builder refuses them and the overlap is the
    audit's; once the desk rebuilds them (one month) no generator is in both."""

    @classmethod
    def setUpClass(cls):
        cls.ix = load("index.json")
        ti = {t: i for i, t in enumerate(cls.ix["tables"])}
        op, pl = ti["eia860m_operating_generators"], ti["eia860m_planned_generators"]
        cls.over = {}
        for i in range(256):
            for cid, c in load("c", f"{i:02x}.json").items():
                o = {l[2] for l in c["links"] if l[1] == op}
                p = {l[2]: float(l[6] or 0) for l in c["links"] if l[1] == pl}
                both = o & set(p)
                if both:
                    cls.over[cid] = (len(both), sum(p[k] for k in both), c["figures"]["planned_mw"])
        m = lambda t: (re.search(r"as of ([A-Z][a-z]+ \d{4})", cls.ix["sources"][t] or "") or [None, ""])[1]  # noqa: E731
        cls.months = (m("eia860m_operating_generators"), m("eia860m_planned_generators"))

    def test_two_months_are_refused_and_counted(self):
        if self.months[0] == self.months[1]:
            self.assertEqual(self.over, {})          # rebuilt from one month: no generator operating and planned at once
            return
        self.assertEqual(self.months, ("October 2026", "September 2026"))
        with self.assertRaises(RuntimeError):
            CP.source_months(self.ix["sources"])
        self.assertEqual(len(self.over), 51)
        self.assertEqual(sum(v[0] for v in self.over.values()), 61)
        self.assertAlmostEqual(sum(v[1] for v in self.over.values()), 5906.7, delta=0.1)
        cols = self.ix["columns"]
        rows = [dict(zip(cols, r)) for r in self.ix["rows"]]

        def order(fp):
            return [r["id"] for r in sorted(rows, key=lambda r: (-fp(r), -r["n_links"], r["id"]))]
        base = order(lambda r: r["footprint_mw"])
        alt = order(lambda r: r["footprint_mw"] - self.over.get(r["id"], (0, 0.0))[1])
        self.assertEqual(base[:10], alt[:10])
        self.assertEqual(sum(1 for a, b in zip(base[:50], alt[:50]) if a != b), 7)


class ThisMachinesTables(unittest.TestCase):
    @unittest.skipUnless(os.path.exists(os.path.join(OUT, "eia860m_planned_generators.csv")), "the EIA-860M tables are not beside this checkout")
    def test_one_month_and_none_in_both(self):
        op = C.read_table(os.path.join(OUT, "eia860m_operating_generators.csv"))
        pl = C.read_table(os.path.join(OUT, "eia860m_planned_generators.csv"))
        month = C.inventory_months(op, pl)       # raises if the desk's copy ever holds two months
        self.assertRegex(month, r"^\d{4}-\d{2}$")
        key = lambda d: set(zip(d["plant_id"].astype(str).str.strip(), d["generator_id"].astype(str).str.strip()))  # noqa: E731
        self.assertEqual(key(op) & key(pl), set())


if __name__ == "__main__":
    unittest.main()
