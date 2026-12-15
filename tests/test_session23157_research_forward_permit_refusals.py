"""Chain 910 (session 23157): a power forward's settle and a county's permit speed are refused by name (the fourteenth thirty's pe05, "Where
will ERCOT North's August 2026 on-peak forward settle?", and pf05, "Which Texas county will approve a 400 MW campus's permits fastest?",
each refused naming nothing). The reasons are matched on the question's words before any table is read, so this test reads no table:
engine.pick on the words alone. No warehouse table, no network and no model.
"""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402


def reasons(question):
    got = engine.pick(question)
    return got[1] if got[0] is None else None


class Named(unittest.TestCase):
    def test_pe05_a_power_forward(self):
        for q in ("Where will ERCOT North's August 2026 on-peak forward settle?", "What is the PJM West on-peak forward for summer 2027?",
                  "Where did ERCOT Houston power futures trade last week?"):
            r = reasons(q)
            self.assertIsNotNone(r, q)
            self.assertEqual(r[0], "none", q)
            self.assertTrue(any("no power forward, futures or swap price is held" in x for x in r[1]), (q, r))

    def test_pf05_permits(self):
        for q in ("Which Texas county will approve a 400 MW campus's permits fastest?", "Which Texas counties approve data center rezoning quickest?"):
            r = reasons(q)
            self.assertIsNotNone(r, q)
            self.assertTrue(any("no table of permits, zoning or local approval times is held" in x for x in r[1]), (q, r))

    def test_neighbours_are_not_refused_by_these(self):
        for q in ("What was the average day-ahead price at ERCOT's North hub in August 2025?",
                  "How many MW of large load had ERCOT approved to energize, and how many were observed running, in its latest report held?"):
            r = reasons(q)
            self.assertFalse(r and any("forward, futures" in x or "permits, zoning" in x for x in r[1]), (q, r))


if __name__ == "__main__":
    unittest.main()
