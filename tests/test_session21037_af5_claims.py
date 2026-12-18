"""Chain 900 (session 21037), row AF5 of docs/state/after_freeze.md, made on Samuel's word of 18 December 2026.

Energy Research Warehouse (ERW). On the local build of 10 December Ask answered a claim ("ERCOT's peak demand has grown
more than 10 percent since 2019") with "Yes. By the warehouse's EIA-930 data, the claim holds, and it is conservative.",
and wrote "ERCO's published records" for ERCOT's own. The figures were right; "conservative" is the reader's to say.
Rule 14 of Ask's rules (warehouse/chat/ask.py RULES, exported to site/lib/chat/spec.json, which both loops read) asks
for the figures and whether they bear the claim out, with no word that grades it, and the operator's own name. Whether
answers follow it needs model calls, so it is read after 1 January 2027 (the key's limit). No request, no model call.
"""

import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "chat"))
os.environ.setdefault("RESEARCH_GENERAL", "off")
import ask  # noqa: E402

RULE = ("\n14. A claim to check: when the question gives a claim (a figure or a change someone stated), give the warehouse's "
        "figures and say plainly whether they bear the claim out, in part or not. Do not grade the claim or whoever made it: "
        "no word such as conservative, modest, generous, cautious, understated or overstated; that judgment is the reader's. "
        "Name a grid operator by its own name (ERCOT), not its EIA code (ERCO).\n")


class RuleFourteen(unittest.TestCase):
    def test_the_rule_follows_rule_13_in_both_loops(self):
        self.assertIn(RULE, ask.RULES)
        self.assertLess(ask.RULES.index("\n13. Repeated hours:"), ask.RULES.index("\n14. A claim to check:"))
        with open(os.path.join(ROOT, "site", "lib", "chat", "spec.json"), encoding="utf-8") as f:
            self.assertIn(RULE, json.load(f)["system"])

    def test_no_dash_of_the_forbidden_kind(self):
        for path in (os.path.join(ROOT, "warehouse", "chat", "ask.py"), __file__):
            with open(path, encoding="utf-8") as f:
                t = f.read()
            self.assertNotIn(chr(0x2014), t, path)


if __name__ == "__main__":
    unittest.main()
