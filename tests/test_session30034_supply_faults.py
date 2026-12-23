"""Session 30034 (chain 970, rows C990-24 and C990-36): two page files that stood still while their step was "scheduled".

/supply stood at 17 November: its Saturday step failed on the runner, and the fallback written for that never ran,
because warehouse/health.py returns 0 on a failed step unless told --strict. /data/faults said eight fixes were waiting
for approval three weeks after the last was approved, because nothing on a clock built its copy.
"""

import os
import re
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
for d in ("derived", "connectors"):
    sys.path.insert(0, os.path.join(ROOT, "warehouse", d))

import data_faults as df  # noqa: E402


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheSupplyStep(unittest.TestCase):
    def test_a_fallback_can_see_the_failure_it_is_for(self):
        """Every "health.py run ... ||" in the scheduled scripts is told --strict: without it the "||" never fires."""
        d = os.path.join(ROOT, "warehouse")
        for name in sorted(os.listdir(d)):
            if name.endswith(".sh"):
                code = "\n".join(ln for ln in src("warehouse", name).splitlines() if not ln.lstrip().startswith("#")).replace("\\\n", " ")
                for ln in code.splitlines():
                    m = re.search(r"health\.py\"? run (.*?)\|\|(.*)", ln)
                    if m and not re.match(r"\s*true\b", m.group(2)):
                        self.assertIn("--strict", m.group(1), f"{name}: {ln.strip()[:160]}")

    def test_the_runner_builds_without_the_burn_where_californias_history_is_not_held(self):
        s = src("warehouse", "refresh_supply.sh")
        self.assertIn("[ ! -f warehouse/output/caiso_fuel_supply_history.csv ]", s)

    def test_the_data_machine_builds_and_commits_both(self):
        s = src("warehouse", "run_data_machine.sh")
        self.assertIn("page_keep.py supply; fi", s)
        self.assertIn("data_faults.py --snapshot --if-changed", s)
        self.assertIn("PAGE_PATHS+=(site/data/supply.json site/data/data_faults.json)", s)


class TheFaults(unittest.TestCase):
    def rows(self, day="2026-12-22"):
        return df.rows_of(df.read_register(), "2026-12-22T00:00:00Z", day)

    def test_the_sites_copy_says_what_the_register_says(self):
        self.assertTrue(df.same_as_site(self.rows()), "run warehouse/derived/data_faults.py --snapshot on the data machine")

    def test_the_day_of_the_build_is_not_a_change_and_a_fault_is(self):
        self.assertTrue(df.same_as_site(self.rows("2027-01-05")))
        t = self.rows()
        t.loc[0, "x_resolution_reason"] = "another reason"
        self.assertFalse(df.same_as_site(t))


if __name__ == "__main__":
    unittest.main()
