"""The ERW forecast's method is chosen walking forward (decided by chain 795 on 29 November 2026,
docs/reviews/rulings-decided-2026-11-29.md; data request 104; the forecast audit's finding 4). Energy Research Warehouse (ERW).

For each target day the method is the one with the lowest error over the two years that end the day before it, counting
only the days held when that day's forecast is made, for hourly demand, the day's peak and the day-ahead price
(warehouse/predict/predict_score.py, "the walk-forward choice"). Made-up frames; no table is read.

    python -m pytest -q tests/test_c795_walkforward.py
"""
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import unittest
from unittest import mock

import numpy as np
import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PRED = os.path.join(ROOT, "warehouse", "predict")
sys.path.insert(0, PRED)
import predict_score as score  # noqa: E402

CANDS = ["a", "b"]


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def module(name, *p):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *p))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def frame(miss, n=1500, start="2020-01-01", hours=3):
    """An hourly frame of n days, `hours` hours each: miss = {method: an array of the day's error, or one number}."""
    days = pd.date_range(start, periods=n, freq="D")
    d = days.repeat(hours)
    hr = pd.DataFrame({"ts": pd.date_range("2020-01-01", periods=n * hours, freq="h", tz="UTC"), "day": d,
                       "hour": np.tile(np.arange(hours), n), "actual": 100.0})
    for m, e in miss.items():
        hr[m] = 100.0 + np.repeat(np.broadcast_to(np.asarray(e, dtype=float), n), hours)
        hr[m + "_lo"], hr[m + "_hi"] = hr[m] - 1, hr[m] + 1
    return hr


def walk(hr, lag=2, cands=CANDS, default="b", extra=(), **kw):
    ahead = hr["day"].max() + pd.Timedelta(days=lag)
    return score.walk_choice(score.day_errors(hr, cands, extra), list(hr["day"].unique()) + [ahead], cands, lag, default=default, **kw)


class NoLookAhead(unittest.TestCase):
    def test_a_day_or_any_later_value_never_changes_its_choice(self):
        rng = np.random.default_rng(795)
        hr = frame({"a": rng.normal(0, 5, 1100), "b": rng.normal(0, 5, 1100)}, n=1100)
        days = pd.DatetimeIndex(hr["day"].unique())
        for lag in (1, 2):
            before = walk(hr, lag)
            for i in (59, 60, 61, 400, 731, 1000, 1099):
                T = days[i]
                h2 = hr.copy()
                # every value not held when T's forecast is made: the days after T - lag, T and all that follow
                late = (h2["day"] > T - pd.Timedelta(days=lag)).to_numpy()
                h2.loc[late, "a"] += 500.0
                h2.loc[late, "actual"] -= 37.0
                h2.loc[late & (h2["hour"] == 1).to_numpy(), "b"] = np.nan
                after = walk(h2, lag)
                pd.testing.assert_frame_equal(before.loc[:T], after.loc[:T])
            # and the last day that is held does count
            i = 400
            h3 = hr.copy()
            h3.loc[h3["day"] == days[i] - pd.Timedelta(days=lag), "a"] += 1e6
            self.assertNotEqual(before.loc[days[i], "mae_a"], walk(h3, lag).loc[days[i], "mae_a"])

    def test_the_window_is_the_two_years_that_end_the_day_before(self):
        hr = frame({"a": 1.0, "b": 2.0})
        days = pd.DatetimeIndex(hr["day"].unique())
        w = walk(hr, 2)
        self.assertEqual(w.loc[days[1000], "days"], 729)          # T-730 to T-2
        self.assertEqual(walk(hr, 1).loc[days[1000], "days"], 730)  # T-730 to T-1, the price's
        T = days[1000]
        for off, moves in ((731, False), (730, True)):
            h2 = hr.copy()
            h2.loc[h2["day"] == T - pd.Timedelta(days=off), "a"] += 1e6
            self.assertEqual(walk(h2, 2).loc[T, "method"], "b" if moves else "a", off)

    def test_the_peaks_choice_reads_nothing_early(self):
        rng = np.random.default_rng(1)
        hr = frame({"a": rng.normal(0, 5, 400), "b": rng.normal(0, 5, 400)}, n=400)
        hr["operator"] = 100.0
        days = pd.DatetimeIndex(hr["day"].unique())
        ahead = days[-1] + pd.Timedelta(days=2)

        def both(h):
            h = h.copy()
            _, _, w = score.choose_walk(h, CANDS, 2, ahead, extra=["operator"])
            pk = score.peaks(h, CANDS + ["operator"])
            return score.choose_walk_peak(h, pk, CANDS, 2, ahead, w, extra=["operator"])[1]
        base = both(hr)
        for i in (100, 250, 399):
            h2 = hr.copy()
            h2.loc[h2["day"] > days[i] - pd.Timedelta(days=2), "a"] += 400.0
            pd.testing.assert_frame_equal(base.loc[:days[i]], both(h2).loc[:days[i]])
            self.assertEqual(base.loc[days[i], "by"], "rule")


class TheBestMethodChanges(unittest.TestCase):
    def setUp(self):
        # a misses by 1 for 900 days and by 9 after; b misses by 3 throughout
        self.n = 1800
        self.hr = frame({"a": np.where(np.arange(self.n) < 900, 1.0, 9.0), "b": 3.0}, n=self.n)
        self.days = pd.DatetimeIndex(self.hr["day"].unique())

    def test_the_walk_follows_and_the_whole_window_does_not(self):
        w = walk(self.hr, 2)
        self.assertEqual(w.loc[self.days[900], "method"], "a")
        self.assertEqual(w.loc[self.days[-1], "method"], "b")
        # the day the mean of a's last two years passes 3: k days of 9 among 729, (729 - k + 9k) / 729 > 3, k > 182.25
        turn = [i for i in range(900, self.n) if w.loc[self.days[i], "method"] == "b"][0]
        self.assertEqual(turn, 900 + 183 + 1)   # day T reads to T-2
        runs = score.method_runs(w, self.days)
        self.assertEqual([r[2:] for r in runs], [["b", "default"], ["a", "rule"], ["b", "rule"]])
        self.assertEqual(runs[0][0], self.days[0].strftime("%Y-%m-%d"))
        self.assertEqual(runs[-1][1], self.days[-1].strftime("%Y-%m-%d"))
        # the comparison: one choice on the last two years is made on the days it is scored on, and one on the whole window
        best, _ = score.choose(self.hr, CANDS)
        self.assertEqual(best, "b")
        whole, _ = score.choose(self.hr, CANDS, days=10 ** 5)
        self.assertEqual(whole, "b")
        choice, maes, w2 = score.choose_walk(self.hr, CANDS, 2, self.days[-1] + pd.Timedelta(days=2))
        self.assertEqual(choice, "b")
        by = self.hr.groupby("day")["erw"].first() - 100.0
        self.assertEqual(by[self.days[800]], 1.0)   # a, as it was then
        self.assertEqual(by[self.days[950]], 9.0)   # still a: the turn is not known yet, and its miss is scored
        self.assertEqual(by[self.days[1500]], 3.0)

    def test_the_last_choice_is_the_old_rules_where_the_window_is_the_same(self):
        rng = np.random.default_rng(3)
        hr = frame({"a": rng.normal(0, 4, 1200), "b": rng.normal(0, 4, 1200)}, n=1200)
        last = hr["day"].max()
        w = walk(hr, 1)                       # the price: T-730 to T-1, the last 730 days
        best, maes = score.choose(hr, CANDS)
        r = w.loc[last + pd.Timedelta(days=1)]
        self.assertEqual((r["method"], r["mae_a"], r["mae_b"]), (best, maes["a"], maes["b"]))


class TiesGapsAndLittleHistory(unittest.TestCase):
    def test_a_tie_goes_to_the_first_name(self):
        hr = frame({"a": 2.0, "b": -2.0}, n=200)
        self.assertEqual(set(walk(hr).loc[hr["day"].min() + pd.Timedelta(days=70):, "method"]), {"a"})
        hr = frame({"a": 2.004, "b": 2.001}, n=200)   # the same to the two decimals the files print
        self.assertEqual(walk(hr).iloc[-1]["method"], "a")
        self.assertEqual(walk(hr, nd=3).iloc[-1]["method"], "b")

    def test_too_little_history_is_yesterday(self):
        self.assertEqual((score.CHOICE_MIN_DAYS, score.CHOICE_DEFAULT, score.CHOICE_DAYS), (60, "yesterday", 730))
        import predict_demand as demand
        self.assertEqual(score.CHOICE_MIN_DAYS, demand.BAND_MIN)
        hr = frame({"yesterday": 5.0, "regression": 1.0}, n=100)
        choice, maes, w = score.choose_walk(hr, ["yesterday", "regression"], 2, hr["day"].max() + pd.Timedelta(days=2))
        days = pd.DatetimeIndex(hr["day"].unique())
        # day i reads days 0 to i-2: 60 scored days first at i = 61
        self.assertEqual(set(w.loc[days[:61], "method"]), {"yesterday"})
        self.assertEqual(set(w.loc[days[:61], "by"]), {"default"})
        self.assertEqual(set(w.loc[days[61:], "method"]), {"regression"})
        self.assertEqual(choice, "regression")
        self.assertEqual(maes, {"yesterday": 5.0, "regression": 1.0})
        self.assertEqual(hr.loc[hr["day"] == days[60], "erw_lo"].iloc[0], 104.0)   # the band is the day's own method's
        # a place with too few days whole: the default, and no error to print
        short = frame({"yesterday": 5.0, "regression": np.nan}, n=100)
        choice, maes, _ = score.choose_walk(short, ["yesterday", "regression"], 2, short["day"].max() + pd.Timedelta(days=2))
        self.assertEqual((choice, maes), ("yesterday", {"yesterday": None, "regression": None}))

    def test_gaps(self):
        n = 400
        e = np.full(n, 1.0)
        e[100:340] = np.nan                    # a has no forecast on 240 days: none of them counts, for either method
        hr = frame({"a": e, "b": 2.0}, n=n)
        w = walk(hr)
        days = pd.DatetimeIndex(hr["day"].unique())
        self.assertEqual(w.loc[days[330], "days"], 100)
        self.assertEqual(w.loc[days[330], "mae_b"], 2.0)
        self.assertEqual(w.loc[days[330], "method"], "a")
        choice, _, _ = score.choose_walk(hr, CANDS, 2, days[-1] + pd.Timedelta(days=2))
        self.assertTrue(hr.loc[hr["day"] == days[200], "erw"].isna().all())   # chosen, but it could not be made: blank
        # a hole of two years in what is scored: the default until 60 days are held again
        e = np.full(1200, 1.0)
        e[200:1000] = np.nan
        w = walk(frame({"a": e, "b": 2.0}, n=1200))
        d = pd.DatetimeIndex(w.index)
        self.assertEqual(w.loc[d[1000], "by"], "default")
        self.assertEqual(w.loc[d[1000 + 61], "by"], "rule")

    def test_the_operator_counts_from_its_first_day(self):
        n = 300
        hr = frame({"a": np.where(np.arange(n) % 2, 1.0, 9.0), "b": 4.0}, n=n)
        days = pd.DatetimeIndex(hr["day"].unique())
        odd = hr["day"].isin(days[1::2]).to_numpy()
        hr["operator"] = np.where((hr["day"] >= days[201]).to_numpy() & odd, 100.0, np.nan)
        e = score.day_errors(hr, CANDS, ["operator"])
        self.assertEqual(int((e.index < days[201]).sum()), 201)         # every day before the first held
        self.assertEqual(int((e.index >= days[201]).sum()), 50)         # then only the days it is held
        self.assertTrue(score.day_errors(hr.drop(columns="operator"), CANDS, ["operator"]).equals(score.day_errors(hr, CANDS)))

    def test_the_peak_with_too_few_whole_days_takes_the_hourly_method(self):
        hr = frame({"a": 1.0, "b": 2.0}, n=200)
        hr["operator"] = np.where(hr["hour"] == 1, np.nan, 100.0)   # no day whole
        ahead = hr["day"].max() + pd.Timedelta(days=2)
        choice, _, w = score.choose_walk(hr, CANDS, 2, ahead, extra=["operator"])
        pk = score.peaks(hr, CANDS + ["operator"])
        self.assertEqual(len(pk), 0)
        m, pw = score.choose_walk_peak(hr, pk, CANDS, 2, ahead, w, extra=["operator"])
        self.assertEqual((m, set(pw["by"])), (choice, {"default"}))
        self.assertEqual(list(pw["method"]), list(w["method"]))


class ThePeakHasItsOwnChoice(unittest.TestCase):
    def test_best_by_the_hour_is_not_best_at_the_peak(self):
        n, cands = 300, ["yesterday", "regression"]
        hr = frame({"yesterday": 0.5, "regression": 2.0}, n=n)
        hr["actual"] = np.where(hr["hour"] == 1, 150.0, 100.0)
        hr["yesterday"] = np.where(hr["hour"] == 1, 144.0, 100.5)   # better over the day, 6 short at its highest hour
        hr["regression"] = np.where(hr["hour"] == 1, 152.0, 105.0)
        ahead = hr["day"].max() + pd.Timedelta(days=2)
        choice, _, w = score.choose_walk(hr, cands, 2, ahead)
        pk = score.peaks(hr, cands)
        m, pw = score.choose_walk_peak(hr, pk, cands, 2, ahead, w)
        self.assertEqual((choice, m), ("yesterday", "regression"))
        score.take_peak(pk, pw, cands)
        self.assertEqual(pk["erw"].iloc[-1], 152.0)
        self.assertEqual(pk["erw_hour"].iloc[-1], 1)
        self.assertEqual(pk["erw"].iloc[0], 144.0)   # its first days: the hourly forecast's method


class TheRun(unittest.TestCase):
    """The demand and price of run.py on a made-up place, the two regressions replaced by cheap ones."""

    @classmethod
    def setUpClass(cls):
        cls.pr = module("predict_run_c795", "warehouse", "predict", "run.py")
        n = 500
        idx = pd.date_range("2025-06-01T06:00Z", periods=n * 24, freq="h")
        rng = np.random.default_rng(7)
        cls.s = pd.Series(1000 + 100 * np.sin(np.arange(n * 24) * 2 * np.pi / 24) + rng.normal(0, 30, n * 24), index=idx)
        cls.made = pd.Timestamp("2026-10-14T20:00Z")

    def place(self, bump=None):
        run, s = self.pr, self.s.copy()
        d = run.demand

        def flat(M, h, sd, seed):
            e = np.random.default_rng(seed).normal(0, sd, M.shape)
            return np.where(np.isnan(M.to_numpy(float)), 1000.0, M.to_numpy(float) + e), None

        def reg(M, h, **k):
            P, B = flat(M, h, 10, 1)
            if bump is not None:
                P[(M.index >= bump), :] += 300.0
            return P, B
        op = pd.DataFrame({"ba-x": s * 1.01})
        with mock.patch.object(d, "regression", reg), mock.patch.object(d, "regression_recent", lambda M, h, **k: flat(M, h, 20, 2)), \
                mock.patch.object(run.data, "place_tz", lambda p, ref: "America/Chicago"), mock.patch.object(run.data, "place_region", lambda p, ref: None):
            return run.demand_place("ba-x", pd.DataFrame({"ba-x": s}), op, None, self.made, {})

    def test_the_demand_and_its_file(self):
        p = self.place()
        self.assertEqual(p["choice"], "regression")
        runs = score.method_runs(p["walk"], p["hr"]["day"])
        self.assertEqual([r[2:] for r in runs], [["yesterday", "default"], ["regression", "rule"]])
        s = self.pr.demand_series(p, self.made, self.pr.read_ledger(os.path.join(ROOT, "no-such-folder")))
        self.assertEqual((s["chosen_rule"], s["peak"]["chosen_rule"]), ("walk_forward_730", "walk_forward_730"))
        self.assertEqual(s["method_runs"], runs)
        self.assertEqual(s["method_runs_columns"], ["first_day", "last_day", "method", "by"])
        self.assertIn("the two years that end the day before", s["peak"]["what"])
        self.assertNotIn("method_runs", s["history_columns"])   # the hours' shape is the one it was
        self.assertEqual(len(s["history"][0]), len(s["history_columns"]))
        self.assertTrue(s["tomorrow"])
        json.dumps(s, allow_nan=False)

    def test_a_method_that_breaks_is_left_only_after_it_is_known(self):
        bump = pd.Timestamp("2026-06-01")
        p = self.place(bump)
        w = p["walk"]
        self.assertEqual(w.loc[bump, "method"], "regression")
        self.assertEqual(w.loc[bump + pd.Timedelta(days=1), "method"], "regression")   # T-2 is the last day held
        self.assertEqual(p["choice"], "regression_recent")
        hr = p["hr"]
        x = hr[hr["day"] == bump]
        self.assertGreater(float((x["erw"] - x["actual"]).abs().mean()), 200)   # and its miss is scored
        self.assertNotEqual(p["peak_walk"].loc[p["target"], "method"], "regression")

    def test_the_price(self):
        run = self.pr
        s = self.s / 20

        def forecasts(sp, tz, dem, dtz, gas, hp=1, hd=3):
            f = run.demand.local_frame(sp, tz)
            f = f[f["day"] <= run.demand.last_whole_day(f, tz)]
            M = run.demand.matrix(f)
            M = M.reindex(pd.date_range(M.index.min(), M.index.max() + pd.Timedelta(days=hp), freq="D"))
            y, wk = run.demand.simple(M, hp)
            P = {"yesterday": y, "week_ago": wk, "regression": np.where(np.isnan(M), 50.0, M + 0.1)}
            return {"frame": f, "M": M, "P": P, "lo": {m: v - 1 for m, v in P.items()}, "hi": {m: v + 1 for m, v in P.items()}, "h": hp}
        with mock.patch.object(run.price, "place_forecasts", forecasts), mock.patch.object(run.data, "place_tz", lambda p, ref: "America/Chicago"):
            q = run.price_place("region-tex", "ercot", {"ercot": s}, {"region-tex": self.s}, None, None, pd.Timestamp("2026-10-13T14:00Z"), {})
        self.assertEqual(q["choice"], "regression")
        self.assertEqual(q["walk"].iloc[-1]["days"], len(q["hr"]["day"].unique()) - 7)   # to the day before; a week without week_ago
        b = run.price_shown(q, pd.Timestamp("2026-10-13T14:00Z"), run.read_ledger(os.path.join(ROOT, "no-such-folder"), "price"))
        self.assertEqual(b["chosen_rule"], "walk_forward_730")
        self.assertEqual([r[3] for r in b["method_runs"]], ["default", "rule"])


class EverySite(unittest.TestCase):
    def test_one_rule_at_every_choice(self):
        run = src("warehouse", "predict", "run.py")
        self.assertEqual(len(re.findall(r"score\.choose_walk\(hr, (demand|price)\.METHODS", run)), 2)
        self.assertIn("score.choose_walk_peak(hr, pk, demand.METHODS", run)
        for name in ("run.py", "long_backtest.py", "long_price.py", "price_hubs.py"):
            self.assertNotIn("score.choose(", src("warehouse", "predict", name), name)
        self.assertIn("score.choose_walk(hr, demand.METHODS", src("warehouse", "predict", "long_backtest.py"))
        self.assertIn("score.choose_walk(hr, price.METHODS, 1,", src("warehouse", "predict", "long_price.py"))
        # the real-time price keeps its own rule (predict_price.md section 7)
        self.assertIn("score.choose(hr, rtm.METHODS", src("warehouse", "predict", "rt_price.py"))

    def test_the_notes_and_the_contract(self):
        n = src("docs", "methods", "predict.md")
        self.assertIn("the method with the lowest mean absolute error over the two years (730 days) that end the day before it", n)
        self.assertIn("fewer than 60 such days", n)
        self.assertIn("The walk-forward choice (chain 795)", src("docs", "methods", "predict_price.md"))
        c = src("docs", "state", "page_files_predict.md")
        for f in ("`chosen_rule`", "`method_runs`", "walk_forward_730"):
            self.assertIn(f, c)

    def test_no_em_dash(self):
        for p in (("docs", "methods", "predict.md"), ("docs", "methods", "predict_price.md"), ("warehouse", "predict", "predict_score.py"), ("tests", "test_c795_walkforward.py")):
            self.assertNotIn(chr(0x2014), src(*p))

    def test_the_replications_rule_is_the_same(self):
        rep = module("replicate_c795", "replication", "predict", "replicate.py")
        rng = np.random.default_rng(11)
        hr = frame({"a": rng.normal(0, 4, 900), "b": rng.normal(0, 4.1, 900)}, n=900)
        hr.loc[rng.random(len(hr)) < 0.03, "a"] = np.nan
        hr["operator"] = np.where((hr["day"] > "2020-06-01").to_numpy() & (rng.random(len(hr)) > 0.02), 100.0, np.nan)
        ahead = hr["day"].max() + pd.Timedelta(days=2)
        x = hr.copy()
        choice, _, w = score.choose_walk(hr, CANDS, 2, ahead, extra=["operator"])
        w = w.copy()
        default = "yesterday"
        mine = rep.walk(rep.hour_table(x, CANDS), list(w.index), CANDS, 2, default=default)
        self.assertEqual([mine[d][0] for d in w.index], list(w["method"]))
        self.assertGreater(len(set(w["method"])), 2)
        _, pw = score.choose_walk_peak(hr, score.peaks(hr, CANDS + ["operator"]), CANDS, 2, ahead, w, extra=["operator"])
        pm = rep.walk(rep.peak_table(x, CANDS), list(pw.index), CANDS, 2, nd=1, default=dict(w["method"]))
        self.assertEqual([pm[d][0] for d in pw.index], list(pw["method"]))
        theirs = rep.runs_by_day(score.method_runs(w, hr["day"]), list(w.index[:-1]))
        self.assertEqual(rep.runs_check(mine, theirs, 0.0), (900, 0))
        theirs[w.index[500]] = ("week_ago", "default")
        self.assertEqual(rep.runs_check(mine, theirs, 0.0)[1], 1)


class ThePage(unittest.TestCase):
    """The page's words follow the field: absent (a file built before the desk's rebuild), they are today's."""

    def test_the_words_are_driven_by_the_field(self):
        view = src("site", "app", "forecast", "view.tsx")
        self.assertIn("walkForward(scores) ?", view)
        self.assertIn("the method whose peaks missed least in those days", view)
        self.assertIn('why={index.choice_rule}', view)   # the rule's own words are the file's
        self.assertIn(f'WALK_FORWARD = "{score.CHOSEN_RULE}"', src("site", "lib", "predict.ts"))
        for p in (("site", "app", "forecast", "view.tsx"), ("site", "app", "forecast", "realtime.tsx"), ("site", "lib", "predict.ts"), ("site", "lib", "predictlines.ts")):
            self.assertIn("methodDayWords(", src(*p), p)

    @unittest.skipUnless(shutil.which("node"), "node is not on this machine")
    def test_the_words_themselves(self):
        js = ("import { methodDayWords, walkForward } from './lib/predict.ts';"
              "console.log(JSON.stringify([methodDayWords({}), methodDayWords(null), walkForward({chosen_rule: 'other'}), methodDayWords({chosen_rule: 'walk_forward_730'})]));")
        out = subprocess.run(["node", "--experimental-strip-types", "--input-type=module", "-e", js], cwd=os.path.join(ROOT, "site"),
                             capture_output=True, text=True, encoding="utf-8", timeout=120)
        if "bad option" in out.stderr or "ERR_UNKNOWN_FILE_EXTENSION" in out.stderr:
            self.skipTest("this node does not read TypeScript")
        self.assertEqual(out.returncode, 0, out.stderr[-1500:])
        a, b, c, d = json.loads(out.stdout.strip().splitlines()[-1])
        self.assertEqual((a, b, c), ("", "", False))
        self.assertIn("for the day forecast now", d)


if __name__ == "__main__":
    unittest.main()
