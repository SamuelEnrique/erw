"""Chain 1010, item BIL-12 (session 49101): the car game names a rate made for EV owners, not an ordinary one.

Energy Research Warehouse (ERW). /play/ev prices charging at home at the state's average price. The source line of
that choice said "A rate made for EV owners can be lower at night" and then gave PG&E's E-TOU-C, which is not a rate
for EV owners and is dearer off-peak (36.757 and 39.940 cents) than California's average (29.75).

Now it says: "A rate made for EV owners can be lower at night: PG&E's EV2-A was 22.558 cents from midnight to 3 p.m.
as of 1 June 2026", with the schedule's address and the day it was read, and keeps E-TOU-C's two rates as the
ordinary rate they are. The figure was read in PG&E's Schedule EV2 on 29 December 2026 (docs/methods/ev_game.md).

    python -m unittest tests.test_c1010_bil12 -v
"""

import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
SENTENCE = "A rate made for EV owners can be lower at night: PG&E's EV2-A was 22.558 cents from midnight to 3 p.m. as of 1 June 2026"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class BIL12(unittest.TestCase):
    def test_the_sentence_and_what_the_line_had(self):
        d = src("site", "app", "play", "ev", "Decisions.tsx")
        self.assertIn(SENTENCE, d)
        self.assertNotIn("can be lower at night: PG&E's E-TOU-C", d)                     # the ordinary rate is no longer the example
        self.assertIn("E-TOU-C, is dearer off-peak: its total rate was 36.757 cents in winter and 39.940 in summer as read on 30 September 2026", d)   # kept
        self.assertIn("against California's average of 29.75 in August 2026", d)       # kept
        self.assertIn("https://www.pge.com/tariffs/assets/pdf/tariffbook/ELEC_SCHEDS_EV2%20(Sch).pdf", d)
        self.assertLess(22.558, 29.75)                                                    # "lower" is true of the figures named

    def test_the_note_says_where_it_was_read(self):
        n = src("docs", "methods", "ev_game.md")
        for words in ("Electric Schedule EV2", "effective June 1, 2026", "$0.22558 a kWh", "is midnight to 3 p.m.", "read on 29 December 2026"):
            self.assertIn(words, n, words)

    # the whole suite's clean copy holds no site/node_modules (the suite runs before npm ci there, as on GitHub), and the
    # loader needs the site's packages: this test then skips, as the chain's other drawn tests do
    @unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules")), "node or site/node_modules is not on this copy")
    def test_a_visitor_is_shown_it(self):
        js = ("const { EV_DECISIONS } = await import('./app/play/ev/Decisions.tsx'); const { publicSource } = await import('./lib/publicwords.ts');"
              "console.log(JSON.stringify(publicSource(EV_DECISIONS.find((d) => d.key === 'home-price').source)));")
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/problem-sets-register.mjs", "--input-type=module", "-e", js], cwd=SITE,
                           capture_output=True, text=True, encoding="utf-8", timeout=120)
        self.assertEqual(r.returncode, 0, r.stderr[-800:])
        self.assertIn(SENTENCE, r.stdout)

    def test_no_em_dash(self):
        self.assertNotIn(chr(0x2014), src("site", "app", "play", "ev", "Decisions.tsx"))


if __name__ == "__main__":
    unittest.main()
