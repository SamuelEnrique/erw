"""Chain 1010, Part 2, item BIL-13 (session 49101): /learn/bill says which of its five bills are tariffs.

Energy Research Warehouse (ERW). The page's first paragraph said it "builds five real bills line by line from the
utilities' own tariffs". Three are tariffs (PG&E, SCE, SDG&E). The two Texas bills carry the wires companies' delivery
tariffs, but their energy charge is set by no tariff: it is the charge at which the bill equals the average price Texas
homes paid. The paragraph now says "five bills line by line, three from the utilities' own tariffs and two on Texas's
average price", and each Texas card says the same of its energy charge.

    python -m unittest tests.test_c1010_bil13 -v
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from c1010_bill_page import CAN_DRAW, ROOT, drawn, outside_a_fold, words  # noqa: E402

SENTENCE = "five bills line by line, three from the utilities' own tariffs and two on Texas's average price"


@unittest.skipUnless(CAN_DRAW, "node or site/node_modules is not on this copy")
class TheSentence(unittest.TestCase):
    def test_it_is_drawn_outside_a_fold(self):
        page, code, log = drawn()
        self.assertEqual(code, 0, log)
        text = words(page)
        self.assertIn("This page builds " + SENTENCE, text)
        self.assertNotIn("five real bills", text)
        at = page.index("data-bill-intro")
        self.assertTrue(outside_a_fold(page, at))
        self.assertLess(at, page.index("The default bills"))                 # in the page's first paragraph, above the cards

    def test_the_paragraph_keeps_what_it_had(self):
        text = words(drawn()[0])
        for kept in ("a PG&E, an SCE and an SDG&E home in California", "Oncor's and in CenterPoint's area of Texas", "how much of each is the wholesale price of energy"):
            self.assertIn(kept, text, kept)

    def test_each_texas_card_says_what_its_energy_charge_is(self):
        text = words(drawn()[0])
        for wires in ("Oncor's", "CenterPoint's"):
            self.assertIn("(the labelled default): no tariff sets it, because the home buys its power from a retailer it chooses. It is the charge at which this bill "
                          f"equals the average price Texas homes paid (EIA, July 2026); the delivery lines are {wires} own tariff.", text, wires)


class TheNote(unittest.TestCase):
    def test_the_method_note_says_it(self):
        with open(os.path.join(ROOT, "docs", "methods", "bill.md"), encoding="utf-8") as f:
            note = " ".join(f.read().split())
        self.assertIn(SENTENCE, note)
        self.assertIn("no tariff sets the energy charge", note)


if __name__ == "__main__":
    unittest.main()
