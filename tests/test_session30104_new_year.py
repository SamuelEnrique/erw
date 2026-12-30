"""Session 30104 (chain 970, 26 December 2026): the first days of 2027, rows C1003-131 to 133.

Chain 1003 ran the ERCOT and EIA readers with the clock at 1 and 2 January 2027 and three of them stopped: ERCOT posts no
workbook of a year before its first Sunday, no member of the hub history was named for 2027, and EIA answers for a file it has
not posted with a web page. These tests hold the mends, and that each of them still stops where something is truly missing.
No request is made and no table of this machine is read or written.
"""

import datetime as dt
import os
import sys
import tempfile
import types
import unittest
from unittest import mock

import numpy as np
import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
for sub in ("warehouse", os.path.join("warehouse", "connectors"), os.path.join("warehouse", "derived")):
    sys.path.insert(0, os.path.join(ROOT, sub))
import consolidate  # noqa: E402
import eia930_ba_interchange_hourly as ix  # noqa: E402
import eia930_region_fuel_hourly as fuel  # noqa: E402
import eia930_region_hourly as rh  # noqa: E402
import ercot_peak_premium as pp  # noqa: E402
import hub_history as hh  # noqa: E402
import interchange_pairs as pairs  # noqa: E402
import iso_prices as ip  # noqa: E402
from gridstatus.base import NoDataFoundException  # noqa: E402

TZ = "America/Chicago"
WEB_PAGE = b"\r\n<!DOCTYPE html>\r\n<html><head><title>U.S. Energy Information Administration</title></head></html>"
CSV_HEAD = b"\xef\xbb\xbfBalancing Authority,Data Date,Hour Number\nERCO,01/01/2027,1\n"


def quiet(*_a):
    pass


def intervals(start, end):
    return pd.date_range(pd.Timestamp(start, tz=TZ), pd.Timestamp(end, tz=TZ), freq="15min", inclusive="left").tz_convert("UTC")


class StandInErcot:
    """ERCOT with a workbook for the years it is given, and a daily report that holds every interval."""

    def __init__(self, years):
        self.years, self.frames, self.singles, self.asked = years, [], [], []

    def doc(self, name):
        return types.SimpleNamespace(url=f"https://example.invalid/{name}", constructed_name=name, publish_date=pd.Timestamp("2026-12-27", tz=TZ))

    def table(self, ts, price):
        return pd.DataFrame([{"Location": h, "Interval Start": t, "SPP": price} for t in ts for h in ip.ERCOT_HUBS])

    def get_rtm_spp(self, year):
        if year not in self.years:
            raise NoDataFoundException(f"No documents found with the given parameters: {year}.zip")
        self.singles.append((self.doc(f"{year}.zip"), pd.Timestamp("2027-01-02T18:00Z")))
        return self.table(intervals("2026-12-20", "2026-12-27"), 20.0)

    def get_spp(self, date, end, market, location_type):
        self.asked.append(pd.Timestamp(date))
        ts = pd.date_range(pd.Timestamp(date).tz_convert("UTC").ceil("15min"), pd.Timestamp(end).tz_convert("UTC"), freq="15min", inclusive="left")
        t = self.table(ts, 20.0)
        self.frames.append((self.doc("daily"), pd.Timestamp("2027-01-02T18:00Z"),
                            t.rename(columns={"Location": "SettlementPointName", "SPP": "SettlementPointPrice"})))
        return t


class ErcotsWorkbook(unittest.TestCase):
    """C1003-131"""

    def pull(self, years, start, running=2027):
        e, wrote = StandInErcot(years), {}
        ctx = dict(log=quiet, start=pd.Timestamp(start, tz=TZ), end=pd.Timestamp("2027-01-02", tz=TZ), run_id="20270102T180000Z")
        with mock.patch.object(ip, "TracedErcot", lambda: e), mock.patch.object(ip, "_ercot_running_year", lambda: running), \
                mock.patch.object(ip, "write_csv", lambda s, name, header, log: wrote.update({name: (s, header)})):
            ip._ercot_rtm(ctx)
        return e, *wrote["ercot_rtm_hub_prices"]

    def test_the_days_of_a_year_without_a_workbook_come_from_the_daily_report(self):
        _, s, _ = self.pull({2026}, "2026-12-20")
        self.assertEqual(len(s), len(intervals("2026-12-20", "2027-01-02")) * len(ip.ERCOT_HUBS))
        new = s[s["ts_utc"] >= "2027-01-01T06:00:00Z"]
        self.assertEqual((len(new), set(new["source"])), (96 * len(ip.ERCOT_HUBS), {"ercot:NP6-905-CD"}))

    def test_a_window_that_lies_in_the_new_year_alone(self):
        e, s, _ = self.pull({2026}, "2027-01-01")
        self.assertEqual(len(s), 96 * len(ip.ERCOT_HUBS))
        self.assertEqual(e.asked[0], pd.Timestamp("2027-01-01", tz=TZ))

    def test_an_earlier_year_without_a_workbook_still_fails(self):
        with self.assertRaises(NoDataFoundException):
            self.pull({2027}, "2026-12-20")


class ThePremiumsBuilder(unittest.TestCase):
    """C1003-132, the first half"""

    def rows(self, end, drop=0):
        ts = intervals("2026-01-01", end)
        if drop:
            ts = ts.delete(range(1000, 1000 + drop))
        local = ts.tz_convert(TZ)
        price = 20 + (np.arange(len(ts)) % 96) / 10
        return pd.DataFrame({"node": "HB_HUBAVG", "ts": ts, "local": local, "value": price, "hour": local.hour, "weekday": local.weekday,
                             "ts_utc": ts.strftime("%Y-%m-%dT%H:%M:%SZ"), "load": 50000.0})

    def build(self, d, now):
        with mock.patch.object(pp, "FIRST_YEAR", 2026):
            return pp.build(d, quiet, now=pd.Timestamp(now, tz=TZ))

    def test_a_year_with_no_price_yet_is_passed_over(self):
        annual, monthly, _ = self.build(self.rows("2027-01-01"), "2027-01-01 13:30")
        self.assertEqual({a[2][:4] for a in annual}, {"2026"})
        self.assertEqual(len({m[2] for m in monthly}), 12)

    def test_the_years_first_day_makes_its_row(self):
        annual, _, _ = self.build(self.rows("2027-01-02"), "2027-01-02 13:30")
        self.assertEqual({a[2][:4] for a in annual}, {"2026", "2027"})

    def test_a_missing_interval_still_stops_it(self):
        with self.assertRaisesRegex(RuntimeError, "2026"):
            self.build(self.rows("2027-01-01", drop=8), "2027-01-01 13:30")


class TheHistorysNewMember(unittest.TestCase):
    """C1003-132, the second half"""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = self.tmp.name

    def series(self, name, market, ts, extra="", price="21.5"):
        with open(os.path.join(self.dir, name + ".csv"), "w", encoding="utf-8", newline="") as f:
            f.write(f"# {name}\n# License: public.\n" + ",".join(ip.SERIES_COLS) + "\n")
            for t in ts:
                row = dict.fromkeys(ip.SERIES_COLS, "")
                row.update(entity="ercot:HB_HUBAVG", variable="spp_rtm" if market == "ercot_rtm" else "spp_dam", ts_utc=t, value=price,
                           unit="USD/MWh", market=market, node="HB_HUBAVG")
                f.write(",".join(row[c] for c in ip.SERIES_COLS) + "\n")

    def append(self, years, dam_2027=("2027-01-01T06:00:00Z",)):
        self.series("ercot_rtm_hub_prices_2026", "ercot_rtm", ["2027-01-01T05:30:00Z"])
        self.series("ercot_dam_hub_prices_2026", "ercot_dam", ["2027-01-01T05:00:00Z"])
        self.series("iso_rtm_hub_prices", "ercot_rtm", ["2027-01-01T05:45:00Z", "2027-01-01T06:00:00Z", "2027-01-01T06:15:00Z"])
        self.series("iso_dam_hub_prices", "ercot_dam", list(dam_2027))
        self.series(hh.ERCOT_HISTORY, "ercot_rtm", ["2026-12-31T06:00:00Z"])
        said, calls = [], []
        with mock.patch.object(ip, "OUT_DIR", self.dir), mock.patch.object(ip, "LOG_DIR", self.dir), \
                mock.patch.object(hh, "running_years", lambda: years), mock.patch.object(hh, "fill_from_nodes", lambda *_: 0), \
                mock.patch.object(ip, "write_status", lambda name, run_id, results: said.extend(results)):
            code = hh.append_ercot(run=lambda a: calls.append(a[0]) or 0)
        return code, said, calls

    def test_the_first_rows_begin_the_years_file(self):
        code, said, calls = self.append({2027})
        self.assertEqual((code, said[0]["status"], calls), (0, "ok", ["split", "build"]), said)
        with mock.patch.object(ip, "OUT_DIR", self.dir):
            self.assertEqual(list(ip.read_series(os.path.join(self.dir, "ercot_rtm_hub_prices_2027.csv"))["ts_utc"]),
                             ["2027-01-01T06:00:00Z", "2027-01-01T06:15:00Z"])
            self.assertEqual(list(ip.read_series(os.path.join(self.dir, "ercot_rtm_hub_prices_2026.csv"))["ts_utc"]),
                             ["2027-01-01T05:30:00Z", "2027-01-01T05:45:00Z"])
            self.assertEqual(len(ip.read_series(os.path.join(self.dir, "ercot_dam_hub_prices_2027.csv"))), 1)

    def test_the_day_ahead_prices_of_1_january_are_posted_on_31_december(self):
        self.assertEqual(self.append({2026, 2027})[0], 0)

    def test_a_year_nobody_named_still_fails(self):
        code, said, _ = self.append({2026})
        self.assertEqual((code, said[0]["status"]), (1, "failed"))
        self.assertIn("ercot_", said[0]["detail"])
        self.assertFalse(os.path.exists(os.path.join(self.dir, "ercot_rtm_hub_prices_2027.csv")))

    def test_the_family_is_built_with_and_without_the_new_member(self):
        members = [("m_2026", {"market": "ercot_rtm", "year": "2026"}), ("m_2027", {"market": "ercot_rtm", "year": "2027"})]
        out, stage = os.path.join(self.dir, "out"), os.path.join(self.dir, "stage")
        os.makedirs(out)

        def member(name, ts):
            with open(os.path.join(out, name + ".csv"), "w", encoding="utf-8", newline="") as f:
                f.write(f"# {name}\nentity,ts_utc,value,market\n" + "".join(f"e,{t},1,ercot_rtm\n" for t in ts))

        with open(os.path.join(out, "fam.csv"), "w", encoding="utf-8", newline="") as f:
            f.write("# Member m_2026: market=ercot_rtm; year=2026 (its rows; its own provenance header follows)\n"
                    "entity,ts_utc,value,market,year\ne,2026-12-31,1,ercot_rtm,2026\n")
        with mock.patch.object(consolidate, "OUT", out), mock.patch.object(consolidate, "STAGE", stage), \
                mock.patch.object(consolidate, "SPLIT_RECORD", os.path.join(self.dir, "split.json")), \
                mock.patch.object(consolidate, "added_columns", lambda _m: ["year"]), mock.patch.object(consolidate, "log", quiet):
            member("m_2026", ["2026-12-31"])
            self.assertEqual(consolidate.build_family("fam", members)[1], {"m_2026": 1, "m_2027": 0})
            member("m_2026", ["2026-12-31"])
            member("m_2027", ["2027-01-01", "2027-01-02"])
            self.assertEqual(consolidate.build_family("fam", members)[1], {"m_2026": 1, "m_2027": 2})
            self.assertEqual(consolidate.split_family("fam", members), {"m_2026": 1, "m_2027": 2})

    def test_the_map_names_both_members_of_2027(self):
        family = [r for r in consolidate.read_map()[hh.ERCOT_HISTORY]]
        self.assertEqual([old for old, _ in family if old.endswith("_2027")], ["ercot_dam_hub_prices_2027", "ercot_rtm_hub_prices_2027"])


class EiasHalfYearFile(unittest.TestCase):
    """C1003-133"""
    NEW, OLD = "EIA930_BALANCE_2027_Jan_Jun.csv", "EIA930_BALANCE_2026_Jul_Dec.csv"

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def save(self, connector, run, name, content):
        d = os.path.join(self.tmp.name, connector, run)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "0001_" + name), "wb") as f:
            f.write(content)
        with open(os.path.join(d, "manifest.csv"), "w", encoding="utf-8") as f:
            f.write(f"file,url,retrieved_at,last_modified\n0001_{name},https://example.invalid/{name},2027-01-01T18:00:00Z,x\n")
        return os.path.join(d, "0001_" + name)

    def test_a_saved_web_page_is_no_copy(self):
        for mod, folder in ((rh, rh.CONNECTOR), (ix, ix.CONNECTOR), (fuel, fuel.RAW_FROM)):
            with self.subTest(mod.__name__), mock.patch.object(mod, "RAW_READ", self.tmp.name):
                good = self.save(folder, "20270101T100000Z", self.OLD, CSV_HEAD)
                self.save(folder, "20270102T100000Z", self.OLD, WEB_PAGE)
                self.assertEqual(os.path.normpath(mod.saved_copy(self.OLD)[0]), os.path.normpath(good))
                self.save(folder, "20270102T100000Z", self.NEW, WEB_PAGE)
                self.assertIsNone(mod.saved_copy(self.NEW))

    def test_the_file_may_be_missing_for_ten_days(self):
        for day, may in ((dt.date(2026, 12, 31), False), (dt.date(2027, 1, 1), True), (dt.date(2027, 1, 10), True), (dt.date(2027, 1, 11), False)):
            with self.subTest(day=day):
                self.assertIs(rh.just_begun(self.NEW, day), may)
        self.assertTrue(rh.just_begun("EIA930_INTERCHANGE_2027_Jul_Dec.csv", dt.date(2027, 7, 3)))
        self.assertFalse(rh.just_begun(self.OLD, dt.date(2027, 1, 2)))

    def test_the_files_before_it_are_read_and_an_old_one_missing_is_not_passed_over(self):
        names = [self.OLD, self.NEW]
        self.assertEqual(rh.posted(names, lambda n: n == self.OLD, quiet, dt.date(2027, 1, 2)), [self.OLD])
        self.assertEqual(rh.posted(names, lambda n: True, quiet, dt.date(2027, 1, 2)), names)
        self.assertEqual(rh.posted(names, lambda n: False, quiet, dt.date(2027, 1, 20)), names)
        self.assertEqual(rh.posted(names, lambda n: n == self.NEW, quiet, dt.date(2027, 1, 2)), names)

    def test_the_download_goes_on_in_the_first_days_and_fails_after_them(self):
        page = types.SimpleNamespace(status_code=200, content=WEB_PAGE, headers={})
        for mod, name in ((rh, self.NEW), (ix, "EIA930_INTERCHANGE_2027_Jan_Jun.csv")):
            with self.subTest(mod.__name__), mock.patch.object(mod.requests, "get", lambda *_a, **_k: page), mock.patch.object(ip.RAW, "open", quiet):
                with mock.patch.object(mod, "just_begun", lambda n: True):
                    mod.download([name], "r", quiet)
                with mock.patch.object(mod, "just_begun", lambda n: False), self.assertRaisesRegex(RuntimeError, "not the CSV"):
                    mod.download([name], "r", quiet)

    def test_the_pairs_read_every_year_that_is_held(self):
        for y in (2018, 2026, 2027):
            open(os.path.join(self.tmp.name, f"eia930_ba_interchange_hourly_{y}.csv"), "w").close()
        self.assertEqual(list(pairs.years_held(self.tmp.name, self.tmp.name)), list(range(2018, 2028)))


if __name__ == "__main__":
    unittest.main()
