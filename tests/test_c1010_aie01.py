"""Chain 1010, item AIE-01 (session 49101): the connector reads rows of a day or longer by date, whatever zone is asked.

Energy Research Warehouse (ERW). connector/erw_mcp.py turned the window of every question into instants of the time
zone asked. A monthly or a daily row is stamped at 00:00 UTC of its date, so a month asked for in America/Los_Angeles
began at 08:00 UTC of its first day: the month's own row fell out and the next month's row came back in its place.
California's homes in March 2026 read 352.9 USD per MWh (April's row) and not 332.8; WTI on 14 October 2026 asked in
Central time read 104.71 (the 15th) and not 96.34. Both pairs are the rows of eia_retail_electricity_prices and
eia_fuel_spot_prices as the warehouse held them on 29 December 2026; here they stand in a small made-up live set.

  1. a table whose rows are all a day or longer is read by date, and the answer says the zone was set aside;
  2. every figure names its first and its last row;
  3. hours are still read in the zone asked;
  4. in a table of mixed steps a zone is refused when a row read is a day or longer.

    python -m unittest tests.test_c1010_aie01 -v
"""

import json
import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "connector"))
import erw_mcp as M  # noqa: E402

RET = "2026-12-21T15:00:00+00:00"


def row(table, e, v, ts, x, u, f):
    return {"table_name": table, "entity": e, "variable": v, "ts_utc": ts, "value": x, "unit": u, "freq": f,
            "source": "eia:x", "vintage": None, "retrieved_at": RET, "extra": None}


CAT = [dict(table_name=t, interval=i, license="public", sector="power", iso=None, ts_min="2026-01-01", ts_max="2026-12-20",
            n_rows=9) for t, i in (("eia_retail_electricity_prices", "P1M"), ("eia_fuel_spot_prices", "P1D"),
                                   ("eia930_all_demand", "P1D;PT1H"))]
CA, WTI, ERCO = "eia:retail_price:CA:RES", "eia:wti_cushing", "eia930:ERCO"
SER = ([row("eia_retail_electricity_prices", CA, "retail_price", f"2026-{m:02d}-01T00:00:00+00:00", x, "USD/MWh", "P1M")
        for m, x in ((2, 321.5), (3, 332.8), (4, 352.9))]
       + [row("eia_fuel_spot_prices", WTI, "spot_price", f"2026-10-{d}T00:00:00+00:00", x, "USD/bbl", "P1D")
          for d, x in ((12, 94.1), (13, 95.39), (14, 96.34), (15, 104.71), (16, 108.21))]
       + [row("eia930_all_demand", ERCO, "demand_mw", f"2026-12-15T{h:02d}:00:00+00:00", 100 + h, "MW", "PT1H")
          for h in range(24)]
       + [row("eia930_all_demand", ERCO, "demand_mw", f"2026-12-16T{h:02d}:00:00+00:00", 200 + h, "MW", "PT1H")
          for h in range(24)]
       + [row("eia930_all_demand", ERCO, "daily_peak_mw", f"2026-12-{d}T00:00:00+00:00", x, "MW", "P1D")
          for d, x in ((15, 123.0), (16, 223.0))])


class Live:
    """the live set's answers, from the rows above"""

    def __init__(self):
        self.asked = []

    def __call__(self, path, params):
        self.asked.append((path, params))
        q = {}
        for k, v in params:
            q.setdefault(k, []).append(v)
        r = {"catalogue": CAT, "series": SER}[path]
        if path == "series":
            for k in ("table_name", "entity", "variable"):
                r = [x for x in r if k not in q or x[k] == q[k][0][3:]]
            for v in q.get("ts_utc", []):
                op, t = v.split(".", 1)
                r = [x for x in r if (x["ts_utc"][:19] >= t[:19] if op == "gte" else x["ts_utc"][:19] < t[:19])]
        o = int(q.get("offset", ["0"])[0])
        return [dict(x) for x in r[o:o + int(q["limit"][0])]]


class Base(unittest.TestCase):
    def setUp(self):
        self.live = Live()
        self.w = M.Warehouse(self.live)

    def call(self, **a):
        return M.handle({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                         "params": {"name": "get_figure", "arguments": a}}, self.w)["result"]

    def got(self, **a):
        r = self.call(**a)
        self.assertFalse(r["isError"], r)
        self.assertEqual(json.loads(r["content"][0]["text"]), r["structuredContent"])
        return r["structuredContent"]

    def refused(self, **a):
        r = self.call(**a)
        self.assertTrue(r["isError"], r)
        return r["structuredContent"]["refused"]


class RowsOfADayOrLongerAreReadByDate(Base):
    MARCH = dict(table="eia_retail_electricity_prices", entity=CA, variable="retail_price", start="2026-03-01",
                 end="2026-03-31")
    DAY = dict(table="eia_fuel_spot_prices", entity=WTI, variable="spot_price", start="2026-10-14")

    def test_californias_homes_in_march_asked_in_pacific_time(self):
        r = self.got(**self.MARCH, timezone="America/Los_Angeles")
        self.assertEqual(r["figure"], 332.8)
        self.assertNotEqual(r["figure"], 352.9)
        self.assertEqual(r["window_utc"], ["2026-03-01T00:00:00Z", "2026-04-01T00:00:00Z"])
        self.assertEqual((r["first_row"], r["last_row"]), ("2026-03-01T00:00", "2026-03-01T00:00"))
        self.assertEqual(r["steps_missing_in_the_window"], 0)

    def test_wti_on_14_october_asked_in_central_time(self):
        r = self.got(**self.DAY, timezone="America/Chicago")
        self.assertEqual(r["figure"], 96.34)
        self.assertEqual((r["first_row"], r["last_row"]), ("2026-10-14T00:00", "2026-10-14T00:00"))

    def test_the_answer_says_that_the_zone_was_set_aside(self):
        for a, z in ((self.MARCH, "America/Los_Angeles"), (self.DAY, "America/Chicago"), (self.DAY, "Asia/Tokyo")):
            note = self.got(**a, timezone=z).get("note", "")
            self.assertIn("read as dates", note)
            self.assertIn(z, note)
            self.assertIn("set aside", note)

    def test_no_note_when_no_zone_was_asked(self):
        for z in ({}, {"timezone": "UTC"}):
            r = self.got(**self.DAY, **z)
            self.assertEqual(r["figure"], 96.34)
            self.assertNotIn("note", r)

    def test_a_week_of_days_in_a_zone_is_the_same_week(self):
        r = self.got(**{**self.DAY, "start": "2026-10-12", "end": "2026-10-16"}, aggregate="list",
                     timezone="America/Chicago")
        self.assertEqual([x[0][:10] for x in r["figures"]],
                         ["2026-10-12", "2026-10-13", "2026-10-14", "2026-10-15", "2026-10-16"])
        self.assertEqual((r["first_row"], r["last_row"]), ("2026-10-12T00:00", "2026-10-16T00:00"))
        self.assertEqual(r["steps_missing_in_the_window"], 0)

    def test_the_tool_says_so_to_the_client(self):
        d = M.TOOLS["get_figure"][1]
        self.assertIn("read by date", d)
        self.assertNotIn("are read in UTC (the default)", d)


class HoursKeepTheirZone(Base):
    D = dict(table="eia930_all_demand", entity=ERCO, variable="demand_mw", start="2026-12-15")

    def test_a_local_day_of_hours_is_still_a_local_day(self):
        r = self.got(**self.D, aggregate="list", timezone="America/Chicago")
        self.assertEqual(r["window_utc"], ["2026-12-15T06:00:00Z", "2026-12-16T06:00:00Z"])
        self.assertEqual((r["first_row"], r["last_row"]), ("2026-12-15T06:00", "2026-12-16T05:00"))
        self.assertEqual(r["rows_used"], 24)
        self.assertNotIn("note", r)


class AZoneIsRefusedForADatedRowOfAMixedTable(Base):
    P = dict(table="eia930_all_demand", entity=ERCO, variable="daily_peak_mw", start="2026-12-15")

    def test_refused_with_a_zone(self):
        t = self.refused(**self.P, timezone="America/Chicago")
        self.assertIn("a day or longer", t)
        self.assertIn("without a time zone", t)

    def test_read_without_one(self):
        r = self.got(**self.P)
        self.assertEqual(r["figure"], 123.0)
        self.assertEqual(r["first_row"], "2026-12-15T00:00")


if __name__ == "__main__":
    unittest.main()
