"""Session 30026 (chain 970): the project map's table is built from every queue it may hold, and its copies are refreshed.

Two faults kept /grid/spp without SPP's queue and the project map on the queues of 5 November:
- GitHub's daily run almost never held the queues (pulled on Mondays) and EIA-860M (written when EIA publishes) on one
  day; it now restores from the archive what it lacks, before the builder;
- scripts/sync.py judged energy_projects by its date column, a plant's own day (to 2039), so an old copy with more rows
  read as ahead of a later one. A snapshot is judged by when it was retrieved.
"""

import csv
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path[:0] = [os.path.join(ROOT, "scripts"), os.path.join(ROOT, "warehouse", "derived"), os.path.join(ROOT, "warehouse", "connectors")]
import energy_projects as EP  # noqa: E402
import sync  # noqa: E402


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class Sync(unittest.TestCase):
    def state(self, text, **k):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "t.csv")
            with open(p, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            return sync.local_state(p, **k)

    def test_a_snapshot_is_judged_by_its_retrieval(self):
        t = "# x\nentity_id,date,retrieved_at\na,2039-12-01,2026-11-05T23:22:50Z\nb,2020-01-01,2026-11-05T23:21:00Z\n"
        self.assertEqual(self.state(t, snapshot=True), (2, "retrieved_at", "2026-11-05 23:22:50"))
        self.assertEqual(self.state(t), (2, "date", "2039-12-01"))
        n, col, newest = self.state(t, snapshot=True)
        self.assertEqual(sync.classify((n, newest), (1, "2026-12-14 15:33:17"), by_retrieval=col == "retrieved_at"), "behind")

    def test_a_snapshot_without_a_retrieval_keeps_its_date(self):
        self.assertEqual(self.state("entity_id,date\na,2026-01-02\n", snapshot=True), (1, "date", "2026-01-02"))

    def test_main_reads_the_interval_of_coverage(self):
        s = src("scripts", "sync.py")
        self.assertIn('cov["interval"] == "snapshot"', s)
        self.assertIn("snapshot=t in snapshots", s)
        self.assertRegex(src("warehouse", "metadata", "coverage.csv"), r"(?m)^energy_projects,[^,]*,[^,]*,\d+,snapshot,")


class Builder(unittest.TestCase):
    def test_the_two_queues_left_out_say_why(self):
        self.assertEqual(sorted(EP.LEFT_OUT), ["miso_interconnection_queue", "nyiso_interconnection_queue"])
        self.assertTrue(set(EP.LEFT_OUT) < set(EP.QUEUES))
        for why in EP.LEFT_OUT.values():
            self.assertTrue(why.startswith("left out: "))

    def test_the_daily_run_restores_what_the_builder_reads(self):
        sh = src("warehouse", "run_daily.sh")
        line = re.search(r'project_inputs="[^"]*"', sh).group(0)
        named = set(re.findall(r"\b[a-z0-9_]+(?:_generators|_interconnection_queue)\b", line))
        self.assertTrue(set(EP.INPUTS) - set(EP.LEFT_OUT) <= named, named)
        self.assertFalse(named & set(EP.LEFT_OUT))
        self.assertEqual(sh.count("restore_tables.py"), 3)   # each call reads the archive's run log whole, so one call holds them
        # after the day's own pulls, so that a pull is never kept from writing, and before the builder
        self.assertLess(sh.index("pull eia860 "), sh.index(line))
        self.assertLess(sh.index("pull iso_queues "), sh.index(line))
        self.assertLess(sh.index(line), sh.index("restore_tables.py $project_inputs"))
        self.assertLess(sh.index("restore_tables.py $project_inputs"), sh.index("run_other energy_projects "))

    @unittest.skipUnless(shutil.which("bash") and os.name != "nt", "bash on Linux, as the runner has it")
    def test_what_was_restored_is_set_aside_and_a_pull_stays(self):
        self.set_aside("bash")

    def set_aside(self, bash):
        sh = src("warehouse", "run_daily.sh")
        a, b = sh.index('inputs_lacked=""'), sh.index("restore the project map's inputs")
        c = sh.index("for t in $inputs_lacked; do")
        script = sh[a:b].rsplit("\n", 1)[0] + "\nfi\nfor t in $inputs_lacked; do echo r > warehouse/output/$t.csv; done\n" + sh[c:sh.index("\ndone\n", c) + 6]
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "warehouse", "output"))
            with open(os.path.join(d, "warehouse", "output", "spp_interconnection_queue.csv"), "w") as f:
                f.write("pulled today")
            with open(os.path.join(d, "s.sh"), "w", newline="\n") as f:
                f.write(script)
            env = {**os.environ, "RESTORE_FROM_REDIVIS": "1", "RUNNER_TEMP": "aside"}
            r = subprocess.run([bash, "s.sh"], cwd=d, env=env, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(os.listdir(os.path.join(d, "warehouse", "output")), ["spp_interconnection_queue.csv"])
            self.assertEqual(len(os.listdir(os.path.join(d, "aside", "restored_inputs"))), 6)


class Page(unittest.TestCase):
    def test_an_empty_queue_read_is_not_a_table_the_warehouse_lacks(self):
        page = src("site", "components", "grid", "YourGrid.tsx")
        self.assertNotIn("interconnection queue in the live set", page)
        at = dict(re.findall(r'^  (ercot|caiso|spp|isone): "([^"]+)",$', src("site", "lib", "queueaddress.ts"), re.M))
        self.assertEqual({g + "_interconnection_queue" for g in at}, set(EP.QUEUES) - set(EP.LEFT_OUT))
        with open(os.path.join(ROOT, "warehouse", "metadata", "sources.csv"), encoding="utf-8", newline="") as f:
            url = {r["source"]: r["report_url"] for r in csv.DictReader(f)}
        for g, a in at.items():
            self.assertEqual(a, url[g + ":interconnection_queue"])


if __name__ == "__main__":
    unittest.main()
