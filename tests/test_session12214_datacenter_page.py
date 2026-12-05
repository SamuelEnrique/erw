"""Chain 800, hostile read D14 (5 December 2026): the datacenter page's builder ran into a TypeError at its second grid.

Energy Research Warehouse (ERW). warehouse/derived/datacenter_page.py main() holds the set of grids held for a license in
`held` and asks `if iso in held` at the top of its loop over the grids; since chain 795 (30 November) a line further down
the same loop reused the name for a year's count of demand hours, so the next grid's test raised "argument of type 'int'
is not a container" and no page file of /cost-of-power was rebuilt (the 2026 files stopped at 7,392 hours, and the hub
row of /cost-of-power was a day short of its twelve months). No network, no table: the source is read.

    python -m unittest tests.test_session12214_datacenter_page -v
"""

import ast
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PATH = os.path.join(ROOT, "warehouse", "derived", "datacenter_page.py")


def main_function():
    with open(PATH, encoding="utf-8") as f:
        tree = ast.parse(f.read())
    return next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "main")


def assigned(fn, name):
    out = []
    for node in ast.walk(fn):
        targets = node.targets if isinstance(node, ast.Assign) else [node.target] if isinstance(node, (ast.AugAssign, ast.AnnAssign)) else []
        for t in targets:
            for n in ast.walk(t):
                if isinstance(n, ast.Name) and n.id == name:
                    out.append(node.lineno)
    return out


class TheHeldSetIsNeverReused(unittest.TestCase):
    def test_held_is_assigned_once_in_main(self):
        self.assertEqual(len(assigned(main_function(), "held")), 1, assigned(main_function(), "held"))

    def test_the_demand_hours_have_their_own_name(self):
        with open(PATH, encoding="utf-8") as f:
            text = f.read()
        self.assertIn('rec = {"hours_held": hours_held, "hours_due": due}', text)
        self.assertIn("if hours_held >= NEAR_DEMAND * due:", text)

    def test_no_em_or_en_dash(self):
        for p in (PATH, os.path.abspath(__file__)):
            with open(p, encoding="utf-8") as f:
                t = f.read()
            self.assertNotIn(chr(0x2014), t, p)
            self.assertNotIn(chr(0x2013), t, p)


if __name__ == "__main__":
    unittest.main()
