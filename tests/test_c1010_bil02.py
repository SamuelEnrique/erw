"""Chain 1010, Part 2, item BIL-02 (session 49101): the car game says the yearly road fee is not counted.

Energy Research Warehouse (ERW). /play/ev answers "yes" or "no" on the cars' prices and their fuel alone and lists what
it leaves out. A yearly fee that a state adds to an EV's registration for the roads was not in that list. It is now, in
the sentence beside the answer (outside any fold), in the decisions row and in the method note. Two fees are given as
examples, each read on 29 December 2026 at the Energy Department's Alternative Fuels Data Center and linked. The list's
"most states" and "about $50 to $275" were not reproduced at a source this reader may open, so the page prints no count
and no range.

    python -m unittest tests.test_c1010_bil02 -v
"""

import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheSentence(unittest.TestCase):
    def test_the_answer_names_the_road_fee(self):
        game = src("site", "app", "play", "ev", "EvGame.tsx")
        p = re.search(r"<p [^>]*data-ev-answer=.*?</p>", game, re.S).group(0)
        self.assertIn("the yearly road fee a state may charge an EV", p)
        self.assertIn("are not counted.", p)
        for kept in ("Repairs", "insurance", "a home charger", "state incentives", "what each car sells for"):
            self.assertIn(kept, p, kept)                                  # what the sentence had stays

    @unittest.skipUnless(NODE, "node is not installed")
    @unittest.skipUnless(os.path.isdir(os.path.join(SITE, "node_modules")), "site/node_modules is not on this copy")
    def test_it_is_drawn_beside_the_answer_outside_a_fold(self):
        r = subprocess.run([NODE, "--import", "./scripts/tsx-register.mjs", "scripts/test-ev-game-render.mjs"], cwd=SITE, capture_output=True, text=True,
                           encoding="utf-8", timeout=600)
        self.assertEqual(r.returncode, 0, r.stdout[-2500:] + r.stderr[-800:])
        self.assertIn("the answer's sentence names the yearly road fee among what is not counted, outside a fold", r.stdout)


class TheRowAndTheNote(unittest.TestCase):
    def test_the_decisions_row_gives_two_read_examples_with_links(self):
        row = re.search(r'\{ key: "left-out",.*?\},', src("site", "app", "play", "ev", "Decisions.tsx"), re.S).group(0)
        self.assertIn("the yearly road fee a state may charge an EV", row)
        self.assertIn("registration fees", row)                           # kept
        for words in ("$214.50", "https://afdc.energy.gov/laws/11265", "$150", "https://afdc.energy.gov/laws/12141", "29 December 2026"):
            self.assertIn(words, row, words)

    def test_no_count_and_no_range_is_printed_unread(self):
        for name in ("EvGame.tsx", "Decisions.tsx"):
            text = src("site", "app", "play", "ev", name)
            self.assertNotIn("most states charge", text, name)
            self.assertIsNone(re.search(r"\$50 to \$2\d\d", text), name)

    def test_the_method_note(self):
        note = src("docs", "methods", "ev_game.md")
        for words in ("the yearly road fee a state may charge an EV", "not reproduced"):
            self.assertIn(words, note, words)
        self.assertNotIn(chr(0x2014), note)


if __name__ == "__main__":
    unittest.main()
