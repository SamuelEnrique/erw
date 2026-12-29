"""Chain 1010, item TEA-13 (session 49101): "When the grid broke" question 5, the ratio compares two price caps.

Energy Research Warehouse (ERW). The question divides Winter Storm Uri's highest 15-minute price by the 2023 heat's and
closed with "Both hit the price cap's neighborhood, but Uri held prices there for days and cut power to millions." It did
not say that the cap itself had changed between the two: USD 9,000 per MWh in February 2021 and USD 5,000 per MWh from
1 January 2022. The ratio of the two highest prices (9,051.55 over 5,075.46, 1.78 times) is close to the ratio of the
two caps (1.8).

Now the closing sentence reads "Each reached the cap of its day: 9,000 dollars in 2021, and 5,000 since 1 January 2022.
So the ratio compares two caps." and keeps what it said of Uri. A step names the two sources; the method note carries
their links. The sentence is drawn in the question's "Why it matters" line (app/learn/problems/[slug]/page.tsx), which
stands with the answer: a problem's answer is shown when the student opens it.

    python -m unittest tests.test_c1010_tea13 -v
"""

import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TEA13(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        p = src("site", "lib", "problems.ts")
        cls.p = p
        cls.c5 = p[p.index('const U2: V = r(etop, "ercot_heat_2023", "USD/MWh");'):p.index("// session 3650: the worked example, question 1's method on Uri's demand")]

    def test_the_sentence(self):
        self.assertIn('why: atCaps ? "Each reached the cap of its day: 9,000 dollars in 2021, and 5,000 since 1 January 2022. So the ratio compares two caps. '
                      'Uri held prices there for days and cut power to millions."', self.c5)

    def test_it_is_said_only_while_both_are_at_their_cap(self):
        self.assertIn("const CAP_2021 = 9000, CAP_2022 = 5000;", self.c5)
        self.assertIn("const atCaps = U.v >= CAP_2021 && U2.v >= CAP_2022;", self.c5)
        # the two prices of the method notes (docs/methods/events.md, docs/methods/ercot_peak_premium.md) are at their caps
        self.assertIn("9,051.55", src("docs", "methods", "events.md"))
        self.assertIn("5,075.46", src("docs", "methods", "ercot_peak_premium.md"))
        self.assertGreaterEqual(9051.55, 9000)
        self.assertGreaterEqual(5075.46, 5000)

    def test_the_caps_carry_their_sources(self):
        self.assertIn("ERCOT's offer cap was 9,000 USD per MWh in February 2021 (EIA, Today in Energy, 7 May 2021) and has been 5,000 USD per MWh since 1 January 2022 "
                      "(ERCOT's Independent Market Monitor, 2021 State of the Market Report, page 18).", self.c5)
        note = src("docs", "methods", "problem_sets.md")
        row = next(ln for ln in note.split("\n") if ln.startswith("| C5 |"))
        self.assertIn("https://www.eia.gov/todayinenergy/detail.php?id=47876", row)
        self.assertIn("https://www.potomaceconomics.com/wp-content/uploads/2022/05/2021-State-of-the-Market-Report.pdf", row)
        # the same two sources as the battery method's own citation
        stack = src("docs", "methods", "battery_stack.md")
        self.assertIn("USD 9,000 per MWh was ERCOT's system-wide offer cap in February 2021", stack)
        self.assertIn("The cap was lowered to USD 5,000 per MWh from 1 January 2022", stack)

    def test_it_is_drawn(self):
        page = src("site", "app", "learn", "problems", "[slug]", "page.tsx")
        self.assertIn("Why it matters: {q.why}", page)
        self.assertNotIn(chr(0x2014), self.p)


if __name__ == "__main__":
    unittest.main()
