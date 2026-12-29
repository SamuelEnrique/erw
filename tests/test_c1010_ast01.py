"""Chain 1010, item AST-01 (lane "sit", session 49101): a company's MW are a filer's, not a corporate group's.

Energy Research Warehouse (ERW). /companies/[id] said a company "operates N MW of power plants". The N is what one name
files with EIA as the operator; other companies of the same group file under their own names and are rows of their own.
The page now says so, and /companies says above its table that a row is a name that files with EIA and not a group.
The new words type no figure.

    python -m unittest tests.test_c1010_ast01 -v
"""

import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheCompanyPage(unittest.TestCase):
    def setUp(self):
        s = src("site", "app", "companies", "[id]", "page.tsx")
        i = s.index('data-company-line="1"')
        self.line = s[i:s.index("leadRows(", i)]

    def test_the_operator_is_a_filer(self):
        self.assertIn(' that files with EIA as the operator of <K c={c} col="plants_mw"', self.line)
        self.assertIn("</K> MW of power plants", self.line)
        self.assertNotIn(" that operates <K", self.line)

    def test_the_group_is_not_counted(self):
        words = "Other companies of its group file under their own names and are not counted here."
        self.assertIn(words, self.line)
        # after the sentence that holds the MW, and only where the company has plants
        self.assertLess(self.line.index("MW of power plants"), self.line.index(words))
        self.assertIn('data-group-not-counted="1"', self.line)

    def test_the_figures_keep_their_keys(self):
        self.assertIn('<K c={c} col="plants_mw"', self.line)
        self.assertIn('<K c={c} col="planned_mw"', self.line)


class TheList(unittest.TestCase):
    def setUp(self):
        self.s = src("site", "app", "companies", "page.tsx")

    def test_a_row_is_a_name(self):
        m = re.search(r'<span data-row-is-a-name="1">([^<]+)</span>', self.s)
        self.assertIsNotNone(m)
        self.assertEqual(m.group(1).replace("&apos;", "'"), "A row is a name that files with EIA, not a corporate group: one group's plants can stand under dozens of rows.")
        self.assertIsNone(re.search(r"\d", m.group(1)))   # no figure is typed

    def test_it_is_drawn_above_the_table_with_the_footprint_rule(self):
        i = self.s.index('data-footprint-rule="1"')
        p = self.s[i:self.s.index("</p>", i)]
        self.assertIn('data-row-is-a-name="1"', p)
        self.assertIn("Footprint MW is the sum of what a company operates, owns, plans and has in the queue.", p)


if __name__ == "__main__":
    unittest.main()
