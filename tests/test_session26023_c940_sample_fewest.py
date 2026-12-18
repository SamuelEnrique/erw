"""Chain 940 (session 26023, C940-484): runs/c940/sample_eye.py's --fewest draw. The script is copied into a temporary
tree (runs/c940/sample_eye.py beside its own runs/c925/extract) with a table of the generic reader's rows and a
settled file whose eye_reads say how often each row was read. No request, no model; nothing written outside the folder."""
import csv
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPT = os.path.join(ROOT, "runs", "c940", "sample_eye.py")
READER = "runs/c925/large_load_rows.py"
TABLE_COLS = ["event_id", "event_date", "mw", "status", "parties", "x_slug", "x_reader", "x_sentence_sha1",
              "x_value_as_written", "x_unit_as_written", "x_stage_words", "x_stage_basis", "x_service_date_words",
              "x_state", "x_load_kind", "x_whose", "x_measure_words"]


class TestSampleFewest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.tmp, "runs", "c940"))
        os.makedirs(os.path.join(self.tmp, "runs", "c925", "extract"))
        shutil.copy(SCRIPT, os.path.join(self.tmp, "runs", "c940", "sample_eye.py"))
        # 12 sentences: rows e0..e9 come from s0..s9; s10 and s11 give no row (the dropped side)
        self.sha = {}
        with open(os.path.join(self.tmp, "runs", "c925", "extract", "x.jsonl"), "w", encoding="utf-8") as f:
            for i in range(12):
                rec = {"slug": "x", "filed": "2026-01-01", "form": "8-K", "doc_url": "u", "context": "",
                       "sentence": f"Sentence {i} with {100 + i} MW of load."}
                f.write(json.dumps(rec) + "\n")
                self.sha[i] = hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest()
        self.table = os.path.join(self.tmp, "table")
        os.makedirs(self.table)
        with open(os.path.join(self.table, "large_load_utility_filings.csv"), "w", encoding="utf-8", newline="") as f:
            f.write("# a provenance line\n")
            w = csv.writer(f)
            w.writerow(TABLE_COLS)
            for i in range(10):
                w.writerow([f"e{i}", "2026-01-01", 100 + i, "asked", "X", "x", READER, self.sha[i],
                            str(100 + i), "MW", "", "", "", "", "", "", ""])
            # a row of another reader is never drawn
            w.writerow(["other", "2026-01-01", 5, "asked", "X", "x", "runs/c900/other.py", self.sha[10],
                        "5", "MW", "", "", "", "", "", "", ""])
        # eye reads per row: e0..e9 read 7, 1, 5, 1, 9, 3, 2, 8, 1, 4 times ("known limits" holds a space)
        self.reads = [7, 1, 5, 1, 9, 3, 2, 8, 1, 4]
        self.settled = os.path.join(self.tmp, "settled.csv")
        with open(self.settled, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["event_id", "slug", "filed", "mw", "status", "verdict", "basis", "eye_reads"])
            for i, k in enumerate(self.reads):
                w.writerow([f"e{i}", "x", "2026-01-01", 100 + i, "asked", "right", "",
                            " ".join(f"eye{j}:known limits" for j in range(k))])

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def draw(self, out, *args):
        r = subprocess.run([sys.executable, "-I", os.path.join(self.tmp, "runs", "c940", "sample_eye.py"),
                            self.table, out, *args], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stderr)
        kept = [row["event_id"] for row in csv.DictReader(open(os.path.join(out, "kept_60.csv"), encoding="utf-8"))]
        dropped = [row["sha1"] for row in csv.DictReader(open(os.path.join(out, "dropped_60.csv"), encoding="utf-8"))]
        return kept, dropped

    def test_fewest_takes_the_least_read_rows(self):
        kept, _ = self.draw(os.path.join(self.tmp, "a"), "--seed", "5", "--fewest", self.settled, "--n", "4")
        # read once: e1, e3, e8; then twice: e6
        self.assertEqual(sorted(kept[:3]), ["e1", "e3", "e8"])
        self.assertEqual(kept[3], "e6")

    def test_fewest_orders_by_reads_and_counts_spaced_verdicts(self):
        kept, _ = self.draw(os.path.join(self.tmp, "b"), "--seed", "5", "--fewest", self.settled, "--n", "10")
        counts = [self.reads[int(e[1:])] for e in kept]
        self.assertEqual(counts, sorted(counts))
        self.assertEqual(len(kept), 10)
        self.assertNotIn("other", kept)

    def test_ties_follow_the_seed_and_repeat(self):
        k1, d1 = self.draw(os.path.join(self.tmp, "c"), "--seed", "5", "--fewest", self.settled, "--n", "3")
        k2, d2 = self.draw(os.path.join(self.tmp, "d"), "--seed", "5", "--fewest", self.settled, "--n", "3")
        self.assertEqual((k1, d1), (k2, d2))
        orders = {tuple(self.draw(os.path.join(self.tmp, f"s{s}"), "--seed", str(s), "--fewest", self.settled, "--n", "3")[0])
                  for s in range(1, 9)}
        self.assertTrue(all(sorted(o) == ["e1", "e3", "e8"] for o in orders))
        self.assertGreater(len(orders), 1)

    def test_without_fewest_the_draw_is_unchanged(self):
        kept, dropped = self.draw(os.path.join(self.tmp, "e"), "--seed", "5", "--n", "4")
        import random
        rnd = random.Random(5)
        gen_ids = [f"e{i}" for i in range(10)]
        self.assertEqual(kept, rnd.sample(gen_ids, 4))
        pool = sorted([self.sha[10], self.sha[11]])
        self.assertEqual(dropped, rnd.sample(pool, 2))


if __name__ == "__main__":
    unittest.main()
