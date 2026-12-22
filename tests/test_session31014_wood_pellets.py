"""Session 31014: the months EIA's API lacks in eia_wood_pellets_monthly, read from the report's own pages, and the customs
record of US wood pellet exports by country, census_wood_pellet_exports_monthly. No network: pages and files built in the form
the publishers' have, a stand-in for the requests of a whole run, figures made up except where a comment says so.

    python -m unittest tests.test_session31014_wood_pellets -v
"""

import csv
import importlib.util
import io
import json
import os
import sys
import tempfile
import types
import unittest
import zipfile
from unittest import mock

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "validate"))
import census_wood_pellet_exports as C  # noqa: E402
import eia_wood_pellets as W  # noqa: E402
import erw_validate as V  # noqa: E402

spec = importlib.util.spec_from_file_location("erw_series_for_31014", os.path.join(ROOT, "warehouse", "thesis", "series.py"))
SR = importlib.util.module_from_spec(spec)
spec.loader.exec_module(SR)

BASE = dict(source_url="u", retrieved_at="2026-12-22T00:00:00Z", vintage="")
KEPT = ("OUT_DIR", "LOG_DIR", "RAW_DIR", "METADATA_DIR", "STATUS_DIR")


# ---- EIA's report ----

def report_file(year="2026", months=("May", "June"), exports=("808,518", "807,986"), head8=None):      # exports: EIA's own
    regions = ("east", "south", "west", "us_total")
    by = lambda cells: {r: [[r, m] + cells for m in months] for r in regions}      # noqa: E731
    pairs = [n for n in ("Roundwood/pulpwood", "Sawmill residuals", "Wood product manufacturing residuals", "Other residuals") for _ in (0, 1)]
    return json.dumps({
        "report_date": " June " + year, "report_year": " " + year,
        "table2": {"table_header": [["Region", "Month", "Number of facilities", "Capacity (tons per year)", "Number of FTE employees"]],
                   "table_body": by(["27", "1,774,407", "1,546"])},
        "table3": {"table_header": [["Month"] + pairs, ["Month"] + ["quantity (tons)", "cost (USD per ton)"] * 4],
                   "table_body": [[m, "1", "25.30", "1", "35.72", "1", "42.94", "W", "W"] for m in months]},
        "table4": {"table_header": [["Region", "Month", "Wood pellets, premium/standard", "Wood pellets, utility"]],
                   "table_body": {r: [[r, m, "93,423", "N/A" if r in ("east", "west") else "809,041"] for m in months] for r in regions}},
        "table7": {"table_header": [["Region", "Month", "Quantity (tons)", "Average price (USD per ton)"]], "table_body": by(["98,566", "264.40"])},
        "table8": {"table_header": head8 or [["Month", "Quantity (tons)", "Average price (USD per ton)"]],
                   "table_body": [[m, q, "209.46"] for m, q in zip(months, exports)]}}).encode()


def month_page(month="January 2019", named=None, sold="0.61", home="0.21", exports="0.40", price="157.58", released="April 16, 2019"):      # EIA's own
    return (f'<span id="release_date">{released}</span> <h1>Highlights for {month}</h1><p>In {month}, the monthly respondents purchased 1.48 million '
            f"tons of raw biomass feedstock, produced 0.67 million tons of densified biomass fuel, and sold {sold} million tons of densified biomass fuel.</p>\n"
            f"<p>Domestic sales of densified biomass fuel in {month} were {home} million tons and averaged $162.17 per ton. "
            f"Exports in {named or month} were {exports} million tons and averaged ${price} per ton.</p>").encode()


def api(*months, q="808518"):
    return W.rows("export-sales-and-price", [{"period": m, "quantity": q, "average-price": "205.71", "quantity-units": "tons",
                                              "average-price-units": "USD per ton"} for m in months], "api", "r")


class EIAsReport(unittest.TestCase):
    def test_the_report_s_tables(self):
        t = W.report_rows(report_file(), BASE, {"eia_wood_pellets:production:SOUTH:WPU": "SOUTH, Wood Pellets Utility"})
        at = {(r["entity"].split(":", 1)[1], r["variable"], r["ts_utc"][:7]): r for r in t.to_dict("records")}
        self.assertEqual((at["export:US", "export_quantity", "2026-06"]["value"], at["export:US", "export_quantity", "2026-06"]["unit"]), (807986.0, "short_ton"))
        self.assertEqual((at["export:US", "export_price", "2026-06"]["value"], at["export:US", "export_price", "2026-06"]["node"]), (209.46, "US"))
        self.assertEqual(at["production:SOUTH:WPU", "production", "2026-06"]["value"], 809041.0)
        self.assertEqual(at["production:SOUTH:WPU", "production", "2026-06"]["node"], "SOUTH, Wood Pellets Utility")
        self.assertEqual(at["production:EAST:WPU", "production", "2026-06"]["value"], 0.0)      # N/A: EIA's "no production"
        self.assertEqual(at["capacity:US-TOTAL", "fte_employees", "2026-05"]["value"], 1546.0)
        self.assertEqual(at["feedstocks:SR", "feedstock_cost", "2026-06"]["value"], 35.72)
        self.assertNotIn(("feedstocks:OR", "feedstock_cost", "2026-06"), at)      # W: withheld
        self.assertEqual(set(t["source"]), {W.REPORT})
        self.assertTrue(set(t["unit"]) <= V.UNITS)

    def test_another_heading_stops(self):
        with self.assertRaisesRegex(RuntimeError, "table8"):
            W.report_rows(report_file(head8=[["Month", "Quantity (tonnes)", "Average price (USD per ton)"]]), BASE, {})

    def test_a_month_s_page(self):
        t = W.highlight_rows(month_page(), "2019-01", BASE).set_index("variable")
        self.assertEqual((t.loc["export_quantity", "value"], t.loc["export_price", "value"]), (400000.0, 157.58))
        self.assertEqual(set(t["ts_utc"]), {"2019-01-01T00:00:00Z"})

    def test_a_sentence_naming_the_year_before(self):
        # February 2019's page, EIA's own figures: the sentence says 2018 and adds up to February 2019's sales
        said = []
        t = W.highlight_rows(month_page("February 2019", "February 2018", "0.71", "0.17", "0.55", "167.69"), "2019-02", BASE, said.append)
        self.assertEqual(list(t["value"]), [550000.0, 167.69])
        self.assertIn("February 2018", said[0])
        with self.assertRaisesRegex(RuntimeError, "do not add up"):
            W.highlight_rows(month_page("February 2019", "February 2018", "0.90", "0.17", "0.55", "167.69"), "2019-02", BASE)
        with self.assertRaisesRegex(RuntimeError, "does not head"):
            W.highlight_rows(month_page("January 2019"), "2019-02", BASE)

    def test_the_release_date(self):
        self.assertEqual(W.released(month_page(), "2019-01"), "2019-04-16T00:00:00Z")
        self.assertEqual(W.released(month_page(released="January 15, 2019"), "2019-10"), "")      # as October 2019's page prints it

    def rest(self, s, old=None, files=None, **k):
        asked = []

        def fetch(connector, url, log, **_):
            asked.append(url)
            return (files or {}).get(url) or (report_file() if url == W.REPORT_FILE else month_page()), {"retrieved_at": "2026-12-22T00:00:00Z", "last_modified": ""}
        with mock.patch.object(W.ip, "fetch_raw", fetch):
            out, seen = W.from_report(s, pd.DataFrame(columns=W.ip.SERIES_COLS) if old is None else old, lambda m: None, **k)
        return out, seen, asked

    def test_only_what_the_api_lacks(self):
        s = api("2018-12", "2019-02", "2026-05")
        with mock.patch.object(W, "missing", lambda t: ["2019-01"]):
            out, (both, moved, to), asked = self.rest(s)
            q = out[out["variable"] == "export_quantity"].set_index("ts_utc")["value"].to_dict()
            self.assertEqual(q, {"2019-01-01T00:00:00Z": 400000.0, "2026-06-01T00:00:00Z": 807986.0})
            self.assertEqual((both, moved, to), (2, 1, "2026-06"))      # May 2026: the quantity agrees, the price differs; the API's stands
            self.assertEqual(asked, [W.REPORT_FILE, W.PAGE + "?year=2019&month=01"])
            # a second run asks for no page it holds, and gives the same rows
            again, _, asked = self.rest(s, out.astype({"value": str}))
            self.assertEqual(asked, [W.REPORT_FILE])
            key = ["entity", "variable", "ts_utc"]
            pd.testing.assert_frame_equal(out.sort_values(key).reset_index(drop=True), again.sort_values(key).reset_index(drop=True))
            # once the API holds a month, the report's row for it goes
        later, _, _ = self.rest(api(*[str(m) for m in pd.period_range("2018-12", "2026-06", freq="M")]), out.astype({"value": str}))
        self.assertEqual(set(later.loc[later["variable"] == "export_quantity", "ts_utc"]), set())

    def test_the_months_of_a_year_gone_from_the_file_are_kept(self):
        s = api("2026-05")
        held, _, _ = self.rest(s)
        out, _, _ = self.rest(s, held.astype({"value": str}), {W.REPORT_FILE: report_file("2027", ("January",), ("1",))})
        months = set(out.loc[out["variable"] == "export_quantity", "ts_utc"].str[:7])
        self.assertEqual(months, {"2026-06", "2027-01"})


# ---- the Census Bureau's files ----

def record(country, q, v, month="202610", df="1", code="4401310000", ytd=(None, None), district="17"):
    n = [3, q, 0, v, 0, 0, v, q, 0, 0, 9, q if ytd[0] is None else ytd[0], 0, v if ytd[1] is None else ytd[1], 0, 0, 0, 0, 0, 0]
    line = df + code + country + district + month + "".join(f"{x:>15}" for x in n)
    assert len(line) == 323
    return line


def month_zip(details, month="202610", unit="KG ", total=None, order=None, stored=False):
    q = total or sum(int(x[38:53]) for x in details if x[1:11] == "4401310000")
    v = sum(int(x[68:83]) for x in details if x[1:11] == "4401310000")
    comm = "14401310000" + f"{'WOOD PELLETS':<50}" + unit + "   " + month + "".join(f"{x:>15}" for x in [1, q, 0, v] + [0] * 16)
    text = {"CONCORD.TXT": ["4401220000" + " " * 200 + "T  ", "4401310000" + f"{'WOOD PELLETS':<150}" + f"{'WOOD PELLETS':<50}" + unit + "   " + " " * 19],
            "COUNTRY.TXT": [f"{c}{'':7}{n:<50}" for c, n in (("4120", "UNITED KINGDOM"), ("4210", "NETHERLANDS"), ("5880", "JAPAN"))],
            "EXP_COMM.TXT": [comm], "EXP_DETL.TXT": details}
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("setup.exe", b"\0" * 300_000, zipfile.ZIP_STORED if stored else None)
        for n in order or C.MEMBERS:
            z.writestr(n, "\r\n".join(text[n]) + "\r\n")
        z.writestr("REF/BIG.CDX", b"x" * 100_000)
    return out.getvalue()


def pieces(b, n=1000):
    return (b[i:i + n] for i in range(0, len(b), n))


OCT = [record("4120", 664_556_336, 123_218_219), record("4120", 1_000, 500, df="2", district="20"), record("4210", 0, 0, ytd=(119_029_830, 19_767_062)),
       record("5880", 46_101_600, 7_835_760), record("4120", 5, 5, code="4401390000")]


class TheCensusFile(unittest.TestCase):
    def test_read_as_it_arrives_and_no_further(self):
        body = month_zip(OCT)
        for stored in (False, True):
            taken = []
            got = C.members(taken.append(len(c)) or c for c in pieces(month_zip(OCT, stored=stored)))
            self.assertEqual([len(got[m]) for m in C.MEMBERS], [1, 3, 1, 4])
        self.assertLess(sum(taken), len(month_zip(OCT, stored=True)))      # the last member is not read
        self.assertEqual(C.unpack(C.pack(got)), got)
        for bad in (b"<html>not found</html>", body[:400]):
            with self.assertRaises(RuntimeError):
                C.members(pieces(bad))
        broken = bytearray(body)
        at = body.index(b"EXP_DETL.TXT") + 30
        broken[at] ^= 0xFF
        with self.assertRaises(Exception):
            C.members(pieces(bytes(broken)))

    def test_the_rows(self):
        rows, ytd = C.month_rows(C.members(pieces(month_zip(OCT))), "2026-10", BASE)
        at = {(r["entity"].rsplit(":", 1)[1], r["variable"]): r for r in rows}
        uk = at["4120", "export_quantity"]
        self.assertEqual((uk["value"], uk["unit"], uk["x_quantity_kg"], uk["node"], uk["ts_utc"]), (664557.336, "t", "664557336", "UNITED KINGDOM", "2026-10-01T00:00:00Z"))
        self.assertEqual((at["4120", "export_value"]["value"], at["4120", "export_value"]["unit"]), (123_218_719.0, "USD"))
        self.assertEqual(at["4210", "export_quantity"]["value"], 0.0)      # the Bureau's own zero
        self.assertEqual(at["all", "export_quantity"]["value"], 710658.936)
        self.assertEqual(at["all", "domestic_export_quantity"]["value"], 710657.936)
        self.assertEqual(ytd[0], 664_557_336 + 119_029_830 + 46_101_600)
        self.assertTrue({r["unit"] for r in rows} <= V.UNITS)

    def test_what_stops(self):
        for body, month in ((month_zip(OCT, total=1), "2026-10"), (month_zip(OCT, unit="DOZ"), "2026-10"), (month_zip(OCT), "2026-09"),
                            (month_zip([record("9999", 1, 1)]), "2026-10"), (month_zip([record("4120", 1, 1, code="4401390000")]), "2026-10")):
            with self.assertRaises(RuntimeError):
                C.month_rows(C.members(pieces(body)), month, BASE)

    def test_a_quantity_given_in_tons_is_kilograms_times_a_thousand(self):
        rows, _ = C.month_rows(C.members(pieces(month_zip([record("5880", 12, 5)], unit="T  "))), "2026-10", BASE)
        self.assertEqual((rows[0]["value"], rows[0]["x_quantity_kg"]), (12.0, "12000"))


class Answer:
    def __init__(self, body, status=200, modified="Tue, 08 Dec 2026 13:31:58 GMT"):
        self.body, self.status_code, self.headers = body, status, {"Last-Modified": modified}

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def iter_content(self, n):
        return pieces(self.body, n)


class TheCensusRun(unittest.TestCase):
    """The whole connector over a stand-in for the Bureau's server, in a folder of its own."""

    def run_it(self, folder, files, modified="Tue, 08 Dec 2026 13:31:58 GMT", args=("--start", "2025-12"), pause=None):
        kept = {k: getattr(C.ip, k) for k in KEPT}
        asked = []

        def request(session, method, url, **k):
            asked.append((method, url.rsplit("/", 1)[1][4:8]))
            body = files.get(asked[-1][1])
            return Answer(b"" if method == "HEAD" else body, modified=modified) if body else Answer(b"", 404)

        class Now(C.dt.datetime):
            @classmethod
            def now(cls, tz=None):
                return cls(2026, 4, 9, 12, len(os.listdir(folder + "/raw/" + C.CONNECTOR)) if os.path.exists(folder + "/raw") else 0, tzinfo=tz)      # each run its own minute
        try:
            C.ip.RAW_DIR = os.path.join(folder, "raw")
            fake = types.SimpleNamespace(datetime=Now, timezone=C.dt.timezone)
            with mock.patch.dict(os.environ, {"ERW_LOCK_EXEMPT": "1"}), mock.patch.object(C.requests.Session, "request", request), \
                    mock.patch.object(C.time, "sleep"), mock.patch.object(C, "dt", fake), mock.patch.object(C.ip, "paused_host", lambda h: pause):
                code = C.main(["--out-dir", os.path.join(folder, "out"), *args])
            path = os.path.join(folder, "out", C.NAME + ".csv")
            if not os.path.exists(path):
                return code, None, [], asked
            with open(path, encoding="utf-8") as h:
                lines = h.read().splitlines()
            return code, "\n".join(x for x in lines if x.startswith("#")), list(csv.DictReader(x for x in lines if not x.startswith("#"))), asked
        finally:
            for k, v in kept.items():
                setattr(C.ip, k, v)

    def files(self, jan=100, held=100):
        f = lambda m, q, y: month_zip([record("4120", q, q, m, ytd=(y, y)), record("5880", 1, 1, m, ytd=(int(m[4:]), int(m[4:])))], m)      # noqa: E731
        return {"2512": f("202512", 50, 50 + 0), "2601": f("202601", held, held), "2602": f("202602", 200, jan + 200)}

    def test_a_table_a_second_run_and_a_revised_month(self):
        with tempfile.TemporaryDirectory() as d:
            code, head, rows, asked = self.run_it(d, self.files())
            self.assertEqual(code, 0)
            self.assertEqual([m for _, m in asked], ["2603", "2602", "2601", "2512"])      # March 2026 is not out yet
            self.assertIn("Months 2025-12 to 2026-02, 2 countries.", head)
            self.assertIn("add up to its newest year to date", head)
            uk = {r["ts_utc"][:7]: float(r["value"]) for r in rows if r["entity"].endswith(":4120") and r["variable"] == "export_quantity"}
            self.assertEqual(uk, {"2025-12": 0.05, "2026-01": 0.1, "2026-02": 0.2})
            self.assertEqual({r["vintage"] for r in rows}, {"2026-12-08T13:31:58Z"})
            # a second run asks for the month that is not held, and whether last year was issued again
            code, _, again, asked = self.run_it(d, self.files())
            self.assertEqual((code, asked, len(again)), (0, [("HEAD", "2512"), ("GET", "2603")], len(rows)))
            # March arrives with a year to date that January no longer adds up to: the year is read again
            new = self.files(jan=90, held=90)
            new["2603"] = month_zip([record("4120", 300, 300, "202603", ytd=(590, 590)), record("5880", 1, 1, "202603", ytd=(3, 3))], "202603")
            code, head, rows, asked = self.run_it(d, new)
            uk = {r["ts_utc"][:7]: float(r["value"]) for r in rows if r["entity"].endswith(":4120") and r["variable"] == "export_quantity"}
            self.assertEqual((code, uk["2026-01"], uk["2026-03"]), (0, 0.09, 0.3))
            self.assertIn("add up to its newest year to date", head)

    def test_last_year_issued_again_is_read_again(self):
        with tempfile.TemporaryDirectory() as d:
            self.run_it(d, self.files())
            files = self.files()
            files["2512"] = month_zip([record("4120", 60, 60, "202512")], "202512")
            code, _, rows, asked = self.run_it(d, files, modified="Wed, 30 Jun 2027 18:55:17 GMT")
            # the saved records are of the file as it was: the new one must be asked for
            self.assertIn(("GET", "2512"), asked)
            dec = [float(r["value"]) for r in rows if r["entity"].endswith(":4120") and r["variable"] == "export_quantity" and r["ts_utc"][:7] == "2025-12"]
        self.assertEqual((code, dec), (0, [0.06]))

    def test_a_month_missing_between_two_writes_nothing(self):
        files = self.files()
        del files["2601"]
        with tempfile.TemporaryDirectory() as d:
            code, head, _, _ = self.run_it(d, files)
        self.assertEqual((code, head), (1, None))

    def test_a_pause_is_asked_first(self):
        with tempfile.TemporaryDirectory() as d:
            code, head, _, asked = self.run_it(d, self.files(), pause={"scope": "census"})
        self.assertEqual((code, head, asked), (1, None, []))


class Offered(unittest.TestCase):
    TITLES = {
        "census_wood_pellets:all": "wood pellets exported from the US in the month, customs record (US Census Bureau)",
        "census_wood_pellets:4120": "wood pellets exported from the US to the United Kingdom in the month, customs record (US Census Bureau)",
        "census_wood_pellets:4210": "wood pellets exported from the US to the Netherlands in the month, customs record (US Census Bureau)",
        "census_wood_pellets:5880": "wood pellets exported from the US to Japan in the month, customs record (US Census Bureau)",
    }

    def test_the_four_and_no_other(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, C.NAME + ".csv"), "w", encoding="utf-8", newline="") as f:
                f.write("# A table made up for this test\n# Retrieved: 20261222T000000Z (UTC)\n")
                w = csv.writer(f)
                w.writerow(["entity", "variable", "ts_utc", "value", "unit", "freq"])
                for e in [*self.TITLES, "census_wood_pellets:4231"]:
                    for v, u in (("export_quantity", "t"), ("export_value", "USD"), ("domestic_export_quantity", "t")):
                        for i in range(30):
                            w.writerow([e, v, f"{2024 + i // 12}-{i % 12 + 1:02d}-01T00:00:00Z", 1000.0 + i, u, "P1M"])
            with mock.patch.dict(os.environ, {"THESIS_TABLE_OVER": d}):
                cat = [e for e in SR.warehouse_catalog(d) if e["table"] == C.NAME]
                got = SR.pull(next(e for e in cat if e["entity"].endswith(":5880")), None, table_dir=d)
        self.assertEqual({e["entity"]: e["title"] for e in cat}, self.TITLES)
        self.assertEqual({(e["variable"], e["unit"], e["freq"]) for e in cat}, {("export_quantity", "t", "P1M")})
        self.assertEqual((got["unit"], got["points"][-1]), ("tonnes", ["2026-06-01", 1029.0]))


class TheFiles(unittest.TestCase):
    def test_no_long_dash(self):
        for f in ("warehouse/connectors/eia_wood_pellets.py", "warehouse/connectors/census_wood_pellet_exports.py", "docs/methods/eia_wood_pellets_monthly.md",
                  "docs/methods/census_wood_pellet_exports.md", "tests/test_session31014_wood_pellets.py"):
            with open(os.path.join(ROOT, *f.split("/")), encoding="utf-8") as h:
                t = h.read()
            self.assertFalse(chr(0x2014) in t or chr(0x2013) in t, f)


if __name__ == "__main__":
    unittest.main()
