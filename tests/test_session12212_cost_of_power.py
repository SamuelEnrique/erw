"""Row D-A3 of the hostile read of 4 December 2026: cost_of_power_monthly's simple mean and its hour count are over every
price hour of the month, and only the load-weighted price, its hours and the shape premium need demand
(warehouse/derived/cost_of_power.py, month_figures and month_rows; docs/methods/cost_of_power.md, "Formulas").

Energy Research Warehouse (ERW). No network, no model: a small synthetic frame built here, never written to a table.

    python -m unittest tests.test_session12212_cost_of_power -v
"""

import os
import re
import sys
import unittest

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))

import cost_of_power as cp  # noqa: E402

TZ = "America/Chicago"


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def month_of_prices(demand_hours):
    """Every hour of November 2026 in Central time (721 hours: the clocks go back on the 1st) with a price, and demand in
    the first demand_hours of them only, as when EIA's extract ends before the month does. Prices 10, 20, 30, ... repeat
    every four hours; demand is 100 MWh, 300 MWh in the dearest hour of each four."""
    start = pd.Timestamp("2026-11-01").tz_localize(TZ).tz_convert("UTC")
    end = pd.Timestamp("2026-12-01").tz_localize(TZ).tz_convert("UTC")
    idx = pd.date_range(start, end, freq="h", inclusive="left")
    price = pd.Series([10.0 * (1 + i % 4) for i in range(len(idx))], index=idx)
    demand = pd.Series([300.0 if i % 4 == 3 else 100.0 for i in range(demand_hours)], index=idx[:demand_hours])
    return price, demand


class ShortDemand(unittest.TestCase):
    def test_the_fixture_month_is_whole(self):
        price, _ = month_of_prices(691)
        self.assertEqual(len(price), cp.hours_in_month("2026-11", TZ))
        self.assertEqual(len(price), 721)

    def test_every_price_hour_counts_in_the_simple_mean_and_its_hours(self):
        price, demand = month_of_prices(691)
        figs, j = cp.month_figures(price, demand, TZ)
        self.assertEqual(list(figs), ["2026-11"])
        f = figs["2026-11"]
        self.assertEqual(f["hours"], 721)                      # every price hour, demand or not
        self.assertAlmostEqual(f["simple_mean"], price.mean())
        self.assertEqual(f["load_hours"], 691)                 # the hours with demand
        self.assertEqual(len(j), 691)
        p = price.iloc[:691]
        self.assertAlmostEqual(f["load_weighted"], (p * demand).sum() / demand.sum())
        self.assertAlmostEqual(f["load_simple_mean"], p.mean())
        # the simple mean over the month differs from the mean of the hours with demand: the cut changed the figure
        self.assertNotAlmostEqual(f["simple_mean"], f["load_simple_mean"], places=4)

    def test_the_rows_say_which_hours_each_figure_covers(self):
        price, demand = month_of_prices(691)
        figs, _ = cp.month_figures(price, demand, TZ)
        f = figs["2026-11"]
        rows = {r["variable"]: r for r in cp.month_rows({"ts_utc": "2026-11-01T00:00:00Z"}, "rt", f)}
        self.assertEqual(set(rows), {"rt_load_weighted", "rt_simple_mean", "rt_shape_premium", "rt_hours", "rt_load_hours"})
        self.assertEqual(rows["rt_hours"]["value"], 721)
        self.assertEqual(rows["rt_load_hours"]["value"], 691)
        self.assertEqual(rows["rt_hours"]["unit"], "count")
        self.assertEqual(rows["rt_load_hours"]["unit"], "count")
        self.assertEqual(rows["rt_simple_mean"]["value"], cp.r4(price.mean()))
        # the premium compares the shaped load with a flat one over the same hours, those with demand
        self.assertEqual(rows["rt_shape_premium"]["value"], cp.r4(cp.r4(f["load_weighted"]) - cp.r4(f["load_simple_mean"])))
        self.assertGreater(rows["rt_shape_premium"]["value"], 0)  # demand peaks in the dear hour

    def test_a_whole_month_is_what_it_was(self):
        price, demand = month_of_prices(721)
        figs, _ = cp.month_figures(price, demand, TZ)
        f = figs["2026-11"]
        self.assertEqual((f["hours"], f["load_hours"]), (721, 721))
        rows = {r["variable"]: r["value"] for r in cp.month_rows({}, "da", f)}
        self.assertEqual(rows["da_shape_premium"], cp.r4(rows["da_load_weighted"] - rows["da_simple_mean"]))

    def test_a_month_without_demand_is_not_written(self):
        price, demand = month_of_prices(691)
        dec = pd.date_range(pd.Timestamp("2026-12-01").tz_localize(TZ).tz_convert("UTC"), periods=48, freq="h")
        more = pd.concat([price, pd.Series(25.0, index=dec)])
        figs, _ = cp.month_figures(more, demand, TZ)
        self.assertEqual(list(figs), ["2026-11"])              # December has prices and no demand: no row, as before

    def test_a_missing_price_hour_leaves_both_counts(self):
        price, demand = month_of_prices(691)
        price = price.drop(price.index[[5, 700]])              # one hour with demand, one without
        figs, _ = cp.month_figures(price, demand, TZ)
        f = figs["2026-11"]
        self.assertEqual((f["hours"], f["load_hours"]), (719, 690))


class CarriedMonths(unittest.TestCase):
    def test_a_carried_month_gets_its_load_hours(self):
        old = pd.DataFrame({"entity": ["e:H"] * 3, "variable": ["rt_hours", "da_hours", "hours_in_month"],
                            "ts_utc": ["2025-09-01T00:00:00Z"] * 3, "value": [700.0, 720.0, 720.0]})
        out = cp.with_load_hours(old)
        got = dict(zip(out["variable"], out["value"]))
        self.assertEqual(got["rt_load_hours"], 700.0)
        self.assertEqual(got["da_load_hours"], 720.0)
        self.assertEqual(len(out), 5)
        # a month written since already has its load hours: nothing is added
        self.assertEqual(len(cp.with_load_hours(out)), 5)


class TheReaders(unittest.TestCase):
    """The pages that pick a complete month for the load-weighted price read its own hours, rt_load_hours, and fall back
    to rt_hours for a table built before."""

    def test_the_builder_uses_the_one_function(self):
        s = src("warehouse", "derived", "cost_of_power.py")
        self.assertIn('figs, j = month_figures(p, x["demand_mwh"], tz)', s)
        self.assertIn("monthly += month_rows(row, pre, f)", s)
        self.assertNotIn('sm = g["price"].mean()', s)

    def test_the_pages(self):
        g = src("site", "app", "cost-of-power", "GridsView.tsx")
        self.assertIn('const loadH = (e: string, m: string) => find(d.monthly, e, "rt_load_hours", m) ?? find(d.monthly, e, "rt_hours", m);', g)
        self.assertNotIn('find(d.monthly, e, "rt_hours", common)', g)
        self.assertIn("rt_load_hours ?? by.get(m)!.rt_hours", src("site", "app", "learn", "bill", "page.tsx"))
        self.assertIn("(m[`${market}_load_hours`] ?? m[`${market}_hours`]) === m.hours_in_month", src("site", "lib", "shapepremium.ts"))
        p = src("site", "lib", "problems.ts")
        self.assertIn('for (const r of of("rt_load_hours")) out.set(day(r.ts_utc), r);', p)
        self.assertEqual(len(re.findall(r'by\([^)]*, "rt_hours"\)', p)), 0)

    def test_the_note_says_which_hours(self):
        n = src("docs", "methods", "cost_of_power.md")
        self.assertIn("`load_hours` (`rt_load_hours`, `da_load_hours`) = those hours.", n)
        self.assertIn("over every complete price hour of the month, whether or not its demand is held", n)


if __name__ == "__main__":
    unittest.main()
