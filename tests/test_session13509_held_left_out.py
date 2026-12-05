"""Session 13509 (chain 805, the long run of 5 December 2026): the Python loop names the held grids a read left out, as the
site's query does since session 13502 (site/lib/chat/heldrows.ts heldGridsLeftOut). Asked for NYISO and ISO-NE, Ask read
iso_trader_daily and wrote that it "holds no NYISO rows" (hard cases h03 and h04): false, they are held for a license."""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "chat"))
sys.path.insert(0, os.path.join(ROOT, "warehouse"))

import license_hold as hold  # noqa: E402

NOTE = ("the rows of ISO-NE and NYISO in iso_trader_daily are held for a license (\"license needed\") and are left out of this "
        "result; MISO's rows are left out too: MISO is paused while its terms are reviewed. Never say that the table holds no "
        "rows for these grids: say that their rows are held")


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class HeldGridsLeftOut(unittest.TestCase):
    def test_iso_trader_daily(self):
        lo = hold.held_grids_left_out("iso_trader_daily")
        self.assertEqual(lo["grids"], ["ISO-NE", "NYISO", "MISO"])
        self.assertEqual(lo["note"], NOTE)

    def test_other_tables(self):
        for t in ("ercot_interconnection_queue", "no_such_table", "datacenter_projects"):
            self.assertIsNone(hold.held_grids_left_out(t), t)

    def test_same_words_as_the_site(self):
        ts = src("site", "lib", "chat", "heldrows.ts")
        for w in ("are held for a license", "and are left out of this result", "MISO's rows are left out too: MISO is paused while its terms are reviewed",
                  "Never say that the table holds no rows for these grids: say that their rows are held"):
            self.assertIn(w, ts)
            self.assertIn(w, src("warehouse", "chat", "license_hold.py"))

    def test_query_carries_it(self):
        py = src("warehouse", "chat", "tools.py")
        self.assertIn('left_out = None if (entity or not held_on) else hold.held_grids_left_out(table)', py)
        self.assertIn('out["held_grids_left_out"] = left_out', py)


if __name__ == "__main__":
    unittest.main()
