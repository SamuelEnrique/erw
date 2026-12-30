"""Session 30101 (chain 970): a value that goes back to an earlier one is archived again, and a stale copy is not.

Energy Research Warehouse (ERW). warehouse/archive/archive.py, gone_back; warehouse/archive/README.md. Local files only, in
temporary directories. The rows are small test fixtures, not data values."""
import os
from unittest import mock

import numpy as np
import pandas as pd

from test_archive import A, R, T1, T2, T3, T4, ArchiveTest as Base, slurp

DERIVED = "iso_curtailment_monthly"   # a rolling-window table
PLAIN = "test_monthly"                # one that can lose rows
COLS = ["entity", "variable", "ts_utc", "value", "retrieved_at"]


def t(*rows):
    return pd.DataFrame([["caiso:ISO", "share", f"{m}-01T00:00:00Z", v, at] for m, v, at in rows], columns=COLS)


class GoesBack(Base):
    # the tests of the base class run in their own file
    for _n in [n for n in dir(Base) if n.startswith("test_")]:
        locals()[_n] = None
    del _n

    def values(self, name):
        d = self.rebuilt(name)
        return dict(zip(d["ts_utc"].str[:7], d["value"].astype(float)))

    def lines(self, name):
        d = os.path.join(self.arch, name)
        return sum(len(A.read_month(os.path.join(d, f))) for f in sorted(os.listdir(d)))

    def forget_last(self, name):
        """The index as it was written before session 30101."""
        seen, keys, run = A.unpack_state(slurp(A.state_path(name)))
        with open(A.state_path(name), "wb") as f:
            f.write(A.pack_state(seen, keys, run))

    def there_and_back(self, name, legacy=False):
        self.put(name, t(("2019-11", "3.2", "2026-09-28T11:00:00Z"), ("2019-12", "3.3019", "2026-09-28T11:00:00Z")))
        self.run_at(T1)
        self.put(name, t(("2019-11", "3.2", "2026-09-29T11:00:00Z"), ("2019-12", "3.691", "2026-09-29T11:00:00Z")))
        self.run_at(T2)
        if legacy:
            self.forget_last(name)
        self.put(name, t(("2019-11", "3.2", "2026-09-30T11:00:00Z"), ("2019-12", "3.3019", "2026-09-30T11:00:00Z")))
        self.run_at(T3)

    def test_a_value_that_goes_back_is_archived_again(self):
        for name in (DERIVED, PLAIN):
            self.there_and_back(name)
            self.assertEqual(self.values(name), {"2019-11": 3.2, "2019-12": 3.3019})
            self.assertEqual(self.lines(name), 4)   # two rows, then December's two changes; November's once
            self.assertEqual(R.check(name, *R.rebuild(name)[1:]), [])

    def test_the_rule_before_lost_it(self):
        with mock.patch.object(A, "gone_back", lambda df, *a: np.zeros(len(df), dtype=bool)):
            self.there_and_back(DERIVED)
        self.assertEqual(self.values(DERIVED)["2019-12"], 3.691)

    def test_a_stale_copy_never_puts_an_old_value_over_a_new_one(self):
        self.put(DERIVED, t(("2019-12", "3.691", "2026-09-28T11:00:00Z")))
        self.run_at(T1)
        self.put(DERIVED, t(("2019-12", "3.3019", "2026-09-29T11:00:00Z")))
        self.run_at(T2)
        for legacy in (False, True):
            if legacy:
                self.forget_last(DERIVED)
            self.put(DERIVED, t(("2019-12", "3.691", "2026-09-28T11:00:00Z"), ("2020-01", "5.1", "2026-09-30T11:00:00Z")))
            self.run_at(T4 if legacy else T3)
            self.assertEqual(self.values(DERIVED)["2019-12"], 3.3019)

    def test_an_index_of_before_settles_once(self):
        self.there_and_back(DERIVED, legacy=True)
        self.assertEqual(self.values(DERIVED), {"2019-11": 3.2, "2019-12": 3.3019})
        self.assertEqual(self.lines(DERIVED), 5)    # both rows read again are archived once more
        self.put(DERIVED, t(("2019-11", "3.2", "2026-10-01T11:00:00Z"), ("2019-12", "3.3019", "2026-10-01T11:00:00Z")))
        self.run_at(T4)
        self.assertEqual(self.lines(DERIVED), 5)    # and never again for a new retrieval time alone

    def test_an_index_of_before_with_no_second_value_archives_nothing_again(self):
        self.put(DERIVED, t(("2019-12", "3.3", "2026-09-28T11:00:00Z")))
        self.run_at(T1)
        self.forget_last(DERIVED)
        self.put(DERIVED, t(("2019-12", "3.3", "2026-09-29T11:00:00Z"), ("2020-01", "5.1", "2026-09-29T11:00:00Z")))
        self.run_at(T2)
        self.assertEqual(self.lines(DERIVED), 2)
        self.put(DERIVED, t(("2019-12", "3.6", "2026-09-30T11:00:00Z"), ("2020-01", "5.1", "2026-09-30T11:00:00Z")))
        self.run_at(T3)
        self.put(DERIVED, t(("2019-12", "3.3", "2026-10-01T11:00:00Z"), ("2020-01", "5.1", "2026-10-01T11:00:00Z")))
        self.run_at(T4)
        self.assertEqual(self.values(DERIVED), {"2019-12": 3.3, "2020-01": 5.1})
        self.assertEqual(self.lines(DERIVED), 4)

    def test_a_large_table_of_before_is_not_archived_whole(self):
        with mock.patch.object(A, "SETTLE_MAX", 1):
            self.there_and_back(DERIVED, legacy=True)
            self.assertEqual(self.lines(DERIVED), 3)
            self.put(DERIVED, t(("2019-11", "3.2", "2026-10-01T11:00:00Z"), ("2019-12", "3.691", "2026-10-01T11:00:00Z")))
            self.run_at(T4)                         # from then on its changes are followed
            self.assertEqual(self.lines(DERIVED), 4)

    def test_a_key_held_twice_is_left_to_the_older_rule(self):
        for when, at in ((T1, "2026-09-28"), (T2, "2026-09-29"), (T3, "2026-09-30")):
            self.put(PLAIN, t(("2019-12", "1", f"{at}T11:00:00Z"), ("2019-12", "2", f"{at}T11:00:00Z")))
            self.run_at(when)
        self.assertEqual(self.lines(PLAIN), 2)

    def test_run_time(self):
        self.assertEqual(A.run_time("20261224T203155Z-local"), "2026-12-24T20:31:55Z")
        self.assertIsNone(A.run_time(""))
