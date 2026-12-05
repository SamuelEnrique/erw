"""Chain 800, session 13100: the "today so far" strip's check key ends at its last hour shown, not at the end of the day.

Energy Research Warehouse (ERW). components/mix/Today (drawn by the Grid tool's Mix view for every grid) sums the hours
of the newest UTC day that eia930_generation_latest holds when the page is drawn: a part of a day, by design. Its check
key named the whole UTC day, so once the table filled the day in, scripts/check-values.mjs summed more hours than the
page had. A local build's check-values run on 5 December 2026 (18:15 UTC) failed on the four held grids' /grid/<iso>
addresses, whose renders came from a fetch cache of about 11:00 UTC: /grid/pjm showed 396,397 MWh for 2026-12-04 (four
hours) against 2,298,918 (24 hours) in Supabase. The figures below are PJM's hours as Supabase held them on 5 December
2026 (table eia930_generation_latest, entity eia930:PJM, variable net_generation_mw, read over SUPABASE_DB_URL).
"""
import os
import re
import unittest
from datetime import datetime, timedelta, timezone

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
NOW = os.path.join(ROOT, "site", "components", "mix", "Now.tsx")
CV = os.path.join(ROOT, "site", "scripts", "check-values.mjs")

# eia930_generation_latest, eia930:PJM, net_generation_mw, 2026-12-04 00:00 to 23:00 UTC (Supabase, 5 December 2026)
PJM_DAY = [101093, 100626, 98168, 96510, 93273, 90541, 89412, 88727, 88997, 89706, 91664, 96514,
           99839, 100812, 98504, 97768, 96857, 96535, 96597, 95994, 95870, 96939, 99404, 98568]


def src(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def today_key(rows):
    """The strip's rule (components/mix/Now.tsx, Today): the newest day, its hours, and the key's window as drawn."""
    day = max(t for t, _ in rows).date()
    hours = sorted(t for t, _ in rows if t.date() == day)
    start = datetime(day.year, day.month, day.day, tzinfo=timezone.utc)
    return start, hours[-1] + timedelta(hours=1), sum(v for t, v in rows if t.date() == day)


def esum(rows, start, end):
    """check-values.mjs series_esum: the rows with start <= ts_utc < end, summed."""
    return sum(v for t, v in rows if start <= t < end)


class TodayKey(unittest.TestCase):
    def test_key_ends_at_the_last_hour_shown(self):
        s = src(NOW)
        self.assertIn("const upTo = Date.parse(last) + H;", s)
        self.assertIn("series_esum|${LATEST}|${entity}|net_generation_mw|${day}T00:00:00Z|${iso(upTo)}", s)
        self.assertNotIn("+ 24 * H)}`} raw={total}", s, "the key must not name the whole UTC day")
        self.assertEqual(s.count("check="), 2, "tests/test_session473.py counts the file's keys")

    def test_check_values_reads_the_window_half_open(self):
        s = src(CV)
        m = re.search(r'if \(p\[0\] === "series_esum"\) \{(.*?)\n  \}', s, re.S)
        self.assertIsNotNone(m)
        self.assertIn("ts_utc.gte.${start},ts_utc.lt.${end}", m.group(1))

    def test_a_part_day_checks_the_same_after_the_day_fills_in(self):
        d0 = datetime(2026, 12, 4, tzinfo=timezone.utc)
        drawn = [(d0 + timedelta(hours=h), v) for h, v in enumerate(PJM_DAY[:4])]
        later = [(d0 + timedelta(hours=h), v) for h, v in enumerate(PJM_DAY)]
        start, end, shown = today_key(drawn)
        self.assertEqual(shown, 396397)
        self.assertEqual(end, d0 + timedelta(hours=4))
        self.assertEqual(esum(later, start, end), shown)
        # the old key, the whole day, read after the day filled in: the miss of 5 December 2026
        self.assertEqual(esum(later, start, start + timedelta(hours=24)), 2298918)


if __name__ == "__main__":
    unittest.main()
