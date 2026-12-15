"""Session 22200 (chain 930, lab-desktop window 2): what the session's agent writer did that Thesis Builder's writer does
not, as changes of the writer's instructions and the assembly (docs/state/c930/part_c.md).

Energy Research Warehouse (ERW). No model call, no network: run.py is loaded by its path and only its functions that
need no model are called, or its source is read.
"""

import importlib.util
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.environ.setdefault("ERW_LOCK_EXEMPT", "1")


def _run():
    spec = importlib.util.spec_from_file_location("thesis_run_22200", os.path.join(ROOT, "warehouse", "thesis", "run.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)      # by its path: `import run` in one process with the whole suite returns another run.py
    return mod


R = _run()


class SourceLine(unittest.TestCase):
    def test_a_series_of_one_grid_names_that_grid(self):
        """C1, queue try 1: "CAISO, ERCOT and SPP" stood under requests withdrawn from CAISO's queue."""
        line = R.series_line({"source": "ERW", "url": "erw:iso_queue_snapshot_summary", "retrieved": "2026-11-06",
                              "id": "erw:iso_queue_snapshot_summary|iso_queue:caiso|withdrawn_count"})
        self.assertEqual(line, "Source: CAISO, via ERW table iso_queue_snapshot_summary, retrieved 6 November 2026.")
        line = R.series_line({"source": "ERW", "url": "erw:iso_queue_snapshot_summary", "retrieved": "2026-11-06",
                              "id": "erw:iso_queue_snapshot_summary|iso_queue:ercot|completed_count"})
        self.assertEqual(line, "Source: ERCOT, via ERW table iso_queue_snapshot_summary, retrieved 6 November 2026.")

    def test_a_series_of_no_one_publisher_keeps_the_table_s_publishers(self):
        line = R.series_line({"source": "ERW", "url": "erw:interconnection_durations_summary", "retrieved": "2026-12-04"})
        self.assertEqual(line, "Source: Berkeley Lab, via ERW table interconnection_durations_summary, retrieved 4 December 2026.")


if __name__ == "__main__":
    unittest.main()
