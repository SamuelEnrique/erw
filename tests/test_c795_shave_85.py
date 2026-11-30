"""Chain 795 (29 November 2026), entry 27 of the rulings: on /battery/customer peak shaving is counted at 85 percent of the
battery's power when the battery typed holds 4 hours or more at its rated power, and at the whole power below that
(docs/reviews/rulings-decided-2026-11-29.md; NREL/TP-5400-63162, January 2015, page 16).

The page's own arithmetic (site/scripts/alt-battery-customer-figures.mjs) on the published cases, and the two sides of 4
hours on one battery; the hover's words; the note.
"""
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def node(code):
    p = subprocess.run([NODE, "--input-type=module", "-e", code], cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=120)
    if p.returncode != 0:
        raise AssertionError(p.stderr[-2000:])
    return json.loads(p.stdout)


@unittest.skipUnless(NODE, "node is not installed")
class TheShare(unittest.TestCase):
    def test_the_published_cases(self):
        d = node("import fs from 'node:fs'; import * as c from './lib/customerbattery.ts';"
                 "const cases = JSON.parse(fs.readFileSync('../replication/battery_customer/cases.json', 'utf8')).cases; const out = {};"
                 "for (const k of cases) { const r = c.readAll(k.typed); if (r.ok) { const s = c.saving(r.x); out[k.id] = [s.yearSaved, s.shavedKw, s.long]; } }"
                 "console.log(JSON.stringify(out));")
        for cid, year, kw, long in (("seattle-md-city-tou", 11830.26, 85, True), ("seattle-md-downtown-tou", 19538.69, 85, True), ("seattle-lg-city", 57397.42, 425, True),
                                    ("sce-tou-gs-2-b-2013-summer", 38698.50, 85, True),
                                    # a 5 hour peak: the energy sets 80 kW, under the 85 the power allows
                                    ("srp-e32-summer-peak", 13376.42, 80, True), ("srp-e32-winter", 7163.97, 80, True),
                                    # batteries of 2 hours: the whole power
                                    ("austin-sv2", 8931.16, 50, False), ("austin-sv3", 53285.72, 250, False)):
            y, k, lg = d[cid]
            self.assertEqual((round(y, 2), round(k, 6), lg), (year, kw, long), cid)

    def test_the_two_sides_of_four_hours(self):
        base = "{ peakKw: 1000, demandCharge: 10, peakRate: 0.2, offPeakRate: 0.1, batteryKw: 100, peakHours: 2, days: 21, roundTrip: 86 }"
        d = node("import * as c from './lib/customerbattery.ts'; const b = " + base + ";"
                 "console.log(JSON.stringify([399, 400, 800, 200, 50].map((kwh) => { const s = c.saving({ ...b, batteryKwh: kwh }); return [s.shavedKw, s.limit, s.long, c.shaveWords(s)]; })));")
        self.assertEqual([x[:3] for x in d], [[100, "power", False], [85, "power", True], [85, "power", True], [100, "power", False], [25, "energy", False]])
        self.assertIn("prints no figure for one of 2 hours", d[3][3])
        self.assertIn("finds less for a battery that holds less than 4 hours", d[3][3])
        self.assertIn("about 60 percent", d[4][3])
        self.assertIn("NREL/TP-5400-63162, January 2015, page 16", d[1][3])


class TheWords(unittest.TestCase):
    def test_the_page_the_note_and_the_decision(self):
        self.assertEqual(src("site", "app", "battery", "customer", "Calc.tsx").count("title={shaveWords(s)}"), 2)
        n = src("docs", "methods", "battery_customer.md")
        self.assertIn("counted at 0.85 K when E is at least 4 K", n)
        self.assertIn("USD 11,830.26 a year (12,795.06 at the whole power)", n)
        s = src("site", "app", "battery", "customer", "Decisions.tsx")
        self.assertIn('def: "85 percent of the battery\'s power at 4 hours or more; the whole of it below 4 hours, an upper bound."', s)


if __name__ == "__main__":
    unittest.main()
