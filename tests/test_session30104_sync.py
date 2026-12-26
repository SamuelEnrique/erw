"""Session 30104 (chain 970, 26 December 2026), row C1003-12: a mend that takes rows away reaches this machine.

The daily run of 25 December 2026 dropped 18 prices of closed exchange days from eia_fuel_spot_prices. This machine's copy of the
day before had 18 rows more and the same newest day, so scripts/sync.py called it ahead: never replaced, with the advice to
upload it, which would have undone the mend. The later retrieval decides now, and the copy held here is set aside first.
No request is made; Redivis and the restore are stand-ins.
"""

import contextlib
import io
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import sync  # noqa: E402

HERE, LATER, EARLIER = "2026-12-24 15:14:10", "2026-12-25 15:28:24", "2026-12-23 15:00:00"


class TheLaterRetrievalDecides(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root, self.out = self.tmp.name, os.path.join(self.tmp.name, "output")
        os.makedirs(self.out)

    def table(self, name, days, retrieved=HERE):
        at = f",{retrieved.replace(' ', 'T')}Z" if retrieved else ""
        with open(os.path.join(self.out, name + ".csv"), "w", encoding="utf-8") as f:
            f.write("# h\nentity,ts_utc,value" + (",retrieved_at" if retrieved else "") + "\n" + "".join(f"e,{d}T00:00:00Z,1{at}\n" for d in days))

    def sync(self, cloud, at, *args):
        cov = os.path.join(self.root, "coverage.csv")
        with open(cov, "w", encoding="utf-8") as f:
            f.write("table,n_rows,license\n" + "".join(f"{t},1,public\n" for t in cloud))
        restored, said = [], io.StringIO()

        def restorer(names, lic, log):
            restored.extend(names)
            for n in names:   # as the real one: a new file under the same name
                p = os.path.join(self.out, n + ".csv")
                with open(p + ".new", "w", encoding="utf-8") as f:
                    f.write("mended\n")
                os.replace(p + ".new", p)
            return {n: (cloud[n][0], None) for n in names}

        asked = []
        with mock.patch.object(sync, "OUT", self.out), mock.patch.object(sync, "COVERAGE", cov), mock.patch.object(sync, "ROOT", self.root), \
                contextlib.redirect_stdout(said):
            code = sync.main(["--no-git", *args], cloud_reader=lambda *_: dict(cloud), restorer=restorer,
                             retrieval_reader=lambda names, lic, log: asked.extend(names) or {n: at.get(n) for n in names})
        return code, restored, said.getvalue(), asked

    def aside(self):
        d = os.path.join(self.root, "runs", "sync_aside")
        return sorted(os.listdir(d)) if os.path.isdir(d) else []

    def test_a_mended_table_with_fewer_rows_replaces_the_longer_one_which_is_kept(self):
        self.table("fuel", ["2026-09-04", "2026-09-07", "2026-12-22"])
        code, restored, said, _ = self.sync({"fuel": (2, "2026-12-22 00:00:00")}, {"fuel": LATER})
        self.assertEqual((code, restored), (0, ["fuel"]))
        self.assertIn("the later retrieval decides", said)
        self.assertNotIn("AHEAD", said)
        kept = self.aside()
        self.assertEqual(len(kept), 1)
        with open(os.path.join(self.root, "runs", "sync_aside", kept[0]), encoding="utf-8") as f:
            self.assertIn("2026-09-07", f.read(), "the row that only this machine held is still on it")

    def test_a_diverged_table_goes_by_its_retrieval_too(self):
        self.table("fuel", ["2026-09-04", "2026-09-07", "2026-12-22"])
        self.assertEqual(self.sync({"fuel": (2, "2026-12-23 00:00:00")}, {"fuel": LATER})[1], ["fuel"])

    def test_a_table_read_later_here_is_never_replaced(self):
        self.table("fuel", ["2026-09-04", "2026-12-22"])
        for there in (EARLIER, HERE, None):
            with self.subTest(there=there):
                code, restored, said, _ = self.sync({"fuel": (1, "2026-12-22 00:00:00")}, {"fuel": there})
                self.assertEqual((code, restored, self.aside()), (0, [], []))
                self.assertIn("AHEAD, not overwritten: fuel", said)

    def test_a_table_without_the_column_keeps_the_old_rule(self):
        self.table("derived", ["2026-09-04", "2026-12-22"], retrieved=None)
        self.assertEqual(self.sync({"derived": (1, "2026-12-22 00:00:00")}, {"derived": LATER})[1], [])

    def test_a_check_writes_nothing_and_a_level_table_is_not_asked_about(self):
        self.table("fuel", ["2026-09-04", "2026-12-22"])
        self.table("level", ["2026-12-22"])
        cloud = {"fuel": (1, "2026-12-22 00:00:00"), "level": (1, "2026-12-22 00:00:00")}
        code, restored, _, asked = self.sync(cloud, {"fuel": LATER}, "--check")
        self.assertEqual((code, restored, self.aside(), asked), (0, [], [], ["fuel"]))


if __name__ == "__main__":
    unittest.main()
