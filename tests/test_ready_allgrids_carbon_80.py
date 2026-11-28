"""Session 11420 (chain 770, part C, ready branch wip/ready-allgrids-carbon-80): the regions builder's "last 12
months" carbon intensity needs 80 percent of the period's hours.

Carried over from session 11419's test of finding 70 (docs/reviews/changed-since-audit-2026-11-28.md, section
"Gate 4 of 28 November", branch wip/audit-changed-70, `033fb7ae4`), which showed the finding: gate 4's weekly step
(`eia930_emissions.py --more --days 10`, Sundays from 29 November) writes ten days of EIA's hourly CO2 for 17
authorities and 13 regions, and build_mix_carbon (warehouse/derived/siting_regions.py) printed a place's carbon
intensity for the whole 12 months from those 240 of 8,760 hours (2.7 percent), while the five years beside it need
80 percent of theirs.

On this branch the period's figure and its hour-of-day profile are written null under 80 percent of the period's
hours, with the reason in the words a hub's price already uses ("too few: N of the period's H hours held (the floor
is 80 percent)") and the span held as the period. The five years and the monthly trend are as before.

The values are placeholders of the test's own, not figures of any place: the test is about how many hours the printed
figure rests on.
"""
import os
import sys
import unittest
from datetime import date

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import siting_regions as sr  # noqa: E402

PLACE = {"code": "TVA", "kind": "authority", "members": ["TVA"], "tz": "America/Chicago"}
FUEL = pd.DataFrame({"code": pd.Series(dtype=str), "variable": pd.Series(dtype=str), "v": pd.Series(dtype=float)})


def hours(start, end, v=400.0, ba="TVA"):
    ts = pd.date_range(start, end, freq="h")
    return pd.DataFrame({"ba": ba, "ts_utc": ts.strftime("%Y-%m-%dT%H:%M:%SZ"), "v": v, "from_emissions": True})


def ten_days():
    """What the first Sunday pull writes for one authority: the ten whole UTC days before 29 November 2026."""
    return hours("2026-11-19T00:00:00Z", "2026-11-28T23:00:00Z")


def build(rows, today=date(2026, 12, 1)):
    P = sr.Periods(today=today)
    return P, sr.build_mix_carbon(PLACE, P, sr.Sources({}), FUEL, rows)


class Measure(unittest.TestCase):
    def test_measure(self):
        P, sec = build(ten_days())
        self.assertEqual(P.label, "2025-12-01..2026-11-30")
        self.assertEqual(P.hours, 8760)
        self.assertEqual(len(ten_days()), 240)
        self.assertAlmostEqual(100 * len(ten_days()) / P.hours, 2.74, places=2)
        # the five years beside it are each null: they need 80 percent of their hours
        self.assertTrue(all(v is None for v in sec["intensity"]["years"]["v"]))


class Floor(unittest.TestCase):
    def test_ten_days_are_blank_with_their_reason(self):
        """Finding 70: the first December build after the first Sunday pull prints no 12-month figure."""
        P, sec = build(ten_days())
        cell = sec["intensity"]
        self.assertIsNone(cell["v"])
        self.assertEqual(cell["held"], "too few: 240 of the period's 8,760 hours held (the floor is 80 percent)")
        self.assertEqual(cell["period"], "2026-11-19..2026-11-28")
        self.assertEqual(sec["intensity_by_hour"], [None] * 24)
        self.assertEqual(sec["intensity_by_hour_held"], cell["held"])
        # the monthly trend still shows the month it holds
        self.assertEqual(cell["trend"]["v"][-1], 400.0)

    def test_the_words_are_the_hub_floor_words(self):
        self.assertEqual(sr.COVER_FLOOR, sr.YEAR_FLOOR)
        src = open(os.path.join(ROOT, "warehouse", "derived", "siting_regions.py"), encoding="utf-8").read()
        words = "hours held (the floor is 80 percent)"
        self.assertGreaterEqual(src.count(words), 3)   # the hub price, the congestion share, the carbon intensity

    def test_at_the_floor_it_prints(self):
        """The whole period but its last 1,752 hours (20 percent): 7,008 of 8,760, exactly 80 percent, prints."""
        P, _ = build(ten_days())
        rows = hours("2025-12-01T00:00:00Z", "2026-11-30T23:00:00Z")
        keep = rows.iloc[:int(sr.COVER_FLOOR * P.hours)]
        self.assertEqual(len(keep), 7008)
        _, sec = build(keep)
        self.assertEqual(sec["intensity"]["v"], 400.0)
        self.assertIsNone(sec["intensity"]["held"])
        self.assertEqual(sec["intensity"]["period"], P.label)
        self.assertIsNone(sec["intensity_by_hour_held"])
        self.assertEqual(sec["intensity_by_hour"], [400.0] * 24)

    def test_one_hour_under_the_floor_is_blank(self):
        P, _ = build(ten_days())
        rows = hours("2025-12-01T00:00:00Z", "2026-11-30T23:00:00Z").iloc[:7007]
        _, sec = build(rows)
        self.assertIsNone(sec["intensity"]["v"])
        self.assertTrue(sec["intensity"]["held"].startswith("too few: 7,007 of the period's 8,760 hours held"))

    def test_a_whole_period_prints_as_before(self):
        P, _ = build(ten_days())
        rows = hours("2025-12-01T00:00:00Z", "2026-11-30T23:00:00Z", v=300.0)
        _, sec = build(rows)
        self.assertEqual(sec["intensity"]["v"], 300.0)
        self.assertEqual(sec["intensity"]["period"], "2025-12-01..2026-11-30")
        self.assertIsNone(sec["intensity"]["held"])

    def test_an_hour_held_twice_counts_once(self):
        """Hours are counted, not rows: ten days written twice are still 240 hours."""
        _, sec = build(pd.concat([ten_days(), ten_days()], ignore_index=True))
        self.assertTrue(sec["intensity"]["held"].startswith("too few: 240 of"))

    def test_the_site_knows_the_reason_kind(self):
        ts = open(os.path.join(ROOT, "site", "app", "cost-of-power", "regions.ts"), encoding="utf-8").read()
        self.assertIn('"too few"', ts)


if __name__ == "__main__":
    unittest.main()
