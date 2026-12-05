"""Session 13524 (chain 805, the long run of 5 December 2026), the reviewer read of main after L25.

A name, a place or an address carries no grid token, so on a table whose held publishers include a grid (ISO-NE, MISO,
NYISO, PJM) the codebook prints such a column's distinct count alone, no examples ("(3K) 59 Hetcheltown Rd" was a New York
queue project's name on /data/methods/energy_projects, ".H.INTERNAL_HUB" ISO-NE's hub). The large_load_public method note
gives no whole-table count of rows or entities (row 49, LB52, took the others out)."""
import csv
import io
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "codebook"))

import build_docs as b  # noqa: E402


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class TheRule(unittest.TestCase):
    def test_examples_switch_keeps_the_count(self):
        v = {"examples": ["(3K) 59 Hetcheltown Rd", "0 Hammond St CSG"], "distinct": 9}
        self.assertEqual(b.values_text(v, examples=False), "9 distinct")
        self.assertEqual(b.values_text(v), "for example (3K) 59 Hetcheltown Rd, 0 Hammond St CSG; 9 distinct")

    def test_name_like_columns(self):
        for c in ("name", "operator", "node", "poi", "county", "source_url", "buyer_name", "transmission_owner"):
            self.assertTrue(b.name_like(c), c)
        for c in ("entity_id", "project_id", "state", "geo", "technology", "status", "event_date", "unit"):
            self.assertFalse(b.name_like(c), c)

    def test_grid_held_tables_read_the_publishers(self):
        rows = [["table", "status", "from", "publishers"],
                ["a_grid_table", "license needed", "2026-10-21", "ISO-NE; MISO; NYISO"],
                ["a_news_table", "license needed", "2026-10-21", "Bloomberg; Canary Media"],
                ["later", "license needed", "2099-01-01", "NYISO"],
                ["open", "public", "2026-10-21", "PJM"]]
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "ls.csv")
            with io.open(p, "w", encoding="utf-8", newline="") as f:
                csv.writer(f).writerows(rows)
            self.assertEqual(b.grid_held_tables(p, today="2026-12-05"), {"a_grid_table"})


class TheSiteFile(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.j = json.loads(src("site", "data", "codebook_methods.json"))
        cls.grid_held = b.grid_held_tables()

    def test_no_example_on_a_grid_held_tables_name_like_column(self):
        bad = [(k, t["table"], c[0]) for k, ts in self.j.items() for t in ts if t["table"] in self.grid_held
               for c in t["columns"] if b.name_like(c[0]) and "for example" in c[4]]
        self.assertEqual(bad, [])

    def test_the_cells_the_read_found(self):
        # EIA's own plant tables (public, not held) may name the same plant: only the grid-held tables are read here
        flat = json.dumps([t for ts in self.j.values() for t in ts if t["table"] in self.grid_held], ensure_ascii=False)
        for s in ("Hetcheltown", "for example .H.INTERNAL_HUB", "for example http://mis.nyiso.com"):
            self.assertNotIn(s, flat)
        ep = {c[0]: c[4] for t in self.j["energy_projects"] if t["table"] == "energy_projects" for c in t["columns"]}
        self.assertEqual(ep["name"], "more than 5000 distinct")
        self.assertIn("for example caiso_queue:", ep["project_id"])   # an id is screened by its token and kept

    def test_tables_held_for_other_publishers_keep_their_examples(self):
        pol = {c[0]: c[4] for t in self.j.get("policy_monitor", []) if t["table"] == "policy_actions" for c in t["columns"]}
        if pol:
            self.assertIn("for example", pol.get("title", "for example"))


class TheNote(unittest.TestCase):
    def test_no_whole_table_count(self):
        md = src("docs", "methods", "large_load_public.md")
        self.assertNotIn("341", md)
        self.assertNotIn("67 entities", md)
        self.assertIn("221 statements from 34 entities", md)


if __name__ == "__main__":
    unittest.main()
