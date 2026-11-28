"""Changed since its audit, /companies, finding 1, the figure for the owner's ruling (session 11412,
docs/reviews/changed-since-audit-2026-11-28.md; the companies audit is docs/reviews/companies-model-audit-2026-11-26.md).

The company files rebuilt on 26 November (commit 8bfc0cc50, the audit's own data request) read EIA-860M's operating
inventory of October 2026 and its planned inventory of September 2026. A generator on September's planned list that
began operating by October is then a company's operating MW and its planned MW at once, and twice in its footprint,
the default order. Before the rebuild both were of September and no generator was in both.

Measured on the rebuilt files: 61 generators at 51 companies, 5,906.7 MW (Entergy Texas 1,306 MW of three units,
Orsted's Revolution Wind 715 MW); for 29 companies every planned MW is a generator already operating. The first 10 by
footprint do not move; 7 of the first 50 change places, none leaves.

For Samuel's ruling, default "left as it is": the other choice is the desk's rebuild with one month for both sheets
(October's planned inventory loaded), which takes the 5,906.7 MW out of planned MW. This test passes on main: it shows
the overlap; it fails once the two sheets are of one month or the overlap is gone."""
import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
D = os.path.join(ROOT, "site", "data", "companies")


def load(*p):
    with open(os.path.join(D, *p), encoding="utf-8") as f:
        return json.load(f)


def month(src):
    m = re.search(r"as of ([A-Z][a-z]+ \d{4})", src or "")
    return m.group(1) if m else ""


class OperatingAndPlannedOfTwoMonths(unittest.TestCase):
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

    def test_the_two_sheets_are_of_different_months(self):
        s = self.ix["sources"]
        self.assertEqual(month(s["eia860m_operating_generators"]), "October 2026")
        self.assertEqual(month(s["eia860m_planned_generators"]), "September 2026")

    def test_generators_counted_operating_and_planned(self):
        self.assertEqual(len(self.over), 51)
        self.assertEqual(sum(v[0] for v in self.over.values()), 61)
        self.assertAlmostEqual(sum(v[1] for v in self.over.values()), 5906.7, delta=0.1)
        self.assertAlmostEqual(self.over["eia-55937"][1], 1306.0, delta=0.05)   # Entergy Texas, three units
        self.assertAlmostEqual(self.over["eia-66027"][1], 715.0, delta=0.05)    # Orsted, Revolution Wind
        self.assertEqual(sum(1 for v in self.over.values() if abs(v[1] - v[2]) < 0.05), 29)

    def test_the_default_order(self):
        cols = self.ix["columns"]
        rows = [dict(zip(cols, r)) for r in self.ix["rows"]]

        def order(fp):
            return [r["id"] for r in sorted(rows, key=lambda r: (-fp(r), -r["n_links"], r["id"]))]
        base = order(lambda r: r["footprint_mw"])
        alt = order(lambda r: r["footprint_mw"] - self.over.get(r["id"], (0, 0.0))[1])
        self.assertEqual(base[:10], alt[:10])
        self.assertEqual(sum(1 for a, b in zip(base[:50], alt[:50]) if a != b), 7)
        self.assertEqual(set(base[:50]), set(alt[:50]))


if __name__ == "__main__":
    unittest.main()
