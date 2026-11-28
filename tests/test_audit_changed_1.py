"""Session 11412 (chain 770, part E, the changes since the audits, /impact finding 1, for the owner): the rules of seven
states that a gas plant takes, whose own words reach every generating plant, are not given to coal, biopower or the CSP
trough, and no state's sales tax exemption for generating machinery is given to them.

docs/methods/forecast.md, section 14, says coal takes "the rules whose words reach every generating plant", and leaves
out "Texas, California, Tennessee or New Mexico, whose rules' words name the kinds of plant they were read for" and
North Dakota. The rules' own words do not name the kinds of plant: California's is Proposition 13's 1 percent of every
property's value; Tennessee's quotes the Comptroller on "Power companies, including hydroelectric, steam, and atomic
power"; New Mexico's puts the plant in asset class 49.13 (steam production plant); Texas's is Tax Code 23.01's market
value of all taxable property; and two more states the note does not name are left out too: Washington ("Steam & Gas
fired") and West Virginia (electric power generation, NAICS 2211, and its business and occupation tax on generating
capacity, Code 11-13-2o). Of the generating-machinery exemptions held for wind, PV and gas in sixteen states (Georgia's
Letter Ruling names NAICS 22111, electric power generation), none is given to coal, biopower or the trough.

Measured at the page's defaults (docs/reviews/changed-since-audit-2026-11-28/impact/measures.out), with each state's gas
rule extended as it stands: California coal (650 MW) USD 38.3 million in the first operating year, 1,533.4 million over
40 years, present value 446.4 million, where the page shows none; biopower 3.4 million a year, the trough 14.4 million;
Washington coal 26.5 million, biopower 2.3, the trough 11.9; West Virginia coal 38.4 million (property and the capacity
tax), biopower 3.4, the trough 17.1. Tennessee, New Mexico and Texas hold no default levy, so nothing moves there until
the reader types one.

These tests show it on main (they pass there). Extending the rules would move figures a reader sees, so it is not made:
for Samuel's ruling, default "left as it is".
"""
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
NEW = ("coal", "biopower", "csp_trough")


def data(name):
    with open(os.path.join(ROOT, "site", "data", "forecast", name), encoding="utf-8") as f:
        return json.load(f)


def rule(P, state, rid):
    return next(r for r in P["states"][state]["rules"] if r["id"] == rid)


class GasRulesNotGiven(unittest.TestCase):
    def setUp(self):
        self.P = data("property_rules.json")

    def test_the_seven_rules_hold_gas_and_not_the_new_types(self):
        for st, rid in (("ca", "ca_prop13"), ("wa", "wa_gas_property"), ("wv", "wv_property"), ("wv", "wv_bo_other"),
                        ("tn", "tn_utility"), ("nm", "nm_thermal"), ("tx", "tx_property")):
            r = rule(self.P, st, rid)
            self.assertIn("natural_gas", r["technologies"], rid)
            for t in NEW:
                self.assertNotIn(t, r["technologies"], (rid, t))

    def test_their_words_reach_every_generating_plant(self):
        self.assertIn("1 percent", rule(self.P, "ca", "ca_prop13")["tip"])
        self.assertIn("steam", rule(self.P, "tn", "tn_utility")["quote"])
        self.assertIn("49.13", rule(self.P, "nm", "nm_thermal")["tip"])
        self.assertIn("23.01", rule(self.P, "tx", "tx_property")["quote"])
        self.assertIn("Steam & Gas fired", rule(self.P, "wa", "wa_gas_property")["tip"])
        self.assertIn("NAICS 2211", rule(self.P, "wv", "wv_property")["tip"])

    def test_three_of_them_carry_a_default_levy(self):
        for st, rid, levy in (("ca", "ca_prop13", 10), ("wa", "wa_gas_property", 8.96), ("wv", "wv_property", 19.2)):
            self.assertEqual(rule(self.P, st, rid)["default_levy"], levy)

    def test_the_new_types_hold_no_rule_in_those_states(self):
        for st in ("ca", "wa", "wv", "tn", "nm", "tx"):
            for t in NEW:
                self.assertFalse([r for r in self.P["states"][st]["rules"] if t in r["technologies"]], (st, t))

    def test_the_note_leaves_the_states_out_by_choice(self):
        # finding 3's words fix (wip/audit-changed-3) names Washington and West Virginia too; either text holds the choice
        with open(os.path.join(ROOT, "docs", "methods", "forecast.md"), encoding="utf-8") as f:
            note = f.read()
        self.assertIn("Not Texas, California, Tennessee", note)
        self.assertIn("name the kinds of plant they were read for", note)


class MachineryExemptionsNotGiven(unittest.TestCase):
    def test_no_state_exempts_coal_and_only_north_dakota_the_two_others(self):
        E = data("sales_exemptions.json")["states"]
        self.assertFalse([s for s, v in E.items() if "coal" in v])
        self.assertEqual(sorted(s for s, v in E.items() if "biopower" in v), ["nd"])
        self.assertEqual(sorted(s for s, v in E.items() if "csp_trough" in v), ["nd"])
        gas = sorted(s for s, v in E.items() if v.get("natural_gas", {}).get("exempt_pct", 0) > 0)
        self.assertEqual(len(gas), 16)
        self.assertIn("NAICS industry code 22111", E["ga"]["natural_gas"]["quote"])


if __name__ == "__main__":
    unittest.main()
