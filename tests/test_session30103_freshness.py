"""Session 30103 (chain 970, 25 December 2026): is each public table level with its publisher?

The labs test of 24 December found questions answered with October's figures while the publisher had newer ones: a session
had run the connector once and nothing asked again. Held here, with fixed days and no network:

  * the rule of warehouse/freshness.py: what is behind, what is the publisher's own lateness, what is never judged;
  * the registry: every public table of coverage.csv has a line that says its rhythm and who asks for it, so a table can
    no longer be added with nobody to refresh it;
  * the health gate closes on it (warehouse/metadata/build_status.py --gate);
  * a refresh really asks: under ERW_FRESH=1 a saved raw file does not stand in for the publisher, and robots.txt comes first;
  * a refresh never harms a held table: a thinner, shorter, cut or strange new table is refused and the held one stays.
"""
import csv
import datetime as dt
import io
import json
import os
import re
import sys
import tempfile
import types
import unittest
from contextlib import redirect_stdout
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "metadata"))
import build_status  # noqa: E402
import freshness as fr  # noqa: E402
import iso_prices as ip  # noqa: E402
import refresh_due as rd  # noqa: E402

D = dt.date


def line(table="t", **k):
    row = dict.fromkeys(fr.COLUMNS, "")
    row.update(table=table, basis="period", rhythm="monthly", lag_days="90", state="live", asked_by="refresh")
    row.update(k)
    return row


class TheRule(unittest.TestCase):
    def test_what_a_rhythm_allows(self):
        self.assertEqual({r: fr.allowed(r) for r in fr.PERIOD},
                         {"hourly": 4, "daily": 4, "weekly": 7, "monthly": 31, "quarterly": 45, "semiannual": 45, "annual": 45, "irregular": 45})

    def test_the_tables_of_the_labs_test_on_the_day_it_ran(self):
        """EIA's monthly figures come about 90 days after a month begins: July's table was due August's on 30 October."""
        v = fr.judge(line(), D(2026, 7, 1), D(2026, 10, 21), D(2026, 12, 24))
        self.assertEqual((v["verdict"], v["due"], v["late"]), ("behind", D(2026, 10, 30), 55))
        v = fr.judge(line(rhythm="daily", lag_days="2"), D(2026, 10, 22), D(2026, 10, 24), D(2026, 12, 24))
        self.assertEqual((v["verdict"], v["late"]), ("behind", 60))

    def test_a_level_table_stays_level_until_its_next_period_is_overdue(self):
        self.assertEqual(fr.judge(line(), D(2026, 9, 1), D(2026, 12, 25), D(2026, 12, 25))["verdict"], "level")
        self.assertEqual(fr.judge(line(), D(2026, 9, 1), D(2026, 12, 25), D(2027, 1, 31))["verdict"], "level")
        self.assertEqual(fr.judge(line(), D(2026, 9, 1), D(2026, 12, 25), D(2027, 2, 1))["verdict"], "behind")

    def test_a_publisher_that_is_late_is_believed_for_one_more_period_only(self):
        ask = D(2026, 12, 20)
        v = fr.judge(line(rhythm="weekly", lag_days="5"), D(2026, 12, 4), ask, D(2026, 12, 21))
        self.assertEqual(v["verdict"], "publisher late")
        v = fr.judge(line(rhythm="weekly", lag_days="5"), D(2026, 10, 2), ask, D(2026, 12, 21))
        self.assertEqual(v["verdict"], "behind", "a feed that looks in the wrong place also finds nothing newer")
        self.assertIn("read its own page", v["why"])

    def test_a_reading_of_the_publisher_settles_it(self):
        old, today = D(2026, 10, 2), D(2026, 12, 27)
        level = line(rhythm="weekly", lag_days="5", publisher_newest="2026-10-02", read_on="2026-12-25")
        self.assertNotEqual(fr.judge(level, old, D(2026, 12, 20), today)["verdict"], "behind")
        newer = line(rhythm="weekly", lag_days="5", publisher_newest="2026-12-18", read_on="2026-12-25")
        self.assertEqual(fr.judge(newer, old, D(2026, 12, 26), today)["verdict"], "behind", "asked since, and still not the week the publisher had")

    def test_a_list_is_judged_by_when_it_was_last_asked(self):
        a = line(basis="ask", rhythm="irregular", lag_days="")
        self.assertEqual(fr.judge(a, None, D(2026, 10, 23), D(2026, 12, 25))["verdict"], "level")
        self.assertEqual(fr.judge(a, None, D(2026, 9, 20), D(2026, 12, 25))["verdict"], "behind")
        posted = line(basis="ask", rhythm="quarterly", publisher_newest="2026-11-04", read_on="2026-12-25")
        self.assertEqual(fr.judge(posted, None, D(2026, 10, 23), D(2026, 12, 25))["verdict"], "behind")
        self.assertEqual(fr.judge(posted, None, D(2026, 12, 25), D(2026, 12, 26))["verdict"], "level")
        waits = line(basis="ask", rhythm="annual", next_release="2027-10-06")
        self.assertEqual(fr.judge(waits, None, D(2026, 10, 23), D(2027, 10, 20))["verdict"], "level", "nothing is due before the publisher's own date")

    def test_a_connector_that_names_one_edition_is_judged_by_a_reading_of_the_page(self):
        """Asking for the 2026 file again always succeeds: it says nothing about a 2027 one."""
        r = line(basis="read", rhythm="annual", read_on="2026-12-25", publisher_newest="2026-07-17")
        self.assertEqual(fr.judge(r, None, D(2026, 10, 23), D(2027, 3, 24))["verdict"], "level")
        self.assertEqual(fr.judge(r, None, D(2027, 3, 24), D(2027, 3, 26))["verdict"], "behind")
        newer = line(basis="read", rhythm="annual", read_on="2027-03-10", publisher_newest="2027-01-05")
        self.assertEqual(fr.judge(newer, None, D(2026, 10, 23), D(2027, 3, 10))["verdict"], "behind", "the page has an edition we do not hold")
        self.assertEqual(fr.judge(newer, None, D(2027, 3, 10), D(2027, 3, 10))["verdict"], "level")

    def test_a_year_s_table_is_finished_with_its_year(self):
        r = line("x_hourly_2026", rhythm="daily", lag_days="2")
        self.assertEqual(fr.judge(r, D(2026, 12, 31), D(2027, 1, 3), D(2027, 6, 1))["verdict"], "closed")
        self.assertEqual(fr.judge(r, D(2026, 12, 20), D(2027, 1, 3), D(2027, 6, 1))["verdict"], "behind")

    def test_closed_barred_and_held_tables_never_close_the_gate(self):
        for s in ("closed", "barred", "held"):
            self.assertEqual(fr.judge(line(state=s), D(2015, 1, 1), None, D(2026, 12, 25))["verdict"], s)


class Files(unittest.TestCase):
    """A small metadata folder of its own."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.p = {k: os.path.join(self.tmp.name, k + ".csv") for k in ("rhythms", "coverage", "asked", "runs")}

    def write(self, name, cols, rows):
        with open(self.p[name], "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, cols, lineterminator="\n", extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)

    def cov(self, *rows):
        self.write("coverage", ["table", "ts_max", "last_run", "license"], [dict(zip(["table", "ts_max", "last_run", "license"], r)) for r in rows])


class TheGate(Files):
    def test_open_closed_and_what_it_names(self):
        self.write("rhythms", fr.COLUMNS, [line("a"), line("b", state="barred")])
        self.cov(("a", "2026-09-01T00:00:00Z", "2026-12-25T21:00:00Z", "public"), ("b", "2026-08-01T00:00:00Z", "2026-09-01T00:00:00Z", "public"))
        ok, said = fr.gate(D(2026, 12, 26), **self.p)
        self.assertTrue(ok, said)
        self.assertIn("1 level", said)
        self.assertIn("1 stopped by a rule we keep", said)
        self.cov(("a", "2026-07-01T00:00:00Z", "2026-10-21T21:00:00Z", "public"), ("new", "2026-07-01T00:00:00Z", "2026-10-21T21:00:00Z", "public"))
        ok, said = fr.gate(D(2026, 12, 26), **self.p)
        self.assertFalse(ok)
        self.assertIn("a (57 days)", said)
        self.assertIn("1 not judged", said)

    def test_an_ask_that_found_nothing_newer_counts_and_a_failed_one_does_not(self):
        self.write("rhythms", fr.COLUMNS, [line("a", basis="ask", rhythm="weekly", lag_days="")])
        self.cov(("a", "", "2026-12-01T00:00:00Z", "public"))
        cols = ["table", "asked_at", "answered_at", "outcome"]
        for answered, outcome, verdict in (("2026-12-24T20:00:00Z", "nothing newer", "level"), ("", "failed", "behind"), ("2026-12-20T20:00:00Z", "failed", "level")):
            self.write("asked", cols, [dict(table="a", asked_at="2026-12-24T20:00:00Z", answered_at=answered, outcome=outcome)])
            self.assertEqual(fr.judge_all(D(2026, 12, 25), **self.p)[0][0]["verdict"], verdict, (answered, outcome))

    def test_the_daily_run_s_own_record_counts_as_an_ask(self):
        self.write("rhythms", fr.COLUMNS, [line("a", basis="ask", rhythm="weekly", lag_days="")])
        self.cov(("a", "", "2026-12-01T00:00:00Z", "public"))
        for status, verdict in (("ok", "level"), ("failed", "behind")):
            self.write("runs", ["run_id", "table", "status"], [dict(run_id="20261224T162809Z", table="a", status=status)])
            self.assertEqual(fr.judge_all(D(2026, 12, 25), **self.p)[0][0]["verdict"], verdict)

    def test_a_new_year_s_table_takes_its_sibling_s_line(self):
        self.write("rhythms", fr.COLUMNS, [line("x_2025", rhythm="annual"), line("x_2026", rhythm="daily", lag_days="2", publisher_newest="2026-12-20", read_on="2026-12-25")])
        self.cov(("x_2025", "2025-12-31", "2026-10-01", "public"), ("x_2026", "2026-12-31", "2027-01-02", "public"), ("x_2027", "2027-01-01", "2027-01-02", "public"),
                 ("y_2027", "2027-01-01", "2027-01-02", "public"))
        out, missing = fr.judge_all(D(2027, 1, 12), **self.p)
        self.assertEqual({v["table"]: v["verdict"] for v in out}, {"x_2025": "closed", "x_2026": "closed", "x_2027": "behind"})
        self.assertEqual(missing, ["y_2027"])

    def test_no_registry_is_a_closed_gate(self):
        self.cov(("a", "2026-09-01T00:00:00Z", "2026-12-25T21:00:00Z", "public"))
        self.assertFalse(fr.gate(D(2026, 12, 26), **self.p)[0])

    def test_the_health_gate_closes_with_it(self):
        """build_status.py --gate: no failed table on GitHub, but a table behind its publisher: exit 1, and it is named."""
        import pandas as pd
        rs = pd.DataFrame([dict(run_id="20261225T150000Z", runner="github", connector="c", table="t", market="", status="ok", detail="")])
        for is_open, code in ((True, 0), (False, 1)):
            out = io.StringIO()
            with mock.patch.object(sys, "argv", ["build_status.py", "--gate"]), mock.patch.object(build_status.pd, "read_csv", return_value=rs), \
                    mock.patch.object(build_status.os.path, "exists", return_value=False), \
                    mock.patch.object(build_status.freshness, "gate", return_value=(is_open, "freshness line")), redirect_stdout(out):
                self.assertEqual(build_status.main(), code)
            self.assertIn("freshness line", out.getvalue())


class TheRegistry(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = fr.rows_of(fr.RHYTHMS)
        cls.cov = {r["table"]: r for r in fr.rows_of(fr.COVERAGE)}
        cls.conf = rd.config()

    def test_every_public_table_says_its_rhythm_and_who_asks(self):
        _, missing = fr.judge_all(D(2026, 12, 25))
        self.assertEqual(missing, [], "a public table with no line in warehouse/metadata/rhythms.csv: nobody would know it has fallen behind")

    def test_the_lines_are_well_formed(self):
        self.assertEqual(len({r["table"] for r in self.rows}), len(self.rows))
        for r in self.rows:
            with self.subTest(r["table"]):
                self.assertIn(r["basis"], fr.BASES)
                self.assertIn(r["rhythm"], fr.PERIOD)
                self.assertIn(r["state"], fr.STATES)
                self.assertIn(r["asked_by"], fr.ASKED_BY)
                self.assertRegex(r["lag_days"], r"^-?\d*$")
                for k in ("publisher_newest", "read_on", "next_release"):
                    self.assertTrue(r[k] == "" or fr.day(r[k]), f"{k}: {r[k]}")
                if r["state"] == "barred":
                    self.assertTrue(r["note"], "a barred table says which rule stops it")

    def test_the_refresh_list_and_the_registry_agree(self):
        lines = {r["table"]: r for r in self.rows}
        listed = [t for c in self.conf.values() for t in c["tables"]]
        self.assertEqual(len(listed), len(set(listed)), "a table is asked for by one run")
        for run, c in self.conf.items():
            with self.subTest(run):
                self.assertEqual(rd.refused_here(c["connector"]), "")
                self.assertTrue(c["host"], "two runs on one host never overlap, so each names its host")
                for t in c["tables"]:
                    self.assertIn(t, lines)
                    self.assertEqual(lines[t]["asked_by"], "refresh")
        for r in self.rows:
            if r["asked_by"] == "refresh":
                self.assertIn(r["table"], listed)
            elif r["state"] == "live" and not r["asked_by"]:
                self.assertTrue(r["note"], f"{r['table']}: nobody asks for it, and its line does not say why")


class AskingAgain(unittest.TestCase):
    """ERW_FRESH=1: the publisher is asked, once; without it a saved file is reused as before."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.url = "https://agency.example.gov/data/file.csv"
        for target, name, value in ((ip, "RAW_DIR", self.tmp.name), (ip, "RAW", ip.RawStore()), (ip, "ASKED_NOW", set()),
                                    (ip, "refresh_refusal", lambda url, reader=None: "")):
            p = mock.patch.object(target, name, value)
            p.start()
            self.addCleanup(p.stop)
        ip.RAW.open("c", "20261021T000000Z")
        ip.RAW.record(self.url, 200, b"october", {"Last-Modified": "Wed, 21 Oct 2026 00:00:00 GMT"})
        ip.ASKED_NOW.clear()
        ip.RAW.open("c", "20261225T000000Z")
        self.sent = []

    def answer(self, status, content):
        def send(session, request, **k):
            self.sent.append(request)
            r = ip.requests.Response()
            r.status_code, r._content, r.url, r.request = status, content, request.url, request
            return r
        return mock.patch.object(ip, "_orig_send", send)

    def test_without_it_the_saved_file_is_reused(self):
        with mock.patch.dict(os.environ, {"ERW_FRESH": ""}), self.answer(200, b"december"):
            self.assertEqual(ip.fetch_raw("c", self.url, lambda m: None)[0], b"october")
        self.assertEqual(self.sent, [])

    def test_with_it_the_publisher_is_asked_once(self):
        with mock.patch.dict(os.environ, {"ERW_FRESH": "1"}), self.answer(200, b"december"):
            self.assertIsNone(ip.raw_cached("c", self.url), "a connector that looks for itself finds nothing saved either")
            self.assertEqual(ip.fetch_raw("c", self.url, lambda m: None)[0], b"december")
            self.assertEqual(ip.raw_cached("c", self.url)[0], b"december", "what this run asked for counts")
            self.assertEqual(ip.fetch_raw("c", self.url, lambda m: None)[0], b"december")
        self.assertEqual(len(self.sent), 1)
        self.assertEqual(self.sent[0].headers["If-Modified-Since"], "Wed, 21 Oct 2026 00:00:00 GMT")

    def test_not_modified_is_an_answer(self):
        with mock.patch.dict(os.environ, {"ERW_FRESH": "1"}), self.answer(304, b""):
            content, rec = ip.fetch_raw("c", self.url, lambda m: None)
        self.assertEqual((content, rec["cached"]), (b"october", True))

    def test_a_closed_year_of_eia_is_not_asked_for_again(self):
        url = "https://www.eia.gov/electricity/data/eia861/archive/zip/f8612020.zip"
        ip.RAW.record(url, 200, b"2020", {})
        ip.ASKED_NOW.clear()
        with mock.patch.dict(os.environ, {"ERW_FRESH": "1"}), self.answer(200, b"again"):
            self.assertEqual(ip.fetch_raw("c", url, lambda m: None)[0], b"2020")
        self.assertEqual(self.sent, [])

    def test_a_refused_address_is_never_sent_and_never_retried(self):
        with mock.patch.dict(os.environ, {"ERW_FRESH": "1"}), mock.patch.object(ip, "refresh_refusal", lambda url, reader=None: "robots.txt disallows it"), \
                mock.patch.object(ip.time, "sleep") as slept, self.answer(200, b"x"):
            with self.assertRaises(ip.RefreshRefused):
                ip.fetch_raw("c", self.url, lambda m: None)
        self.assertEqual((self.sent, slept.call_count), ([], 0))


    def test_a_closed_year_is_found_among_the_raw_files_the_table_was_built_from(self):
        """A refresh writes into a folder of its own; ERW_RAW_SAVED names where the held table's files are."""
        url = "https://www.eia.gov/electricity/data/eia861/archive/zip/f8612019.zip"
        ip.RAW.record(url, 200, b"2019", {})
        ip.ASKED_NOW.clear()
        with tempfile.TemporaryDirectory() as own, mock.patch.object(ip, "RAW_DIR", own):
            with mock.patch.dict(os.environ, {"ERW_FRESH": "1", "ERW_RAW_SAVED": self.tmp.name}):
                self.assertEqual(ip.raw_cached("c", url)[0], b"2019")
            with mock.patch.dict(os.environ, {"ERW_FRESH": "1", "ERW_RAW_SAVED": ""}):
                self.assertIsNone(ip.raw_cached("c", url))

    def test_a_staged_table_linked_to_the_held_one_is_never_opened_to_write(self):
        held, staged = os.path.join(self.tmp.name, "held.csv"), os.path.join(self.tmp.name, "staged.csv")
        with open(held, "w", encoding="utf-8") as f:
            f.write("held")
        os.link(held, staged)
        for mode, flags in (("w", 0), ("a", 0), ("r+", 0), (None, os.O_WRONLY)):
            with self.assertRaises(RuntimeError):
                ip.keep_links("open", (staged, mode, flags))
        ip.keep_links("open", (staged, "r", 0))
        ip.keep_links("open", (os.path.join(self.tmp.name, "new.csv"), "w", 0))
        rd.put(staged, os.path.join(self.tmp.name, "moved.csv"))
        ip.keep_links("os.rename", (staged, held))


class TheRobotsFileFirst(unittest.TestCase):
    def reader(self, never="", rules=(), delay=0, refused="", named=""):
        return types.SimpleNamespace(never=lambda u: never, robots_of=lambda u: (list(rules), delay, "", refused), shuts_us_out=lambda t, u: named,
                                     pg=types.SimpleNamespace(MAX_CRAWL_DELAY=30.0, robots_allows=lambda r, u: not any(p in u for p in r)))

    def test_every_reason_not_to_ask(self):
        u = "https://www.ercot.com/misapp/servlets/x"
        for k, said in ((dict(never="not fetched: paused"), "paused"), (dict(rules=["/misapp"]), "robots.txt disallows it"), (dict(refused="cannot be read"), "cannot be read"),
                        (dict(named="claudebot"), "claudebot"), (dict(delay=60), "60 seconds")):
            self.assertIn(said, ip.refresh_refusal(u, self.reader(**k)))
        self.assertEqual(ip.refresh_refusal(u, self.reader()), "")

    def test_the_gate_stands_only_in_a_refresh_and_never_before_our_own_stores(self):
        with mock.patch.object(ip, "refresh_refusal", lambda url, reader=None: "no"):
            with mock.patch.dict(os.environ, {"ERW_FRESH": ""}):
                ip.refresh_gate("https://agency.example.gov/x")
            with mock.patch.dict(os.environ, {"ERW_FRESH": "1"}):
                ip.refresh_gate("https://abc.supabase.co/rest/v1/x")
                with self.assertRaises(ip.RefreshRefused):
                    ip.refresh_gate("https://agency.example.gov/x")


    def test_the_pause_a_robots_file_asks_for_is_kept(self):
        slept = []
        with mock.patch.object(ip, "refresh_refusal", lambda url, reader=None: ""), mock.patch.dict(ip._delay, {"slow.example.gov": 10}, clear=True), \
                mock.patch.dict(ip._sent, {}, clear=True), mock.patch.object(ip.time, "sleep", slept.append), mock.patch.dict(os.environ, {"ERW_FRESH": "1"}):
            for u in ("https://slow.example.gov/a", "https://quick.example.gov/a", "https://slow.example.gov/b"):
                ip.refresh_gate(u)
        self.assertEqual(len(slept), 1)
        self.assertGreater(slept[0], 9)

    def test_a_host_that_answers_nobody_without_a_key_has_no_robots_file_to_read(self):
        """api.eia.gov answers 403 API_KEY_MISSING to its robots address too (docs/licenses.md); a pause still stops it."""
        shut = self.reader(refused="robots.txt cannot be read (HTTP 403)")
        self.assertEqual(ip.refresh_refusal("https://api.eia.gov/v2/steo/data/", shut), "")
        self.assertIn("cannot be read", ip.refresh_refusal("https://api.eia.gov.example.org/v2/", shut))
        self.assertEqual(ip.refresh_refusal("https://api.eia.gov/v2/steo/data/", self.reader(never="paused")), "paused")


HEAD = "# Energy Research Warehouse (ERW): a test\nentity,variable,ts_utc,value,unit,source,retrieved_at\n"


def body(rows, retrieved="2026-10-21T00:00:00Z", unit="MW", source="x:y"):
    return HEAD + "".join(f"e,v,{t}T00:00:00Z,{v},{unit},{source},{retrieved}\n" for t, v in rows)


class TheCertificates(unittest.TestCase):
    """GFZ, Destatis and Statistics Denmark answer, and the reader of robots files could not check their certificates."""

    def test_the_reader_knows_every_authority_the_connectors_know_and_checks_as_strictly(self):
        import ssl
        import certifi
        import importlib.util
        spec = importlib.util.spec_from_file_location("pages_30103", os.path.join(ROOT, "warehouse", "thesis", "pages.py"))
        pages = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(pages)
        ctx = pages.certificates()
        self.assertEqual((ctx.verify_mode, ctx.check_hostname), (ssl.CERT_REQUIRED, True))
        known = {c["serialNumber"] for c in ctx.get_ca_certs()}
        theirs = {c["serialNumber"] for c in ssl.create_default_context(cafile=certifi.where()).get_ca_certs()}
        self.assertEqual(theirs - known, set())
        sent = {}

        class Opener:
            addheaders = []

            def open(self, req, timeout):
                raise pages.urllib.error.URLError("no request in a test")

        def build(*handlers):
            sent["contexts"] = [h._context for h in handlers if isinstance(h, pages.urllib.request.HTTPSHandler)]
            return Opener()
        with mock.patch.object(pages.urllib.request, "build_opener", build), self.assertRaises(pages.urllib.error.URLError):
            pages.transport("https://www.example.org/robots.txt")
        self.assertEqual(sent["contexts"], [ctx])


class TheHeldTableIsSafe(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.held_rows = [(f"2026-{m:02d}-01", m) for m in range(1, 8)]
        self.held = self.m(body(self.held_rows))

    def m(self, text):
        p = os.path.join(self.tmp.name, "x.csv")
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        return rd.measure(p)

    def weigh(self, text, basis="period", registry=("x:y",)):
        return rd.weigh(self.held, self.m(text), basis, set(registry))

    def test_what_is_taken(self):
        self.assertEqual(self.weigh(body(self.held_rows + [("2026-08-01", 8)]))[0], "ok")
        self.assertEqual(self.weigh(body([(t, v + 1) for t, v in self.held_rows]))[0], "ok", "a revision is news too")
        self.assertEqual(self.weigh(body(list(reversed(self.held_rows)), retrieved="2026-12-25T00:00:00Z"))[0], "nothing newer")

    def test_what_is_refused(self):
        more = self.held_rows + [("2026-08-01", 8)]
        for text, why in ((HEAD, "no rows"), (body(self.held_rows[3:] + [("2026-08-01", 8)]), "thinner"), (body(self.held_rows[1:] + [("2026-08-01", 8)]), "history starts"),
                          (body([("2025-12-01", 0)] + self.held_rows[:-1]), "it ends on"), (body(more, unit="GW"), "a unit"),
                          (body(more, source="x:z"), "a source"), (body(more).replace("value,unit", "worth,unit"), "columns")):
            outcome, said = self.weigh(text)
            self.assertEqual(outcome, "refused", said)
            self.assertIn(why, said)

    def test_a_series_its_publisher_renamed_is_refused(self):
        """Red Electrica's series 10344 was "Diesel engines" and is "Internal combustion engine": the merge kept both."""
        two = lambda rows: HEAD + "".join(f"e,{v},{t}-01T00:00:00Z,1,MW,x:y,\n" for v, t in rows)
        old = [(v, f"2026-{m:02d}") for v in ("diesel", "wind") for m in range(1, 10)]
        self.held = self.m(two(old))
        renamed = old + [("wind", "2026-10")] + [("combustion", f"2026-{m:02d}") for m in range(1, 11)]
        self.assertEqual(self.weigh(two(renamed)), ("refused", "combustion came where diesel stopped: a series renamed?"))
        added = old + [("wind", "2026-10"), ("diesel", "2026-10")] + [("combustion", f"2026-{m:02d}") for m in range(1, 11)]
        self.assertEqual(self.weigh(two(added))[0], "ok", "a new series beside the others is news")
        self.assertIn("is gone: diesel", self.weigh(two([r for r in added if r[0] != "diesel"]))[1])
        ended = [r for r in old if r != ("diesel", "2026-09")]
        self.held = self.m(two(ended))
        self.assertEqual(self.weigh(two([(v, t) for v, t in renamed if (v, t) != ("diesel", "2026-09")]))[0], "ok", "a series that had stopped before is no rename")

    def test_a_rolling_table_s_start_moves_with_its_end_and_no_further(self):
        """rrc_production writes the newest 24 months: a month on, its first month is gone too."""
        months = lambda a, b: HEAD + "".join(f"e,v,{y}-{m:02d}-01T00:00:00Z,1,MW,x:y,\n" for y in (2024, 2025, 2026) for m in range(1, 13) if a <= f"{y}-{m:02d}" <= b)
        self.held = self.m(months("2024-08", "2026-07"))
        roll = lambda text: rd.weigh(self.held, self.m(text), "period", {"x:y"}, rolling=True)
        self.assertIn("its history starts on 2024-10-01", self.weigh(months("2024-10", "2026-09"))[1], "any other table is refused")
        self.assertEqual(roll(months("2024-10", "2026-09"))[0], "ok")
        self.assertIn("its history starts on 2024-12-01", roll(months("2024-12", "2026-08") + "".join(f"f,v,2026-0{m}-01T00:00:00Z,1,MW,x:y,\n" for m in range(1, 5)))[1], "four months lost, one gained")
        self.assertIn("it ends on 2026-06-01", roll(months("2024-07", "2026-06"))[1])

    def test_entities_that_are_gone_are_named(self):
        two = lambda es: HEAD + "".join(f"e{i},v,2026-{m:02d}-01T00:00:00Z,1,MW,x:y,\n" for i in es for m in range(1, 13))
        self.held = self.m(two(range(100)))
        self.assertIn("1 entities gone: e7", self.weigh(two([i for i in range(100) if i != 7]))[1])

    def test_an_added_x_column_is_let_in_and_no_other(self):
        more = body(self.held_rows + [("2026-08-01", 8)])
        self.assertEqual(self.weigh(more.replace("retrieved_at\n", "retrieved_at,x_ba\n").replace("Z\n", "Z,PJM\n"))[0], "ok")
        self.assertEqual(self.weigh(more.replace("retrieved_at\n", "retrieved_at,ba\n").replace("Z\n", "Z,PJM\n"))[0], "refused")
        self.held = self.m(more.replace("retrieved_at\n", "retrieved_at,x_ba\n").replace("Z\n", "Z,PJM\n"))
        self.assertEqual(self.weigh(more)[0], "refused", "a column of the held table that is gone is not let in")

    def test_the_rows_a_publisher_no_longer_gives_are_kept_as_they_were_read(self):
        held, new = (os.path.join(self.tmp.name, n) for n in ("held.csv", "new.csv"))
        def put(path, text):
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(text)
        def got():
            with open(new, encoding="utf-8") as f:
                return [x.split(",")[2][:10] + "=" + x.split(",")[3] for x in f if x.startswith("e,")]
        put(held, body([("2024-01-01", 1), ("2025-01-01", 2), ("2025-06-01", 3)]))
        edition = body([("2025-01-01", 20), ("2026-01-01", 30)], retrieved="2026-12-25T00:00:00Z")
        put(new, edition)
        self.assertEqual(rd.keep_rows(held, new, "2"), 2)
        self.assertEqual(got(), ["2024-01-01=1", "2025-01-01=20", "2025-06-01=3", "2026-01-01=30"], "the newest edition wins where both speak")
        with open(new, encoding="utf-8") as f:
            text = f.read()
        self.assertIn("# Kept: 2 rows the publisher's newest edition does not give", text)
        self.assertIn("e,v,2024-01-01T00:00:00Z,1,MW,x:y,2026-10-21T00:00:00Z", text, "a kept row says when it was read")
        put(new, edition)
        self.assertEqual(rd.keep_rows(held, new, "2 before"), 1)
        self.assertEqual(got(), ["2024-01-01=1", "2025-01-01=20", "2026-01-01=30"], "within the edition's own periods only what it says")
        put(new, edition)
        with self.assertRaisesRegex(ValueError, "fewer than the 3"):
            rd.keep_rows(held, new, "3")

    def test_a_list_may_shrink_a_little(self):
        rows = [(f"2026-01-{d:02d}", d) for d in range(1, 21)]
        self.held = self.m(body(rows))
        self.assertEqual(self.weigh(body(rows[1:]), basis="ask")[0], "ok")
        self.assertEqual(self.weigh(body(rows[3:]), basis="ask")[0], "refused")
        self.held = self.m(body(rows[:6]))
        self.assertEqual(self.weigh(body(rows[1:6]), basis="ask")[0], "ok", "one application of six withdrawn is no fault")


class TheStep(unittest.TestCase):
    """One run of the step on a folder of its own, with the connector, the validator, the stores and the lock stood in for."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = self.tmp.name
        for d in (("warehouse", "output"), ("warehouse", "metadata")):
            os.makedirs(os.path.join(self.root, *d))
        self.old = body([("2026-06-01", 6), ("2026-07-01", 7)])
        self.held = os.path.join(self.root, "warehouse", "output", "t.csv")
        with open(self.held, "w", encoding="utf-8", newline="") as f:
            f.write(self.old)
        self.new, self.rc, self.valid, self.asked = body([("2026-06-01", 6), ("2026-07-01", 7), ("2026-08-01", 8)]), 0, 0, []
        self.conf = {"eia_steo": dict(run="eia_steo", connector="eia_steo", args="", minutes=5.0, host="h", tables=["t"], note="")}
        # chain 1011 (session 49200, 30 December 2026): the drive is stood in for as well. The step starts no pull under DISK_FLOOR_GB free,
        # and it read the real drive of the machine the test ran on: with lab-desktop's drive C under 6 GB (27 to 30 December) seven of
        # these tests failed with no change of code, on main's own tree, and the data machine's push guard refused its nightly commit over
        # them. The floor itself is held by test_a_full_drive_stops_the_pulls_and_says_what_is_left, which sets the drive it needs.
        for target, name, value in ((rd, "refused_here", lambda c: ""), (rd, "free_gb", lambda path: rd.DISK_FLOOR_GB + 100.0)):
            p = mock.patch.object(target, name, value)
            p.start()
            self.addCleanup(p.stop)
        self.lock = mock.MagicMock()
        p = mock.patch.dict(sys.modules, {"lock": self.lock})
        p.start()
        self.addCleanup(p.stop)
        self.r = rd.Refresh(self.root, log=lambda m: None, run=self.run_)

    def run_(self, cmd, **k):
        self.asked.append((cmd, k.get("env", {}).get("ERW_FRESH")))
        if "erw_validate.py" in cmd[1]:
            return types.SimpleNamespace(returncode=self.valid, stdout="BLOCKED: a bad row", stderr="")
        if "pull_budget.py" in cmd[1]:
            out = cmd[cmd.index("--out-dir") + 1]
            if self.rc == 0 and self.new is not None:
                tmp = os.path.join(out, "t.tmp")
                with open(tmp, "w", encoding="utf-8", newline="") as f:
                    f.write(self.new)
                rd.put(tmp, os.path.join(out, "t.csv"))   # as the ERW's writers do: a new file under the name
                os.makedirs(os.path.join(out, "raw", "eia_steo", "run"), exist_ok=True)
                with open(os.path.join(out, "raw", "eia_steo", "run", "manifest.csv"), "w", encoding="utf-8") as f:
                    f.write("x")
            else:
                k["stdout"].write("eia_steo FAILED: HTTP 503\n")
        return types.SimpleNamespace(returncode=self.rc, stdout="", stderr="")

    def step(self):
        verdicts, left = rd.pull_all(self.r, ["eia_steo"], self.conf, {"t": "period"}, {"x:y"}, 5)
        taken = self.r.take(verdicts[0], {"t": "period"}, {"x:y"})
        self.r.record(verdicts)
        with open(self.held, encoding="utf-8") as f:
            return verdicts[0]["tables"]["t"], taken, f.read(), fr.rows_of(self.r.status_path)[0]

    def test_a_newer_table_is_taken_with_its_raw_files_and_its_ask_recorded(self):
        v, taken, now, rec = self.step()
        self.assertEqual((v["outcome"], taken, now), ("ok", ["t"], self.new))
        self.assertTrue(os.path.exists(os.path.join(self.root, "warehouse", "raw", "eia_steo", "run", "manifest.csv")))
        self.assertEqual((rec["newest_before"], rec["newest_after"], rec["outcome"]), ("2026-07-01", "2026-08-01", "ok"))
        self.assertTrue(rec["answered_at"])
        self.assertEqual(self.asked[0][1], "1", "the connector runs with ERW_FRESH=1")

    def test_pulling_alone_leaves_the_held_table_as_it_was(self):
        rd.pull_all(self.r, ["eia_steo"], self.conf, {"t": "period"}, {"x:y"}, 5)
        with open(self.held, encoding="utf-8") as f:
            self.assertEqual(f.read(), self.old)

    def test_a_failed_refused_or_blocked_pull_leaves_it_too_and_keeps_the_last_answer(self):
        self.r.record([dict(connector="eia_steo", asked_at="2026-12-20T00:00:00Z", seconds=1, tables={"t": dict(outcome="nothing newer", detail="")})])
        cases = ((1, self.new, 0, "failed", "HTTP 503"), (0, body([("2026-07-01", 7)]), 0, "refused", "thinner"), (0, self.new, 1, "refused", "validator"))
        for rc, new, valid, outcome, why in cases:
            self.rc, self.new, self.valid = rc, new, valid
            v, taken, now, rec = self.step()
            self.assertEqual((v["outcome"], taken, now), (outcome, [], self.old))
            self.assertIn(why, rec["detail"])
            self.assertEqual(rec["answered_at"], "2026-12-20T00:00:00Z")

    def test_a_table_another_run_wrote_meanwhile_is_weighed_again(self):
        verdicts, _ = rd.pull_all(self.r, ["eia_steo"], self.conf, {"t": "period"}, {"x:y"}, 5)
        newer = body([("2026-06-01", 6), ("2026-07-01", 7), ("2026-08-01", 8), ("2026-09-01", 9)])
        with open(self.held, "w", encoding="utf-8", newline="") as f:
            f.write(newer)
        self.assertEqual(self.r.take(verdicts[0], {"t": "period"}, {"x:y"}), [])
        with open(self.held, encoding="utf-8") as f:
            self.assertEqual(f.read(), newer)

    def test_the_stores_stop_at_the_first_that_fails_and_come_first_the_next_time(self):
        """soft_step runs a failed step once more: by then nothing is due, and the tables taken must still reach the stores."""
        self.rc = 1
        self.assertFalse(self.r.stores(["t"]))
        self.assertEqual(len(self.asked), 1)
        self.assertIn("build_coverage.py", self.asked[0][0][1])
        self.assertEqual(self.r.waiting(), {"t"})
        self.rc, self.asked = 0, []
        self.assertTrue(self.r.stores([]))
        self.assertEqual([os.path.basename(c[1]) for c, _ in self.asked], ["build_coverage.py", "archive.py", "load.py"])
        self.assertIn("t", " ".join(self.asked[1][0]))
        self.assertEqual(self.r.waiting(), set())
        self.asked = []
        self.assertTrue(self.r.stores([]))
        self.assertEqual(self.asked, [])

    def test_tables_that_are_not_in_the_live_set_need_no_load(self):
        """On 26 December 2026 Belgium's table was taken alone: load.py found none of the live set in it and left 1, which would
        have failed the step on every night that brought no live table."""
        for word, passes in ((rd.NOT_LIVE, True), (rd.NOT_LIVE + "\nFAILED: the database did not answer", False), ("FAILED: coverage.csv is older", False)):
            def run(cmd, word=word, **k):
                load = "load.py" in cmd[1]
                k["stdout"].write(f"--only ['^(t)$']: {word}\n" if load else "done\n")
                return types.SimpleNamespace(returncode=int(load))
            self.r.run = run
            self.assertEqual(self.r.stores(["t"]), passes, word)
            self.assertEqual(self.r.waiting(), set() if passes else {"t"}, word)
            self.r.waiting(set())
        with open(os.path.join(ROOT, "warehouse", "supabase", "load.py"), encoding="utf-8") as f:
            self.assertIn(rd.NOT_LIVE, f.read(), "the loader's own words: change both")

    def test_no_table_is_taken_without_the_data_lock(self):
        verdicts, _ = rd.pull_all(self.r, ["eia_steo"], self.conf, {"t": "period"}, {"x:y"}, 5)
        self.lock.require.side_effect = RuntimeError("the data lock is held by another run")
        with self.assertRaises(RuntimeError):
            self.r.take(verdicts[0], {"t": "period"}, {"x:y"})
        with open(self.held, encoding="utf-8") as f:
            self.assertEqual(f.read(), self.old)

    def test_a_run_that_wrote_into_the_held_table_is_found_and_stops_the_step(self):
        was = self.run_
        def writes_in_place(cmd, **k):
            if "pull_budget.py" in cmd[1]:
                with open(self.held, "a", encoding="utf-8") as f:
                    f.write("e,v,2026-08-01T00:00:00Z,8,MW,x:y,\n")
            return was(cmd, **k)
        self.r.run = writes_in_place
        verdicts, left = rd.pull_all(self.r, ["eia_steo", "never_started"], dict(self.conf, never_started=dict(self.conf["eia_steo"], tables=[])), {"t": "period"}, {"x:y"}, 5, workers=1)
        self.assertEqual((self.r.hurt, left), (["t"], ["never_started"]))
        self.assertIn("WROTE INTO THE HELD TABLE", verdicts[0]["tables"]["t"]["detail"])
        self.assertEqual(self.r.take(verdicts[0], {"t": "period"}, {"x:y"}), [])

    def test_a_table_replaced_by_another_run_is_not_taken_for_that(self):
        a = rd.stamp(self.held)
        with open(self.held + ".tmp", "w", encoding="utf-8") as f:
            f.write("another run's")
        rd.put(self.held + ".tmp", self.held)
        self.assertFalse(rd.written_in_place(a, rd.stamp(self.held)))
        self.assertFalse(rd.written_in_place(a, a))
        self.assertFalse(rd.written_in_place(None, a))

    def test_a_file_held_open_for_a_moment_is_waited_for(self):
        real, tries = os.replace, []
        def busy_twice(src, dst):
            tries.append(src)
            if len(tries) < 3:
                raise PermissionError(5, "Access is denied")
            return real(src, dst)
        with open(self.held + ".tmp", "w", encoding="utf-8") as f:
            f.write("new")
        with mock.patch.object(rd.os, "replace", busy_twice), mock.patch.object(rd.time, "sleep") as slept:
            rd.put(self.held + ".tmp", self.held)
        self.assertEqual((len(tries), slept.call_count), (3, 2))
        with mock.patch.object(rd.os, "replace", side_effect=PermissionError), mock.patch.object(rd.time, "sleep"), self.assertRaises(PermissionError):
            rd.put("a", "b")

    def test_a_feed_of_two_hosts_waits_for_both(self):
        import threading
        going, seen, lock = set(), [], threading.Lock()
        base = self.conf["eia_steo"]
        conf = {"a": dict(base, host="one"), "b": dict(base, host="two"), "ab": dict(base, host="one; two")}
        def pull(name, *_):
            with lock:
                going.add(name)
                seen.append(set(going))
            rd.time.sleep(0.05)
            with lock:
                going.discard(name)
            return {"connector": name, "tables": {}}
        with mock.patch.object(self.r, "pull", pull):
            verdicts, left = rd.pull_all(self.r, ["a", "ab", "b"], conf, {}, set(), 5, workers=3)
        self.assertEqual((len(verdicts), left), (3, []))
        self.assertFalse([s for s in seen if "ab" in s and len(s) > 1])

    def test_one_connector_s_fault_is_its_own(self):
        conf = dict(self.conf, other=dict(self.conf["eia_steo"], connector="eia_steo", host="k", tables=["u"]))
        was = self.r.pull
        with mock.patch.object(self.r, "pull", lambda n, *a: (_ for _ in ()).throw(OSError("the drive went away")) if n == "other" else was(n, *a)):
            verdicts, left = rd.pull_all(self.r, ["other", "eia_steo"], conf, {"t": "period"}, {"x:y"}, 5, workers=1)
        self.assertEqual({v["connector"]: [x["outcome"] for x in v["tables"].values()] for v in verdicts}, {"other": ["failed"], "eia_steo": ["ok"]})
        self.assertIn("the drive went away", verdicts[0]["tables"]["u"]["detail"])

    def test_a_full_drive_stops_the_pulls_and_says_what_is_left(self):
        with mock.patch.object(rd, "free_gb", return_value=rd.DISK_FLOOR_GB - 1):
            verdicts, left = rd.pull_all(self.r, ["eia_steo"], self.conf, {"t": "period"}, {"x:y"}, 5)
        self.assertEqual((verdicts, left, self.r.short, self.asked), ([], ["eia_steo"], True, []))


class WhatIsDue(unittest.TestCase):
    def test_worst_first_and_nobody_twice_in_a_night(self):
        conf = {n: dict(run=n, connector=n, args="", minutes=5.0, host=n, tables=[n], note="") for n in ("a", "b", "c", "d")}
        rhythms = [line("a"), line("b", rhythm="weekly", lag_days="5"), line("c"), line("d", state="barred")]
        cov = [dict(table="a", ts_max="2026-07-01", last_run="2026-10-21"), dict(table="b", ts_max="2026-10-16", last_run="2026-10-21"),
               dict(table="c", ts_max="2026-09-01", last_run="2026-12-25"), dict(table="d", ts_max="2026-01-01", last_run="2026-02-01")]
        self.assertEqual([n for _, n in rd.plan(conf, rhythms, cov, [], D(2026, 12, 25))], ["b", "a"])
        tried = [dict(table="b", asked_at="2026-12-25T01:00:00Z", answered_at="", outcome="failed")]
        self.assertEqual([n for _, n in rd.plan(conf, rhythms, cov, tried, D(2026, 12, 25))], ["a"])

    def test_the_years_of_a_run(self):
        self.assertEqual(rd.spell("--years {years:2025:84}", D(2026, 12, 25)), ["--years", "2025", "2026"])
        self.assertEqual(rd.spell("--years {years:2025:84}", D(2027, 2, 1)), ["--years", "2025", "2026"], "EIA has no file of 2027 before late March")
        self.assertEqual(rd.spell("--year {year}", D(2027, 4, 1)), ["--year", "2027"])

        self.assertEqual(rd.spell("--years {year:448} {year:83} --from {day:120}", D(2026, 12, 25)), ["--years", "2025", "2026", "--from", "2026-08-27"])
        self.assertEqual(rd.spell("--from {month:1100}", D(2026, 12, 25)), ["--from", "2023-12"])

    def test_a_year_s_table_whose_year_is_whole_is_not_asked_for(self):
        conf = {"y": dict(run="y", connector="y", args="", minutes=5.0, host="y", tables=["y_2026"], note="")}
        due = lambda last: rd.plan(conf, [line("y_2026", rhythm="daily", lag_days="2")], [dict(table="y_2026", ts_max=last, last_run="2026-12-28")], [], D(2027, 1, 9))
        self.assertEqual(len(due("2026-12-27")), 1)
        self.assertEqual(due("2026-12-31"), [])

    def test_ercot_s_barred_paths_are_never_run(self):
        self.assertIn("ruling 2", rd.refused_here("ercot_as_prices"))
        self.assertEqual(rd.refused_here("ercot_cdr"), "", "its docstring says it does not ask them")
        self.assertEqual(rd.refused_here("no_such_connector_at_all"), "no such script")

    def test_a_script_with_request_code_of_its_own_is_not_run(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "x.py")
            with mock.patch.object(rd, "script_of", return_value=p):
                for text, said in (('import requests\n"--out-dir"\n', "shared request code"), ('import requests\nimport iso_prices as ip\n"--out-dir"\n', ""),
                                   ('import csv\n"--out-dir"\n', ""), ("import iso_prices as ip\n", "no --out-dir")):
                    with open(p, "w", encoding="utf-8") as f:
                        f.write(text)
                    self.assertIn(said, rd.refused_here("x")) if said else self.assertEqual(rd.refused_here("x"), "")

    def test_a_script_whose_neighbour_takes_out_dir_can_be_staged(self):
        self.assertEqual((rd.refused_here("caiso_dam_cleared"), rd.refused_here("caiso_area_load")), ("", ""))
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "x.py")
            with open(os.path.join(d, "shared.py"), "w", encoding="utf-8") as f:
                f.write('A = "--out-dir"\n')
            self.assertTrue(rd.takes_out_dir(p, "import shared\n"))
            self.assertFalse(rd.takes_out_dir(p, "import iso_prices as ip\n"), "every connector imports that one: it says nothing of this one")


class TheTableItExtends(unittest.TestCase):
    def test_a_trial_extends_the_table_in_its_own_folder(self):
        """eia_epa_tables --extend-monthly read the checkout's own table, whatever folder the trial named."""
        import eia_epa_tables as E
        for seeded in (True, False):
            with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out, \
                 mock.patch.multiple(ip, OUT_DIR=out, LOG_DIR=out, RAW_DIR=out, METADATA_DIR=out, STATUS_DIR=out), \
                 mock.patch.object(ip.RAW, "open"), mock.patch.object(E, "run_extension", return_value="x") as ran, redirect_stdout(io.StringIO()):
                if seeded:
                    open(os.path.join(d, E.CF + ".csv"), "w").close()
                E.main(["--extend-monthly", "--out-dir", d])
            self.assertEqual(os.path.dirname(ran.call_args[0][1]), d if seeded else out)


class OneFieldTwoHeadings(unittest.TestCase):
    """EIA's workbook of 2025 heads a plant's authority "Balancing Authority Code", the one of 2026 BA_CODE: one column."""

    def test_the_authority_of_both_years_stands_in_one_column(self):
        import eia923_receipts as R
        import pandas as pd
        row = {"YEAR": "2026", "MONTH": "10", "Plant Id": "7", "FUEL_GROUP": "Coal", "SUPPLIER": "A MINE", "QUANTITY": "5", "FUEL_COST": "200"}
        got = {}
        for heading in ("Balancing Authority Code", "BA_CODE"):
            r = {**row, heading: "MISO"}
            got[heading] = R.sheet_rows(pd.DataFrame([["a title"] + [None] * (len(r) - 1), list(r), list(r.values())]), 2026, "u", "t", {})
            self.assertEqual(list(got[heading]["x_balancing_authority_code"]), ["MISO"])
            self.assertNotIn("x_ba_code", got[heading])
        self.assertEqual(*(list(g["event_id"]) for g in got.values()))


class InputsFirst(unittest.TestCase):
    def test_a_derived_table_is_built_after_the_one_it_reads(self):
        conf = {n: {"tables": [t]} for n, t in (("a", "ta"), ("b", "tb"), ("c", "tc"))}
        notes = {"ta": "derived from tb; tz", "tb": "derived from tc", "tc": "derived from tq"}
        self.assertEqual(rd.inputs_first(["a", "b", "c"], conf, notes), ["c", "b", "a"])
        self.assertEqual(rd.inputs_first(["b", "a"], conf, notes), ["b", "a"])
        self.assertEqual(rd.inputs_first(["a", "b"], conf, {"ta": "tb", "tb": "ta"}), ["a", "b"], "a circle ends")

    def test_ercot_s_nodes_are_placed_before_what_stands_on_them(self):
        conf, notes = rd.config(), {r["table"]: r["note"] for r in fr.rows_of(fr.RHYTHMS)}
        names = [n for n in ("ercot_node_planned_generation", "ercot_node_transmission", "ercot_node_wires_utilities", "ercot_node_places") if n in conf]
        self.assertEqual(rd.inputs_first(names, conf, notes)[0], "ercot_node_places")

    def test_each_derived_table_is_put_in_place_before_the_next_is_built(self):
        did = []

        class Fake:
            short = hurt = False
            root = meta = ""
            status_path = "x"

            def __init__(self, *a, **k):
                pass

            def waiting(self):
                return []

            def take(self, v, basis, registry):
                did.append("take " + v["connector"])
                return []

            def record(self, verdicts):
                pass

            def stores(self, taken, load=True):
                return True

        def pull_all(r, names, *a, **k):
            did.extend("pull " + n for n in names)
            return [{"connector": n, "tables": {}} for n in names], []
        names = ["ercot_node_planned_generation", "ercot_node_places", "eia_coal_prices"]
        with mock.patch.object(rd, "Refresh", Fake), mock.patch.object(rd, "pull_all", pull_all), mock.patch.object(rd, "plan", return_value=[(1, n) for n in names]), \
             redirect_stdout(io.StringIO()):
            self.assertEqual(rd.main([]), 0)
        self.assertEqual(did, ["pull eia_coal_prices", "take eia_coal_prices", "pull ercot_node_places", "take ercot_node_places",
                               "pull ercot_node_planned_generation", "take ercot_node_planned_generation"])


class TheYearOfSubRegions(unittest.TestCase):
    """eia930_subba.py --year 2026 --since <day>: the newest months alone, for a whole year asked again passes its ceiling."""

    def run_year(self, *args):
        import eia930_subba as S
        asked = []

        def page(connector, url):
            asked.append(url)
            first = ip.re.search(r"start=(\d{4}-\d\d)", url).group(1)
            data = [{"period": f"{first}-02T{h:02d}", "subba": "PGAE", "subba-name": "Pacific Gas and Electric", "parent": "CISO",
                     "parent-name": "California Independent System Operator", "value": "10000", "value-units": "megawatthours"} for h in range(3)]
            return json.dumps({"response": {"total": "3", "data": data}}).encode(), {}
        with tempfile.TemporaryDirectory() as d, mock.patch.object(ip, "load_key", return_value="k"), mock.patch.object(ip, "raw_cached", side_effect=page), \
             mock.patch.object(ip, "write_snapshot") as wrote, mock.patch.multiple(ip, OUT_DIR=d, LOG_DIR=d, RAW_DIR=d, METADATA_DIR=d, STATUS_DIR=d), \
             mock.patch.object(ip.RAW, "open"), redirect_stdout(io.StringIO()):
            rc = S.main(["--year", "2026", *args, "--out-dir", d])
        return rc, asked, wrote

    def test_only_the_months_from_that_day_on_are_asked(self):
        rc, asked, wrote = self.run_year("--since", "2026-11-15")
        self.assertEqual(rc, 0)
        self.assertEqual([ip.re.search(r"start=(\d{4}-\d\d-\d\d)", u).group(1) for u in asked], ["2026-11-01", "2026-12-01"])
        self.assertIn("(2 monthly windows)", " ".join(wrote.call_args[0][2]))

    def test_without_it_the_whole_year_is(self):
        rc, asked, wrote = self.run_year()
        self.assertEqual((rc, len(asked)), (0, 12))

    def test_a_day_after_the_year_asks_nothing(self):
        with mock.patch.object(sys, "stderr", io.StringIO()):
            rc, asked, wrote = self.run_year("--since", "2027-02-10")
        self.assertEqual((rc, asked), (1, []))
        wrote.assert_not_called()



class ATitleNamesNoEnd(unittest.TestCase):
    """A table that is asked for again outgrows an end written in its method note's title ("1990 to 2024"): the title says
    when the series begins."""

    def test_no_title_of_a_refreshed_table_says_when_it_ends(self):
        month = "(?:January|February|March|April|May|June|July|August|September|October|November|December)"
        end = re.compile(rf"(?:18|19|20)\d\d to (?:\d{{1,2}} )?(?:{month} (?:or {month} )?)?20\d\d|as of \d{{1,2}} {month}")
        late, read = [], 0
        for name, conf in rd.config().items():
            for stem in [*conf["tables"], conf["connector"]]:
                path = os.path.join(ROOT, "docs", "methods", stem + ".md")
                if os.path.exists(path):
                    read += 1
                    with open(path, encoding="utf-8") as f:
                        title = f.readline().strip()
                    # Italy's says where its hours end and its quarter hours begin
                    if end.search(title) and "a quarter hour from 2026" not in title:
                        late.append(f"{stem}: {title}")
        self.assertGreater(read, 200)
        self.assertEqual(late, [])


if __name__ == "__main__":
    unittest.main()
