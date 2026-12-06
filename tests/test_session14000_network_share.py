"""Session 14000 (chain 800, review page question 16, its default): the Network panel's share line in a reviewer's view.

Energy Research Warehouse (ERW). For any request but the internal view's, a held grid's node (NYIS, ISNE, MISO, PJM)
loses its operator label (site/lib/heldnodes.ts), so its panel reached the words for a grid whose demand is not held:
"which the warehouse holds for the seven ISO grids only", untrue for those four. A reviewer is now told ERCOT, CAISO
and SPP; the internal view's words stand. No network, no model, no build.

    python -m unittest tests.test_session14000_network_share -v
"""

import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class TheShareLine(unittest.TestCase):
    def setUp(self):
        self.n = src("site", "app", "network", "Network.tsx")

    def test_a_reviewer_reads_the_three_grids_the_view_opens(self):
        self.assertIn('export const REVIEWER_SHARE_WORDS = "Not held: a share needs the grid\'s demand, which this view gives for ERCOT, CAISO and SPP only";', self.n)
        self.assertIn('if (!s) return pick.iso ? "Not held" : reviewer ? REVIEWER_SHARE_WORDS : "Not held: a share needs the grid\'s demand, which the warehouse holds for the seven ISO grids only";', self.n)
        # the fold under the map says the same for a reviewer
        self.assertIn('(ba_supply_monthly) {reviewer ? "gives this view for ERCOT, CAISO and SPP only" : "holds for the seven ISO grids only"}.</p>', self.n)

    def test_reviewer_is_the_reviewers_view_and_never_the_internal(self):
        self.assertIn("const reviewer = useReviewer() && !internal;", self.n)
        # no held grid named in the reviewer's words
        words = "Not held: a share needs the grid's demand, which this view gives for ERCOT, CAISO and SPP only"
        for held in ("PJM", "MISO", "NYISO", "ISO-NE", "seven"):
            self.assertNotIn(held, words)


if __name__ == "__main__":
    unittest.main()
