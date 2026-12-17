"""Chain 900, session 21037 (Samuel's word of 17 December 2026): warehouse/predict/weekly_due.py, the rule that makes the
forecast's weekly files (long_backtest.json, long_price.json) on Sundays and on any day the copy on disk is older than
a week, so a Sunday build the push guard refused does not leave main's older copy failing tests/test_predict.py."""
import datetime as dt
import importlib.util
import json
import os
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("weekly_due", os.path.join(ROOT, "warehouse", "predict", "weekly_due.py"))
wd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wd)
NOW = dt.datetime(2026, 12, 17, 17, 0, tzinfo=dt.timezone.utc)


class WeeklyDue(unittest.TestCase):
    def file(self, doc):
        f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8")
        f.write(doc if isinstance(doc, str) else json.dumps(doc))
        f.close()
        self.addCleanup(os.remove, f.name)
        return f.name

    def test_sunday_always(self):
        self.assertTrue(wd.due(self.file({"built": "2026-12-17T00:00:00Z"}), "7", NOW)[0])

    def test_a_copy_of_this_week_waits_for_sunday(self):
        ok, why = wd.due(self.file({"built": "2026-12-14T03:12:31Z"}), "4", NOW)
        self.assertFalse(ok)
        self.assertIn("not due until Sunday", why)

    def test_main_s_copy_of_30_november_is_built_again(self):
        ok, why = wd.due(self.file({"built": "2026-11-30T08:29:05Z"}), "4", NOW)
        self.assertTrue(ok)
        self.assertIn("more than 7", why)

    def test_no_file_no_time_or_a_bad_file_is_built(self):
        self.assertTrue(wd.due(os.path.join(ROOT, "no-such-file.json"), "4", NOW)[0])
        self.assertTrue(wd.due(self.file({"places": []}), "4", NOW)[0])
        self.assertTrue(wd.due(self.file("{not json"), "4", NOW)[0])
        self.assertTrue(wd.due(self.file({"built": "yesterday"}), "4", NOW)[0])


if __name__ == "__main__":
    unittest.main()
