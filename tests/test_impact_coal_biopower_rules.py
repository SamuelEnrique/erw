"""Coal's and biopower's state rules on /impact (decided by chain 795 on 29 November 2026; the changed-since audit of 28
November, /impact finding 1, docs/reviews/changed-since-audit-2026-11-28.md; first built in session 11416).

Energy Research Warehouse (ERW). The seven state rules first read for a gas plant whose words reach every generating plant
(California's ca_prop13, Washington's wa_gas_property, West Virginia's wv_property and wv_bo_other, Tennessee's tn_utility,
New Mexico's nm_thermal, Texas's tx_property) are given to coal and biopower, not to the CSP trough, whose place in those
words is an inference; and the machinery sales tax exemptions whose quoted words reach every generating plant are named for
the two in ten states, at 0, because the machinery's share of JEDI's purchases is not held for them.

Measured with the page's own functions (lib/forecast.ts, defaults and propertyTax) at the page's defaults, first operating
year, USD: before, coal and biopower showed no property tax in any of the six states; after, California coal 38,335,765
(biopower 3,418,555), Washington 26,464,027 (2,280,940), West Virginia 38,390,549 (3,428,953: property and
generating-capacity taxes, 5,922,800 and 455,600 of them the capacity tax). Tennessee, New Mexico and Texas hold no default
levy, so they show none until the reader types one. Iowa's coal tax, under its own rule, is unchanged at 2,903,940.

    python -m unittest tests.test_impact_coal_biopower_rules -v
"""
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
NEW = ("coal", "biopower")
SEVEN = (("ca", "ca_prop13"), ("wa", "wa_gas_property"), ("wv", "wv_property"), ("wv", "wv_bo_other"),
         ("tn", "tn_utility"), ("nm", "nm_thermal"), ("tx", "tx_property"))
TEN = ("ks", "wv", "ma", "mi", "sc", "in", "oh", "ca", "ga", "ms")
JS = """
const F = await import("./lib/forecast.ts");
const D = await import("./lib/forecastdata.ts");
const P = D.params();
const out = {};
for (const st of ["ca", "wa", "wv", "tn", "nm", "tx", "ia"]) for (const t of ["coal", "biopower", "csp_trough"]) {
  const x = F.defaults(P, t, st);
  out[st + ":" + t] = F.propertyTax(P, x, 0).tax;
  if (["tn", "nm", "tx"].includes(st) && t !== "csp_trough") out[st + ":" + t + ":levy"] = F.propertyTax(P, { ...x, levy: 20 }, 0).tax;
}
console.log(JSON.stringify(out));
"""


def data(name):
    with open(os.path.join(SITE, "data", "forecast", name), encoding="utf-8") as f:
        return json.load(f)


def rule(P, state, rid):
    return next(r for r in P["states"][state]["rules"] if r["id"] == rid)


class SevenRules(unittest.TestCase):
    def setUp(self):
        self.P = data("property_rules.json")

    def test_the_seven_hold_gas_coal_and_biopower_and_not_the_trough(self):
        for st, rid in SEVEN:
            r = rule(self.P, st, rid)
            for t in ("natural_gas",) + NEW:
                self.assertIn(t, r["technologies"], (rid, t))
            self.assertNotIn("csp_trough", r["technologies"], rid)

    def test_no_other_rule_of_the_six_states_takes_them(self):
        for st in ("ca", "wa", "wv", "tn", "nm", "tx"):
            for r in self.P["states"][st]["rules"]:
                if (st, r["id"]) not in SEVEN:
                    for t in NEW:
                        self.assertNotIn(t, r["technologies"], (st, r["id"], t))

    def test_three_of_them_carry_a_default_levy(self):
        for st, rid, levy in (("ca", "ca_prop13", 10), ("wa", "wa_gas_property", 8.96), ("wv", "wv_property", 19.2)):
            self.assertEqual(rule(self.P, st, rid)["default_levy"], levy)
        for st, rid in (("tn", "tn_utility"), ("nm", "nm_thermal"), ("tx", "tx_property")):
            self.assertIsNone(rule(self.P, st, rid).get("default_levy"))

    def test_the_hovers_say_whose_words(self):
        for st, rid, words in (("ca", "ca_prop13", "the words are the Constitution's"),
                               ("wa", "wa_gas_property", "the Department's words, not a statute's"),
                               ("wv", "wv_property", "The tables are the Tax Division's, not a statute's"),
                               ("wv", "wv_bo_other", "property and generating-capacity taxes"),
                               ("tn", "tn_utility", "the Comptroller's FAQ and assessment glossary, whose words"),
                               ("nm", "nm_thermal", "the Internal Revenue Service's class"),
                               ("tx", "tx_property", "as the Comptroller states it, reaches all taxable property")):
            self.assertIn(words, rule(self.P, st, rid)["tip"], rid)

    def test_the_note_says_it(self):
        with open(os.path.join(ROOT, "docs", "methods", "forecast.md"), encoding="utf-8") as f:
            note = f.read()
        self.assertNotIn("Not Texas, California, Tennessee", note)
        self.assertIn("also the seven rules first read for a gas plant whose words reach every generating plant", note)
        self.assertIn("The trough is not given the seven", note)


class TenExemptions(unittest.TestCase):
    def setUp(self):
        self.E = data("sales_exemptions.json")["states"]

    def test_ten_states_name_it_for_coal_and_biopower_at_0(self):
        self.assertEqual(sorted(s for s, v in self.E.items() if "coal" in v), sorted(TEN))
        self.assertEqual(sorted(s for s, v in self.E.items() if "biopower" in v), sorted(TEN + ("nd",)))
        for s in TEN:
            for t in NEW:
                e = self.E[s][t]
                self.assertEqual(e["exempt_pct"], 0, (s, t))
                self.assertEqual((e["cite"], e["quote"]), (self.E[s]["natural_gas"]["cite"], self.E[s]["natural_gas"]["quote"]))
                self.assertIn("so 0 is held and the tax shown is an upper bound before this exemption", e["tip"])

    def test_the_trough_is_not_given_one(self):
        self.assertEqual([s for s, v in self.E.items() if "csp_trough" in v], ["nd"])


@unittest.skipUnless(shutil.which("node"), "node is not on this machine")
class FirstYearTax(unittest.TestCase):
    def test_the_page_functions_give_the_measured_figures(self):
        out = subprocess.run([shutil.which("node"), "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", JS],
                             cwd=SITE, capture_output=True, text=True, timeout=600)
        self.assertEqual(out.returncode, 0, out.stderr[-2000:])
        r = json.loads(out.stdout.strip().splitlines()[-1])
        want = {"ca:coal": 38335765, "ca:biopower": 3418555, "wa:coal": 26464027, "wa:biopower": 2280940,
                "wv:coal": 38390549, "wv:biopower": 3428953, "ia:coal": 2903940}
        for k, v in want.items():
            self.assertAlmostEqual(r[k], v, delta=1, msg=k)
        for st in ("ca", "wa", "wv"):
            self.assertIsNone(r[st + ":csp_trough"], st)
        for st in ("tn", "nm", "tx"):
            for t in NEW:
                self.assertIsNone(r[st + ":" + t], (st, t))
                self.assertGreater(r[st + ":" + t + ":levy"], 0, (st, t))


if __name__ == "__main__":
    unittest.main()
