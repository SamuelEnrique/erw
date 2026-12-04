"""Chain 805 (session 12410): L11's test into tests/test_session12405_window2.py. Run from the root."""
from pathlib import Path

p = Path("tests/test_session12405_window2.py")
s = p.read_text(encoding="utf-8")
b = "    def test_the_builder_writes_the_next_runs_right(self):"
new = '''    def test_a_card_that_tested_nothing_prints_no_rounds_count(self):
        """Session 12410, hostile read L11: "26 claims were tested and 14 passed" only on a card that ran a test of its own."""
        card = src("site", "components", "analysis", "FindingCard.tsx")
        self.assertIn("  const tested = nw.length > 0 || qs.length > 0;", card)
        self.assertIn("      {!tested ? null : rd?.not_held ? (", card)

    def test_start_counts_as_about_and_data_do(self):
        """Session 12410, hostile read S1 (window 1's request): /start reads lib/about.ts counts, its own copies gone."""
        page, lib = src("site", "app", "start", "page.tsx"), src("site", "lib", "start.ts")
        self.assertIn("counts(cat.data, DOCS.sources)", page)
        self.assertNotIn("publisherCount", page + lib)
        self.assertIn("Tables with public rows", page)
        self.assertIn("Outside publishers whose own reports the counted tables are read from", page)

'''
assert s.count(b) == 1
s = s.replace(b, new + b)
p.write_text(s, encoding="utf-8")
print("ok")
