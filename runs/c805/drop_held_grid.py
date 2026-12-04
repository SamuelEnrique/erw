"""Chain 805 (session 12410): NOTE_HELD_GRID gone (window 1's list follows NEVER, agreed 4 December): the two tests that read
it now hold /data's list to NEVER through reviewerMay. Run from the root."""
from pathlib import Path

p = Path("tests/test_session12405_window2.py")
s = p.read_text(encoding="utf-8")
a = s.index("    def test_the_held_grids_method_notes_are_not_listed_on_data(self):")
b = s.index("    def test_the_thesis_page_mends_what_a_stored_report_gets_wrong(self):")
new = '''    def test_the_held_grids_method_notes_are_not_listed_on_data(self):
        """Session 12410, hostile read M1 and M2: /data lists a tool's notes only where a reviewer may open them
        (reviewerMay, so NEVER), and window 1's NEVER closes the held grids' notes and those printing their prices: one
        list, which cannot drift from what a reviewer may open (window 1's word of 4 December). The long list of every
        note is gone (M9)."""
        ds = src("site", "lib", "datasources.ts")
        self.assertNotIn("NOTE_HELD_GRID", ds)
        self.assertIn("  return !NOTE_NOT_LISTED.test(slug);", ds)
        self.assertIn(".map((t) => ({ ...t, methods: t.methods.filter(noteListed) }))", ds)
        self.assertIn(".map((t) => ({ ...t, methods: t.methods.filter((m) => reviewerMay(`/data/methods/${m}`)) }))", ds)
        page = src("site", "app", "data", "page.tsx")
        self.assertNotIn("Every method note", page)  # session 12410 (M9): the list of every note is gone; the notes by tool remain
        self.assertNotIn("NOTE_NOT_LISTED", page)

'''
s = s[:a] + new + s[b:]
p.write_text(s, encoding="utf-8")

p = Path("tests/test_session12410_notes_battery.py")
s = p.read_text(encoding="utf-8")
rep = [
    ("address or site/lib/datasources.ts marks it (NOTE_NOT_LISTED, NOTE_HELD_GRID).", "address or site/lib/datasources.ts marks it (NOTE_NOT_LISTED)."),
    ("NEVER; datacenter_pays_algorithm by NOTE_HELD_GRID) are checked to be shut, not reworded.",
     "NEVER; datacenter_pays_algorithm by window 1's NEVER, on its own branch) are not reworded."),
    ('        not_listed, held = ts_regex(data, "NOTE_NOT_LISTED"), ts_regex(data, "NOTE_HELD_GRID")\n',
     '        not_listed = ts_regex(data, "NOTE_NOT_LISTED")\n'),
    ("            self.assertFalse(not_listed.search(slug) or held.search(slug), slug)\n",
     "            self.assertFalse(not_listed.search(slug), slug)\n"),
    ('        self.assertTrue(ts_regex(src("site", "lib", "datasources.ts"), "NOTE_HELD_GRID").search("datacenter_pays_algorithm"))\n',
     '        # datacenter_pays_algorithm is shut by window 1\'s NEVER (wip/c800-h-never, 56bffc9bb), not on this branch yet\n'),
]
for o, n in rep:
    assert s.count(o) == 1, o[:50]
    s = s.replace(o, n)
p.write_text(s, encoding="utf-8")
print("ok")
