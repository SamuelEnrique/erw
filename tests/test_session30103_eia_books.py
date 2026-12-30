"""Session 30103 (chain 970): three feeds read from EIA's workbooks follow EIA without a person.

Energy Research Warehouse (ERW). Pages and workbooks are built here in EIA's form (figures made up for the test, not EIA's),
and each connector runs whole over a stand-in for www.eia.gov, in a temporary folder:

  eia_lng_liquefaction     the quarter's file is the newest EIA's page links, whichever way its name is written; a name that
                           tells no quarter stops the run; a sheet reads the same with an empty column in it and without
  eia_coal_distribution    the quarterly report's quarters after the last final year, marked preliminary; a quarter no report
                           gives any more stays as held, one still given is replaced whole; the year is read in the workbook
  eia_uranium_production   Table 2 read as the list of facilities, with no request for the Tables 3 and 4 that are gone; the
                           quarters, counts and statuses EIA no longer gives stay as held; the older form is still read

No network, no key, nothing of warehouse/output.

    python -m unittest tests.test_session30103_eia_books -v
"""

import contextlib
import csv
import datetime as dt
import io
import os
import sys
import tempfile
import unittest
from unittest import mock

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import eia_coal_distribution as C  # noqa: E402
import eia_lng_liquefaction as L  # noqa: E402
import eia_uranium_production as U  # noqa: E402
import iso_prices as ip  # noqa: E402

DIRS = ("OUT_DIR", "LOG_DIR", "RAW_DIR", "METADATA_DIR", "STATUS_DIR")
READ, POSTED = "2026-12-25T12:00:00Z", "2026-11-09T15:44:51Z"
THEN = dict(retrieved_at="2026-10-23T12:52:16Z", vintage="2026-08-13T18:57:16Z")


def book(rows):
    b = io.BytesIO()
    pd.DataFrame(rows).to_excel(b, header=False, index=False)
    return b.getvalue()


def run(connector, files, folder, *args):
    """The whole connector over a stand-in for EIA's site: (its exit code, the addresses it asked, its complaint)."""
    asked = []

    def fetch(name, url, log, **k):
        asked.append(url)
        if url not in files:
            raise ip.SourceGap(f"HTTP 404 for {url}")
        return files[url], {"url": url, "retrieved_at": READ, "last_modified": "Mon, 09 Nov 2026 15:44:51 GMT"}

    was, err = {k: getattr(ip, k) for k in DIRS}, io.StringIO()
    try:
        ip.RAW_DIR = os.path.join(folder, "raw")
        with mock.patch.object(ip, "fetch_raw", fetch), mock.patch.object(ip, "RAW", ip.RawStore()), \
                contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err):
            code = connector.main(["--out-dir", os.path.join(folder, "out"), *args])
    finally:
        for k, v in was.items():
            setattr(ip, k, v)
    return code, asked, err.getvalue()


def hold(folder, name, cols, rows):
    """A table as an earlier run left it, set beside the run as the refresh does."""
    os.makedirs(os.path.join(folder, "out"), exist_ok=True)
    with open(os.path.join(folder, "out", name + ".csv"), "w", encoding="utf-8", newline="") as f:
        f.write("# an earlier run's header\n")
        w = csv.DictWriter(f, cols, restval="", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def table(folder, name):
    """(the header lines, the columns, the rows) of what the run wrote."""
    with open(os.path.join(folder, "out", name + ".csv"), encoding="utf-8") as f:
        lines = f.read().splitlines()
    rows = csv.DictReader(x for x in lines if not x.startswith("#"))
    return "\n".join(x for x in lines if x.startswith("#")), rows.fieldnames, list(rows)


class Folder(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.d = t.name


# ---- LNG ----------------------------------------------------------------------------------------------------------------

LNG = "https://www.eia.gov/naturalgas/importsexports/liquefactioncapacity/U.S.liquefactioncapacity_"


def lng_book(gap):
    """The two sheets in EIA's form. gap: what stands between the capacities and the status, [] in most editions, [None] for
    the empty column of the third-quarter 2026 one, [a value] for a column that holds something under no heading."""
    each, unit = [None] * bool(gap), ["Bcf/d", "Mtpa"]
    dated = [dt.datetime(2020, 1, 1), dt.datetime(2020, 3, 1)]
    rights = ["DOE-authorized export quantity FTA countries", None, "DOE FTA application docket number", "DOE-authorized export quantity non-FTA countries",
              None, "DOE non-FTA application docket number", "FERC-authorized export quantity", None, "FERC docket number", "Project type"]
    given = [0.7, 5.5, "10-1-LNG", 0.6, 5.0, "10-2-LNG", 0.5, 4.0, "CP10-1", "Brownfield"]
    running = [["Existing"], ["Project name", "Train", "Baseload nameplate capacity per Train", None, "Peak nameplate capacity per Train", None, *each, "Project status",
                              "In-service date", "Date of the start of commercial service", "Location (U.S. state)", *rights, "Operator"],
               [None, None, *unit, *unit, *each, None, None, None, None, *unit, None, *unit, None, *unit],
               ["Made Up LNG", "Train 1", 0.5, 4.0, 0.6, 5.0, *gap, "Commercial operation", *dated, "LA", *given, "An Operator"], ["Notes:"]]
    approved = [["Approved"], ["(listed)"], ["Project name", "Project operator", "Proposed design capacity per train", None, "Number of trains", "Proposed design capacity",
                                             None, "Project status", "Location (state)", *rights],
                [None, None, *unit, None, *unit, None, None, *unit, None, *unit, None, *unit], ["Later LNG", "An Operator", 0.5, 4.0, 2, 1.0, 8.0, "Proposed", "TX", *given]]
    b = io.BytesIO()
    with pd.ExcelWriter(b) as w:
        pd.DataFrame(running).to_excel(w, sheet_name="Existing & Under Construction", header=False, index=False)
        pd.DataFrame(approved).to_excel(w, sheet_name="Approved", header=False, index=False)
    return b.getvalue()


def lng_page(*names, hidden=()):
    link = '<li class="ico xls"><a href="/naturalgas/importsexports/liquefactioncapacity/U.S.liquefactioncapacity_{}">file</a></li>\n'
    return ("<ul>" + "".join(map(link.format, names)) + "<!--" + "".join(map(link.format, hidden)) + "--></ul>").encode()


class Lng(Folder):
    def run_lng(self, page, *args):
        """Every quarter's file is served, and holds its own address in place of a workbook."""
        files = {LNG + n: n.encode() for n in ("2026_Q3.xlsx", "2026_Q4.xlsx", "2027_1Q.xlsx", "2025_Q4.xlsx", "2024_3Q.xlsx")}

        def parse(content, base):
            return [dict({c: "" for c in L.ENTITY_COLS + L.EXTRA}, entity_id="eia_lng:made_up", status="operating", x_train=content.decode(), **base)]
        with mock.patch.object(L, "parse", parse):
            return run(L, {L.PAGE: page, **files}, self.d, *args)

    def test_the_newest_quarter_is_the_one_the_page_links(self):
        for newest, others in (("2026_Q4.xlsx", ("2026_Q3.xlsx", "2025_Q4.xlsx", "2024_3Q.xlsx")), ("2027_1Q.xlsx", ("2026_Q4.xlsx", "2026_Q3.xlsx"))):
            with self.subTest(newest):
                code, asked, _ = self.run_lng(lng_page(*others, newest))
                self.assertEqual((code, asked), (0, [L.PAGE, LNG + newest]))
                head, _, rows = table(self.d, L.TABLE)
                self.assertEqual((rows[0]["source_url"], rows[0]["x_train"]), (LNG + newest, newest))
                self.assertIn(f"projects, U.S.liquefactioncapacity_{newest} (session 2021)", head)
        self.assertEqual(self.run_lng(b"", "--file", "U.S.liquefactioncapacity_2024_3Q.xlsx")[1], [LNG + "2024_3Q.xlsx"])   # one named by hand asks for no page

    def test_a_quarter_the_page_does_not_show_is_not_taken(self):
        self.assertEqual(self.run_lng(lng_page("2026_Q3.xlsx", hidden=["2026_Q4.xlsx"]))[:2], (0, [L.PAGE, LNG + "2026_Q3.xlsx"]))

    def test_a_name_that_tells_no_quarter_stops_the_run(self):
        for page, why in ((lng_page("2026_Q3.xlsx", "Dec2026.xlsx"), "gives no year and quarter"), (b"<ul></ul>", "no U.S.liquefactioncapacity_")):
            with self.subTest(why):
                code, asked, err = self.run_lng(page)
                self.assertEqual((code, asked), (1, [L.PAGE]))
                self.assertIn(why, err)
                self.assertFalse(os.path.exists(os.path.join(self.d, "out", L.TABLE + ".csv")))


    def test_a_sheet_reads_the_same_with_an_empty_column_and_without(self):
        base = dict(source="s", source_url="u", retrieved_at="r", vintage="v")
        with_, without = L.parse(lng_book([None]), base), L.parse(lng_book([]), base)
        self.assertEqual(with_, without)
        self.assertEqual([(r["entity_id"], r["status"], r["status_date"], r["geo"], r["x_peak_mtpa"], r["x_doe_fta_docket"], r["x_ferc_mtpa"], r["operator"]) for r in without],
                         [("eia_lng:made_up_lng:train_1", "operating", "2020-01-01", "US-LA", 5.0, "10-1-LNG", 4.0, "An Operator"),
                          ("eia_lng:later_lng", "planned", "", "US-TX", 8.0, "10-1-LNG", 4.0, "An Operator")])
        with self.assertRaisesRegex(RuntimeError, "values under no heading"):
            L.parse(lng_book(["a remark"]), base)


# ---- coal ---------------------------------------------------------------------------------------------------------------

YEARLY, QUARTERLY = "https://www.eia.gov/coal/distribution/annual/", "https://www.eia.gov/coal/distribution/quarterly/"
WYOMING, UTAH = ("Wyoming", "Texas", "Electric Power Sector", "Railroad"), ("Utah", "Nevada", "Coke Plant", "Truck")
US = ("U.S. (All States)", "U.S. (All States)", "Electric Power Sector", "Railroad")
COAL_COLS = ip.SERIES_COLS + ["x_origin", "x_destination", "x_consumer_type", "x_mode"]   # as held before session 30103: no x_status


def coal(*rows):
    """(origin workbook, destination workbook): rows of (year, quarter, flow, short tons)."""
    return (book([C.O_HEAD] + [[y, q, *flow, v] for y, q, flow, v in rows]),
            book([C.D_HEAD] + [[y, q, flow[1], flow[0], *flow[2:], v] for y, q, flow, v in reversed(rows)]))


def flow_id(flow):
    return "eia_coal_flow:" + ":".join(C.slug(x) for x in flow)


def held_flow(flow, ts, value):
    return dict(THEN, entity=flow_id(flow), variable="shipments", ts_utc=ts, value=value, unit="short_ton", freq="P3M", source=C.SOURCE, x_origin=flow[0])


def quarter_link(q, kind):
    return f'<li><a href="pdf/q{q}_{kind}.pdf">PDF</a> <a\n\t\thref="xls/q{q}_{kind}.xlsx"><span>XLS</span></a></li>'


class Coal(Folder):
    def files(self, shown, hidden=(3,), page=None):
        """EIA's two pages and their workbooks: 2025 final, and {quarter: (origin workbook, destination workbook)} shown."""
        o, d = coal((2025, 4, WYOMING, 100), (2025, 4, US, 100))
        links = {q: quarter_link(q, "origin") + quarter_link(q, "destination") for q in (1, 2, 3, 4)}
        html = "<h2>2026/Quarters</h2><!--" + "".join(links[q] for q in hidden) + "-->" + "".join(links[q] for q in shown)
        out = {YEARLY: b'<a href="xls/o_25state.xlsx">XLSX</a><a href="xls/d_25state.xlsx">XLSX</a>', YEARLY + "xls/o_25state.xlsx": o,
               YEARLY + "xls/d_25state.xlsx": d, QUARTERLY: (page or html).encode()}
        for q, (qo, qd) in shown.items():
            out.update({f"{QUARTERLY}xls/q{q}_origin.xlsx": qo, f"{QUARTERLY}xls/q{q}_destination.xlsx": qd})
        return out

    def test_the_quarters_after_the_final_year_are_added_and_marked_preliminary(self):
        shown = {1: coal((2026, 1, WYOMING, 90), (2026, 1, US, 90)), 4: coal((2025, 4, WYOMING, 7), (2025, 4, US, 7))}   # q4 is still last year's
        code, asked, err = run(C, self.files(shown), self.d)
        self.assertEqual(code, 0, err)
        self.assertFalse([u for u in asked if "q3_" in u or "q4_destination" in u])   # one hidden in a comment, one already final
        head, _, rows = table(self.d, C.NAME)
        got = {(r["entity"], r["ts_utc"][:7]): (float(r["value"]), r["x_status"], r["source_url"].rsplit("/", 1)[-1]) for r in rows}
        self.assertEqual(got, {(flow_id(f), t): v for f in (WYOMING, US) for t, v in
                               (("2025-10", (100.0, "", "o_25state.xlsx")), ("2026-01", (90.0, "preliminary", "q1_origin.xlsx")))})
        self.assertIn("Q1 2026, preliminary (session 957)", head)
        self.assertNotIn("Kept as held", head)

    def test_a_quarter_no_longer_given_stays_and_one_given_is_replaced_whole(self):
        hold(self.d, C.NAME, COAL_COLS, [held_flow(WYOMING, "2024-10-01T00:00:00Z", "80.0"), held_flow(WYOMING, "2025-10-01T00:00:00Z", "70.0"),
                                         held_flow(UTAH, "2025-10-01T00:00:00Z", "5.0")])   # EIA's final 2025 has no such flow
        code, _, err = run(C, self.files({1: coal((2026, 1, WYOMING, 90), (2026, 1, US, 90))}), self.d)
        self.assertEqual(code, 0, err)
        head, _, rows = table(self.d, C.NAME)
        wyoming = {r["ts_utc"][:7]: (r["value"], r["retrieved_at"], r["vintage"], r["x_status"]) for r in rows if r["entity"] == flow_id(WYOMING)}
        self.assertEqual(wyoming, {"2024-10": ("80.0", THEN["retrieved_at"], THEN["vintage"], ""), "2025-10": ("100.0", READ, POSTED, ""),
                                   "2026-01": ("90.0", READ, POSTED, "preliminary")})
        self.assertFalse([r for r in rows if r["entity"] == flow_id(UTAH)])
        self.assertIn("Kept as held: 1 rows of 1 quarters, 2024-10 to 2024-10", head)

    def test_a_quarter_not_as_read_stops_the_run(self):
        good = (2026, 1, WYOMING, 90)
        o, d = coal(good)
        cases = {"holds [(2026, 2)]": {1: coal((2026, 2, WYOMING, 90))}, "holds [(2025, 1), (2026, 1)]": {1: coal(good, (2025, 1, UTAH, 5))},
                 "do not agree row for row": {1: (o, coal((2026, 1, WYOMING, 91))[1])}, "headings not as read": {1: (d, o)}}
        for why, shown in cases.items():
            with self.subTest(why):
                code, _, err = run(C, self.files(shown), self.d)
                self.assertEqual(code, 1)
                self.assertIn(why, err)
        for page in ("<h2>2026/Quarters</h2>", quarter_link(1, "origin")):
            with self.subTest(page):
                self.assertEqual(run(C, self.files({1: (o, d)}, page=page), self.d)[0], 1)
        self.assertFalse(os.path.exists(os.path.join(self.d, "out", C.NAME + ".csv")))


# ---- uranium ------------------------------------------------------------------------------------------------------------

BOOK = [U.BASE_URL.format(n) for n in (0, 1, 2, 3, 4)]
TITLE = [["Domestic Uranium Production Report 3rd Quarter 2026"], ["Release Date: November 2026"], ["Next Release Date: February 2027"], [None]]
NOTICE = "<p>We are reviewing the report&rsquo;s data for inconsistencies and will <b>repost</b> it when the review is complete.</p><h2>Third-quarter 2026</h2>"
SERIES_COLS = ip.SERIES_COLS + U.SERIES_X


def table1(quarters, *rows):
    return book(TITLE + [["Table 1. Total production"], ["pounds U3O8"], [None], ["Facility", "Location", *quarters], *rows, ["Data source: EIA"]])


def listed(periods, *rows, head=("Owner", "Facility", "Facility type", "Location", "Capacity", "Units")):
    """Table 2 as EIA gives it since the third quarter of 2026."""
    return book(TITLE + [["Table 2. U.S. uranium production facilities"], [None], [*head, "Operating status at end of"], [None] * 6 + list(periods), *rows,
                         ["Data source: EIA"]])


PERIODS = (2025, "First-quarter\n2026", "Second-quarter \n2026")
MILL = ["A Mill Co.", "White Mill", "Mill or heap leach", "San Juan, Utah", 2000, "Short tons of ore per day", "Operating", "Partially\npermitted and\nlicensed", None]
PLANT = ["A Plant LLC", "Green Creek", "In-situ recovery", "Sweetwater, Wyoming", 900, "Pounds U3O8 per year", "Standby", "under\nconstruction", None]


class Uranium(Folder):
    def files(self, one=None, two=None, page=NOTICE, **more):
        return {U.PAGE: page.encode(), BOOK[1]: one or table1(["Q1 2026", "Q2 2026"], ["White Mill", "San Juan, Utah", 0, 50], ["Total production", None, 0, 50]),
                BOOK[2]: two or listed(PERIODS, MILL, PLANT), **more}

    def test_the_list_of_facilities_gives_what_tables_3_and_4_gave(self):
        code, asked, err = run(U, self.files(), self.d)
        self.assertEqual((code, asked), (0, [U.PAGE, BOOK[1], BOOK[2]]), err)
        head, cols, rows = table(self.d, U.ENTITIES)
        a, b = {r["entity_id"]: r for r in rows}["eia_uranium_facility:white_mill"], {r["entity_id"]: r for r in rows}["eia_uranium_facility:green_creek"]
        self.assertEqual([a[c] for c in ("operator", "geo", "x_kind", "x_location", "x_capacity", "x_capacity_unit")],
                         ["A Mill Co.", "US-UT", "mill", "San Juan, Utah", "2000", "short tons of ore per day"])
        self.assertEqual((b["x_kind"], b["x_capacity_unit"]), ("isr", "pounds U3O8 per year"))
        self.assertEqual([c for c in cols if c.startswith("x_status")], ["x_status_2025", "x_status_first_quarter_2026", "x_status_second_quarter_2026"])
        self.assertEqual([a[c] for c in cols if c.startswith("x_status")], ["operating", "partially permitted and licensed", ""])
        self.assertIn("(Table 2), owner, place", head)
        said = '"We are reviewing the report\'s data for inconsistencies and will repost it when the review is complete."'
        for name in (U.SERIES, U.ENTITIES):
            self.assertIn(said, table(self.d, name)[0])

    def test_what_eia_no_longer_gives_stays_and_a_quarter_given_is_replaced_whole(self):
        def row(entity, variable, ts, value, **k):
            return dict(THEN, entity=entity, variable=variable, ts_utc=ts + "T00:00:00Z", value=value, source=U.SOURCE, **k)
        hold(self.d, U.SERIES, SERIES_COLS, [
            row("eia_u3o8:white_mill", "production", "2025-10-01", "40.0"), row("eia_u3o8:white_mill", "production", "2026-04-01", "49.0"),
            row("eia_u3o8:closed_plant", "production", "2026-01-01", "3.0"),                # its quarter is given, and no longer names it
            row("eia_uranium_facilities:total", "facilities_producing", "2024-01-01", "7.0"),
            row("eia_uranium_facilities:total", "facilities_producing", "2026-04-01", "6.0")])   # a quarter Table 1 gives: another variable
        code, _, err = run(U, self.files(), self.d)
        self.assertEqual(code, 0, err)
        head, _, rows = table(self.d, U.SERIES)
        got = {(r["entity"].split(":")[1], r["variable"][:4], r["ts_utc"][:7]): (r["value"], r["vintage"]) for r in rows}
        now, then = POSTED, THEN["vintage"]
        self.assertEqual(got, {("white_mill", "prod", "2025-10"): ("40.0", then), ("white_mill", "prod", "2026-01"): ("0.0", now), ("white_mill", "prod", "2026-04"): ("50.0", now),
                               ("total", "prod", "2026-01"): ("0.0", now), ("total", "prod", "2026-04"): ("50.0", now),
                               ("total", "faci", "2024-01"): ("7.0", then), ("total", "faci", "2026-04"): ("6.0", then)})
        self.assertIn("2 facilities_producing rows, 2024-01 to 2026-04; 1 production rows, 2025-10 to 2025-10", head)

    def test_a_facility_keeps_its_id_when_eia_corrects_its_name(self):
        rows = [["Crowe Butte Operation", "Dawes, Nebraska", 5], ["Crow Butte Operation", "Dawes, Nebraska", 5]]
        for r in rows:
            with self.subTest(r[0]):
                self.assertEqual(run(U, self.files(one=table1(["Q2 2026"], r, ["Total production", None, 5])), self.d)[0], 0)
                got = [x for x in table(self.d, U.SERIES)[2] if x["entity"] != "eia_u3o8:total"]
                self.assertEqual([(x["entity"], x["x_facility"]) for x in got], [("eia_u3o8:crowe_butte_operation", r[0])])

    def test_the_statuses_of_periods_no_longer_shown_stay(self):
        cols = U.ENTITY_COLS + ["x_kind", "x_location", "x_capacity", "x_capacity_unit", "x_status_2025", "x_status_first_quarter_2026"]
        hold(self.d, U.ENTITIES, cols, [dict(entity_id="eia_uranium_facility:white_mill", x_status_2025="standby", x_status_first_quarter_2026="operating")])
        code, _, err = run(U, self.files(two=listed((2026, "First-quarter\n2027"), MILL, PLANT)), self.d)
        self.assertEqual(code, 0, err)
        head, got, rows = table(self.d, U.ENTITIES)
        self.assertEqual(got, cols + ["x_status_2026", "x_status_first_quarter_2027"])   # the held columns in their order: the refresh refuses another
        self.assertEqual({r["name"]: [r[c] for c in got if c.startswith("x_status")] for r in rows},
                         {"White Mill": ["standby", "operating", "operating", "partially permitted and licensed"], "Green Creek": ["", "", "standby", "under construction"]})
        self.assertIn("Kept from earlier editions, because the newest no longer shows them: x_status_2025, x_status_first_quarter_2026", head)

    def test_the_older_form_is_read_too_when_eia_posts_it_again(self):
        counts = book(TITLE + [["Table 2. Number of uranium mills"], [None], [None], ["End of", *U.KINDS], [2025, 0, 1, 6, 0, 7], ["Data source: EIA"]])
        three = book(TITLE + [["Table 3"], [None], ["Owner", "Mill", "County, state", "Milling capacity (short tons of ore per day)", "Operating status at end of"],
                              [None] * 4 + [2025], ["A Mill Co.", "White Mill", "San Juan, Utah", 2000, "operating"], ["Total capacity", None, None, 2000]])
        four = book(TITLE + [["Table 4"], [None], ["In-situ recovery plant owner", "Plant", "County, state", "Production capacity (pounds U3O8 per year)", "Operating status at end of"],
                             [None] * 4 + [2025], ["A Plant LLC", "Green Creek", "Sweetwater, Wyoming", 900, "standby"], ["Total capacity", None, None, 900]])
        code, asked, err = run(U, self.files(two=counts, page="<h1>The report</h1>", **{BOOK[3]: three, BOOK[4]: four}), self.d)
        self.assertEqual((code, asked), (0, [U.PAGE, *BOOK[1:]]), err)
        head, _, rows = table(self.d, U.ENTITIES)
        self.assertEqual({r["name"]: (r["x_kind"], r["x_status_2025"]) for r in rows}, {"White Mill": ("mill", "operating"), "Green Creek": ("isr", "standby")})
        self.assertIn("(Tables 3 and 4), owner, place", head)
        self.assertNotIn("EIA's page, retrieved", head)
        self.assertEqual(sum(r["variable"] == "facilities_producing" for r in table(self.d, U.SERIES)[2]), 5)

    def test_a_list_not_as_read_stops_the_run(self):
        byproduct = [*MILL[:2], "Byproduct recovery", *MILL[3:]]
        for why, two in (("a facility type not as read: 'Byproduct recovery'", listed(PERIODS, byproduct)),
                         ("Table 2: headings not as read", listed(PERIODS, MILL, head=("Owner", "Facility", "Location", "Facility type", "Capacity", "Units")))):
            with self.subTest(why):
                code, _, err = run(U, self.files(two=two), self.d)
                self.assertEqual(code, 1)
                self.assertIn(why, err)
                self.assertFalse(os.path.exists(os.path.join(self.d, "out", U.ENTITIES + ".csv")))


if __name__ == "__main__":
    unittest.main()
