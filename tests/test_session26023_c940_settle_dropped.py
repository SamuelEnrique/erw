"""Chain 940 (session 26023, C940-321): the rules of runs/c940/settle_dropped.py, which settles one verdict for every
dropped sentence an eye read drew. Each case builds eye reads in a temporary folder (the module's ROOT and OUT point
there) and a table naming the sentences that give a row. No request, no model; nothing written outside the folder."""
import csv
import importlib.util
import io
import os
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
spec = importlib.util.spec_from_file_location("c940_settle_dropped", os.path.join(ROOT, "runs", "c940", "settle_dropped.py"))
SD = importlib.util.module_from_spec(spec)
spec.loader.exec_module(SD)

SAMPLE_COLS = ["n", "sha1", "slug", "filed", "doc_url"]


def write(path, cols, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        w.writerows(rows)


class TestSettleDropped(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.old = (SD.ROOT, SD.OUT, SD.HAND)
        SD.ROOT = self.tmp
        SD.OUT = os.path.join(self.tmp, "settled_dropped.csv")
        SD.HAND = [("known limits", "a listed kind", "dddd")]
        self.table = os.path.join(self.tmp, "table")
        os.makedirs(self.table)

    def tearDown(self):
        SD.ROOT, SD.OUT, SD.HAND = self.old
        shutil.rmtree(self.tmp)

    def eye(self, name, verdicts):
        """verdicts: [(sha1, verdict)], written as dropped_60_sample.csv and n,verdict,note."""
        d = os.path.join(self.tmp, "runs", "c940", name)
        write(os.path.join(d, "dropped_60_sample.csv"), SAMPLE_COLS,
              [[i, s, "x", "2026-01-01", "u"] for i, (s, _) in enumerate(verdicts, 1)])
        write(os.path.join(d, "dropped_60.csv"), ["n", "verdict", "note"],
              [[i, v, ""] for i, (_, v) in enumerate(verdicts, 1)])

    def settle(self, rowed=()):
        with open(os.path.join(self.table, "large_load_utility_filings.csv"), "w", encoding="utf-8", newline="") as f:
            f.write("# a provenance line\n")
            w = csv.writer(f)
            w.writerow(["event_id", "x_sentence_sha1"])
            for i, s in enumerate(rowed):
                w.writerow([f"e{i}", s])
        old_argv = sys.argv
        sys.argv = ["settle_dropped.py", self.table]
        try:
            with redirect_stdout(io.StringIO()):
                self.assertEqual(SD.main(), 0)
        finally:
            sys.argv = old_argv
        return {r["sha1"]: r for r in csv.DictReader(open(SD.OUT, encoding="utf-8"))}

    def test_newest_read_wins_by_number_not_by_name(self):
        self.eye("eye9", [("aaaa", "right")])
        self.eye("eye10", [("aaaa", "known limits")])  # "eye10" sorts before "eye9" as text
        s = self.settle()
        self.assertEqual(s["aaaa"]["verdict"], "known limits")
        self.assertEqual(s["aaaa"]["reads"], "eye9:right; eye10:known limits")

    def test_newest_fault_whose_sentence_gives_a_row_is_mended(self):
        self.eye("eye1", [("bbbb", "wrong")])
        s = self.settle(rowed=["bbbb"])
        self.assertEqual(s["bbbb"]["verdict"], "mended")
        self.assertIn("gives a row on table", s["bbbb"]["basis"])

    def test_newest_fault_whose_sentence_gives_no_row_stays(self):
        self.eye("eye1", [("bbbb", "wrong")])
        self.assertEqual(self.settle()["bbbb"]["verdict"], "wrong")

    def test_right_sentence_that_gives_a_row_now(self):
        self.eye("eye1", [("cccc", "right")])
        self.assertEqual(self.settle(rowed=["cccc"])["cccc"]["verdict"], "a row now")

    def test_hand_entry_wins_by_prefix(self):
        self.eye("eye1", [("dddd0123", "right")])
        self.eye("eye2", [("dddd0123", "right")])
        s = self.settle()
        self.assertEqual(s["dddd0123"]["verdict"], "known limits")
        self.assertTrue(s["dddd0123"]["basis"].startswith("settled by hand: "))

    def test_blank_verdict_not_counted(self):
        self.eye("eye1", [("eeee", "right")])
        self.eye("eye2", [("eeee", "")])
        s = self.settle()
        self.assertEqual(s["eeee"]["reads"], "eye1:right")

    def test_reads_with_their_own_sha1_column(self):
        d = os.path.join(self.tmp, "runs", "c940", "eye3")
        write(os.path.join(d, "dropped_60.csv"), ["sha1", "slug", "filed", "doc_url", "verdict", "note"],
              [["ffff", "x", "2026-01-01", "u", "right", ""]])
        self.assertEqual(self.settle()["ffff"]["verdict"], "right")

    def test_lengths_that_differ_skip_the_read(self):
        self.eye("eye1", [("gggg", "right")])
        d = os.path.join(self.tmp, "runs", "c940", "eye2")
        write(os.path.join(d, "dropped_60_sample.csv"), SAMPLE_COLS, [[1, "gggg", "x", "2026-01-01", "u"]])
        write(os.path.join(d, "dropped_60.csv"), ["n", "verdict", "note"], [[1, "wrong", ""], [2, "right", ""]])
        self.assertEqual(self.settle()["gggg"]["reads"], "eye1:right")


class TestSettledDroppedFile(unittest.TestCase):
    """The committed docs/state/c940/settled_dropped.csv: one row a sentence, and every hand entry used."""

    def test_file(self):
        p = os.path.join(ROOT, "docs", "state", "c940", "settled_dropped.csv")
        rows = list(csv.DictReader(open(p, encoding="utf-8")))
        self.assertEqual(len(rows), len({r["sha1"] for r in rows}))
        self.assertTrue({r["verdict"] for r in rows} <= {"right", "known limits", "mended", "a row now", "not sure", "wrong", "not right"})
        for verdict, _, ids in SD.HAND:
            for i in ids.split():
                hit = [r for r in rows if r["sha1"].startswith(i)]
                self.assertEqual(len(hit), 1, i)
                self.assertEqual(hit[0]["verdict"], verdict, i)


if __name__ == "__main__":
    unittest.main()
