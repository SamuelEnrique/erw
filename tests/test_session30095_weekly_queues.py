"""Session 30095 (chain 970), Samuel's ruling of 17 December 2026: the four queues of large power users are copied each week.

Nothing repeated the pull: the copies held were of 16 November and 14 December, both by hand. The weekly pull asks the publishers
alone; the Internet Archive is asked only by --pull. No request is made here: the two pulls are stood in for."""
import importlib.util
import os
import re
import tempfile
import unittest
from unittest import mock

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def load():
    s = importlib.util.spec_from_file_location("llw30095", os.path.join(ROOT, "warehouse", "connectors", "large_load_waits.py"))
    m = importlib.util.module_from_spec(s)
    import sys
    sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
    s.loader.exec_module(m)
    return m


class TheWeek(unittest.TestCase):
    def test_the_night_runs_the_pull_then_the_two_tables(self):
        with open(os.path.join(ROOT, "warehouse", "run_data_machine_tables.sh"), encoding="utf-8") as f:
            steps = [ln.strip().strip('"').split("|") for ln in f if re.match(r'\s+"dm_load_', ln)]
        self.assertEqual([(s[0], s[1], s[2]) for s in steps], [
            ("dm_load_queues_pull", "-", "weekly"), ("dm_load_waits", "large_load_waits", "weekly"),
            ("dm_load_wait_summary", "large_load_wait_summary", "weekly")])
        self.assertTrue(steps[0][3].endswith("--current --publishers nyiso,grantpud,bpa,aeso"))

    def test_current_asks_the_publishers_and_not_the_archive(self):
        m = load()
        for flag, archive in (("--current", 0), ("--pull", 1)):
            with tempfile.TemporaryDirectory() as d, mock.patch.object(m, "do_pull_archive") as arch, \
                    mock.patch.object(m, "do_pull_current") as cur, mock.patch.object(m, "count_rows"):
                m.main([flag, "--publishers", "nyiso,grantpud,bpa,aeso", "--raw-root", d, "--out-dir", os.path.join(d, "out")])
                self.assertEqual(arch.call_count, archive, flag)
                self.assertEqual(cur.call_count, 1, flag)
                self.assertEqual(cur.call_args[0][-1], {"nyiso", "grantpud", "bpa", "aeso"})


if __name__ == "__main__":
    unittest.main()
