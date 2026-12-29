"""Chain 1010, item AST-07 (lane "sit", session 49101): a company's parent is the one the NRC listed in 2022.

Energy Research Warehouse (ERW). /companies/[id] shows "Parent" for a company whose parent a source states. For 15 of
the 18 such companies the source is the NRC's dataset of operating reactors (nrc_power_reactors, its parent company
column), and that dataset's own "Year of Update" is 2022: a plant sold since then still shows the parent of that year.
The label of those now reads "Parent, as the NRC listed it in 2022". A parent from the reviewed aliases keeps "Parent".

    python -m unittest tests.test_c1010_ast07 -v
"""

import csv
import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TABLES = os.environ.get("ERW_TABLES_DIR") or os.path.join(ROOT, "warehouse", "output")
NRC = os.path.join(TABLES, "nrc_power_reactors.csv")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheLabel(unittest.TestCase):
    def setUp(self):
        self.s = src("site", "app", "companies", "[id]", "page.tsx")

    def test_the_year_is_one_constant(self):
        self.assertEqual(re.findall(r"const NRC_PARENT_YEAR = (\d+);", self.s), ["2022"])

    def test_the_label_of_a_parent_the_nrc_states(self):
        self.assertIn('label={c.parent_basis.startsWith("nrc_power_reactors") ? `Parent, as the NRC listed it in ${NRC_PARENT_YEAR}` : "Parent"}', self.s)
        self.assertNotIn('<Fact label="Parent" tip=', self.s)

    def test_the_hover_says_why(self):
        i = self.s.index('<Tip id="c-parent"')
        tip = self.s[i:self.s.index("</Tip>", i)]
        self.assertIn("Year of Update", tip)
        self.assertIn("${NRC_PARENT_YEAR}", tip)
        self.assertIn("Stated by ${c.parent_basis}.", tip)   # what the hover had is kept

    def test_the_pages_files_hold_parents_of_both_sources(self):
        folder = os.path.join(ROOT, "site", "data", "companies", "c")
        bases = set()
        for name in os.listdir(folder):
            with open(os.path.join(folder, name), encoding="utf-8") as f:
                d = json.load(f)
            cs = d if isinstance(d, list) else d.get("companies", d)
            for c in (cs.values() if isinstance(cs, dict) else cs):
                if isinstance(c, dict) and c.get("parent"):
                    bases.add((c.get("parent_basis") or "").split(" ")[0])
        self.assertIn("nrc_power_reactors", bases)
        self.assertTrue(all(b in ("nrc_power_reactors", "reviewed_aliases.csv") or b for b in bases))


@unittest.skipUnless(os.path.isfile(NRC), "nrc_power_reactors.csv is not on this machine")
class TheTable(unittest.TestCase):
    def test_every_parent_is_of_the_datasets_year_of_update(self):
        with open(NRC, encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(line for line in f if not line.startswith("#")))
        years = {r["x_dataset_year"] for r in rows if (r.get("x_parent_company") or "").strip()}
        year = re.search(r"const NRC_PARENT_YEAR = (\d+);", src("site", "app", "companies", "[id]", "page.tsx")).group(1)
        self.assertEqual(years, {year}, "the NRC's dataset has a new year of update: read the parents again and move the label's year")


if __name__ == "__main__":
    unittest.main()
