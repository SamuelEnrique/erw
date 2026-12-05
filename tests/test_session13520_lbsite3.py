"""Session 13520 (chain 805, the long run of 5 December 2026), the laptop audit's LB49 to LB51.

LB49: a table the license record holds prints no lowest-to-highest range for any number column on the site (a held grid's
figure may be either end), dates and years kept. LB50: its entity examples name no held grid, and say how many more are
held. LB51: /data's Tables list, a publisher's tables count and lib/about.ts open() follow the Sources list's rule
(lib/toolheld.ts tableListed): no battery, storage or shoulder table; natural gas storage stays."""
import json
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "codebook"))

import build_docs as b  # noqa: E402

HELD = re.compile(r"(?:^|[:_/\s])(?:pjm|miso|nyiso|nyis|isone|isne)(?:[:_.\-/\s]|$)", re.I)
RANGE = re.compile(r"^-?[\d.e+]+ to -?[\d.e+]+")


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class TheBuilder(unittest.TestCase):
    def test_values_text_drops_held_entities_and_counts_them(self):
        v = {"list": ["caiso:TH_SP15_GEN-APND", "ercot:HB_HUBAVG", "isone:.H.INTERNAL_HUB", "miso:INDIANA.HUB", "nyiso:N.Y.C.", "spp:SPPNORTH_HUB"]}
        self.assertEqual(b.values_text(v, drop_held=True), "caiso:TH_SP15_GEN-APND, ercot:HB_HUBAVG, spp:SPPNORTH_HUB, and 3 more, held for a license")
        self.assertEqual(b.values_text({"list": ["iso:caiso", "iso:isone", "iso:pjm"]}, drop_held=True), "iso:caiso, and 2 more, held for a license")
        self.assertEqual(b.values_text({"examples": ["nyiso_queue:1", "caiso_queue:2"], "distinct": 9}, drop_held=True),
                         "for example caiso_queue:2; and 1 more, held for a license; 9 distinct")
        self.assertIn("isone", b.values_text(v))      # the internal documents keep the whole list

    def test_year_columns_keep_their_range(self):
        self.assertTrue(b.year_like("x_entry_year"))
        self.assertTrue(b.year_like("vintage"))
        self.assertFalse(b.year_like("capacity_mw"))


class TheSiteFile(unittest.TestCase):
    def setUp(self):
        self.book = json.loads(src("site", "data", "codebook_methods.json"))
        self.held = b.license_held_tables()

    def test_no_number_range_on_a_held_table(self):
        bad = []
        for key, tables in self.book.items():
            for t in tables:
                if t["table"] not in self.held:
                    continue
                for name, _label, _unit, typ, vt in t["columns"]:
                    if (typ in ("number", "integer") or name == "value") and not b.year_like(name) and RANGE.match(vt):
                        bad.append((key, t["table"], name, vt[:40]))
        self.assertEqual(bad, [])

    def test_the_rows_named_by_the_audit(self):
        cells = {(t["table"], c[0]): c[4] for ts in self.book.values() for t in ts for c in t["columns"]}
        for k in (("energy_projects", "capacity_mw"), ("energy_projects", "mw"), ("clean_energy_hourly", "x_carbon_free_mwh"),
                  ("clean_energy_hourly", "x_generation_mwh"), ("company_directory", "capacity_mw")):
            self.assertFalse(RANGE.match(cells[k]), k)
        self.assertTrue(RANGE.match(cells[("iso_queue_statistics", "x_entry_year")]))   # a year keeps its range

    def test_no_held_grid_named_among_entities(self):
        bad = [(t["table"], c[0]) for ts in self.book.values() for t in ts for c in t["columns"]
               if c[0] in ("entity", "entity_id") and HELD.search(c[4])]
        self.assertEqual(bad, [])
        cells = {(t["table"], c[0]): c[4] for ts in self.book.values() for t in ts for c in t["columns"]}
        self.assertIn("more, held for a license", cells[("clean_energy_hourly", "entity")])

    def test_no_dash_in_the_file(self):
        s = src("site", "data", "codebook_methods.json")
        self.assertNotIn(chr(0x2014), s)
        self.assertNotIn(chr(0x2013), s)


class TheTablesList(unittest.TestCase):
    def test_one_rule_for_tables_sources_and_open(self):
        held = src("site", "lib", "toolheld.ts")
        self.assertIn("export function tableListed(r: { table_name: string; source_report?: string | null }): boolean {", held)
        self.assertIn("read.data.filter((r) => tableListed(r))", src("site", "app", "data", "page.tsx"))
        self.assertIn("const last = new Map(cat.filter((r) => tableListed(r)).map((r) => [r.table_name, r.last_run]));", src("site", "lib", "datasources.ts"))
        self.assertIn("if (!tableListed(r)) return false;", src("site", "lib", "about.ts"))


if __name__ == "__main__":
    unittest.main()
