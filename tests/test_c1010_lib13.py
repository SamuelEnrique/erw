"""Chain 1010, item LIB-13 (session 49101): a script that sets each staged table rebuilt from the archive beside its
writer's own output, row by row, and lists those that differ. No table is changed, nothing is released or settled.

Energy Research Warehouse (ERW). The first full release was staged in the Redivis draft on 11 December 2026
(docs/redivis/release-full/tables.csv). Most tables were staged from the file its connector or builder wrote; some
were staged from "a copy rebuilt from the ERW archive", because the machine that staged them did not hold the writer's
file. A rebuilt copy is the archive's replay of a table, and nothing had set those copies beside the writers' own rows.
warehouse/redivis/staged_vs_built.py does, where a machine holds both, and says so where it does not.

Held here, with made-up rows (no table of the warehouse is read by this test):
  1. the list of staged tables that name the archive is read from the committed table list;
  2. a file is told apart: the writer's own, or itself a rebuilt copy;
  3. two sets of rows are compared as rows, not as counts: the same rows in another order are the same; one changed
     value, a row more or a row less is a difference, counted on each side; the day a row was retrieved is left out,
     as the archive leaves it out;
  4. the list written to docs/state names every one of those tables once and prints no row of any table.

    python -m unittest tests.test_c1010_lib13 -v
"""

import csv
import importlib.util
import os
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPT = os.path.join(ROOT, "warehouse", "redivis", "staged_vs_built.py")
HEAD = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage\n"


def load():
    if not os.path.isfile(SCRIPT):
        raise AssertionError("warehouse/redivis/staged_vs_built.py is not there")
    spec = importlib.util.spec_from_file_location("staged_vs_built", SCRIPT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def table(path, rows, first="# Energy Research Warehouse (ERW): a made-up table for a test\n"):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(first + "# Retrieved: 20260101T000000Z (UTC) by a test\n" + HEAD)
        for hour, value, got in rows:
            f.write(f"test:a,load,2026-01-01T{hour:02d}:00:00Z,{value},MW,PT1H,US,,,test:src,https://example.org/,{got},\n")


class TheStagedList(unittest.TestCase):
    def test_the_tables_that_name_the_archive_are_read_from_the_list(self):
        m = load()
        named = m.staged_from_archive()
        with open(os.path.join(ROOT, "docs", "redivis", "release-full", "tables.csv"), encoding="utf-8", newline="") as f:
            want = [r["table"] for r in csv.DictReader(f) if "rebuilt from the ERW archive" in r["staged_from"]]
        self.assertEqual([t for t, _ in named], want)
        self.assertGreater(len(named), 50)
        self.assertTrue(all("as of run" in s for _, s in named))


class TheFiles(unittest.TestCase):
    def setUp(self):
        self.m = load()
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.p = lambda n: os.path.join(self.dir.name, n)

    def test_a_rebuilt_copy_is_not_the_writers_own_file(self):
        table(self.p("own.csv"), [(0, 1, "2026-01-02T00:00:00Z")])
        table(self.p("copy.csv"), [(0, 1, "2026-01-02T00:00:00Z")],
              first="# Rebuilt from the ERW archive by warehouse/restore_tables.py (session 305), as of run 20261226T165641Z-github\n")
        self.assertEqual(self.m.whose(self.p("own.csv")), "own")
        self.assertEqual(self.m.whose(self.p("copy.csv")), "rebuilt")
        self.assertEqual(self.m.whose(self.p("none.csv")), "absent")

    def rows(self, name, rows):
        table(self.p(name), rows)
        return self.m.frame(self.p(name))

    def test_the_same_rows_in_another_order_are_the_same(self):
        a = self.rows("a.csv", [(0, 10, "2026-01-02T00:00:00Z"), (1, 11, "2026-01-02T00:00:00Z"), (2, 12, "2026-01-02T00:00:00Z")])
        b = self.rows("b.csv", [(2, 12, "2026-01-02T00:00:00Z"), (0, 10, "2026-01-02T00:00:00Z"), (1, 11, "2026-01-02T00:00:00Z")])
        d = self.m.diff(a, b)
        self.assertEqual((d["rebuilt"], d["built"], d["only_rebuilt"], d["only_built"], d["same"]), (3, 3, 0, 0, True))

    def test_the_day_a_row_was_retrieved_is_left_out(self):
        a = self.rows("a.csv", [(0, 10, "2026-01-02T00:00:00Z")])
        b = self.rows("b.csv", [(0, 10, "2026-03-09T00:00:00Z")])
        self.assertTrue(self.m.diff(a, b)["same"])

    def test_one_changed_value_is_a_row_on_each_side(self):
        a = self.rows("a.csv", [(0, 10, "x"), (1, 11, "x"), (2, 12, "x")])
        b = self.rows("b.csv", [(0, 10, "x"), (1, 99, "x"), (2, 12, "x")])
        d = self.m.diff(a, b)
        self.assertEqual((d["only_rebuilt"], d["only_built"], d["same"]), (1, 1, False))

    def test_a_row_more_and_a_row_twice_are_counted(self):
        a = self.rows("a.csv", [(0, 10, "x"), (1, 11, "x"), (3, 13, "x")])
        b = self.rows("b.csv", [(0, 10, "x"), (1, 11, "x")])
        d = self.m.diff(a, b)
        self.assertEqual((d["rebuilt"], d["built"], d["only_rebuilt"], d["only_built"], d["same"]), (3, 2, 1, 0, False))
        twice = self.rows("c.csv", [(0, 10, "x"), (0, 10, "x"), (1, 11, "x")])
        d = self.m.diff(twice, b)
        self.assertEqual((d["only_rebuilt"], d["only_built"], d["same"]), (1, 0, False))   # the same count would hide it

    def test_part_of_the_archive_is_not_taken_for_the_table(self):
        # a machine's month files hold its own runs' lines only: on lab-desktop on 29 December 2026 the replay of one
        # table gave 48 rows where its run recorded 10,016. That is no difference of the table, and is not called one
        self.assertTrue(self.m.whole(1160, 1160))
        self.assertFalse(self.m.whole(48, 10016))
        self.assertFalse(self.m.whole(48, None))
        self.assertIn("--from-bucket", self.m.PART)

    def test_other_columns_are_a_difference_of_their_own(self):
        a = self.rows("a.csv", [(0, 10, "x")])
        b = a.rename(columns={"vintage": "version"})
        d = self.m.diff(a, b)
        self.assertFalse(d["same"])
        self.assertIn("columns", d["note"])


class TheList(unittest.TestCase):
    def test_every_table_once_and_no_row(self):
        m = load()
        named = m.staged_from_archive()
        results = [{"table": t, "staged_from": s, "verdict": "not compared", "why": "a made-up reason", "rebuilt": "", "built": "",
                    "only_rebuilt": "", "only_built": "", "as_of": ""} for t, s in named]
        results[0].update(verdict="same", why="", rebuilt=3, built=3, only_rebuilt=0, only_built=0, as_of="run-a")
        results[1].update(verdict="differs", why="", rebuilt=3, built=2, only_rebuilt=1, only_built=0, as_of="run-b")
        text = m.report(results, "2026-12-29T00:00:00Z")
        for t, _ in named:
            self.assertEqual(text.count(f"| `{t}` |"), 1, t)
        self.assertIn("Release nothing, settle nothing", text)
        self.assertIn("1 same, 1 differ", text)
        self.assertNotIn(chr(0x2014), text)
        self.assertNotIn("test:a", text)


if __name__ == "__main__":
    unittest.main()
