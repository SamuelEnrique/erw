"""Session 14000 (chain 800, review page question 18, its default): "Datacenters" for the page at /cost-of-power.

Energy Research Warehouse (ERW). The header, the start page and the mockups call the page "Datacenters"; its browser tab,
its method note's first lines, the All grids view's CSV heads and two Research cards still said "What a datacenter
pays", and the cards said both "the All grids tab" and "the All grids view". Words only: no figure changed. No network,
no model, no build.

    python -m unittest tests.test_session14000_datacenters_name -v
"""

import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class TheName(unittest.TestCase):
    def test_the_tab_title(self):
        self.assertIn('export const metadata: Metadata = { title: "Datacenters" };', src("site", "app", "cost-of-power", "page.tsx"))

    def test_the_method_notes_first_lines(self):
        lines = src("docs", "methods", "datacenter_cost.md").splitlines()
        self.assertEqual(lines[0], "# Datacenters")
        self.assertTrue(lines[4].startswith('The method of the page `/cost-of-power` ("Datacenters";'), lines[4])

    def test_the_all_grids_csv_heads(self):
        v = src("site", "app", "cost-of-power", "AllGridsView.tsx")
        self.assertIn('`Energy Research Warehouse (ERW): the All grids view of /cost-of-power ("Datacenters"), ${sitingHref(x)}`', v)
        self.assertIn('`Energy Research Warehouse (ERW): the ERCOT nodes of the All grids view of /cost-of-power ("Datacenters"), ', v)
        self.assertEqual(v.count("What a datacenter pays"), 1)   # session 700's comment, the history, alone

    def test_the_two_cards_and_their_files_agree(self):
        gen = src("site", "scripts", "siting-card.mjs")
        for cid in ("siting_gigawatt", "siting_flexible"):
            card = json.loads(src("site", "data", "findings", f"{cid}.json"))
            words = json.dumps(card)
            self.assertNotIn("What a datacenter pays", words, cid)
            self.assertNotIn("All grids tab", words, cid)
            self.assertIn("the All grids view", card["source_line"])
            # the CSV's header is the card's csv_header, line for line
            csv = src("site", "public", "findings", f"{cid}.csv").splitlines()
            self.assertEqual(csv[:len(card["csv_header"])], [f"# {h}" for h in card["csv_header"]], cid)
            self.assertEqual(card["csv_sha256"], "")
        # the generator writes the same words
        self.assertEqual(gen.count('the All grids view of "Datacenters" ('), 2)
        self.assertEqual(gen.count('the All grids view of \\"Datacenters\\", from') + gen.count('the All grids view of "Datacenters", from'), 2)
        self.assertEqual(gen.count("(the All grids view); method docs/methods/siting.md"), 2)


if __name__ == "__main__":
    unittest.main()
