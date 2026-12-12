"""Chain 870, session 17070 (Samuel's part B of 11 December 2026): Texas beside New York and Bonneville in
large_load_wait_summary, from ERCOT's dated documents in aggregate. ERCOT names no request, so nothing of Texas is a
measured wait: a lower bound for the cohort held by the pause, ERCOT's projection for two QSA cohorts (expected, never
measured), and the loads qualified in Batch Zero.

The saved ERCOT texts are on the data machine only (warehouse/raw is not in git): the case that reads them is skipped
elsewhere; the rules are pinned on the code everywhere.
"""

import datetime as dt
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
RAW = os.path.join(ROOT, "warehouse", "raw", "large_load_statements")
MAIN_RAW = os.path.join(os.path.dirname(ROOT), "erw", "warehouse", "raw", "large_load_statements")


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def raw_root():
    for r in (RAW, MAIN_RAW):
        if os.path.exists(os.path.join(r, "S870", "text")) and os.path.exists(os.path.join(r, "S308", "text")):
            return r
    return None


class TexasRules(unittest.TestCase):
    def test_texas_is_read_not_typed(self):
        s = read("warehouse", "derived", "large_load_wait_summary.py")
        self.assertIn("tx = ercot_rows(a.raw_root, now)", s)
        # every ERCOT figure comes from a sentence of a saved document; a missing one raises
        self.assertIn('raise ValueError(f"ERCOT: {what}: the sentence is not in the saved document")', s)
        self.assertNotIn("6608", s)
        self.assertNotIn("180,072", s)
        # a projection is never written as a measured wait, and no median is made for Texas
        self.assertIn('"expected_at_least"', s)
        self.assertNotIn('variable="median_at_least", value=round(waited', s)

    def test_the_method_says_it_plainly(self):
        m = read("docs", "methods", "large_load_waits.md")
        self.assertIn("## ERCOT (Texas): aggregates only (chain 870, 11 December 2026)", m)
        self.assertIn("ERCOT publishes no request by name, number or size", m)
        self.assertIn("never a measured wait", m)
        y = read("warehouse", "metadata", "variables", "large_load_wait_summary.yaml")
        for v in ("expected_at_least", "expected_at_most", "waited_at_least"):
            self.assertIn(f"- name: {v}\n", y)

    def test_no_dash(self):
        for p in (("warehouse", "derived", "large_load_wait_summary.py"), ("docs", "methods", "large_load_waits.md"),
                  ("warehouse", "metadata", "variables", "large_load_wait_summary.yaml"), ("tests", "test_session17070.py")):
            t = read(*p)
            self.assertNotIn(chr(0x2014), t, p)
            self.assertNotIn(chr(0x2013), t, p)


@unittest.skipUnless(raw_root(), "ERCOT's saved documents are on the data machine only")
class TexasFromTheDocuments(unittest.TestCase):
    def setUp(self):
        import large_load_wait_summary as w
        self.w = w
        self.rows = w.ercot_rows(raw_root(), "2026-12-11T21:00:00Z")
        self.by = {(r["entity"], r["variable"]): r for r in self.rows}

    def test_the_pause_cohort(self):
        e = "llwaitsum:ercot:approval_to_energize_paused"
        self.assertEqual(self.by[(e, "requests")]["value"], "17")
        self.assertEqual(self.by[(e, "lower_bounds")]["value"], "17")
        self.assertEqual(self.by[(e, "measured")]["value"], "0")
        w = self.by[(e, "waited_at_least")]
        self.assertEqual(w["x_days"], (dt.date(2026, 8, 26) - dt.date(2026, 8, 3)).days)
        self.assertEqual(w["unit"], "month")
        self.assertIn("slide 10", w["x_note"])
        self.assertIn("9,456 MW", w["x_note"])
        self.assertIn("129 days after the pause began", w["x_note"])

    def test_the_qsa_cohorts_are_expected(self):
        a = "llwaitsum:ercot:qsa_2026_08_to_projected_energization"
        b = "llwaitsum:ercot:qsa_2026_11_to_projected_energization"
        self.assertEqual(self.by[(a, "requests")]["value"], "6")
        self.assertEqual(self.by[(b, "requests")]["value"], "17")
        self.assertEqual(self.by[(a, "expected_at_least")]["x_days"], (dt.date(2027, 1, 1) - dt.date(2026, 8, 1)).days)
        self.assertEqual(self.by[(a, "expected_at_most")]["x_days"], (dt.date(2027, 3, 31) - dt.date(2026, 8, 1)).days)
        self.assertEqual(self.by[(b, "expected_at_most")]["x_days"], (dt.date(2027, 6, 30) - dt.date(2026, 11, 1)).days)
        for e in (a, b):
            self.assertNotIn((e, "measured"), self.by)
            self.assertIn("not a measured wait", self.by[(e, "expected_at_least")]["x_note"])

    def test_batch_zero(self):
        r = self.by[("llwaitsum:ercot:batch_zero_qualified", "requests")]
        self.assertEqual(r["value"], "344")
        self.assertIn("9 April 2027", r["x_note"])
        self.assertTrue(all(x["x_publisher"] == "ERCOT" and x["geo"] == "US-TX" for x in self.rows))
        self.assertFalse(any(chr(0x2013) in str(v) or chr(0x2014) in str(v) for x in self.rows for v in x.values()))


if __name__ == "__main__":
    unittest.main()
