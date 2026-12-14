"""Chain 900 (14 December 2026): SPP's queue gained the status "DISIS PHASE TWO" in the week to 14 December, and the
daily run's iso_queues step failed on it ("status value(s) not in STATUS_MAP"). It is a study phase, mapped as
"DISIS STAGE" is."""
import importlib.util
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def load():
    spec = importlib.util.spec_from_file_location("iso_queues_c900", os.path.join(ROOT, "warehouse", "connectors", "iso_queues.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class SppStatus(unittest.TestCase):
    def test_disis_phase_two_is_active(self):
        m = load()
        self.assertEqual(m.STATUS_MAP["spp"]["DISIS PHASE TWO"], "active")
        self.assertEqual(m.STATUS_MAP["spp"]["DISIS STAGE"], "active")


if __name__ == "__main__":
    unittest.main()
