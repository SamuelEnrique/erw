"""Session 23089 (chain 910): a rate a lender charges on a loan is refused by name (the tenth thirty's lb06).

"What interest rate do banks charge on construction loans for solar farms?" was refused with no reason named, where the set expected a
refusal by name. The engine's entry for loans, defaults and the cost of capital (engine_places.NOT_HELD_RE, session 23035) now holds a rate
on a loan, a lending, borrowing, mortgage or prime rate, a borrowing cost, a loan spread, SOFR and LIBOR too, and its reason names what is
held: the Treasury yields at 2, 10 and 30 years (q_treasury_yield_year since session 23088). The words session 23035 pinned stay.

No table, no network and no model.
"""
import os
import sys
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

LB06 = "What interest rate do banks charge on construction loans for solar farms?"


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        got = engine.pick(question)
    return getattr(got[0], "NAME", None), got[1]


class TheRefusal(unittest.TestCase):
    def test_a_rate_on_a_loan_is_refused_by_name(self):
        for q in (LB06, "What is the cost of debt for a utility-scale battery project in Texas?", "What was the average 30-year mortgage rate in 2025?",
                  "How much did SOFR move in 2025?", "What lending rates do banks offer wind developers?",
                  "What is the default rate on loans to battery storage projects in ERCOT?"):
            name, why = pick(q)
            self.assertIsNone(name, q)
            text = " ".join(str(x) for x in why[1])
            self.assertIn("no loan, default or cost-of-capital series is held", text, q)      # session 23035's words
            self.assertIn("no rate a lender charges on a loan; held: the market yields on US Treasury securities at 2, 10 and 30 years", text, q)

    def test_what_is_not_a_loan_rate_is_read_as_before(self):
        self.assertEqual(pick("How far did the ten-year Treasury yield move over 2025?")[0], "treasury_yield_year")
        for q in ("How many large loads did ERCOT approve to energize in 2025?",
                  "What was the CO2 rate of ERCOT's grid in 2025, in kilograms per MWh?"):
            _, why = pick(q)
            self.assertNotIn("rate a lender charges", " ".join(str(x) for x in (why[1] if isinstance(why[1], (list, tuple)) else [why[1]])), q)


if __name__ == "__main__":
    unittest.main()
