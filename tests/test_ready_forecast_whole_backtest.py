"""Ready branch wip/ready-forecast-whole-backtest (session 11416, chain 770 part C): the forecast audit of 28 November,
finding 4 (docs/reviews/forecast-model-audit-2026-11-28.md), made real for Samuel's ruling. Each place's method (the
demand, the day-ahead price and the day's peak) is chosen on the whole walk-forward backtest, not on the last two years
it is also scored on. It carries over tests/test_audit_forecast_4.py (branch wip/audit-forecast-4), whose file checks
stopped running when the files it read were rebuilt, as checks that hold before and after the desk's rebuild.

Measured on the files built 2026-11-28T05:12:47Z (runs/c770/11416/forecast_choice.py): 19 choices move; SPP's price
(region-cent, ba-swpp) becomes yesterday's price (backtest MAE 34.62 to 18.72 USD/MWh at CENT), PSCO's peak becomes
yesterday's peak (backtest MAPE 10.383 to 8.348), Tennessee's and TVA's peak the regression (8.614 to 7.951)."""
import json
import os
import re
import sys
import unittest

import numpy as np
import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PRED = os.path.join(ROOT, "warehouse", "predict")
SITE = os.path.join(ROOT, "site", "data", "predict")
BEFORE_REBUILD = "2026-11-28T05:12:47Z"
sys.path.insert(0, PRED)
import predict_score as score  # noqa: E402

CAND = {"demand": ["yesterday", "week_ago", "regression", "regression_recent"],
        "price": ["yesterday", "week_ago", "regression"],
        "demand_peak": ["yesterday", "week_ago", "regression", "regression_recent"]}


def src(name):
    with open(os.path.join(PRED, name), encoding="utf-8") as f:
        return f.read()


def load(name):
    with open(os.path.join(SITE, name), encoding="utf-8") as f:
        return json.load(f)


class TheRule(unittest.TestCase):
    def frame(self):
        # 1,500 days: method a misses by 1 in the last 730 days and by 10 before; b misses by 3 throughout
        days = pd.date_range("2020-01-01", periods=1500, freq="D")
        recent = days > days.max() - pd.Timedelta(days=730)
        act = np.full(len(days), 100.0)
        return pd.DataFrame({"day": days, "actual": act, "a": act + np.where(recent, 1.0, 10.0), "b": act + 3.0})

    def test_the_window_is_the_whole_backtest(self):
        self.assertIsNone(score.CHOOSE_DAYS)
        self.assertEqual(score.CHOICE_DAYS, 730)

    def test_choose_on_takes_the_whole_backtest_and_reports_the_last_two_years(self):
        hr = self.frame()
        self.assertEqual(score.choose(hr, ["a", "b"])[0], "a")  # the old rule: the last two years
        best, maes = score.choose_on(hr, ["a", "b"])
        self.assertEqual(best, "b")
        self.assertEqual(maes, {"a": 1.0, "b": 3.0})  # method_mae_last_2_years keeps its meaning
        self.assertEqual(score.choose(hr, ["a", "b"], days=None)[0], "b")

    def test_every_choice_site_uses_the_rule(self):
        run = src("run.py")
        self.assertEqual(len(re.findall(r"score\.choose_on\(hr, (demand|price)\.METHODS", run)), 2)
        self.assertNotIn("score.choose(hr", run)
        self.assertIn("peak_summary(pk, demand.METHODS, days=score.CHOOSE_DAYS)", run)
        self.assertIn("over the whole walk-forward backtest", run)
        lb = src("long_backtest.py")
        self.assertIn("score.choose_on(hr, demand.METHODS", lb)
        self.assertIn("peak_summary(base, demand.METHODS, days=score.CHOOSE_DAYS)", lb)
        self.assertIn("score.choose_on(hr, price.METHODS)", src("long_price.py"))
        # the real-time price keeps its own rule (predict_price.md section 7)
        self.assertIn("score.choose(hr, rtm.METHODS", src("rt_price.py"))

    def test_the_note_says_it(self):
        with open(os.path.join(ROOT, "docs", "methods", "predict.md"), encoding="utf-8") as f:
            note = f.read()
        self.assertIn("the choice is made on the whole walk-forward backtest", note)


class TheFiles(unittest.TestCase):
    def setUp(self):
        self.sc = load("scores.json")
        cols = self.sc["rows_columns"]
        self.R = {}
        for r in self.sc["rows"]:
            d = dict(zip(cols, r))
            if d["key"] in ("", None):
                self.R[(d["place"], d["series"], d["method"], d["cut"])] = d
        self.places = [p["place"] for p in load("index.json")["places"]]

    def pick(self, place, series, cut):
        v = {m: self.R[(place, series, m, cut)]["mae"] for m in CAND[series]}
        return min((x, m) for m, x in v.items())[1]

    def named(self, place, series):
        s = load(place + ".json")["series"]
        return s["demand"]["peak"]["method"] if series == "demand_peak" else s[series]["method"]

    def test_the_choices_on_the_whole_backtest(self):
        moved = []
        for place in self.places:
            for series in CAND:
                if not all((place, series, m, "all") in self.R for m in CAND[series]):
                    continue
                if any(self.R[(place, series, m, c)]["mae"] is None for m in CAND[series] for c in ("all", "last_2_years")):
                    continue
                whole, two = self.pick(place, series, "all"), self.pick(place, series, "last_2_years")
                if self.sc["built"] == BEFORE_REBUILD:
                    # the files built before this branch: each names the last two years' choice
                    self.assertEqual(self.named(place, series), two, (place, series))
                    if whole != two:
                        moved.append((place, series, two, whole))
                else:
                    # rebuilt on this branch: each names the whole backtest's choice
                    self.assertEqual(self.named(place, series), whole, (place, series))
        if self.sc["built"] == BEFORE_REBUILD:
            self.assertEqual(len(moved), 19)
            d = {(p, s): (o, n) for p, s, o, n in moved}
            self.assertEqual(d[("region-cent", "price")], ("regression", "yesterday"))
            self.assertEqual(d[("ba-swpp", "price")], ("regression", "yesterday"))
            self.assertEqual(d[("ba-psco", "demand_peak")], ("regression_recent", "yesterday"))
            self.assertEqual(d[("region-ten", "demand_peak")], ("regression_recent", "regression"))
            self.assertEqual(self.R[("region-cent", "price", "regression", "all")]["mae"], 34.62)
            self.assertEqual(self.R[("region-cent", "price", "yesterday", "all")]["mae"], 18.72)

    def test_spp_price_shown_after_the_rebuild_is_not_behind_yesterday_over_the_backtest(self):
        if self.sc["built"] == BEFORE_REBUILD:
            self.skipTest("the files are those built before this branch; the desk rebuilds them at landing")
        for place in ("region-cent", "ba-swpp"):
            erw = self.R[(place, "price", "erw", "all")]["mae"]
            self.assertLessEqual(erw, self.R[(place, "price", "yesterday", "all")]["mae"])


if __name__ == "__main__":
    unittest.main()
