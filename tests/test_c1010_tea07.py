"""Chain 1010, item TEA-07 (session 49101): what the commonest fuel sets, and what it does not.

Energy Research Warehouse (ERW). "Know your grid", question 2 (the share of each grid's generation from natural gas)
closed with "The fuel that runs most often sets both the price and the emissions of a grid's power." The price half is
untrue: in a market the price of an hour is set by the last plant needed in it, whatever fuel makes most of the power.

It now reads: "The fuel that makes most of the power sets much of a grid's emissions. The price is another matter: the
last plant needed in each hour sets it." The dated editions keep what they printed.

    python -m unittest tests.test_c1010_tea07 -v
"""

import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TEA07(unittest.TestCase):
    NEW = ("The fuel that makes most of the power sets much of a grid's emissions. The price is another matter: the last plant "
           "needed in each hour sets it.")
    OLD = "The fuel that runs most often sets both the price and the emissions of a grid's power."

    def test_question_two_closes_with_the_new_words(self):
        p = src("site", "lib", "problems.ts")
        a2 = p[p.index('id: "a2"'):p.index('id: "a2"') + 2500]
        why = a2[a2.index("why:"):a2.index("why:") + 400]
        self.assertIn(self.NEW, why)

    def test_the_untrue_half_is_gone_from_the_live_sets(self):
        self.assertNotIn(self.OLD, src("site", "lib", "problems.ts"))
        folder = os.path.join(ROOT, "site", "lib", "problemsets")
        for name in os.listdir(folder):
            self.assertNotIn("sets both the price and the emissions", src("site", "lib", "problemsets", name), name)

    def test_the_dated_editions_keep_what_they_printed(self):
        for day in ("2026-10-15", "2026-11-20", "2026-11-21"):
            self.assertIn(self.OLD, src("site", "data", "problem_editions", day + ".json"), day)


if __name__ == "__main__":
    unittest.main()
