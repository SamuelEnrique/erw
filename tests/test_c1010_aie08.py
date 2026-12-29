"""Chain 1010, item AIE-08 (session 49101): what the connector may add up, and what it may not.

Energy Research Warehouse (ERW). connector/erw_mcp.py added the values of any rows and gave the sum the rows' own unit.
A day of 3,000 MW held every five minutes summed to 864,000 "MW"; a month of prices, of shares or of barrels a day
summed to a number with no meaning; two rows under one time stamp were added as if they were two hours; and a week of
a price that trades on weekdays was said to miss two steps.

  1. a sum of MW, GW or kW is multiplied by the step in hours and labelled MWh, GWh or kWh;
  2. a sum of a price, a share, an intensity or a daily rate is refused, in get_figure and in read_table;
  3. several rows under one time stamp make no figure;
  4. weekends are not missing steps in a series of trading days.

    python -m unittest tests.test_c1010_aie08 -v
"""

import json
import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "connector"))
import erw_mcp as M  # noqa: E402

RET = "2026-12-21T15:00:00+00:00"
T5, T1, TD = "ercot_fuel_mix_5min", "eia930_all_demand", "eia_fuel_spot_prices"


def row(table, e, v, ts, x, u, f):
    return {"table_name": table, "entity": e, "variable": v, "ts_utc": ts, "value": x, "unit": u, "freq": f,
            "source": "s:x", "vintage": None, "retrieved_at": RET, "extra": None}


CAT = [dict(table_name=t, interval=i, license="public", sector="power", iso=None, ts_min="2026-01-01", ts_max="2026-12-20",
            n_rows=9) for t, i in ((T5, "PT5M"), (T1, "PT1H"), (TD, "P1D"))]
FIVE = [row(T5, "ercot:solar", "generation_mw", f"2026-12-15T{h:02d}:{m:02d}:00+00:00", 3000, "MW", "PT5M")
        for h in range(24) for m in range(0, 60, 5)]
HOURS = ([row(T1, "eia930:ERCO", "demand_mw", f"2026-12-15T{h:02d}:00:00+00:00", 50000 + h, "MW", "PT1H") for h in range(24)]
         + [row(T1, "eia930:SWPP", "demand_mw", f"2026-12-15T{h:02d}:00:00+00:00", 30000 + h, "MW", "PT1H") for h in range(24)]
         + [row(T1, "eia930:ERCO", "gas_share", f"2026-12-15T{h:02d}:00:00+00:00", 40 + h, "pct", "PT1H") for h in range(24)]
         + [row(T1, "eia930:ERCO", "co2_intensity", f"2026-12-15T{h:02d}:00:00+00:00", 300 + h, "kg/MWh", "PT1H") for h in range(24)]
         + [row(T1, "eia930:ERCO", "twice", "2026-12-15T00:00:00+00:00", 10, "MW", "PT1H")] * 2
         + [row(T1, "eia930:ERCO", "capacity_gw", f"2026-12-15T{h:02d}:00:00+00:00", 2, "GW", "PT1H") for h in range(4)]
         + [row(T1, "eia930:ERCO", "monthly_mw", f"2026-{m:02d}-01T00:00:00+00:00", 100, "MW", "P1M") for m in (1, 2, 3)])
# 12 to 23 October 2026: a Monday to the Friday of the week after, the weekdays only
DAYS = ([row(TD, "eia:wti_cushing", "spot_price", f"2026-10-{d}T00:00:00+00:00", 90 + d, "USD/bbl", "P1D")
         for d in (12, 13, 14, 15, 16, 19, 20, 21, 22, 23)]
        + [row(TD, "eia:us_crude", "production", f"2026-10-{d}T00:00:00+00:00", 13000, "thousand bbl/d", "P1D")
           for d in range(12, 19)]
        + [row(TD, "eia:us_crude", "stocks", f"2026-10-{d}T00:00:00+00:00", 400 + d, "MMbbl", "P1D")
           for d in range(12, 19)])


class Live:
    def __init__(self):
        self.asked = []

    def __call__(self, path, params):
        self.asked.append((path, params))
        q = {}
        for k, v in params:
            q.setdefault(k, []).append(v)
        r = {"catalogue": CAT, "series": FIVE + HOURS + DAYS}[path]
        if path == "series":
            for k in ("table_name", "entity", "variable"):
                r = [x for x in r if k not in q or x[k] == q[k][0][3:]]
            for v in q.get("ts_utc", []):
                op, t = v.split(".", 1)
                r = [x for x in r if (x["ts_utc"][:19] >= t[:19] if op in ("gte", "gt") else x["ts_utc"][:19] < t[:19])]
        o = int(q.get("offset", ["0"])[0])
        return [dict(x) for x in r[o:o + int(q["limit"][0])]]


class Base(unittest.TestCase):
    def setUp(self):
        self.w = M.Warehouse(Live())

    def call(self, tool, **a):
        return M.handle({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": tool, "arguments": a}},
                        self.w)["result"]

    def got(self, tool="get_figure", **a):
        r = self.call(tool, **a)
        self.assertFalse(r["isError"], r)
        self.assertEqual(json.loads(r["content"][0]["text"]), r["structuredContent"])
        return r["structuredContent"]

    def refused(self, tool="get_figure", **a):
        r = self.call(tool, **a)
        self.assertTrue(r["isError"], r)
        return r["structuredContent"]["refused"]


class ASumOfPowerIsEnergy(Base):
    def test_a_day_of_3000_mw_every_five_minutes_is_72000_mwh(self):
        r = self.got(table=T5, entity="ercot:solar", variable="generation_mw", start="2026-12-15", aggregate="sum")
        self.assertEqual((r["rows_used"], r["figure"], r["unit"]), (288, 72000.0, "MWh"))
        self.assertIn("5 minutes", r["sum_is"])

    def test_a_day_of_hours(self):
        r = self.got(table=T1, entity="eia930:ERCO", variable="demand_mw", start="2026-12-15", aggregate="sum")
        self.assertEqual((r["figure"], r["unit"]), (float(sum(50000 + h for h in range(24))), "MWh"))

    def test_gw_becomes_gwh(self):
        r = self.got(table=T1, entity="eia930:ERCO", variable="capacity_gw", start="2026-12-15", aggregate="sum")
        self.assertEqual((r["figure"], r["unit"]), (8.0, "GWh"))

    def test_the_mean_the_highest_and_the_lowest_keep_mw(self):
        for a, x in (("mean", 3000.0), ("max", 3000.0), ("min", 3000.0)):
            r = self.got(table=T5, entity="ercot:solar", variable="generation_mw", start="2026-12-15", aggregate=a)
            self.assertEqual((r["figure"], r["unit"]), (x, "MW"))
            self.assertNotIn("sum_is", r)

    def test_power_with_no_step_in_hours_is_not_added(self):
        t = self.refused(table=T1, entity="eia930:ERCO", variable="monthly_mw", start="2026-01-01", end="2026-03-31",
                         aggregate="sum")
        self.assertIn("step", t)

    def test_read_table_across_hours_gives_mwh_for_each_entity(self):
        r = self.got("read_table", table=T1, where=[{"column": "variable", "value": "demand_mw"}], aggregate="sum",
                     of="value", by="entity")
        g = {x["entity"]: x["figure"] for x in r["groups"]}
        self.assertEqual(g["eia930:ERCO"], float(sum(50000 + h for h in range(24))))
        self.assertEqual(r["unit"], "MWh")

    def test_read_table_across_entities_in_one_hour_stays_mw(self):
        r = self.got("read_table", table=T1, where=[{"column": "variable", "value": "demand_mw"},
                                                    {"column": "ts_utc", "value": "2026-12-15T05:00:00"}],
                     aggregate="sum", of="value")
        self.assertEqual((r["figure"], r["unit"]), (80010.0, "MW"))


class WhatIsNotAdded(Base):
    def test_a_price_a_share_an_intensity_and_a_daily_rate(self):
        for t, e, v in ((TD, "eia:wti_cushing", "spot_price"), (T1, "eia930:ERCO", "gas_share"),
                        (T1, "eia930:ERCO", "co2_intensity"), (TD, "eia:us_crude", "production")):
            a = dict(table=t, entity=e, variable=v, start="2026-10-12" if t == TD else "2026-12-15",
                     end="2026-10-18" if t == TD else "2026-12-15")
            said = self.refused(**a, aggregate="sum")
            self.assertIn("not added", said, v)
            self.assertIn("mean", said, v)
            self.assertIn("figure", self.got(**a, aggregate="mean"))

    def test_read_table_refuses_the_same_sums(self):
        for t, v in ((TD, "spot_price"), (T1, "gas_share"), (T1, "co2_intensity"), (TD, "production")):
            said = self.refused("read_table", table=t, where=[{"column": "variable", "value": v}], aggregate="sum",
                                of="value")
            self.assertIn("not added", said, v)

    def test_a_stock_in_barrels_is_still_added_when_asked(self):
        r = self.got(table=TD, entity="eia:us_crude", variable="stocks", start="2026-10-12", end="2026-10-13",
                     aggregate="sum")
        self.assertEqual((r["figure"], r["unit"]), (825.0, "MMbbl"))


class OneTimeStampOneRow(Base):
    def test_two_rows_under_one_time_stamp_make_no_figure(self):
        for a in ("sum", "mean", "max", "value"):
            t = self.refused(table=T1, entity="eia930:ERCO", variable="twice", start="2026-12-15", aggregate=a)
            self.assertIn("one time stamp", t)

    def test_the_list_still_shows_them(self):
        r = self.got(table=T1, entity="eia930:ERCO", variable="twice", start="2026-12-15", aggregate="list")
        self.assertEqual(len(r["figures"]), 2)


class TradingDays(Base):
    W = dict(table=TD, entity="eia:wti_cushing", variable="spot_price", start="2026-10-12", end="2026-10-23")

    def test_two_weeks_of_weekdays_miss_nothing(self):
        r = self.got(**self.W, aggregate="mean")
        self.assertEqual((r["rows_used"], r["steps_missing_in_the_window"]), (10, 0))
        self.assertNotIn("warning", r)
        self.assertIn("trading days", r["note"])

    def test_a_weekday_without_a_row_is_still_missing(self):
        r = self.got(**{**self.W, "end": "2026-10-27"}, aggregate="mean")
        self.assertEqual(r["steps_missing_in_the_window"], 2)
        self.assertIn("2 steps", r["warning"])

    def test_a_series_of_every_day_counts_every_day(self):
        r = self.got(table=TD, entity="eia:us_crude", variable="stocks", start="2026-10-12", end="2026-10-20",
                     aggregate="mean")
        self.assertEqual((r["rows_used"], r["steps_missing_in_the_window"]), (7, 2))


class TheMethodNoteSaysSo(unittest.TestCase):
    def test_the_note_holds_the_four_rules(self):
        with open(os.path.join(ROOT, "connector", "METHOD.md"), encoding="utf-8") as f:
            text = f.read()
        for words in ("A sum of MW, GW or kW is energy", "72,000 MWh", "is not added", "under one time stamp make no figure",
                      "Weekends are not missing steps in a series of trading days"):
            self.assertIn(words, text)
        self.assertNotIn(chr(0x2014), text)


if __name__ == "__main__":
    unittest.main()
