"""Session 30026 (chain 970): load.py --prune-source deletes one source by name, and only one sources.csv no longer has.

Since 7 December one old spelling of a source in Supabase held the data machine's live-set load, and --prune, which would
delete it, refuses on a machine whose other tables differ from coverage.csv.
"""

import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "supabase"))
import load  # noqa: E402


class PruneSource(unittest.TestCase):
    def test_only_a_named_source_gone_from_the_registry(self):
        self.assertEqual(load.sources_to_prune(["old name", "other"], ["old name"], ["a", "b"]), ["old name"])
        self.assertEqual(load.sources_to_prune(["other"], ["old name"], ["a"]), [])   # not in Supabase: nothing to delete
        self.assertEqual(load.sources_to_prune(["old name"], [], ["a"]), [])          # not asked for: kept

    def test_a_source_the_registry_has_stops_the_load(self):
        with self.assertRaises(SystemExit):
            load.sources_to_prune([], ["a"], ["a", "b"])

    def test_the_schedule_never_prunes(self):
        for f in ("run_daily.sh", "run_data_machine.sh"):
            with open(os.path.join(ROOT, "warehouse", f), encoding="utf-8") as fh:
                self.assertNotIn("--prune", "\n".join(ln for ln in fh if not ln.lstrip().startswith("#")))


if __name__ == "__main__":
    unittest.main()
