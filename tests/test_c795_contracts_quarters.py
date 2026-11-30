"""The contracts page reads each quarter from its own file, with the rows of the newest file first filed later (the contracts
audit's finding 1, decided by chain 795 on 29 November 2026: docs/reviews/rulings-decided-2026-11-29.md). Energy Research
Warehouse (ERW).

1. The loader's rule (warehouse/supabase/load.py own_quarters) on a small made-up pair of files, no real figure: an own file
   is read, a late filer is kept, nothing is read twice, the window applies, a missing history fails nothing and says so.
2. The replication's rule (replication/contracts/replicate.py served), written apart from the loader's, gives the same rows.
3. The summary says which quarter rests on which file, and a load without the history keeps the live rows.
4. Measured where the two tables are in this checkout (or ERW_TABLES_DIR): counts only, the tables are internal.

    python -m pytest -q tests/test_c795_contracts_quarters.py
"""
import contextlib
import importlib.util
import io
import os
import sys
import tempfile
import unittest

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "supabase"))
import load  # noqa: E402

TABLES = os.environ.get("ERW_TABLES_DIR") or os.path.join(ROOT, "warehouse", "output")
RETRIEVED = {"ferc_eqr_contracts": "20261004T035009Z", "ferc_eqr_contracts_history": "20261005T165835Z"}
POWER = {"ENERGY", "CAPACITY", "TOLLING ENERGY"}
COLS = ["event_id", "event_date", "x_company_id", "x_contract_unique_id", "x_product_name", "x_quarter"]
NEWEST = [
    ["n1", "2024-02-01", "C1", "K1", "ENERGY", "2026_Q2"],     # before the history's quarters: kept
    ["n2", "2025-08-01", "C1", "K2", "ENERGY", "2026_Q2"],     # 2025 Q3, its contract in the own file: not read twice
    ["n3", "2025-08-02", "C1", "K3", "ENERGY", "2026_Q2"],     # 2025 Q3, first filed later: kept
    ["n4", "2025-09-02", "C1", "K4", "CAPACITY", "2026_Q2"],   # its contract is in the own file for another product: kept
    ["n5", "2026-05-01", "C1", "K5", "ENERGY", "2026_Q2"],     # the newest quarter: kept
    ["n6", "2027-01-01", "C1", "K6", "ENERGY", "2026_Q2"],     # dated after the quarter filed for: kept
    ["n7", "2025-08-01", "C2", "K2", "ENERGY", "2026_Q2"],     # another filer's contract of the same number: kept
]
HISTORY = [
    ["h1", "2025-07-02", "C1", "K7", "ENERGY", "2025_Q3"],
    ["h2", "2025-08-01", "C1", "K2", " Energy ", "2025_Q3"],   # the product compared trimmed and in capitals
    ["h3", "2025-09-30", "C1", "K4", "ENERGY", "2025_Q3"],
    ["h4", "2024-03-01", "C1", "K8", "ENERGY", "2025_Q3"],     # signed before its file's quarter: not its own quarter's row
    ["h5", "2025-08-02", "C1", "K9", "ENERGY", "2025_Q4"],     # 2025 Q3 filed again for 2025 Q4: not taken
    ["h6", "2025-11-01", "C1", "K1", "ENERGY", "2025_Q4"],
    ["h7", "2026-05-01", "C1", "K1", "ENERGY", "2026_Q2"],     # the newest quarter is the newest file's own
]
WANT = ["h1", "h2", "h3", "h6", "n1", "n3", "n4", "n5", "n6", "n7"]


def frame(rows):
    return pd.DataFrame(rows, columns=COLS, dtype=str)


def replicate():
    spec = importlib.util.spec_from_file_location("eqr_replicate", os.path.join(ROOT, "replication", "contracts", "replicate.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class TheRule(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.d.name, "h.csv")
        with open(self.path, "w", encoding="utf-8", newline="") as f:
            f.write("# a header comment\n")
            frame(HISTORY).to_csv(f, index=False)
        load.OWN_QUARTERS_NOT_READ.clear()

    def tearDown(self):
        load.OWN_QUARTERS_NOT_READ.clear()
        self.d.cleanup()

    def own(self, *a, **k):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            df = load.own_quarters(*a, **k)
        return df, out.getvalue()

    def test_own_files_and_the_late_filers(self):
        df, said = self.own(frame(NEWEST), self.path, None, chunksize=2)
        self.assertEqual(sorted(df["event_id"]), WANT)
        self.assertEqual(list(df.columns), COLS)
        self.assertIn("2025 Q3, 2025 Q4 read from their own files (4 rows) with 3 rows of the newest file signed then and first filed later; "
                      "1 rows of the newest file not read twice", said)
        self.assertEqual(load.OWN_QUARTERS_NOT_READ, {})

    def test_nothing_signed_in_a_quarter_is_lost_but_what_is_read_from_its_own_file(self):
        df, _ = self.own(frame(NEWEST), self.path)
        lost = set(r[0] for r in NEWEST) - set(df["event_id"])
        self.assertEqual(lost, {"n2"})

    def test_the_window_applies_to_the_own_files(self):
        df, _ = self.own(frame(NEWEST[1:]), self.path, "2025-08-01", chunksize=3)
        self.assertEqual(sorted(df["event_id"]), [x for x in WANT if x not in ("h1", "n1")])

    def test_a_missing_history_fails_nothing_and_says_so(self):
        df, said = self.own(frame(NEWEST), os.path.join(self.d.name, "ferc_eqr_contracts_history.csv"))
        self.assertEqual(sorted(df["event_id"]), sorted(r[0] for r in NEWEST))
        self.assertIn("NOTE ferc_eqr_contracts_history.csv is not on this machine: every quarter is read from the newest quarter's file alone, as before", said)
        # live rows of a load that had the history are kept, and the table is held, not failed
        why = load.held_reason(load.EQR, RuntimeError(load.REFUSED_OLDER + ": it has 7 rows here and 10 in Supabase"), "source")
        self.assertIn("the live rows are kept", why)
        self.assertIsNone(load.held_reason(load.EQR, RuntimeError("another failure"), "source"))
        load.OWN_QUARTERS_NOT_READ.clear()
        self.assertIsNone(load.held_reason(load.EQR, RuntimeError(load.REFUSED_OLDER + ": x"), "source"))

    def test_a_history_with_no_earlier_quarter_reads_the_newest_alone(self):
        p = os.path.join(self.d.name, "one.csv")
        frame([HISTORY[-1]]).to_csv(p, index=False)
        df, said = self.own(frame(NEWEST), p)
        self.assertEqual(len(df), len(NEWEST))
        self.assertIn("holds no quarter before the newest", said)

    def test_the_replication_reads_the_same_rows(self):
        m = replicate()

        class R:
            def __init__(self, r):
                self.id, self.day, self.filed_for = r[0], r[1], r[5]
                self.contract, self.product = r[2] + "|" + r[3], r[4].strip().upper()
        own = [R(r) for r in HISTORY if r[5] != "2026_Q2" and m.quarter_of(r[1]).replace("-", "_") == r[5]]
        got = m.served([R(r) for r in NEWEST], own, "2024-01-09")
        self.assertEqual(sorted(r.id for r in got), WANT)

    def test_the_summary_says_which_file(self):
        df, _ = self.own(frame(NEWEST), self.path)
        got = {(r["quarter"], r["file"]): r["rows"] for r in load.eqr_summary(df)["by_quarter_file"]}
        self.assertEqual(got, {("2024_Q1", "2026_Q2"): 1, ("2025_Q3", "2025_Q3"): 3, ("2025_Q3", "2026_Q2"): 3, ("2025_Q4", "2025_Q4"): 1,
                               ("2026_Q2", "2026_Q2"): 1, ("2027_Q1", "2026_Q2"): 1})


@unittest.skipUnless(all(os.path.exists(os.path.join(TABLES, t + ".csv")) for t in RETRIEVED), "the two internal tables are not in this checkout (or ERW_TABLES_DIR)")
class MeasuredFromTheTables(unittest.TestCase):
    def test_the_load_of_5_october(self):
        for t, r in RETRIEVED.items():
            with open(os.path.join(TABLES, t + ".csv"), encoding="utf-8") as f:
                if not any(line.startswith("# Retrieved: " + r) for line in (f.readline() for _ in range(60))):
                    self.skipTest(f"{t} is another retrieval than the one measured ({r})")
        cut = "2024-01-09"
        path = os.path.join(TABLES, "ferc_eqr_contracts.csv")
        with open(path, encoding="utf-8") as f:
            skip = sum(1 for line in f if line.startswith("#"))
        before = pd.concat([c[c["event_date"].str[:10] >= cut] for c in
                            pd.read_csv(path, skiprows=skip, dtype=str, keep_default_na=False, na_values=[], chunksize=20000)], ignore_index=True)
        after = load.own_quarters(before, os.path.join(TABLES, "ferc_eqr_contracts_history.csv"), cut)
        files = {(r["quarter"], r["file"]): r["rows"] for r in load.eqr_summary(after)["by_quarter_file"]}
        self.assertEqual(len(before), 18989)
        self.assertEqual([files[(q, q)] for q in ("2025_Q3", "2025_Q4", "2026_Q1")], [2976, 3290, 1954])
        p = after[after["x_product_name"].str.strip().str.upper().isin(POWER)]
        q = load.execution_quarter(p["event_date"])
        own = p[q == p["x_quarter"]]
        self.assertEqual([int((load.execution_quarter(own["event_date"]) == x).sum()) for x in ("2025_Q3", "2025_Q4", "2026_Q1", "2026_Q2")], [2129, 2209, 701, 227])
        key = p["x_company_id"] + "|" + p["x_contract_unique_id"]
        for x, n in (("2025_Q3", 122), ("2026_Q1", 159)):
            late = set(key[(q == x) & (p["x_quarter"] == "2026_Q2")]) - set(key[(q == x) & (p["x_quarter"] == x)])
            self.assertEqual(len(late), n, x)          # the audit's count of contracts first filed later: every one kept
        self.assertGreater(len(after), 22087)
        self.assertLess(len(after), 22087 + 5122)
        self.assertLessEqual(int(load.execution_quarter(after["event_date"]).value_counts().max()), 5000)   # what the page reads of a quarter


class ThePageAndTheNote(unittest.TestCase):
    def read(self, *p):
        with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
            return f.read()

    def test_the_words(self):
        page = self.read("site", "app", "contracts", "page.tsx")
        self.assertIn("data-own-file={h.quarter}", page)
        self.assertIn("signed then and first filed later", page)
        note = self.read("docs", "methods", "contracts.md")
        self.assertIn("**Each quarter from its own file, with the late filers**", note)
        self.assertIn("20. **own-quarter**", note)
        for f in (note, page, self.read("warehouse", "supabase", "load.py"), self.read("warehouse", "supabase", "live_set.yaml")):
            self.assertNotIn("wip/ready-contracts-quarters", f)
            self.assertNotIn("owner's other choice", f)

    def test_the_live_set_names_the_history(self):
        import yaml
        live = yaml.safe_load(self.read("warehouse", "supabase", "live_set.yaml"))
        self.assertEqual(live["select"]["ferc_eqr_contracts"], {"event_days": 1000, "own_quarter_from": "ferc_eqr_contracts_history"})


if __name__ == "__main__":
    unittest.main()
