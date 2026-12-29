"""Chain 1010, item TEA-19 (session 49101): "Your own balancing authority" question 7 without the two large-load counts.

Energy Research Warehouse (ERW). Question 7 asked for the Tennessee Valley Authority's peak and its growth since 2019
against ERCOT's, and then "How many public large-load rows are placed in each?", answering none and 67. The rows are the
public documents the ERW has read. Set beside each other, the two counts said how much had been read for each authority,
not how much load had asked to connect there.

Now the question, its answer and its steps no longer hold the two counts, the set no longer names the large-load table
among its tables, and the replication no longer reads them. The peak, the growth and the difference stay.

    python -m unittest tests.test_c1010_tea19 -v
"""

import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TEA19(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        t = src("site", "lib", "problemsets", "your-own-balancing-authority.ts")
        cls.t = t
        cls.b7 = t[t.index("// ---------------------------------------------------------------- b7"):t.index("return { example, questions: [q1, q2, q3, q4, q5, q6, q7] };")]
        cls.code = "\n".join(ln for ln in cls.b7.split("\n") if not ln.strip().startswith("//"))

    def test_the_two_counts_are_gone(self):
        for old in ('["large_loads", "count"]', "large-load rows", "large_loads, count in each file", "How many public"):
            self.assertNotIn(old, self.code, old)
        self.assertNotIn('LL = "large_load_public"', self.t)
        self.assertIn("  tables: [OWN, PLAN, RET, GEN, CO2, TRADE, DEMAND],", self.t)
        self.assertIn('id: "b7", tables: [DEMAND],', self.b7)

    def test_what_stays(self):
        self.assertIn("and ERCOT's growth was how many points more?`,", self.b7)
        self.assertIn('", ERCOT\'s ", ge, ": ", gd, " more."],', self.b7)
        self.assertIn('line: [ge, " - ", ga, " = ", gd],', self.b7)
        self.assertIn('why: "Demand growth since 2019 is where new load shows first.",', self.b7)

    def test_the_replication_follows(self):
        self.assertNotIn("large_loads", "\n".join(ln for ln in src("replication", "problem_sets", "replicate_country.py").split("\n") if not ln.strip().startswith("#")))
        for name in ("country_answers.csv", "country_inputs.csv"):
            text = src("replication", "problem_sets", name)
            self.assertNotIn("ll_tva", text, name)
            self.assertNotIn("large_loads", text, name)
        self.assertIn("your-own-balancing-authority,b7,growth_tva", src("replication", "problem_sets", "country_answers.csv"))

    def test_no_em_dash(self):
        self.assertNotIn(chr(0x2014), self.t)


if __name__ == "__main__":
    unittest.main()
