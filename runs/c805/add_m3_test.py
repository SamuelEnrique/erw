"""Chain 805 (session 12410): M3's test into tests/test_session12405_window2.py. Run from the root."""
from pathlib import Path

p = Path("tests/test_session12405_window2.py")
s = p.read_text(encoding="utf-8")
b = "    def test_the_builder_writes_the_next_runs_right(self):"
new = '''    def test_data_counts_its_tables_as_about_does_and_calls_no_held_table_public(self):
        """Session 12410, hostile read M3 and S1: /data's count is About's (lib/about.ts open), held tables counted apart."""
        page = src("site", "app", "data", "page.tsx")
        self.assertIn('import { open } from "@/lib/about";', page)
        self.assertIn("with public rows, {count(cat.data.length - open(cat.data).length)} held for a license", page)
        self.assertNotIn("public tables</>", page)
        self.assertNotIn("Every public table, the publisher", page)

'''
assert s.count(b) == 1
s = s.replace(b, new + b)
p.write_text(s, encoding="utf-8")
print("ok")
