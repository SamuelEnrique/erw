"""Ready branch wip/ready-board-week-calendar (session 11416, chain 770 part C): the board's second audit of 28 November,
finding 1 (docs/reviews/board-model-audit-2026-11-28.md), made real for Samuel's ruling. The change of the week's
day-ahead mean and of "RT minus DA, week" is on the 7 calendar days before the week's last 7, from the board's own
complete local days, not on the 7 days before that the trader table holds (which skipped ERCOT's 16 November). Carries
over tests/test_audit_board2_1.py (branch wip/audit-board2-1), its measured gap now the branch's figure.

Measured on the file built 2026-11-28T03:44:37Z (runs/c770/11416/board_week.py): ERCOT Hub average's change -1.6915 to
+0.5901 USD/MWh; the sign turns at five of six ERCOT hubs; CAISO ZP26 -5.778 to -6.6919; SP15 and NP15 lose their change
(16 November's real time is held nowhere). The page file is rebuilt at landing by the desk."""
import datetime as dt
import json
import os
import sys
import unittest

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
BEFORE = "2026-11-28T03:44:37Z"
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import board_page as bp  # noqa: E402


def frame(vals):
    days = sorted(vals)
    return pd.DataFrame({"mean": [vals[d] for d in days], "offpeak": [vals[d] for d in days]}, index=pd.Index(days))


class TheRule(unittest.TestCase):
    def setUp(self):
        self.saved = (bp.here, bp.pb.read_table, bp.ls.held_grids)
        nov = lambda d: dt.date(2026, 11, d)   # noqa: E731
        rows = []
        for d in range(1, 27):
            ts = f"2026-11-{d:02d}T06:00:00Z"
            rows.append(("ercot:HB_HUBAVG", "da_mean_usd", ts, 30.0 + (d >= 20)))
            if d != 16:  # the trader table lacks the real time of 16 November
                rows.append(("ercot:HB_HUBAVG", "da_rt_spread_mean_usd", ts, -4.0 if d >= 20 else (-10.0 if d == 12 else -2.0)))
        t = pd.DataFrame(rows, columns=["entity", "variable", "ts_utc", "value"]).assign(market="ercot")
        top = pd.DataFrame(columns=["entity", "market", "ts_utc", "value", "freq"])
        bp.here = lambda name: True
        bp.pb.read_table = lambda name, **k: t if name == "iso_trader_daily" else top
        bp.ls.held_grids = lambda: set()
        da = {nov(d): 30.0 + (d >= 20) for d in range(1, 27)}
        rt = {nov(d): da[nov(d)] + (-4.0 if d >= 20 else (-10.0 if d == 12 else -2.0)) for d in range(1, 27)}
        self.daily = {("ercot:HB_HUBAVG", "da"): frame(da), ("ercot:HB_HUBAVG", "rt"): frame(rt)}

    def tearDown(self):
        bp.here, bp.pb.read_table, bp.ls.held_grids = self.saved

    def test_change_on_the_7_calendar_days_before(self):
        week, _ = bp.build_week(lambda *a: None, self.daily)
        m = week[0]["means"]["da_rt_spread_mean_usd"]
        self.assertEqual(m["end"], "2026-11-26")
        self.assertEqual(m["v"], -4.0)
        # 13 to 19 November, all -2.0 on the board's own days: change -2.0 (the old rule took 12 to 19 November
        # without 16, with 12 November's -10.0 in it)
        self.assertEqual(m["ch"], -2.0)
        self.assertEqual(week[0]["means"]["da_mean_usd"]["ch"], 1.0)

    def test_the_old_rule_without_the_daily_frames_gives_no_change(self):
        week, _ = bp.build_week(lambda *a: None, None)
        self.assertIsNone(week[0]["means"]["da_rt_spread_mean_usd"]["ch"])

    def test_a_missing_board_day_gives_no_change(self):
        rt = self.daily[("ercot:HB_HUBAVG", "rt")].drop(index=dt.date(2026, 11, 16))
        week, _ = bp.build_week(lambda *a: None, {**self.daily, ("ercot:HB_HUBAVG", "rt"): rt})
        self.assertIsNone(week[0]["means"]["da_rt_spread_mean_usd"]["ch"])

    def test_the_builder_and_the_words(self):
        with open(os.path.join(ROOT, "warehouse", "derived", "board_page.py"), encoding="utf-8") as f:
            src = f.read()
        self.assertIn('CALENDAR_PREV = {"da_mean_usd": "mean", "da_rt_spread_mean_usd": "mean"}', src)
        self.assertIn("week, spikes = build_week(log, daily)", src)
        for name in ("BoardView.tsx", "Workbench.tsx"):
            with open(os.path.join(SITE, "components", "board", name), encoding="utf-8") as f:
                self.assertIn("the change is on the 7 calendar days before them, from the board's own hours", f.read(), name)
        with open(os.path.join(ROOT, "docs", "methods", "price_board.md"), encoding="utf-8") as f:
            self.assertIn("**The week's change on the 7 calendar days before (session 11416", f.read())


class TheFile(unittest.TestCase):
    def test_ercot_hub_average(self):
        with open(os.path.join(SITE, "data", "board.json"), encoding="utf-8") as f:
            b = json.load(f)
        w = next(x for x in b["week"] if x["hub"] == "ercot-hb-hubavg")
        m = w["means"]["da_rt_spread_mean_usd"]
        with open(os.path.join(SITE, "public", "board", "h", "ercot-hb-hubavg.json"), encoding="utf-8") as f:
            h = json.load(f)
        holidays = bp.pb.nerc_holidays(range(2018, 2028))
        d = {}
        for k in ("da", "rt"):
            idx = pd.DatetimeIndex([pd.Timestamp((h["t0"] + i) * 3600, unit="s", tz="UTC") for i in range(len(h[k]))])
            d[k] = bp.daily_of(pd.Series(h[k], index=idx, dtype="float64").dropna(), "America/Chicago", "ercot", holidays)
        end = dt.date.fromisoformat(m["end"])
        cal = [end - dt.timedelta(days=k) for k in range(13, 6, -1)]
        prior = sum(d["rt"].at[x, "mean"] - d["da"].at[x, "mean"] for x in cal) / 7
        if b["built"] == BEFORE:
            self.assertAlmostEqual(m["ch"], -1.6915, places=4)            # as built, on the trader table's days
            self.assertAlmostEqual(m["v"] - prior, 0.5901, places=4)      # this branch's figure
        else:
            self.assertAlmostEqual(m["ch"], m["v"] - prior, delta=0.001)  # rebuilt on this branch


if __name__ == "__main__":
    unittest.main()
