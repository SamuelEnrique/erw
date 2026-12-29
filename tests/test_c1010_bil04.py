"""Chain 1010, item BIL-04 (session 49101): San Diego's default bill carries its baseline credit and today's hours.

Energy Research Warehouse (ERW). /learn/bill's SDG&E bill opened with a baseline allowance of 0 kWh, so no baseline
credit ("that much too high", the page said), and with super off-peak hours of midnight to 6 a.m. on weekdays only,
the hours of the tariff sheet dated 2018: USD 332.91 for 600 kWh.

Now the allowance is SDG&E's by climate zone (Schedule DR, Special Condition 3: coastal by default, 9.2 kWh a day in
winter), and the super off-peak hours are those in force since 1 April 2026 (weekdays also 10 a.m. to 2 p.m.: 78 of
the week's 168 hours, 0.4643). The default bill is USD 287.84. The reader's own allowance, typed, still wins.

The publisher's figures were read on 29 December 2026 on sdge.com (docs/methods/bill.md).

    python -m unittest tests.test_c1010_bil04 -v
"""

import json
import os
import shutil
import subprocess
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


RULES = json.loads(src("site", "data", "bill_rules.json"))
S = RULES["bills"]["SDGE"]


def by_hand(kwh=600, zone=None, season=None, own=None):
    """The SDG&E bill from the rules file alone: period energy, the credit on 130 percent of the allowance, the daily charge."""
    d = S["defaults"]
    season = season or d["season"]
    p, sp = d["peak_share"], d["super_share"]
    r = next(c for c in S["components"] if c["basis"] == "per_kWh_period")["rate"][season]
    allowance = own if own is not None else S["baseline_quantities"]["basic"][zone or d["region"]][0 if season == "summer" else 1] * d["days"]
    return (kwh * (p * r["on"] + sp * r["super"] + (1 - p - sp) * r["off"]) + min(kwh, allowance * S["baseline_credit"]["share"]) * S["baseline_credit"]["rate"]
            + d["days"] * S["base_services"]["rate"])


class TheRules(unittest.TestCase):
    def test_the_allowance_by_zone_is_the_tariffs(self):
        q = S.get("baseline_quantities", {})
        self.assertEqual(q.get("basic"), {"coastal": [9.0, 9.2], "inland": [10.4, 9.6], "mountain": [13.6, 12.9], "desert": [15.9, 10.9]})
        for n in ("9.0 10.4 13.6 15.9", "9.2 9.6 12.9 10.9"):
            self.assertIn(n, q["quote"])                                         # the sheet's two rows, as it prints them
        s = RULES["sources"][q["cite"]]
        self.assertTrue(s["url"].startswith("https://www.sdge.com/"), s["url"])
        self.assertEqual(S["defaults"]["region"], "coastal")
        self.assertNotIn("baseline_kwh", S["defaults"])                         # no typed 0 any more: the zone's allowance

    def test_the_hours_in_force_since_april_2026(self):
        self.assertEqual(S["defaults"]["super_share"], round(78 / 168, 4))      # weekdays 6 + 4 hours, weekends 14: 78 of 168
        self.assertEqual(S["defaults"]["super_share"], 0.4643)
        p = S["periods"]
        self.assertEqual(p["since"], "2026-04-01")
        self.assertIn("10 a.m. to 2 p.m.", p["now"])
        for k in ("now_cite", "since_cite"):
            self.assertTrue(RULES["sources"][p[k]]["url"].startswith("https://"), k)
        self.assertIn("Super Off-Peak Midnight", p["super"])                    # the sheet's own words are kept

    def test_the_default_bill_is_287_84(self):
        self.assertEqual(f"{by_hand():.2f}", "287.84")
        self.assertEqual(f"{by_hand(own=0):.2f}", "326.23")                     # what the hours alone do: the credit is the rest
        self.assertLess(by_hand(zone="inland"), by_hand())                      # 9.6 kWh a day in winter earns more credit


@unittest.skipUnless(NODE, "node is not installed")
@unittest.skipUnless(os.path.isdir(os.path.join(SITE, "node_modules")), "site/node_modules is not on this copy")
class ThePage(unittest.TestCase):
    def test_the_sites_code_gives_the_same(self):
        js = ("import fs from 'node:fs'; const b = await import('./lib/bill.ts'); const r = JSON.parse(fs.readFileSync('data/bill_rules.json', 'utf-8'));"
              "const d = b.defaultsTOU(r, 'SDGE'); const t = (x) => b.billTOU(r, 'SDGE', x); const line = (x) => t(x).lines.find((l) => l.name === 'Baseline credit').detail;"
              "console.log(JSON.stringify({ total: t(d).total, detail: line(d), inland: t({ ...d, region: 'inland' }).total, own: line({ ...d, baselineKwh: 333 }),"
              " summer: line({ ...d, season: 'summer' }) }));")
        r = subprocess.run([NODE, "--no-warnings", "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", js], cwd=SITE, capture_output=True,
                           text=True, encoding="utf-8", timeout=120)
        self.assertEqual(r.returncode, 0, r.stderr[-1200:])
        o = json.loads(r.stdout)
        self.assertAlmostEqual(o["total"], by_hand(), places=9)
        self.assertEqual(f"{o['total']:.2f}", "287.84")
        self.assertAlmostEqual(o["inland"], by_hand(zone="inland"), places=9)
        self.assertIn("358.8 kWh (up to 130 percent of the coastal zone's 276 kWh allowance, 9.2 kWh a day for 30 days)", o["detail"])
        self.assertIn("432.9 kWh (up to 130 percent of your 333 kWh allowance)", o["own"])     # the reader's own allowance still wins
        self.assertIn("270 kWh allowance, 9 kWh a day for 30 days", o["summer"])

    def test_the_calculator_offers_the_zones(self):
        r = subprocess.run([NODE, "--import", "./scripts/tsx-register.mjs", "scripts/test-bill-render.mjs"], cwd=SITE, capture_output=True, text=True,
                           encoding="utf-8", timeout=600)
        self.assertEqual(r.returncode, 0, r.stdout[-2500:] + r.stderr[-800:])
        for words in ("SDG&E as it opens: the coastal zone's allowance", "SDG&E: the four climate zones are offered", "SDG&E as it opens: 287.84"):
            self.assertIn(words, r.stdout, words)


class TheWords(unittest.TestCase):
    def test_the_page_says_what_it_does(self):
        dec = src("site", "app", "learn", "bill", "Decisions.tsx")
        self.assertIn("78 of the week's 168 hours", dec)
        self.assertIn("SDG&E's by climate zone", dec)
        self.assertNotIn("SDG&E 0 kWh, so no credit", dec)
        self.assertNotIn("no baseline credit until you enter your allowance", src("site", "app", "learn", "bill", "page.tsx"))
        note = src("docs", "methods", "bill.md")
        for words in ("Schedule DR, Special Condition 3", "1 April 2026", "287.84"):
            self.assertIn(words, note, words)

    def test_the_replication_follows(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "replication", "bill", "replicate.py"), "--headline"], cwd=ROOT, capture_output=True, text=True,
                           encoding="utf-8", timeout=120)
        self.assertEqual(r.returncode, 0, r.stdout[-800:] + r.stderr[-800:])
        self.assertIn("287.84", r.stdout)
        self.assertNotIn("332.91", r.stdout)

    def test_no_em_dash(self):
        for p in (("site", "data", "bill_rules.json"), ("site", "app", "learn", "bill", "BillCalc.tsx"), ("site", "lib", "bill.ts")):
            self.assertNotIn(chr(0x2014), src(*p), p[-1])


if __name__ == "__main__":
    unittest.main()
