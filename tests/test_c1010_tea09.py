"""Chain 1010, item TEA-09, the words part (session 49101): an authority's capacity is nameplate capacity.

Energy Research Warehouse (ERW). "What it owns" of a balancing authority adds capacity_mw of eia860m_operating_generators,
which is EIA's "Nameplate Capacity (MW)" (the connector's own header says so; the table keeps net summer capacity apart
as net_summer_mw). The builder's label, its method note, the page files' note and the problem set "Your own balancing
authority" called it net summer capacity.

This commit corrects the words a person wrote: the builder's label (warehouse/derived/authority_facts.py), the two notes
and the problem set's closing sentence. The page files under site/data/regions carry the old label until the builder
runs again: that part is a builder's run and is recorded as "needs rebuild".

    python -m unittest tests.test_c1010_tea09 -v
"""

import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MAIN_TABLES = os.environ.get("ERW_TABLES") or os.path.join(ROOT, "warehouse", "output")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TEA09(unittest.TestCase):
    def test_the_builders_label(self):
        b = src("warehouse", "derived", "authority_facts.py")
        self.assertIn('"basis": "nameplate capacity (capacity_mw) by the plant\'s balancing authority"', b)
        self.assertNotIn("net summer", b)

    def test_the_notes(self):
        self.assertIn("their nameplate capacity (`capacity_mw`, EIA's \"Nameplate Capacity (MW)\"", src("docs", "methods", "authority_facts.md"))
        self.assertIn("(EIA-860M `capacity_mw`, nameplate) by the plant's balancing authority", src("docs", "state", "page_files_regions.md"))
        self.assertNotIn("`capacity_mw`, net summer", src("docs", "state", "page_files_regions.md"))

    def test_the_problem_set(self):
        y = src("site", "lib", "problemsets", "your-own-balancing-authority.ts")
        self.assertIn("An authority's capacity is the sum of the nameplate capacity of the plants EIA places in it", y)
        self.assertNotIn("the sum of the net summer capacity", y)

    def test_a_connector_writes_nameplate_into_capacity_mw(self):
        d = os.path.join(ROOT, "warehouse", "connectors")
        hits = [n for n in sorted(os.listdir(d)) if n.startswith("eia860") and n.endswith(".py")
                and '"capacity_mw": d["Nameplate Capacity (MW)"]' in src("warehouse", "connectors", n)]
        self.assertTrue(hits, "no EIA-860 connector maps Nameplate Capacity (MW) to capacity_mw")

    def test_the_tables_header_says_nameplate(self):
        path = os.path.join(MAIN_TABLES, "eia860m_operating_generators.csv")
        if not os.path.isfile(path):
            self.skipTest("eia860m_operating_generators is not on this machine (set ERW_TABLES to read it)")
        with open(path, encoding="utf-8") as f:
            head = "".join(next(f) for _ in range(6))
        self.assertIn("capacity_mw is EIA nameplate capacity (MW)", head)


if __name__ == "__main__":
    unittest.main()
