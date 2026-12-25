"""Session 30102 (chain 970): archive.py settle archives again the rows a rebuild gives wrongly, by hand and only those.

Energy Research Warehouse (ERW). warehouse/archive/archive.py, settle; warehouse/archive/README.md. Local files only, in
temporary directories. The rows are small test fixtures, not data values."""
import os
import re
import unittest
from unittest import mock

import test_session30101_archive_goes_back as g
from test_archive import A, R, T1, T2, T3, T4

NAME = g.DERIVED
KEPT = "2026-09-28T11:00:00Z"


class Settle(g.GoesBack):
    # the tests of the class before run in their own file
    for _n in [n for n in dir(g.GoesBack) if n.startswith("test_")]:
        locals()[_n] = None
    del _n

    def corrected(self):
        """100, corrected to 50 and back to 100 and again to 50, every row with the time it was first read."""
        for when, v in ((T1, "50"), (T2, "100"), (T3, "50")):
            self.put(NAME, g.t(("2026-10", "7", KEPT), ("2026-11", v, KEPT)))
            self.run_at(when)

    def test_a_correction_that_keeps_its_time_needs_settle(self):
        self.corrected()
        self.assertEqual(self.values(NAME)["2026-11"], 100)          # the daily rule cannot tell it from a stale copy
        before = self.lines(NAME)
        self.assertEqual(A.settle([NAME], False, now=T4), 0)
        self.assertEqual((self.lines(NAME), self.values(NAME)["2026-11"]), (before, 100))   # shown, not written
        self.assertEqual(A.settle([NAME], False, True, now=T4), 0)
        self.assertEqual(self.lines(NAME), before + 1)
        self.assertEqual(self.values(NAME), {"2026-10": 7, "2026-11": 50})
        self.assertEqual(int(A.differing(NAME, False)[3].sum()), 0)
        self.assertEqual(A.settle([NAME], False, True, now=T4), 0)
        self.assertEqual(self.lines(NAME), before + 1)               # settled: nothing more to write

    def test_a_row_read_later_elsewhere_is_left(self):
        self.put(NAME, g.t(("2026-11", "50", KEPT)))
        self.run_at(T1)
        self.put(NAME, g.t(("2026-11", "60", "2026-09-29T11:00:00Z")))
        self.run_at(T2)
        self.put(NAME, g.t(("2026-11", "50", KEPT)))                 # this machine is behind
        off, later = A.differing(NAME, False)[3:]
        self.assertEqual((int(off.sum()), int(later.sum())), (0, 1))
        A.settle([NAME], False, True, now=T3)
        self.assertEqual(self.values(NAME)["2026-11"], 60)

    def test_a_table_is_named_whole(self):
        self.corrected()
        before = self.lines(NAME)
        A.settle(["iso_curtailment"], False, True, now=T4)
        A.settle(None, False, True, now=T4)
        self.assertEqual(self.lines(NAME), before)

    def test_apply_takes_the_data_lock(self):
        src = open(os.path.join(os.path.dirname(A.__file__), "archive.py"), encoding="utf-8").read()
        self.assertTrue(re.search(r'args\.command == "settle" and args\.apply\):.*\n(.*\n){0,3}\s+lock\.require', src))
