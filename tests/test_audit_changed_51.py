"""Session 11412 (docs/reviews/changed-since-audit-2026-11-28.md, finding 51): the Network view's method note, read
at /data/methods/grid_network, said the files of a past day and of the June 2025 story "still carry" NYISO's and
ISO-NE's prices, and named ISNE, MISO and NYIS among the grids whose outer ring the replay draws. Since done-line
request 576 (commit 8fcf85de3, 26 November 2026) the builders skip a held grid: the public files' hub prices are
CISO's, ERCO's, MISO's and SWPP's only, and no view draws MISO's (paused), NYISO's or ISO-NE's (held). Words only:
the note and a code comment; no figure moves."""
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheFilesCarryNoHeldPrice(unittest.TestCase):
    def test_no_public_network_file_carries_nyiso_or_isone_prices(self):
        d = os.path.join(ROOT, "site", "public", "network")
        seen = set()
        for name in os.listdir(d):
            if not name.endswith(".json"):
                continue
            with open(os.path.join(d, name), encoding="utf-8") as f:
                hp = json.load(f).get("hub_prices")
            if isinstance(hp, dict):
                self.assertNotIn("NYIS", hp, name)
                self.assertNotIn("ISNE", hp, name)
                seen |= set(hp)
        self.assertTrue(seen <= {"CISO", "ERCO", "MISO", "SWPP"}, seen)


class TheNoteSaysSo(unittest.TestCase):
    def setUp(self):
        self.note = read("docs", "methods", "grid_network.md")

    def test_the_old_words_are_gone(self):
        self.assertNotIn("still carry the prices is data request 576", self.note)
        self.assertNotIn("in the replay, for CISO, ERCO, ISNE, MISO, NYIS, SWPP", self.note)

    def test_the_new_words_say_what_the_files_hold(self):
        self.assertIn("in the replay, for CISO, ERCO and SWPP, CISO and SWPP from 2 September 2024", self.note)
        self.assertIn("they no\n  longer carry NYISO's or ISO-NE's", self.note)
        self.assertIn("the files' hub prices are CISO's, ERCO's, MISO's and SWPP's", self.note)
        # the older pin of session 11000 still holds
        self.assertIn("data request 576", self.note)

    def test_the_code_comment_follows(self):
        lib = read("site", "lib", "networkV3.ts")
        self.assertNotIn("still carry them (data request 576)", lib)
        self.assertIn("carried them until done-line request 576", lib)


if __name__ == "__main__":
    unittest.main()
