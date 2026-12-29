"""Chain 1010, item TEA-10 (session 49101): "Who trades with whom", why two reports of one flow differ.

Energy Research Warehouse (ERW). Three closing sentences of the set said the two sides of a tie "measure the same wires
at different meters", that a quoted number says "whose meter it came from", and that comparing a region with itself
"removes the difference between the two meters". Neighbouring operators agree on one meter for each tie: the reports
differ by what was filed, not by what was measured.

Now each of the three says: "Neighbours use a common meter, so a gap is a filing not yet checked or a transfer one side
does not count." No figure changes.

    python -m unittest tests.test_c1010_tea10 -v
"""

import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
COMMON = "Neighbours use a common meter, so a gap is a filing not yet checked or a transfer one side does not count."


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TEA10(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t = src("site", "lib", "problemsets", "who-trades-with-whom.ts")

    def why(self, qid):
        q = self.t[self.t.index(f'id: "{qid}"'):]
        line = q[q.index("    why: "):]
        return line[:line.index("\n")]

    def test_the_three_closing_sentences(self):
        for qid in ("t2", "t4", "t5"):
            self.assertIn(COMMON, self.why(qid), qid)
        self.assertEqual(self.t.count("Neighbours use a common meter"), 0 + sum(1 for q in ("t2", "t4", "t5") if COMMON in self.why(q)))

    def test_no_sentence_speaks_of_two_meters(self):
        for old in ("at different meters", "whose meter it came from", "the difference between the two meters"):
            self.assertNotIn(old, self.t.replace("// chain 1010 (TEA-10): the two sides do not read different meters.", ""), old)

    def test_what_the_sentences_had_is_kept(self):
        self.assertIn("which one a number is should be said when it is quoted.", self.why("t2"))
        self.assertIn("The mean of the two hides the disagreement.", self.why("t4"))
        self.assertIn("Two reports that disagree on a level can still agree on a change", self.why("t5"))
        self.assertNotIn(chr(0x2014), self.t)


if __name__ == "__main__":
    unittest.main()
