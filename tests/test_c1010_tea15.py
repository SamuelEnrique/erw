"""Chain 1010, item TEA-15 (session 49101): "A storm across the country", the four flows into Tennessee add to its net.

Energy Research Warehouse (ERW). Question 5 printed Tennessee's net imports in its highest hour of Winter Storm Elliott
(5,807 MW) beside four flows read from flow_mw, each first region's own report: 57, 2,561, 4,827 and -52 MW, which add to
7,393 MW. A reader who added them could not reach the net. The file holds both sides of every pair: flow_mw_b is
Tennessee's own report turned to the pair's direction, and by it the four are 57, 732, 5,070 and -52 MW, which add to
5,807 MW.

Now the question reads flow_mw_b for the four flows, a step adds them to the net, and the answer says that the
Mid-Atlantic reported 2,561 MW for the flow Tennessee put at 732 MW. The neighbour is found in the file, not typed.
replication/problem_sets/replicate_country.py follows, and stops if the four do not add to the net within 1 MW.

    python -m unittest tests.test_c1010_tea15 -v
"""

import csv
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TEA15(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        t = src("site", "lib", "problemsets", "storm-across-the-country.ts")
        cls.t = t
        cls.s5 = t[t.index("// ---------------------------------------------------------------- s5"):t.index("// ---------------------------------------------------------------- s6")]
        el = json.loads(src("site", "data", "regions", "events", "elliott_2022.json"))
        d = el["regions"]["TEN"]["demand_mw"]
        cls.i = max((k for k, v in enumerate(d) if isinstance(v, (int, float))), key=lambda k: d[k])
        cls.el = el
        cls.pairs = sorted(k for k in el["pairs"] if k.endswith("-TEN"))

    def test_the_four_add_to_the_net_within_1_mw(self):
        net = self.el["regions"]["TEN"]["net_imports_mw"][self.i]
        four = [self.el["pairs"][k]["flow_mw_b"][self.i] for k in self.pairs]
        self.assertEqual(len(four), 4)
        self.assertLessEqual(abs(sum(four) - net), 1, (four, net))
        # and the reports the question read before do not
        self.assertGreater(abs(sum(self.el["pairs"][k]["flow_mw"][self.i] for k in self.pairs) - net), 1)

    def test_the_question_reads_tennessees_own_report(self):
        self.assertIn('v: fig(E, ["pairs", k, "flow_mw_b", tn.i], "MW") }));', self.s5)
        self.assertNotIn('fig(E, ["pairs", k, "flow_mw", tn.i], "MW")', self.t)
        self.assertIn("by Tennessee's own report, and which sent the most into Tennessee?", self.s5)
        self.assertIn('adds ? ["The four add to Tennessee\'s net imports: ", ...flows.flatMap((f, j) => [j ? " + " : "", f.v]), " = ", ti, "."]', self.s5)
        self.assertIn("const adds = Math.abs(flows.reduce((a, f) => a + f.v.v, 0) - ti.v) <= 1;", self.s5)

    def test_the_answer_names_the_neighbour_whose_report_differs(self):
        self.assertIn('[` The ${name(far.from)} reported `, farOwn, " for the flow Tennessee put at ", far.v, "."]', self.s5)
        gap = {k: abs(self.el["pairs"][k]["flow_mw_a"][self.i] - self.el["pairs"][k]["flow_mw_b"][self.i]) for k in self.pairs}
        far = max(gap, key=gap.get)
        self.assertEqual(far, "MIDA-TEN")                                               # the Mid-Atlantic
        self.assertEqual((self.el["pairs"][far]["flow_mw_a"][self.i], self.el["pairs"][far]["flow_mw_b"][self.i]), (2561, 732))

    def test_the_replication_follows(self):
        rows = [r for r in csv.DictReader(ln for ln in src("replication", "problem_sets", "country_answers.csv").split("\n") if ln and not ln.startswith("#"))
                if r["set"] == "storm-across-the-country" and r["question"] == "s5"]
        got = {r["figure"]: float(r["value"]) for r in rows}
        self.assertEqual([got[k] for k in self.pairs], [float(self.el["pairs"][k]["flow_mw_b"][self.i]) for k in self.pairs])
        self.assertEqual(got["MIDA-TEN_own"], 2561.0)
        self.assertLessEqual(abs(sum(got[k] for k in self.pairs) - got["imports"]), 1)
        rep = src("replication", "problem_sets", "replicate_country.py")
        self.assertIn('raise SystemExit(f"storm s5: Tennessee\'s four flows add to {total}, not to its net imports")', rep)
        inputs = src("replication", "problem_sets", "country_inputs.csv")
        self.assertIn("pairs/MIDA-TEN/flow_mw_b/", inputs)
        self.assertNotIn("pairs/MIDA-TEN/flow_mw/", inputs)

    def test_what_the_question_had_is_kept(self):
        self.assertIn("In a storm a region leans on its neighbours", self.s5)
        self.assertIn("The table Power between regions, pair by pair gives the same pairs over the whole window", self.s5)
        self.assertIn("below zero, Tennessee sent power to", self.s5)
        self.assertNotIn(chr(0x2014), self.t)


if __name__ == "__main__":
    unittest.main()
