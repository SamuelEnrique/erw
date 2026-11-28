"""Session 11416 (chain 770, part C): the ready branch wip/ready-impact-state-rules-all-plants, for Samuel's ruling on
the changed-since audit's /impact finding 1 (docs/reviews/changed-since-audit-2026-11-28.md; the test that showed it on
main is wip/audit-changed-1, tests/test_audit_changed_1.py, carried here and turned to assert the change).

The change: the seven state rules first read for a gas plant whose own words reach every generating plant (California's
ca_prop13, Washington's wa_gas_property, West Virginia's wv_property and wv_bo_other, Tennessee's tn_utility, New
Mexico's nm_thermal, Texas's tx_property) are given to coal, biopower and the CSP trough in
site/data/forecast/property_rules.json, and docs/methods/forecast.md section 14 says so.

Measured with the page's own functions (lib/forecast.ts, defaults and propertyTax) at the page's defaults, first
operating year, USD: on origin/main coal, biopower and the trough show no property tax in any of the six states; on this
branch California coal 38,335,765 (biopower 3,418,555, the trough 14,353,830), Washington coal 26,464,027 (2,280,940,
11,896,454), West Virginia coal 38,390,549 (3,428,953, 17,116,100). Tennessee, New Mexico and Texas hold no default
levy, so they still show none until the reader types one. Iowa's coal tax, under its own rule, is unchanged at
2,903,940. The machinery sales tax exemptions (sixteen states for gas) are not extended on this branch: the ruling's
measured effect is the property line.

At landing the desk redraws replication/impact/page_figures.json (the other-states tax chart of the four new cases moves;
this machine's nlr_jedi_multipliers lacks the new types' rows) and rebuilds impact_tax_rules from the rules file.
"""
import json
import os
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
URL = lambda *p: "file:///" + os.path.join(SITE, *p).replace("\\", "/")   # noqa: E731
NEW = ("coal", "biopower", "csp_trough")
SEVEN = (("ca", "ca_prop13"), ("wa", "wa_gas_property"), ("wv", "wv_property"), ("wv", "wv_bo_other"),
         ("tn", "tn_utility"), ("nm", "nm_thermal"), ("tx", "tx_property"))
JS = """
const F = await import(process.argv[1]);
const D = await import(process.argv[2]);
const P = D.params();
const out = {};
for (const st of ["ca", "wa", "wv", "tn", "nm", "tx", "ia"]) for (const t of ["coal", "biopower", "csp_trough"]) {
  const x = F.defaults(P, t, st);
  out[st + ":" + t] = F.propertyTax(P, x, 0).tax;
}
console.log(JSON.stringify(out));
"""


def data(name):
    with open(os.path.join(SITE, "data", "forecast", name), encoding="utf-8") as f:
        return json.load(f)


def rule(P, state, rid):
    return next(r for r in P["states"][state]["rules"] if r["id"] == rid)


class SevenRulesGiven(unittest.TestCase):
    def setUp(self):
        self.P = data("property_rules.json")

    def test_the_seven_rules_hold_gas_and_the_new_types(self):
        for st, rid in SEVEN:
            r = rule(self.P, st, rid)
            self.assertIn("natural_gas", r["technologies"], rid)
            for t in NEW:
                self.assertIn(t, r["technologies"], (rid, t))

    def test_no_other_rule_changed(self):
        # only the seven rules take the new types in the six states; North Dakota's and the rest are as they were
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

    def test_the_note_says_it(self):
        with open(os.path.join(ROOT, "docs", "methods", "forecast.md"), encoding="utf-8") as f:
            note = f.read()
        self.assertNotIn("Not Texas, California, Tennessee", note)
        self.assertIn("Since session 11416 (the changed-since audit of 28 November, /impact finding 1)", note)
        self.assertIn("Biopower and the trough take the same seven.", note)
        self.assertIn("session 11416", self.P["note"].lower())

    def test_the_machinery_exemptions_are_not_extended(self):
        E = data("sales_exemptions.json")["states"]
        self.assertFalse([s for s, v in E.items() if "coal" in v])
        self.assertEqual(sorted(s for s, v in E.items() if "biopower" in v), ["nd"])


class FirstYearTax(unittest.TestCase):
    @unittest.skipUnless(os.path.isdir(os.path.join(SITE, "node_modules")), "site/node_modules is not on this copy")
    def test_the_page_functions_give_the_measured_figures(self):
        out = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", JS,
                              URL("lib", "forecast.ts"), URL("lib", "forecastdata.ts")],
                             cwd=SITE, capture_output=True, text=True, timeout=600)
        self.assertEqual(out.returncode, 0, out.stderr[-2000:])
        r = json.loads(out.stdout.strip().splitlines()[-1])
        want = {"ca:coal": 38335765, "ca:biopower": 3418555, "ca:csp_trough": 14353830,
                "wa:coal": 26464027, "wa:biopower": 2280940, "wa:csp_trough": 11896454,
                "wv:coal": 38390549, "wv:biopower": 3428953, "wv:csp_trough": 17116100,
                "ia:coal": 2903940}
        for k, v in want.items():
            self.assertAlmostEqual(r[k], v, delta=1, msg=k)
        for st in ("tn", "nm", "tx"):
            for t in NEW:
                self.assertIsNone(r[st + ":" + t], (st, t))


if __name__ == "__main__":
    unittest.main()
