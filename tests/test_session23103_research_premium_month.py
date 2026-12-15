"""Chain 910 (session 23103): the month of a year with the widest (or narrowest) Texas evening premium (the twelfth thirty's na04, "Which
month of 2025 had the widest evening price premium at ERCOT's West hub?", given the year's change by premium_years).

Pinned on a MADE-UP copy of ercot_peak_premium_monthly written here: ERCOT's West hub and the bus average, the twelve months of 2025, the
West premium 10 plus the month's number (January 11, ..., December 22) with May set to 30 and July to 4; the bus average 5 in every month
but March, 9, and June, 2. March has all its intervals less the 4 of the spring change (2,972); April at West is short (2,000 of 2,880)
and is not ranked though its premium (40) is the largest. A year named once is needed; two years, or none, are refused by name. A
question naming two years and no month stays with premium_years. No warehouse table, no network and no model.
"""
import calendar
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

COLUMNS = ["entity", "variable", "ts_utc", "value", "unit", "retrieved_at"]


def west(m):
    return {5: 30.0, 7: 4.0, 4: 40.0}.get(m, 10.0 + m)


def busavg(m):
    return {3: 9.0, 6: 2.0}.get(m, 5.0)


def write_table(folder):
    with open(os.path.join(folder, "ercot_peak_premium_monthly.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23103): ERCOT peak premium by month\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write(",".join(COLUMNS) + "\n")
        for node, prem in (("HB_WEST", west), ("HB_BUSAVG", busavg)):
            for m in range(1, 13):
                ts = f"2025-{m:02d}-01T00:00:00Z"
                n = calendar.monthrange(2025, m)[1] * 96 - (4 if m == 3 else 0)
                if node == "HB_WEST" and m == 4:
                    n = 2000
                f.write(",".join([f"ercot:{node}", "peak_minus_midday_median", ts, str(prem(m)), "USD/MWh", "2026-12-15T12:00:00Z"]) + "\n")
                f.write(",".join([f"ercot:{node}", "n_intervals", ts, str(n), "count", "2026-12-15T12:00:00Z"]) + "\n")


class TheMonth(unittest.TestCase):
    def ask(self, question, module="premium_month"):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write_table(d)
            card = engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
        if module:
            self.assertEqual(card["id"], module, card.get("refusal"))
            self.assertTrue(card["reproduced"]["python_all_matched"])
        return card

    def test_na04_the_widest_month_at_west(self):
        card = self.ask("Which month of 2025 had the widest evening price premium at ERCOT's West hub?")
        n = card["numbers"]
        self.assertEqual((n["widest_month"], n["widest_usd"], n["narrowest_month"], n["narrowest_usd"], n["months_ranked"]),
                         ("2025-05", 30.0, "2025-07", 4.0, 11))
        self.assertEqual(card["subtitle"], "In 2025, the evening price premium at ERCOT's West hub was widest in May 2025, USD 30.00 per MWh, and "
                                           "narrowest in July 2025, USD 4.00, of the 11 months ranked; not ranked, short of their 15-minute "
                                           "intervals: April 2025 (2,000)")

    def test_the_narrowest_leads_when_asked_and_the_bus_average_when_no_hub(self):
        card = self.ask("In which month of 2025 was the Texas evening premium narrowest?")
        self.assertTrue(card["subtitle"].startswith("In 2025, the evening price premium at the bus average (HB_BUSAVG) was narrowest in June "
                                                    "2025, USD 2.00 per MWh, and widest in March 2025, USD 9.00, of the 12 months ranked"),
                        card["subtitle"])

    def test_a_year_once_is_needed(self):
        for q in ("Which month had the widest evening premium in ERCOT?",
                  "Which month of 2024 or 2025 had the widest Texas evening premium?"):
            card = self.ask(q, module=None)
            self.assertIn("this answer ranks the months of one year named", card.get("refusal") or "", q)

    def test_two_years_and_no_month_stay_with_the_years_answer(self):
        card = self.ask("How far did the Texas evening price premium move from 2024 to 2025?", module=None)
        self.assertNotEqual(card.get("id"), "premium_month")


if __name__ == "__main__":
    unittest.main()
