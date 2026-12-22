"""Session 30040 (chain 970, rows C990-37 and 41): a company's line is a sentence, its names stand once, the open tools in groups."""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheCompanyPage(unittest.TestCase):
    def setUp(self):
        self.s = src("site", "app", "companies", "[id]", "page.tsx")

    def test_the_line_is_a_sentence_whose_figures_carry_their_keys(self):
        i = self.s.index('data-company-line="1"')
        line = self.s[i:self.s.index("leadRows(", i)]
        self.assertIn('<K c={c} col="plants_mw"', line)
        self.assertIn('<K c={c} col="planned_mw"', line)
        self.assertNotIn("c.segment", line)

    def test_every_kind_of_the_builder_reads_as_a_subject(self):
        kinds = re.findall(r'"([^"]+)"', re.search(r"KIND_ORDER = \[([^\]]+)\]", src("site", "lib", "companydb.ts")).group(1))
        words = dict((k.strip(), v) for k, v in re.findall(r'"?([\w ]+?)"?: "(An? [^"]+)"', re.search(r"const KIND_WORDS[^=]*= \{(.+?)\};", self.s).group(1)))
        for k in kinds:
            self.assertTrue(k in words or k in ("regulator", "utility", "developer", "operator", "power marketer"), k)

    def test_a_name_stands_once(self):
        self.assertIn("m.set(n, [...(m.get(n) ?? []), rest])", self.s)
        self.assertIn("{names.map(([n, uses]) => <li key={n}>", self.s)


class TheInReviewPage(unittest.TestCase):
    def test_groups_only_once_many_are_open(self):
        s = src("site", "app", "in-review", "page.tsx")
        self.assertIn("const GROUPED_ABOVE = 8;", s)
        self.assertIn("{live.length > GROUPED_ABOVE ? null : live.map(entry)}", s)
        self.assertIn("filter((p) => live.includes(p))", s)


if __name__ == "__main__":
    unittest.main()
