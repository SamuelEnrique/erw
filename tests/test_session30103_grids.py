"""Session 30103 (chain 970), the grid operators' feeds on a schedule: a run that comes back every few days.

Energy Research Warehouse (ERW). Six connectors were written for one pull, and a second one showed what they lacked:
Spain's balance would have held a series twice after REE retitled it; the ceiling of California's curtailment table counted
the run and not the table; ERCOT's notices read "Extended Forecast" as a notice that had ended, kept a row they had read
wrongly beside the one read well, and a staged run asked for every release again; California's alert day prices could not be
staged, and no notice after October was priced; the Texas production dump, 3.5 GB, was read whole into memory. Every page
and answer here is made up for the test. No network, no key.

    python -m unittest tests.test_session30103_grids -v
"""

import contextlib
import csv
import io
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

import pandas as pd
import requests

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
for folder in ("connectors", "derived"):
    sys.path.insert(0, os.path.join(ROOT, "warehouse", folder))
import caiso_alert_prices as alert  # noqa: E402
import caiso_curtailment_intervals as curt  # noqa: E402
import ercot_grid_notices as ercot  # noqa: E402
import flex_alert_scorecard as flex  # noqa: E402
import ree_balance as ree  # noqa: E402
import rrc_production as rrc  # noqa: E402

ip = ree.ip
PT = "America/Los_Angeles"


class Staged(unittest.TestCase):
    """A run as the refresh stages it: the held table beside it in --out-dir, and the machine's raw files elsewhere."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out, self.checkout, self.machine = (os.path.join(tmp.name, d) for d in ("stage", "checkout", "machine"))
        os.makedirs(self.out)
        # set_out_dir moves these for the whole process: they are put back when the test ends
        for name in ("OUT_DIR", "LOG_DIR", "RAW_DIR", "METADATA_DIR", "STATUS_DIR"):
            self.patch(ip, name, os.path.join(self.checkout, name.lower()))
        for name in ("dir", "manifest"):
            self.patch(ip.RAW, name, None)
        env = mock.patch.dict(os.environ, {"ERW_RAW_SAVED": self.machine})
        env.start()
        self.addCleanup(env.stop)
        self.slept = []
        sleep = mock.patch("time.sleep", self.slept.append)
        sleep.start()
        self.addCleanup(sleep.stop)

    def patch(self, where, name, value):
        p = mock.patch.object(where, name, value)
        p.start()
        self.addCleanup(p.stop)

    def path(self, table):
        return os.path.join(self.out, table + ".csv")

    def hold(self, table, rows, cols):
        with open(self.path(table), "w", encoding="utf-8", newline="") as f:
            f.write("# the held table\n")
            pd.DataFrame(rows, columns=cols).to_csv(f, index=False, lineterminator="\n")

    def table(self, name):
        with open(self.path(name), encoding="utf-8", newline="") as f:
            return list(csv.DictReader(line for line in f if not line.startswith("#")))

    def text(self, name):
        with open(self.path(name), encoding="utf-8") as f:
            return f.read()

    def save(self, *where, text):
        path = os.path.join(*where)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)

    def run_it(self, module, *args):
        """(exit code, what it printed) of the connector's own main, staged."""
        said = io.StringIO()
        with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
            code = module.main([*args, "--out-dir", self.out])
        return code, said.getvalue()


class SpainsBalance(Staged):
    """REE gave series 10344 a new title in December 2026, with the same values."""

    def answers(self, *series):
        """REE's answer for one month: each series as (its id, its title, its value)."""
        body = json.dumps({"data": {"attributes": {"title": "Electrical energy balance", "last-update": "2026-12-25T10:00:00.000+01:00"}},
                           "included": [{"type": "Non-renewable", "attributes": {"content": [
                               {"type": title, "id": i, "attributes": {"values": [{"value": v, "datetime": "2024-01-01T00:00:00.000+01:00"}]}}
                               for i, title, v in series]}}]})
        self.patch(ip, "fetch_raw", lambda *a, **k: (body.encode("utf-8"), {"retrieved_at": "2026-12-25T10:00:00Z"}))
        return body

    def test_a_retitled_series_keeps_the_name_it_is_held_under(self):
        body = self.answers(("10344", "Internal combustion engine", 150.5), ("10288", "Combined cycle", 900.0))
        rows, _ = ree.file_rows(body, "u", "2026-12-25T10:00:00Z", "", {"open_month": 0})
        self.assertEqual({r["x_series_id"]: r["variable"] for r in rows}, {"10344": "diesel_engines", "10288": "combined_cycle"})

    def test_a_series_retitled_since_the_held_table_stops_the_run(self):
        """And nothing else does: a value REE revised and a series it gives for the first time are written."""
        run = lambda: self.run_it(ree, "--first", "2024", "--last", "2024")  # noqa: E731
        self.answers(("10288", "Combined cycle", 900.0))
        self.assertEqual(run()[0], 0)                                                      # the table as first written
        self.answers(("10288", "Combined cycle", 901.0), ("10290", "Biofuels", 12.0))
        self.assertEqual(run()[0], 0)
        self.assertEqual({r["variable"]: float(r["value"]) for r in self.table(ree.NAME)}, {"combined_cycle": 901.0, "biofuels": 12.0})
        held = self.text(ree.NAME)
        self.answers(("10288", "Gas turbines", 901.0), ("10290", "Biofuels", 12.0))
        code, said = run()
        self.assertEqual(code, 1)
        self.assertIn("10288, held as combined_cycle, is now titled gas_turbines", said)
        self.assertEqual(self.text(ree.NAME), held)                                        # and nothing is written


def daily_report(day):
    """CAISO's page of a day: 5 MWh of solar cut at noon for a local economic reason, so three rows (an hour, two days)."""
    y, m, d = (int(x) for x in day.split("-"))
    cut = {("solar", "econ_local"): ["0"] * 12 + ["5"] + ["0"] * 11}
    arrays = [f"var curt_hr_tot_{fuel}_{cat}_mwh = [{','.join(cut.get((fuel, cat), ['0'] * 24))}];" for fuel in ("solar", "wind") for cat in curt.CATS]
    return "\n".join([f"var chart_date = new Date(Date.UTC({y}, {m - 1}, {d}));"] + arrays)


class CaliforniasCurtailment(Staged):
    """--new-only reads the days from 2026 on; the ceiling is the table's, which holds the years before them too."""

    def setUp(self):
        super().setUp()
        self.asked = []
        address = lambda day: f"/documents/daily-renewable-report-jan-{day[8:]}-2026.html"  # noqa: E731
        days = ["2026-01-02", "2026-01-03"]
        month = "/library/daily-renewable-reports-jan-2026"
        site = {curt.DRR_PAGE: f'<a href="{month}">', curt.CAISO + month: " ".join(f'<a href="{address(d)}">' for d in days)}
        site.update({curt.CAISO + address(d): daily_report(d) for d in days})

        def get(url, log, what):
            self.asked.append(url)
            return mock.Mock(text=site[url])
        self.patch(curt, "get", get)
        self.address = lambda day: curt.CAISO + address(day)
        old = pd.date_range("2025-01-01", periods=10).strftime("%Y-%m-%dT00:00:00Z")
        # ten days of 2025, and 2 January 2026 as an earlier run read it: thirteen rows
        rows = [("curtailed_solar_day_mwh", t, "7.0", "MWh", "P1D") for t in old] + [
            ("curtailed_solar_econ_local_mwh", "2026-01-02T20:00:00Z", "5.0", "MWh", "PT1H"),
            ("curtailed_solar_day_mwh", "2026-01-02T00:00:00Z", "5.0", "MWh", "P1D"), ("curtailed_wind_day_mwh", "2026-01-02T00:00:00Z", "0.0", "MWh", "P1D")]
        self.hold(curt.NAME, [["caiso:ISO", v, t, x, u, f, "US-CA", "", "", "caiso:daily_renewable_report", "u", "2026-01-04T00:00:00Z", ""]
                              for v, t, x, u, f in rows], ip.SERIES_COLS)

    def test_the_ceiling_counts_the_table_and_nothing_is_written_past_it(self):
        self.patch(curt, "CEILING", 15)                                                    # the run's own six rows are far under it
        held = self.text(curt.NAME)
        code, said = self.run_it(curt, "--new-only")
        self.assertEqual(code, 1)
        self.assertIn("16 rows would pass the ceiling of 15", said)
        self.assertEqual(self.text(curt.NAME), held)

    def test_a_run_that_reaches_the_ceiling_writes_and_says_what_the_file_holds(self):
        self.patch(curt, "CEILING", 16)                                                    # a day read again is not counted twice
        self.assertEqual(self.run_it(curt, "--new-only")[0], 0)
        self.assertEqual(len(self.table(curt.NAME)), 16)
        self.assertIn("this file holds 16.", self.text(curt.NAME))
        self.assertIn("Window: 2025-01-01 to 2026-01-03.", self.text(curt.NAME))

    def test_a_report_the_machine_has_saved_is_read_from_its_file(self):
        self.save(self.machine, curt.NAME, "20260104T000000Z", "drr_2026-01-02.html", text=daily_report("2026-01-02"))
        self.assertEqual(self.run_it(curt, "--new-only")[0], 0)
        self.assertNotIn(self.address("2026-01-02"), self.asked)
        self.assertIn(self.address("2026-01-03"), self.asked)

    def test_the_newest_copy_of_a_day_is_the_one_read_whichever_folder_holds_it(self):
        self.save(self.machine, curt.NAME, "20260105T000000Z", "drr_2026-01-02.html", text="newer")
        self.save(self.checkout, curt.NAME, "20260104T000000Z", "drr_2026-01-02.html", text="older")
        for parents in ((self.machine, self.checkout), (self.checkout, self.machine)):
            found = curt.saved_reports(*(os.path.join(p, curt.NAME) for p in parents))
            self.assertEqual({d: os.path.basename(os.path.dirname(p)) for d, p in found.items()}, {"2026-01-02": "20260105T000000Z"})


def release(title, words="The grid operator for most of the state gave this out as a notice to the public today."):
    return f"<html><h1>{title}</h1><p>{words}</p></html>"


WATCH = "ERCOT Issues Weather Watch"


class ErcotsNotices(Staged):

    def rows_of(self, source, slug, kind, day):
        """A held row, as the table keeps one."""
        return [f"ercot_notice:{day}:{kind}:held", day, kind, "ERCOT", "", "", "", "", "issued", source, f"{ercot.BASE}/news/release/{slug}", "2026-10-19T00:00:00Z",
                "a label", "ERCOT", day, "no", "the words held"]

    COLS = ["event_id", "event_date", "event_type", "parties", "entity_ids", "mw", "price", "currency", "status", "source", "source_url", "retrieved_at",
            "x_label", "x_region", "x_issued_at", "x_counts", "x_text"]

    def ercots_site(self, *slugs):
        """ERCOT's pages: this year's listing holds these releases, each a weather watch; its other pages hold none."""
        self.asked = []
        year = str(pd.Timestamp.now().year)

        class Session:
            headers = {}

            def get(_, url, timeout=None):
                self.asked.append(url)
                page = "<table></table>"
                if url.endswith("year=" + year):
                    page = "".join(f'<a href="/news/release/{s}">{WATCH}</a>' for s in slugs)
                elif "/news/release/" in url:
                    page = release(WATCH)
                return mock.Mock(status_code=200, content=page.encode("utf-8"), text=page)
        self.patch(ercot.requests, "Session", Session)

    def test_extended_is_not_ended(self):
        kind = lambda title: ercot.release_kind(title, "")[0]  # noqa: E731
        self.assertEqual(kind("ERCOT Provides New Extended Forecast of Grid Conditions"), "statement")
        self.assertEqual(kind("Conservation Alert extended through Tuesday morning"), "conservation_appeal")
        self.assertEqual(kind("Energy Emergency Alert Has Ended"), "update")

    def test_a_release_read_again_replaces_its_held_row_and_no_other_row_leaves(self):
        self.save(self.machine, "pages", "rel_2024-01-11-weather-watch.html", text=release(WATCH))
        self.hold(ercot.NAME, [
            self.rows_of("ercot:news_releases", "2024-01-11-weather-watch", "update", "2024-01-11"),     # the kind read wrongly
            self.rows_of("ercot:news_releases", "2023-08-24-another", "conservation_appeal", "2023-08-24"),
            self.rows_of("ercot:operations_messages", "", "advisory", "2026-05-21")], self.COLS)         # a month no longer served
        code, said = self.run_it(ercot, "--from-raw", os.path.join(self.machine, "pages"))
        self.assertEqual(code, 0, said)
        self.assertEqual([(r["event_date"], r["event_type"]) for r in self.table(ercot.NAME)],
                         [("2023-08-24", "conservation_appeal"), ("2024-01-11", "weather_watch"), ("2026-05-21", "advisory")])

    def test_a_release_the_machine_has_saved_is_not_asked_again(self):
        self.save(self.machine, ercot.NAME, "20261019T000000Z", "rel_01112026-saved.html", text=release(WATCH))
        self.ercots_site("01112026-saved", "02112026-new")
        code, said = self.run_it(ercot, "--pull")
        self.assertEqual(code, 0, said)
        self.assertNotIn(ercot.BASE + "/news/release/01112026-saved", self.asked)
        self.assertIn(ercot.BASE + "/news/release/02112026-new", self.asked)
        self.assertEqual({r["event_date"] for r in self.table(ercot.NAME)}, {"2026-01-11", "2026-02-11"})     # both are in the table

    def test_the_pull_waits_between_its_requests(self):
        self.ercots_site("02112026-new")
        self.assertEqual(self.run_it(ercot, "--pull")[0], 0)
        self.assertGreaterEqual(len([s for s in self.slept if s >= 2]), len(self.asked) - 1)


class CaliforniasAlertDays(Staged):

    def test_a_staged_run_goes_on_from_the_table_beside_it_and_asks_the_missing_days_alone(self):
        today = pd.Timestamp.now(tz=PT).normalize()
        held, new = (today - pd.Timedelta(days=n) for n in (12, 11))

        def prices(days, fetch, nodes, source, page, log, **k):
            """A day's hours at both hubs, as iso_prices.pull_days gives them."""
            pulled.extend(d.strftime("%Y-%m-%d") for d in days)
            d0 = days[0].tz_localize(PT)
            hours = pd.date_range(d0, (days[0] + pd.Timedelta(days=1)).tz_localize(PT), freq="h", inclusive="left").tz_convert("UTC")
            return pd.DataFrame([dict(node=n, interval_start=h, interval_end=h + pd.Timedelta(hours=1), value=40.0, vintage="", source=source, source_url=page,
                                      retrieved_at="2026-12-25T00:00:00Z") for n in nodes for h in hours]), []
        self.patch(alert, "spec", lambda: ({"reports": {"caiso:PRC_LMP": ("prices", "page")}},
                                           dict(fetch=None, source="caiso:PRC_LMP", page="page", variable="lmp_dam", freq="PT1H", market="caiso_dam")))
        self.patch(ip, "pull_days", prices)
        pulled = []
        self.patch(alert, "wanted_days", lambda: [held.strftime("%Y-%m-%d")])
        self.assertEqual(self.run_it(alert)[0], 0)                                         # the held table, with one day
        before = self.table(alert.NAME)
        pulled.clear()
        self.patch(alert, "wanted_days", lambda: [d.strftime("%Y-%m-%d") for d in (held, new)])
        self.assertEqual(self.run_it(alert)[0], 0)
        self.assertEqual(pulled, [new.strftime("%Y-%m-%d")])
        after = self.table(alert.NAME)
        self.assertEqual([r for r in after if r in before], before)
        self.assertEqual({pd.Timestamp(r["ts_utc"]).tz_convert(PT).strftime("%Y-%m-%d") for r in after}, {d.strftime("%Y-%m-%d") for d in (held, new)})

    def test_a_notice_after_the_study_s_window_has_its_prices_asked(self):
        after = (pd.Timestamp(flex.END) + pd.Timedelta(days=15)).strftime("%Y-%m-%d")      # 15 November 2026: a day gone by
        to_come = (pd.Timestamp.now(tz=PT) + pd.Timedelta(days=5)).strftime("%Y-%m-%d")    # a notice for a day with no prices yet
        notices = pd.DataFrame({"event_date": ["2024-07-10", after, to_come]})
        self.patch(flex, "inputs", lambda log=print: {"emr": notices, "hold": ["2023-08-15"]})
        self.assertEqual(flex.price_days(), ["2023-08-15", "2024-07-10", after])


class TheTexasDump(Staged):
    """The Railroad Commission's production dump is 3.5 GB; it goes to the drive as it comes."""

    def test_it_is_not_held_in_memory_and_each_address_is_checked_first(self):
        page = '<form id="fileList" action="/webclient/link.xhtml"><input type="hidden" name="a" value="b">PDQ_DSV.zip</form>'
        answers = {"GET": (page.encode("utf-8"), "text/html"), "POST": (b"PK" + b"x" * 3_000_000, "application/zip")}
        given, checked = [], []

        def send(_, request, **k):
            r = requests.Response()
            body, r.headers["Content-Type"] = answers[request.method]
            r.status_code, r.url, r.request, r.raw = 200, request.url, request, io.BytesIO(body)
            given.append(r)
            return r
        self.patch(requests.adapters.HTTPAdapter, "send", send)
        self.patch(ip, "refresh_gate", checked.append)                                     # robots.txt and the closed hosts, under the refresh
        with open(rrc.download(lambda line: None), "rb") as f:
            self.assertEqual(f.read(), answers["POST"][0])
        with self.assertRaises(RuntimeError):                                              # requests: the content was consumed, and not kept
            given[-1].content
        self.assertEqual(checked, [rrc.SHARE, "https://mft.rrc.texas.gov/webclient/link.xhtml"])


if __name__ == "__main__":
    unittest.main()
