"""The trader view audit of 26 November, finding 3 (docs/reviews/trader-model-audit-2026-11-26.md), decided by chain 795
on 29 November 2026 (the branch of session 11406): the board's off-peak week is the mean of its hours.

The week's "Off-peak DA" was the mean of 7 daily off-peak means, so a weekend day's 24 off-peak hours counted as much as
a weekday's 8. warehouse/derived/board_page.py (build_week) weighs each day's mean by its off-peak hours (off_hours),
which is the mean of every off-peak hour of the week. Measured on the page's own hourly files: the week to 25 November
2026, SP15 42.72 to 39.36, NP15 57.22 to 58.74, SPP North 19.08 to 16.61; the board of 28 November, SP15 41.08 to 36.95,
SPP North 24.70 to 21.35; the board of 29 November, SP15 40.71 to 36.34. The site file is rebuilt at landing by the desk:
a board built before shows the mean of the daily means, one built after the mean of the hours, at every hub alike."""
import collections
import datetime as dt
import json
import os
import sys
import unittest
from zoneinfo import ZoneInfo

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))


def board():
    try:
        import board_page
    except Exception as exc:  # the builder imports the warehouse's libraries
        raise unittest.SkipTest(f"board_page does not import here: {exc}")
    return board_page


def week(hid, end, bp):
    with open(os.path.join(SITE, "public", "board", "h", hid + ".json"), encoding="utf-8") as f:
        hf = json.load(f)
    tz = ZoneInfo(hf["tz"])
    by = collections.defaultdict(list)
    for i, v in enumerate(hf["da"]):
        loc = dt.datetime.fromtimestamp((hf["t0"] + i) * 3600, tz=dt.timezone.utc).astimezone(tz)
        by[loc.date()].append((loc, v))
    days = [end - dt.timedelta(days=k) for k in range(6, -1, -1)]
    daily, weights, hours = [], [], []
    for d in days:
        work = d.weekday() < 5 and d not in bp.pb.nerc_holidays([d.year])
        off = [v for loc, v in by[d] if not (work and 6 <= loc.hour <= 21)]
        if not off:
            raise unittest.SkipTest(f"{hid}: the page's hourly file holds no hour of {d}")
        daily.append(sum(off) / len(off))
        weights.append(bp.off_hours(d.isoformat() + "T00:00:00Z", hf["tz"]))
        assert len(off) == weights[-1], (d, len(off), weights[-1])
        hours += off
    rule = sum(x * w for x, w in zip(daily, weights)) / sum(weights)   # build_week's rule
    return sum(daily) / 7, rule, sum(hours) / len(hours)


class OffPeakWeekWeighsHours(unittest.TestCase):
    def test_off_hours(self):
        bp = board()
        self.assertEqual(bp.off_hours("2026-11-24T00:00:00Z", "America/Los_Angeles"), 8)      # a Tuesday
        self.assertEqual(bp.off_hours("2026-11-22T00:00:00Z", "America/Los_Angeles"), 24)     # a Sunday
        self.assertEqual(bp.off_hours("2026-11-26T00:00:00Z", "America/Chicago"), 24)         # Thanksgiving
        self.assertEqual(bp.off_hours("2026-11-01T00:00:00Z", "America/Chicago"), 25)         # the clocks go back, a Sunday
        self.assertEqual(bp.off_hours("2026-03-09T00:00:00Z", "America/Chicago"), 8)          # a Monday after the change

    def test_the_rule_is_in_build_week(self):
        with open(os.path.join(ROOT, "warehouse", "derived", "board_page.py"), encoding="utf-8") as f:
            src = f.read()
        self.assertIn('if v == "da_offpeak_mean_usd":', src)
        self.assertIn("w = [off_hours(d, tz) for d in ds]", src)
        self.assertIn("return sum(x * k for x, k in zip(vals, w)) / sum(w)", src)

    PINNED = {("2026-11-25", "caiso-th-sp15-gen-apnd"): (42.72, 39.36), ("2026-11-25", "caiso-th-np15-gen-apnd"): (57.22, 58.74),
              ("2026-11-25", "spp-sppnorth-hub"): (19.08, 16.61), ("2026-11-28", "caiso-th-sp15-gen-apnd"): (41.08, 36.95),
              ("2026-11-28", "spp-sppnorth-hub"): (24.70, 21.35), ("2026-11-29", "caiso-th-sp15-gen-apnd"): (40.71, 36.34),
              ("2026-11-29", "caiso-th-np15-gen-apnd"): (49.12, 47.22), ("2026-11-29", "spp-sppnorth-hub"): (27.53, 25.93)}

    def test_the_figures_of_the_board(self):
        bp = board()
        with open(os.path.join(SITE, "data", "board.json"), encoding="utf-8") as f:
            b = json.load(f)
        rows = {w["hub"]: w for w in b["week"]}
        forms = set()
        for hid in ("caiso-th-sp15-gen-apnd", "caiso-th-np15-gen-apnd", "spp-sppnorth-hub"):
            m = rows[hid]["means"]["da_offpeak_mean_usd"]
            days_mean, rule, hourly = week(hid, dt.date.fromisoformat(m["end"]), bp)
            self.assertAlmostEqual(rule, hourly, places=9)                  # build_week's rule is the hour-weighted mean
            pin = self.PINNED.get((b["built"][:10], hid))
            if pin:
                self.assertEqual((round(days_mean, 2), round(rule, 2)), pin)
            was, now = abs(days_mean - m["v"]) < 0.005, abs(rule - m["v"]) < 0.005
            self.assertTrue(was or now, (hid, m, days_mean, rule))
            if was != now:
                forms.add("before" if was else "after")
        self.assertLessEqual(len(forms), 1, "one rule at every hub: a board built before the change, or after it")

    def test_the_words(self):
        with open(os.path.join(SITE, "components", "board", "BoardView.tsx"), encoding="utf-8") as f:
            s = f.read()
        self.assertIn('da_offpeak_mean_usd: "The mean of every off-peak hour of the latest 7 days, each hour counted once', s)
        self.assertIn("or 10 or more when a NERC holiday falls among them", s)   # main's words of session 11411, kept
        for name, words in (("price_board.md", "**The off-peak week is the mean of its hours"), ("price_board.md", "all 24 hours of a CAISO Saturday are off-peak"),
                            ("trader_view.md", "weighs each day by its off-peak hours, so each hour counts once"), ("trader_view.md", "all of a CAISO Saturday is off-peak")):
            with open(os.path.join(ROOT, "docs", "methods", name), encoding="utf-8") as f:
                t = f.read()
            self.assertIn(words, t)
            self.assertNotIn(chr(0x2014), t)


if __name__ == "__main__":
    unittest.main()
