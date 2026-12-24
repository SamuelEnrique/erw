"""Session 13516 (chain 805, the long run of 5 December 2026): the laptop audit's LB33, LB34, LB35 and LB40.

LB33: the codebook's Values cell prints no range for a table the license record holds today (four tables kept theirs
because their entity examples named no held prefix). LB34 and LB35: one rule (lib/toolheld.ts registryListed) decides the
registry rows /terms and /data list, the seller's table and source left out. LB40: /data's download link and the paragraph
on the site's own download are drawn on the server for the internal view's form alone."""
import csv
import json
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class Codebook(unittest.TestCase):
    def test_held_tables_print_no_range(self):
        sys.path.insert(0, os.path.join(ROOT, "warehouse", "codebook"))
        try:
            import build_docs
        finally:
            sys.path.pop(0)
        held = build_docs.license_held_tables()
        for t in ("hub_price_comparison", "clean_energy_summary", "iso_queue_statistics", "ai_power_regions"):
            self.assertIn(t, held)
        d = json.loads(src("site", "data", "codebook_methods.json"))
        seen = 0
        for note, entries in d.items():
            for e in entries:
                if e["table"] not in held:
                    continue
                for c in e["columns"]:
                    if c[0] == "value":
                        seen += 1
                        self.assertNotRegex(c[4], r"-?\d[\d.]* to -?\d", (note, e["table"]))
        self.assertGreaterEqual(seen, 8)

    def test_record_reader(self):
        sys.path.insert(0, os.path.join(ROOT, "warehouse", "codebook"))
        try:
            import build_docs
        finally:
            sys.path.pop(0)
        self.assertIn("held = t in held_tables or any(HELD_ENTITY.match", src("warehouse", "codebook", "build_docs.py"))
        self.assertEqual(build_docs.license_held_tables(os.path.join(ROOT, "no_such_file.csv")), set())


class OneRegistryRule(unittest.TestCase):
    def test_one_rule_read_by_both_pages(self):
        held = src("site", "lib", "toolheld.ts")
        self.assertIn("export function registryListed(s: { source?: string; report?: string }): boolean {", held)
        self.assertIn('if ((s.source ?? "").startsWith("anthropic:")) return false;', held)
        self.assertIn("export const TOOL_HELD_TABLE = /^battery_stack|^merchant_revenue(_monthly)?$/;", held)
        self.assertIn("DOCS.sources.filter(registryListed)", src("site", "app", "terms", "page.tsx"))
        ds = src("site", "lib", "datasources.ts")
        self.assertIn("if (!registryListed(s)) continue;", ds)
        self.assertNotIn('startsWith("anthropic:")) continue', ds)
        self.assertNotIn("@/lib/about", re.sub(r"//.*", "", "\n".join(l for l in held.splitlines() if l.startswith("import"))))

    def test_the_seller_table_matches(self):
        rx = re.compile(r"^battery_stack|^merchant_revenue(_monthly)?$")
        for t in ("merchant_revenue_monthly", "merchant_revenue", "battery_stack_monthly"):
            self.assertTrue(rx.search(t), t)
        for t in ("merchant_revenue_hourly_x", "iso_rtm_hub_prices", "storage_capacity"):
            self.assertFalse(rx.search(t), t)
        with open(os.path.join(ROOT, "warehouse", "metadata", "sources.csv"), encoding="utf-8", newline="") as f:
            self.assertIn("erw:merchant_revenue", {r["source"] for r in csv.DictReader(f)})


class DownloadOnTheServer(unittest.TestCase):
    def test_link_and_paragraph_for_the_full_view(self):
        page = src("site", "app", "data", "page.tsx")
        self.assertIn("  const down = full || siteOpen();\n", page)
        self.assertIn("down ? <a href={`/api/download?table=${r.table_name}`}>Download CSV</a> : <span>On this site</span>", page)
        self.assertNotIn("<DownloadCell", page)
        self.assertNotIn("<InternalOnly", page)
        i = page.index("The site&apos;s own download (Download CSV, above)")
        self.assertIn("{down ? (", page[i - 300:i])


if __name__ == "__main__":
    unittest.main()
