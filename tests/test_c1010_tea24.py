"""Chain 1010, item TEA-24 (session 49101): "Networks and money" question 2, when the answer is Salt River Project.

Energy Research Warehouse (ERW). The question asks which balancing authority exported the most power, net, in the
network's newest hour. When the answer is Salt River Project the closing sentence still said only that a net exporter
has "often cheap hydro, wind or solar". Behind this one stands a nuclear plant: Palo Verde, which EIA places in Salt
River Project's balancing authority and which belongs mostly to other utilities, so their shares leave on its ties.

Now, when the answer is Salt River Project, the closing sentence adds: "Its exports are about the output of the Palo
Verde nuclear plant, which stands in its area and belongs mostly to other utilities." The plant is read from the area's
page file; "about" is said only while the net export is within a quarter of the plant's capacity. The owners' shares
are EIA's (Form EIA-860, data year 2025): Salt River Project holds 17.49 percent of each unit.

    python -m unittest tests.test_c1010_tea24 -v
"""

import csv
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MAIN_TABLES = os.environ.get("ERW_TABLES") or os.path.join(ROOT, "warehouse", "output")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TEA24(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        p = src("site", "lib", "problems.ts")
        cls.p = p
        cls.e2 = p[p.index("const top = topExporter(net, H)!;"):p.index("// the money: the seller's tab")]

    def test_the_sentence_when_the_answer_is_salt_river_project(self):
        self.assertIn("` Its exports are about the output of the ${paloVerde.name} nuclear plant, which stands in its area and belongs mostly to other utilities.`", self.e2)
        self.assertIn('const srpWords = top.id !== "SRP" || !paloVerde ? ""', self.e2)
        self.assertIn('ties carry the surplus to where it is worth more." + srpWords,', self.e2)

    def test_the_plant_stands_in_its_area(self):
        f = json.loads(src("site", "data", "regions", "authority", "srp.json"))
        self.assertTrue(f["name"].startswith("Salt River Project"))
        plant = next(p for p in f["owns"]["largest_plants"] if p["plant_id"] == "6008")
        self.assertEqual((plant["name"], plant["technology_group"]), ("Palo Verde", "nuclear"))
        self.assertEqual(plant, max(f["owns"]["largest_plants"], key=lambda p: p["mw"]))    # the largest EIA places there
        self.assertIn('readPageFile("regions/authority/srp.json")', self.e2)
        self.assertIn('p.plant_id === "6008" && p.technology_group === "nuclear"', self.e2)
        # "about": said only within a quarter of the plant's capacity
        self.assertIn("Math.abs(top.mw / paloVerde.mw - 1) <= 0.25", self.e2)

    def test_it_belongs_mostly_to_other_utilities(self):
        path = os.path.join(MAIN_TABLES, "eia860_generator_owners.csv")
        if not os.path.isfile(path):
            self.skipTest("eia860_generator_owners is not on this machine (set ERW_TABLES to read it)")
        with open(path, encoding="utf-8", newline="") as fh:
            rows = [r for r in csv.DictReader(ln for ln in fh if not ln.startswith("#")) if r["x_plant_code"] == "6008"]
        units = sorted({r["x_generator_id"] for r in rows})
        self.assertEqual(units, ["1", "2", "3"])
        for u in units:
            shares = {r["name"]: float(r["x_percent_owned"]) for r in rows if r["x_generator_id"] == u}
            self.assertAlmostEqual(sum(shares.values()), 1.0, places=6)
            self.assertAlmostEqual(shares["Salt River Project"], 0.1749, places=4)
            self.assertLess(shares["Salt River Project"], 0.5)
        row = next(ln for ln in src("docs", "methods", "problem_sets.md").split("\n") if ln.startswith("| E2 |"))
        self.assertIn("17.49 percent of each of the three units", row)

    def test_it_is_drawn(self):
        self.assertIn("Why it matters: {q.why}", src("site", "app", "learn", "problems", "[slug]", "page.tsx"))
        self.assertNotIn(chr(0x2014), self.p)


if __name__ == "__main__":
    unittest.main()
