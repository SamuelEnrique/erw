"""Session 23006 (chain 910): the word "cleared" as a facility's status (warehouse/datacenters/facility_fields.py,
STATUS_WORDS), item 4 of docs/reviews/extraction-read-2026-12-14/facilities_60.md. A bare "cleared" read "trees were
cleared" as permitted; the word now counts only where a body or a purpose follows it ("cleared by", "cleared for",
"cleared to").

Every sentence below is MADE UP for this test (no site, county or company named here exists); no warehouse table is
read, no request is made, no environment variable is set. The rule is read by a new extraction only
(warehouse/datacenters/extract.py): this test changes and reads no stored row.

    .venv/Scripts/python.exe -m pytest -q tests/test_session23006_facility_cleared.py
"""

import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
p = os.path.join(ROOT, "warehouse", "datacenters")
if p not in sys.path:
    sys.path.insert(0, p)

import facility_fields as ff  # noqa: E402


class Cleared(unittest.TestCase):
    def test_land_cleared_is_no_status(self):
        for words in ("Neighbors say trees were cleared at the Made-Up Hollow data center site",
                      "Forty acres cleared, residents of Made-Up County ask what comes next",
                      "the land was cleared last spring",
                      "Brush cleared; no permit on file for the Made-Up Ridge campus"):
            self.assertEqual(ff.status_from_words(words), ("", ""), words)

    def test_cleared_by_a_body_or_for_a_purpose_is_permitted(self):
        """Permitted before the patch too; the span now holds the word that follows."""
        for words, span in (("Made-Up Ridge data center cleared by the commission", "cleared by"),
                            ("Made-Up Hollow campus cleared for construction", "cleared for"),
                            ("Developer cleared to build 300 MW campus in Made-Up County", "cleared to"),
                            ("Project CLEARED BY county board", "CLEARED BY")):
            self.assertEqual(ff.status_from_words(words), ("permitted", span), words)

    def test_the_other_words_for_permitted_are_as_before(self):
        for words, span in (("county approves rezoning for data center", "approves"),
                            ("the board approved the Made-Up Ridge campus", "approved"),
                            ("permit granted for the campus", "granted"),
                            ("site rezoned for a data center", "rezoned")):
            self.assertEqual(ff.status_from_words(words), ("permitted", span), words)

    def test_the_order_of_the_statuses_is_as_before(self):
        """A status earlier in the list still wins over cleared."""
        self.assertEqual(ff.status_from_words("campus cleared for construction, then cancelled")[0], "cancelled")
        self.assertEqual(ff.status_from_words("cleared by the commission after it broke ground")[0], "under_construction")

    def test_a_later_word_is_read_where_cleared_no_longer_is(self):
        # before the patch this was permitted (the bare word)
        self.assertEqual(ff.status_from_words("trees were cleared; developer plans a campus"), ("announced", "plans"))

    def test_only_the_one_pattern_changed(self):
        self.assertEqual([s for s, _ in ff.STATUS_WORDS],
                         ["cancelled", "operating", "under_construction", "permitted", "applied", "announced"])
        permitted = dict(ff.STATUS_WORDS)["permitted"]
        self.assertIn(r"\bcleared (?:by|for|to)\b", permitted)
        self.assertNotIn(r"\bcleared\b", permitted)


if __name__ == "__main__":
    unittest.main()
