"""Session 31003: queue_outcomes_annual and caiso_midday_exports_monthly. No network, no table on disk: made-up rows only."""

import os
import re
import sys
import unittest

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import caiso_midday_exports as cme  # noqa: E402
import queue_outcomes as qo  # noqa: E402

REGIONS = ["CAISO", "ERCOT", "ISO-NE", "MISO", "NYISO", "PJM", "SPP", "Southeast", "West"]


def queue(years, per=40, skip=()):
    """per requests of 10 MW a region and year: half withdrawn, a quarter operating, a quarter active."""
    rows = []
    for y in years:
        for r in REGIONS:
            if (r, y) in skip:
                continue
            for i in range(per):
                st = "withdrawn" if i % 2 == 0 else "operational" if i % 4 == 1 else "active"
                rows.append((st, r, r + "_BA", float(y), 10.0, float(y + 1) if st == "withdrawn" else float("nan")))
    return pd.DataFrame(rows, columns=["q_status", "region", "lbnl_entity", "year", "mw", "wd_year"])


class QueueOutcomes(unittest.TestCase):
    def test_shares_and_regions(self):
        rows = qo.cohort_rows(queue(range(2000, 2026)))
        v = {(e, y, k): x for e, _, y, k, x, _ in rows}
        self.assertEqual(v["queue:us:all", 2010, "cohort_requests"], 360)
        self.assertEqual(v["queue:us:all", 2010, "cohort_mw"], 3600)
        self.assertEqual(v["queue:ercot:all", 2010, "cohort_withdrawn_mw_pct"], 50)
        self.assertEqual(v["queue:ercot:all", 2010, "cohort_operating_requests_pct"], 25)
        for (e, y, k), x in v.items():
            if k == "cohort_mw":
                self.assertAlmostEqual(sum(v[e, y, f"cohort_{s}_mw_pct"] for s in qo.WORD.values()), 100, places=3)
        self.assertEqual({e for e, _, _ in v}, {"queue:us:all", "queue:ercot:all", "queue:caiso:all", "queue:west:all", "queue:southeast:all"})
        self.assertEqual(min(y for _, y, _ in v), 2003)

    def test_a_thin_region_year_has_no_row(self):
        d = pd.concat([queue(range(2000, 2026), skip={("CAISO", 2022)}), queue([2022], per=2)[lambda x: x["region"] == "CAISO"]])
        got = {(e, y) for e, _, y, _, _, _ in qo.cohort_rows(d)}
        self.assertNotIn(("queue:caiso:all", 2022), got)
        self.assertIn(("queue:us:all", 2022), got)

    def test_the_us_starts_where_most_grids_are_held(self):
        counts = pd.DataFrame({r: {y: 0 if (y < 2008 and i > 2) else 50 for y in range(2000, 2026)} for i, r in enumerate(REGIONS)})
        start, held = qo.held_from(counts, 2000)
        self.assertEqual((start, held[2007], held[2008]), (2008, 3, 9))

    def test_unknown_status_and_left_out_areas(self):
        d = queue([2010])
        d.loc[0, "q_status"] = "unknown"
        d.loc[1, "lbnl_entity"] = "PSCo"
        self.assertEqual(len(qo.comprehensive(d)), len(d) - 2)

    def test_a_count_that_differs_from_the_publisher_stops_the_build(self):
        a = pd.DataFrame({"active": [1.0]}, index=[2010])
        qo.same(a, a, "x", 0)
        for b in (a + 1, a.rename(index={2010: 2011})):
            with self.assertRaises(RuntimeError):
                qo.same(a, b, "x", 0)

    def test_the_implied_withdrawal_must_add_up(self):
        d = queue(range(2000, 2026))
        w = pd.DataFrame({"n": 1.0, "gw": 0.5}, index=range(2000, 2026))
        b = {"Active (2024)": 2290.0, "Suspended (2024)": 114.0, "New additions (2025)": 603.0, "Active (2025)": -2061.0,
             "Suspended (2025)": -137.0, "Online (2025)": -53.0, "Withdrawn (2025, implied)": 756.0}
        v = {(y, k): x for _, _, y, k, x, _ in qo.published_rows(d, {"balance": b, "withdrawn": w})}
        self.assertEqual(v[2025, "withdrawn_implied_mw"], 756000)
        self.assertEqual(v[2025, "active_year_end_mw"], 2061000)
        self.assertEqual(v[2025, "withdrawn_dated_mw"], 500)
        with self.assertRaises(RuntimeError):
            qo.published_rows(d, {"balance": {**b, "Withdrawn (2025, implied)": 700.0}, "withdrawn": w})


def utc(index):
    return index.strftime("%Y-%m-%dT%H:%M:%SZ")


class MiddayExports(unittest.TestCase):
    def month(self, month, f):
        h = cme.month_hours(month)
        return pd.DataFrame({"mw": [f(t) for t in h.tz_convert(cme.TZ)], "from_ties": False}, index=h)

    def test_months_keep_the_clock_changes(self):
        self.assertEqual([len(cme.month_hours(m)) for m in ("2025-03", "2025-11", "2025-07")], [743, 721, 744])

    def test_solar_hours_follow_the_pacific_clock(self):
        # export 100 MW from 09:00 to 16:00 local, import 50 otherwise, in the month whose clock changes
        d = self.month("2025-03", lambda t: 100.0 if 9 <= t.hour < 16 else -50.0)
        d = pd.concat([d, self.month("2025-04", lambda t: 1.0).iloc[:1]])
        rows, out = cme.monthly(d)
        v = {k: x for m, k, x, _ in rows if m == "2025-03"}
        self.assertEqual((v["midday_net_interchange_mw"], v["midday_exporting_hours"], v["midday_exports_mwh"]), (100, 217, 21700))
        self.assertEqual((v["all_exporting_hours"], v["all_hours_in_month"]), (217, 743))
        self.assertEqual(v["all_net_interchange_mwh"], 21700 - 50 * (743 - 217))
        self.assertEqual(out, [("2025-04", "in progress")])

    def test_exports_are_not_netted_against_import_hours(self):
        d = self.month("2025-07", lambda t: 100.0 if t.day == 1 else -100.0)
        v = {k: x for _, k, x, _ in cme.monthly(d)[0]}
        self.assertEqual((v["midday_exports_mwh"], v["midday_exporting_hours"]), (700, 7))
        self.assertLess(v["midday_net_interchange_mwh"], 0)

    def test_a_short_month_is_left_out(self):
        d = self.month("2025-07", lambda t: 1.0)
        self.assertEqual(cme.monthly(d.drop(d.index[100:160]))[0], [])
        self.assertTrue(cme.monthly(d.drop(d.index[100:120]))[0])

    def test_ties_stand_in_only_when_whole(self):
        h = utc(pd.date_range("2025-07-01", periods=100, freq="h", tz="UTC"))
        ties = pd.DataFrame([(e, t, 5.0) for t in h for e in ("CISO-A", "CISO-B")], columns=["entity", "ts_utc", "value"])
        total = pd.DataFrame({"ts_utc": h[:98], "value": 10.0})
        out, agree = cme.net_interchange(total, ties.iloc[:-1])  # hour 98 has both ties, hour 99 has one
        self.assertEqual((len(out), int(out["from_ties"].sum()), out["mw"].iloc[-1], agree), (99, 1, 10.0, 1.0))
        with self.assertRaises(RuntimeError):
            cme.net_interchange(total.assign(value=-10.0), ties)


class Pages(unittest.TestCase):
    def test_the_method_pages(self):
        for n, t in (("queue_outcomes", qo.NAME), ("caiso_midday_exports", cme.NAME)):
            with open(os.path.join(ROOT, "docs", "methods", n + ".md"), encoding="utf-8") as f:
                s = f.read()
            self.assertIn(t, s)
            self.assertNotIn(chr(0x2014), s)
            self.assertIsNone(re.search(r"\.(py|csv|yaml)\b|warehouse/|runs/", s))


if __name__ == "__main__":
    unittest.main()
