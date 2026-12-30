"""Session 30103: three EIA feeds whose API route has stopped go on from where EIA publishes them now.

Energy Research Warehouse (ERW). Tests eia_co2_state.py (the old route stands at 2022; the State Energy Data System, SEDS,
gives every year), eia_drilling.py (the route stands at February 2026; the page's workbook goes on) and
eia_shale_gas_reserves.py (the route stands at 2021; the yearly report goes on). The records, the page and the workbooks are
built here in EIA's form; every figure is made up for the test, not EIA's. Each connector's main() is run whole, into a
folder of its own, with stand-ins for the requests. No network, no key.

    python -m unittest tests.test_session30103_eia_routes -v
"""

import datetime as dt
import io
import os
import sys
import tempfile
import unittest
from unittest import mock

import openpyxl
import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import eia_co2_state as C  # noqa: E402
import eia_drilling as D  # noqa: E402
import eia_shale_gas_reserves as S  # noqa: E402
import iso_prices as ip  # noqa: E402


class Reply:
    status_code = 200

    def __init__(self, url, records):
        self.url, self.records = url, records

    def raise_for_status(self):
        pass

    def json(self):
        return {"response": {"total": str(len(self.records)), "data": self.records}}


class Trial(unittest.TestCase):
    """A connector's whole run: routes gives the API's records by a piece of the address, files the documents by theirs."""

    def run_it(self, connector, routes, files=None):
        self.asked = []

        def get(url, **kw):
            self.asked.append(url)
            return Reply(url, next(records for piece, records in routes.items() if piece in url))

        def fetch(name, url, log, **kw):
            self.asked.append(url)
            return files[url], {"retrieved_at": "2026-12-25T00:00:00Z", "last_modified": "Thu, 12 Nov 2026 17:14:36 GMT"}

        kept = {k: getattr(ip, k) for k in ("OUT_DIR", "LOG_DIR", "RAW_DIR", "METADATA_DIR", "STATUS_DIR")}
        with tempfile.TemporaryDirectory() as d:
            try:
                ip.RAW_DIR = os.path.join(d, "raw")
                with mock.patch.object(ip, "RAW", ip.RawStore()), mock.patch.object(ip, "raw_cached", return_value=None), \
                        mock.patch.object(ip, "load_key", return_value="not-a-key"), mock.patch.object(ip, "fetch_raw", fetch), \
                        mock.patch("requests.get", get), mock.patch("time.sleep"), \
                        mock.patch("sys.stdout", io.StringIO()), mock.patch("sys.stderr", io.StringIO()):
                    code = connector.main(["--out-dir", os.path.join(d, "out")])
                path = os.path.join(d, "out", connector.NAME + ".csv")
                if not os.path.exists(path):
                    return code, None, ""
                with open(path, encoding="utf-8") as f:
                    head = "".join(line for line in f if line.startswith("#"))
                return code, pd.read_csv(path, comment="#", keep_default_na=False), head
            finally:
                for k, v in kept.items():
                    setattr(ip, k, v)


# ---- CO2 by state ----------------------------------------------------------------------------------------------------------

def old_route(year):
    return {"period": str(year), "sectorId": "TC", "sector-name": "Transportation carbon dioxide emissions", "fuelId": "CO", "fuel-name": "Coal",
            "stateId": "AK", "state-name": "Alaska", "value": "1.5", "value-units": "million metric tons of CO2"}


def seds(series, year, value="1.5", state="AK", name="Alaska", unit="Million metric tons CO2"):
    return {"period": str(year), "seriesId": series, "seriesDescription": "", "stateId": state, "stateDescription": name, "value": value, "unit": unit}


SEDS_IDS = [fuel + sector + "E" for fuel in ("CL", "NN", "PM", "FF") for sector in ("AC", "CC", "EI", "IC", "RC", "TC")]


class Co2(Trial):
    def routes(self, ids):
        return {"/v2/co2-emissions/": [old_route(y) for y in (2021, 2022)],
                "/v2/seds/": [seds(i, y, value={"CLACE": "0.25", "CLTCE": "1.758"}.get(i, "3")) for y in (2022, 2023, 2024) for i in ids]
                + [seds("CLACE", 2024, value=None, state="US", name="United States")]}

    def test_every_year_is_read_from_seds(self):
        code, t, head = self.run_it(C, self.routes(SEDS_IDS))
        self.assertEqual(code, 0)
        self.assertEqual((t.ts_utc.min()[:4], t.ts_utc.max()[:4], len(t)), ("2022", "2024", 72))      # the U.S. blank has no row
        self.assertTrue(all("/v2/seds/" in u for u in self.asked))
        self.assertEqual((set(t.source), set(t.unit)), ({"eia:co2-emissions/co2-emissions-aggregates"}, {"tCO2"}))
        # SEDS's AC is transportation, the table's TC; SEDS's TC is all sectors, the table's TT
        new = t[t.ts_utc.str[:4] == "2024"].set_index("entity")
        self.assertEqual(new.node["eia_co2:AK:TC:CO"], "Alaska, Transportation carbon dioxide emissions, Coal")
        self.assertEqual(new.node["eia_co2:AK:TT:CO"], "Alaska, Total carbon dioxide emissions from all sectors, Coal")
        self.assertAlmostEqual(new.value["eia_co2:AK:TC:CO"], 250000.0)
        self.assertAlmostEqual(new.value["eia_co2:AK:TT:CO"], 1758000.0)
        self.assertIn("=CLTCE&", new.source_url["eia_co2:AK:TT:CO"])
        self.assertNotIn("not-a-key", head + "".join(t.source_url))

    def test_a_sector_without_a_figure_stops_the_run(self):
        code, t, _ = self.run_it(C, self.routes([i for i in SEDS_IDS if i != "FFRCE"]))
        self.assertEqual((code, t), (1, None))

    def test_a_record_not_understood_stops(self):
        self.assertEqual(C.rows([C.earlier(seds("NNEIE", 2024))], "u", "r").entity[0], "eia_co2:AK:EC:NG")
        for bad in (seds("TETCE", 2024), seds("NNEIE", 2024, state="X3"), seds("NNEIE", 2024, unit="Billion Btu")):
            with self.assertRaises(RuntimeError):
                C.rows([C.earlier(bad)], "u", "r")


# ---- drilling --------------------------------------------------------------------------------------------------------------

ROTARY, SERVICE = "E_ERTRR0_XR0_NUS_C", "E_ERTS0_XRS_NUS_C"
RIGS = {ROTARY: "U.S. Rotary Rigs in Operation (Count)", SERVICE: "U.S. Active Well Service Rigs in operation (Count)"}


class Sheet:
    def __init__(self, name, lines):
        self.name, self.lines, self.nrows, self.ncols = name, lines, len(lines), max(len(x) for x in lines)

    def cell_value(self, i, j):
        return self.lines[i][j] if j < len(self.lines[i]) else ""


class Book:
    """xlrd's workbook, as far as the connector reads it."""
    datemode = 0

    def __init__(self, *sheets):
        self.all = list(sheets)

    def sheets(self):
        return self.all


def months(first, count):
    return [f"{first + i // 12}-{i % 12 + 1:02d}" for i in range(count)]


def rig(month, value, series=ROTARY):
    return {"period": month, "duoarea": "NUS", "process": series.split("_")[2], "series": series, "series-description": RIGS[series],
            "value": value, "units": "COUNT"}


def rig_sheet(name, figures, series=ROTARY, words=None, heads=("Sourcekey", "Date")):
    """EIA dates a month by its middle, as Excel's day count."""
    days = [((dt.date(int(m[:4]), int(m[5:]), 15) - dt.date(1899, 12, 30)).days, v) for m, v in figures]
    return Sheet(name, [["Back to Contents", name], [heads[0], series], [heads[1], words or RIGS[series]]] + [[float(d), v] for d, v in days])


class Drilling(Trial):
    def setUp(self):
        self.spring = months(2025, 14)                                    # January 2025 to February 2026: where the route stands
        self.route = [rig(m, str(500 + i)) for i, m in enumerate(self.spring)] + [rig("2025-01", "70", SERVICE), rig("2025-02", None, SERVICE)]
        self.rotary = [(m, 500.0 + i) for i, m in enumerate(months(2025, 22))]                        # the workbook: to October 2026
        self.service = [("2025-01", 70.0), ("2025-02", "")]

    def go(self, *sheets):
        with mock.patch("xlrd.open_workbook", return_value=Book(Sheet("Contents", [["Workbook Contents"]]), *sheets)):
            return self.run_it(D, {"/v2/petroleum/crd/drill/": self.route}, {"https://www.eia.gov/dnav/pet/xls/PET_CRD_DRILL_S1_M.xls": b"xls"})

    def test_the_months_after_the_route_come_from_the_workbook(self):
        code, t, head = self.go(rig_sheet("Data 1", self.rotary), rig_sheet("Data 2", self.service, SERVICE))
        self.assertEqual(code, 0)
        self.assertEqual((t.ts_utc.max(), len(t)), ("2026-10-01T00:00:00Z", 23))
        self.assertEqual(set(t.entity), {f"eia_drilling:{ROTARY}", f"eia_drilling:{SERVICE}"})
        by_book = t[t.source_url.str.endswith(".xls")]
        self.assertEqual((by_book.ts_utc.min()[:7], len(by_book)), ("2026-03", 8))
        last = t[t.ts_utc.str[:7] == "2026-10"].iloc[0]
        self.assertEqual((last.variable, last.value, last.unit, last.freq, last.node, last.source, last.vintage),
                         ("rotary_rigs", 521.0, "count", "P1M", RIGS[ROTARY], "eia:petroleum/crd/drill", "2026-11-12T17:14:36Z"))
        self.assertIn("The route stands at 2026-02", head)
        self.assertIn("15 months in both, 15 equal", head)

    def test_a_revised_month_is_the_workbook_s_and_another_series_is_refused(self):
        route = D.rows([rig(m, "500") for m in months(2010, 150)], "api", "r")

        def book(changed):
            figures = [(m, 501.0 if i < changed else 500.0) for i, m in enumerate(months(2010, 151))]
            with mock.patch("xlrd.open_workbook", return_value=Book(rig_sheet("Data 1", figures))):
                return D.book_rows(b"", "r")
        t, said = D.join(route, book(1))
        self.assertEqual((len(t), t.duplicated(["entity", "ts_utc"]).any(), t.value.iloc[0], t.source_url.iloc[0]), (151, False, 501.0, D.BOOK))
        self.assertIn("149 equal, largest difference 1", said)
        with self.assertRaises(RuntimeError):
            D.join(route, book(5))                                                                       # 5 of 150 differ
        with self.assertRaises(RuntimeError):
            D.join(route, book(0).assign(entity="eia_drilling:E_ERTRRO_XR0_NUS_C"))                      # not the route's series

    def test_a_workbook_not_as_read_stops_the_run(self):
        for sheet in (rig_sheet("Data 1", self.rotary, heads=("Source key", "Date")), rig_sheet("Data 1", self.rotary, heads=("Sourcekey", "Week")),
                      rig_sheet("Data 1", self.rotary, words="U.S. Rotary Rigs in Operation (Percent)"),
                      rig_sheet("Data 1", self.rotary + self.rotary[-1:]), rig_sheet("Data 1", [("2026-10", "")])):
            code, t, _ = self.go(sheet, rig_sheet("Data 2", self.service, SERVICE))
            self.assertEqual((code, t), (1, None))


# ---- shale gas reserves ----------------------------------------------------------------------------------------------------

REPORT = "https://www.eia.gov/naturalgas/crudeoilreserves/"
PAGE = """<a href="excel/ARR_2023_TABLES_ALL.xlsx">earlier</a> <a class="ico" href='/naturalgas/crudeoilreserves/excel/ARR_2024_TABLES_ALL.xlsx'>all
tables</a> <a href="/naturalgas/crudeoilreserves/archive/2025/excel/ARR_2025_TABLES_ALL.xlsx">closed</a> <a href="excel/ARR_2024_T9.xlsx">9</a>"""
NEWEST = REPORT + "excel/ARR_2024_TABLES_ALL.xlsx"
# the line's words in the report, the route's code for the area, its production and its reserves in 2021
LINES = [("Alaska", "SAK", "-", "-"), ("Lower 48 States", "R48", 900, 9000), ("Louisiana", "SLA", 300, 3000), ("   North Onshore", "RLAN", 300, 3000),
         ("Texas", "STX", 400, 4000), ("   RRC District 2 Onshore", "RTX02", 150, 1500), ("   RRC District 7C", "RTX07C", 250, 2500),
         ("Federal Offshore", "RUSF", "-", "-"), ("Other States (a)", None, 5, 50), ("U.S. Total", "NUS", 900, 9000)]


def reserve(area, process, value, year):
    return {"period": str(year), "duoarea": area, "process": process, "series": f"RES_EPG0_{process}_{area}_BCF",
            "series-description": f"{area} by {process} (Billion Cubic Feet)", "value": value, "units": "BCF"}


def tables(lines=LINES, unit="(billion cubic feet)", measure="Natural gas proved reserves of shale plays", years=(2021, 2022, 2023, 2024), copies=1):
    """The report's workbook: a year's figure is the year before's and 1 more."""
    book = openpyxl.Workbook()
    book.active.title = "8"
    book.active.append(["Return to table of contents"])
    book.active.append(["Table 8: Natural gas, wet after lease separation, proved reserves, reserves changes, by states and areas, 2024"])
    for n in range(copies):
        sheet = book.create_sheet(f"9{n or ''}")
        for line in (["Return to table of contents"], ["Table 9: Natural gas, wet after lease separation, proved reserves and production of shale plays, "
                                                       "by states and areas, 2021 to 24"], [unit], [None],
                     [None, "Natural gas production from shale plays", None, None, None, measure], ["State and Subdivision", *years, *years]):
            sheet.append(line)
        for name, _, made, held in lines:
            sheet.append([name] + [v if v == "-" else v + i for v in (made, held) for i in range(len(years))])
        sheet.append(["(a) Includes Alabama and Kansas."])
        sheet.append(["- No data reported"])
    out = io.BytesIO()
    book.save(out)
    return out.getvalue()


class Shale(Trial):
    def setUp(self):
        self.route = [reserve(area, process, "0" if v == "-" else str(v - (2021 - year)), year) for year in (2020, 2021)
                      for _, area, made, held in LINES if area for process, v in (("R5302", made), ("R5301", held))]
        self.route += [reserve("NUS", "R5303", "77", year) for year in (2020, 2021)]
        self.names = {r["series"]: r["series-description"] for r in self.route}

    def go(self, workbook):
        return self.run_it(S, {"/v2/natural-gas/enr/shalegas/": self.route}, {REPORT: PAGE.encode(), NEWEST: workbook})

    def test_the_years_after_the_route_come_from_the_report(self):
        code, t, head = self.go(tables())
        self.assertEqual(code, 0)
        self.assertEqual(t.ts_utc.max(), "2024-01-01T00:00:00Z")
        self.assertEqual(self.asked[-2:], [REPORT, NEWEST])                                        # the newest edition, none from /archive/
        by_report = t[t.source_url == NEWEST]
        self.assertEqual((sorted(set(by_report.ts_utc.str[:4])), len(by_report)), (["2022", "2023", "2024"], 3 * 2 * 7))   # no dash, no Other States
        self.assertEqual(set(by_report.variable), {"proved_reserves", "reserves_based_production"})
        self.assertEqual(t[t.variable == "revision_increases"].ts_utc.max()[:4], "2021")
        self.assertLessEqual(set(t.entity), {f"eia_shale_gas_reserves:{s}" for s in self.names})
        new = t[t.ts_utc.str[:4] == "2024"].set_index("entity")
        district = new.loc["eia_shale_gas_reserves:RES_EPG0_R5301_RTX07C_BCF"]
        self.assertEqual((district.value, district.unit, district.geo, district.node, district.source),
                         (2503.0, "bcf", "US-TX", "RTX07C by R5301 (Billion Cubic Feet)", "eia:natural-gas/enr/shalegas"))
        self.assertEqual(new.value["eia_shale_gas_reserves:RES_EPG0_R5302_NUS_BCF"], 903.0)
        self.assertEqual(new.geo["eia_shale_gas_reserves:RES_EPG0_R5301_RLAN_BCF"], "US-LA")
        self.assertIn("a year, 2020 to 2024", head)
        self.assertIn("14 figures in both, 14 equal", head)

    def test_the_newest_edition_the_page_names(self):
        self.assertEqual(S.newest_book(PAGE), NEWEST)
        self.assertEqual(S.newest_book(PAGE + '<a href="excel/ARR_2026_TABLES_ALL.xlsx">'), REPORT + "excel/ARR_2026_TABLES_ALL.xlsx")
        with self.assertRaises(RuntimeError):
            S.newest_book('<a href="archive/2025/excel/ARR_2025_TABLES_ALL.xlsx">')

    def test_a_revised_figure_is_the_report_s_and_another_quantity_is_refused(self):
        route = S.rows(self.route, "api", "r")

        def report(**change):
            lines = [(n, a, change.get(a, made), held) for n, a, made, held in LINES]
            return S.report_rows(tables(lines), NEWEST, self.names, "r")
        t, said = S.join(route, report(RLAN=290))
        north = t[t.entity.str.contains("R5302_RLAN") & (t.ts_utc.str[:4] == "2021")]
        self.assertEqual((len(north), north.value.iloc[0], north.source_url.iloc[0]), (1, 290.0, NEWEST))
        self.assertIn("14 figures in both, 13 equal, largest difference 10", said)
        with self.assertRaises(RuntimeError):
            S.join(route, report(RLAN=290, SLA=290))                                                  # 2 of 14 differ
        later = S.report_rows(tables(years=(2022, 2023, 2024, 2025)), NEWEST, self.names, "r")        # an edition without the route's years
        t, said = S.join(route, later)
        self.assertEqual((len(t), said), (len(route) + len(later), "no year in both"))

    def test_a_report_not_as_read_stops_the_run(self):
        for workbook in (tables(unit="(trillion cubic feet)"), tables(measure="Natural gas proved reserves of tight plays"), tables(copies=0), tables(copies=2),
                         tables(LINES[:-1]), tables([("Nevada", None, 1, 2)] + LINES), tables([("   North Onshore", None, 1, 2)] + LINES),
                         tables([LINES[1]] + LINES)):
            code, t, _ = self.go(workbook)
            self.assertEqual((code, t), (1, None))


if __name__ == "__main__":
    unittest.main()
