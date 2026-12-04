"""Chain 805 (session 12410): the builder's checks into tests/test_session12405_window2.py. Run from the root."""
from pathlib import Path

p = Path("tests/test_session12405_window2.py")
s = p.read_text(encoding="utf-8")
b = "    def test_about_names_only_tools_a_reviewer_may_open(self):"
new = '''    def test_the_builder_writes_the_next_runs_right(self):
        """Session 12410, hostile read T2, T3, T4, T11, T12, T14, in warehouse/thesis (no model, no request)."""
        import importlib.util
        spec = importlib.util.spec_from_file_location("thesis_run_12410", os.path.join(ROOT, "warehouse", "thesis", "run.py"))
        R = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(R)
        self.assertEqual(R.amount_words("66 million USD", "USD"), "66 million USD")
        self.assertEqual(R.amount_words("12.5 million", "USD"), "12.5 million USD")
        self.assertEqual(R.amount_words("not disclosed", "USD"), "")
        self.assertEqual(R.series_line({"source": "ERW", "url": "erw:interconnection_durations_summary", "retrieved": "2026-12-04"}),
                         "Source: Berkeley Lab, via ERW table interconnection_durations_summary, retrieved 4 December 2026.")
        build = src("warehouse", "thesis", "build.py")
        self.assertIn('"blocked_domains": SEARCH_BLOCKED}]', build)
        self.assertIn("SEARCH_BLOCKED = list(LICENSED_HOSTS) + list(REPORT_MILLS)", build)
        self.assertIn('if bad and pool and "fact" in where and', build)
        self.assertIn('part = part[part["x_projected"].astype(str).str.lower() != "projected"]', src("warehouse", "thesis", "series.py"))

'''
assert s.count(b) == 1
s = s.replace(b, new + b)
p.write_text(s, encoding="utf-8")
print("ok")
