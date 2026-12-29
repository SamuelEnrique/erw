"""Chain 1010, item TEA-16 (session 49101): "Who trades with whom", a border with one report.

Energy Research Warehouse (ERW). Question 6 (California and Mexico) closed with "Flows across the borders with Canada
and Mexico are known from the United States side only, so they cannot be checked against a second report." The flows are
not unknown on the other side: they are only absent from EIA's file, which United States operators fill in.

Now it closes: "EIA's form is filed by United States operators, so its file holds one side. For a second report look to
the neighbour: Ontario's operator publishes the flow on each of its interties." The question, its figures and the step
that says Mexico's operators file nothing with EIA stay.

    python -m unittest tests.test_c1010_tea16 -v
"""

import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TEA16(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        t = src("site", "lib", "problemsets", "who-trades-with-whom.ts")
        cls.t = t
        cls.q6 = t[t.index('id: "t6"'):t.index("// ---------------------------------------------------------------- t7")]

    def test_the_closing_sentence(self):
        self.assertIn('why: "EIA\'s form is filed by United States operators, so its file holds one side. For a second report look to the neighbour: '
                      'Ontario\'s operator publishes the flow on each of its interties.",', self.q6)
        self.assertNotIn("are known from the United States side only", self.t)
        self.assertNotIn("cannot be checked against a second report", self.t)

    def test_the_question_and_its_step_stay(self):
        self.assertIn("Mexico's operators file nothing with EIA's Form EIA-930.", self.q6)
        self.assertIn("With one report there is no second figure to compare, so no gap can be formed.", self.q6)
        self.assertNotIn(chr(0x2014), self.t)


if __name__ == "__main__":
    unittest.main()
