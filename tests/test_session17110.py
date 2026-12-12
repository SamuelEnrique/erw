"""Chain 870, session 17110 (row C875-2 of window 2, 12 December 2026): after ERCOT's Large Load Interconnection Status
Update stopped (19 June 2026), the same sentences are read from its Monthly Operational Overview, only for days after
the newest status update, so a month the decks cover keeps its one row (Ask's first example asks for June 2026's)."""

import importlib.util
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("lls_17110", os.path.join(ROOT, "warehouse", "connectors", "ercot_large_load_status.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

DECK = ["Large Load Interconnection Status Update June 19, 2026",
        "Of the 8,927 MW that have received Approval to Energize, ERCOT has observed a non-simultaneous monthly peak consumption of 3,900 MW in May 2026."]
MAY_OV = ["ERCOT Monthly Operational Overview (May 2026) ERCOT Public June 15, 2026",
          "Of the 8,900 MW that have received Approval to Energize, ERCOT has observed a non-simultaneous monthly peak consumption of 3,800 MW in May 2026."]
JUL_OV = ["ERCOT Monthly Operational Overview (July 2026) ERCOT Public August 17, 2026",
          "Of the 9,456 MW that have received Approval to Energize, ERCOT has observed a non-simultaneous monthly peak consumption of 4,370 MW in July 2026."]


class Overviews(unittest.TestCase):
    def test_kinds(self):
        self.assertTrue(m.is_status_update(DECK))
        self.assertFalse(m.is_overview(DECK))
        self.assertTrue(m.is_overview(JUL_OV))
        self.assertFalse(m.is_status_update(JUL_OV))
        self.assertTrue(m.OVERVIEW.search("ERCOT-Monthly-Operational-Overview-September.pdf"))
        self.assertTrue(m.OVERVIEW.search("ERCOT-Monthly-Operational-Overview-Final-May-2026.pdf"))

    def test_one_row_a_month(self):
        docs = [("https://www.ercot.com/x/June-19-LLWG-Report.pptx", "June-19-LLWG-Report.pptx", DECK),
                ("https://www.ercot.com/files/docs/2026/06/15/ERCOT-Monthly-Operational-Overview-Final-May-2026.pdf", "ERCOT-Monthly-Operational-Overview-Final-May-2026.pdf", MAY_OV),
                ("https://www.ercot.com/files/docs/2026/08/17/ERCOT-Monthly-Operational-Overview-July-2026.pdf", "ERCOT-Monthly-Operational-Overview-July-2026.pdf", JUL_OV)]
        self.assertEqual(str(m.newest_update(docs)), "2026-06-19")
        rows, notes = m.rows_of(docs, "2026-12-12T00:00:00Z")
        by = {(r["variable"], r["ts_utc"][:10]): r for r in rows}
        self.assertEqual(by[("approved_to_energize_mw", "2026-06-19")]["value"], 8927.0)
        self.assertEqual(by[("approved_to_energize_mw", "2026-06-19")]["source"], m.SOURCE)
        self.assertNotIn(("approved_to_energize_mw", "2026-06-15"), by)
        self.assertTrue(any("not after the newest status update" in n for n in notes))
        j = by[("approved_to_energize_mw", "2026-08-17")]
        self.assertEqual((j["value"], j["source"]), (9456.0, "ercot:monthly_operational_overview"))
        self.assertEqual(by[("observed_nonsimultaneous_peak_mw", "2026-08-17")]["x_month_as_written"], "July 2026")

    def test_no_dash(self):
        for p in (("warehouse", "connectors", "ercot_large_load_status.py"), ("tests", "test_session17110.py")):
            t = open(os.path.join(ROOT, *p), encoding="utf-8").read()
            self.assertNotIn(chr(0x2014), t)
            self.assertNotIn(chr(0x2013), t)


if __name__ == "__main__":
    unittest.main()
