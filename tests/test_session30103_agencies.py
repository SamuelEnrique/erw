"""Session 30103: the feeds of the US agencies and laboratories that a schedule alone would not mend.

Energy Research Warehouse (ERW). Each connector is run whole, as a refresh runs it (its main, with --out-dir a temporary folder),
against a publisher made up here: a table of addresses and what each one answers, in place of the request code. An address not in
the table is HTTP 404. Every figure is made up for the tests, not a publisher's. No network, no key, no warehouse/output.

    Berkeley Lab, utility-scale solar    the newest edition the publications page lists is read, not one fixed address; its dollar
                                         year is the sheet's own; the held table's columns of an earlier year stay
    Berkeley Lab, Tracking the Sun       the newest edition the data lake lists is read
    Census, Quarterly Services Survey    the dataset of the current release is read, out of its zip, with the day it was written
    Federal Reserve, G.17                the header names the base year the figures show
    EPA, Toxics Release Inventory        a column is known by its name, whatever number EPA puts before it
    NRC, new reactors                    a project is found at its new address, once, under the id it had
    DOE, GRIP grants and LNG exports     a program page taken down is read from the saved copy; the list is asked where it now is
    NOAA, climate divisions              the folder is asked where it now is

    python -m unittest tests.test_session30103_agencies -v
"""

import contextlib
import datetime as dt
import io
import json
import os
import shutil
import sys
import tempfile
import unittest
import zipfile
from unittest.mock import patch

import openpyxl
import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import iso_prices as ip  # noqa: E402
import census_qss as QSS  # noqa: E402
import doe_grip as GRIP  # noqa: E402
import doe_lng_exports as LNG  # noqa: E402
import epa_tri_energy as TRI  # noqa: E402
import frb_utility_output as FRB  # noqa: E402
import lbnl_hybrid_ppa_prices as HYBRID  # noqa: E402
import lbnl_ppa_prices as PPA  # noqa: E402
import lbnl_solar_projects as SOLAR  # noqa: E402
import lbnl_tracking_the_sun as TTS  # noqa: E402
import noaa_climdiv_states as CLIMDIV  # noqa: E402
import noaa_region_weather as REGION  # noqa: E402
import nrc_new_reactors as NRC  # noqa: E402

FOLDERS = ("OUT_DIR", "LOG_DIR", "RAW_DIR", "METADATA_DIR", "STATUS_DIR")
NA = "#N/A"


class Feed(unittest.TestCase):
    """A connector's main against a made-up publisher."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="erw_30103_")
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        before = {k: getattr(ip, k) for k in FOLDERS}
        self.addCleanup(lambda: [setattr(ip, k, v) for k, v in before.items()])
        raw = patch.object(ip, "RAW", ip.RawStore())
        raw.start()
        self.addCleanup(raw.stop)
        ip.RAW_DIR = os.path.join(self.tmp, "raw")
        self.out, self.asked, self.said = os.path.join(self.tmp, "out"), [], ""

    def run_feed(self, module, publisher, *args, saved=None):
        """The run's exit code. saved: addresses an earlier run kept, for a page the publisher no longer has."""
        def answer(url, body):
            return body, {"url": url, "retrieved_at": "2026-12-25T12:00:00Z", "last_modified": "Wed, 21 Oct 2026 20:19:47 GMT", "file": "", "cached": False}

        def fetch(connector, url, log, offline=False, fresh=False, **how):
            self.asked.append(url)
            if url not in publisher:
                raise ip.SourceGap(f"HTTP 404 for {url}")
            return answer(url, publisher[url])

        def kept(connector, url):
            return answer(url, saved[url]) if url in (saved or {}) else None
        said = io.StringIO()
        with patch.object(ip, "fetch_raw", fetch), patch.object(ip, "raw_cached", lambda c, u: None), patch.object(ip, "raw_saved", kept, create=True), \
                contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(said):
            code = module.main(["--out-dir", self.out, *args])
        self.said = said.getvalue()
        return code

    def table(self, name):
        """(the header's text, the rows as text) of a table the run wrote."""
        path = os.path.join(self.out, name + ".csv")
        with open(path, encoding="utf-8", newline="") as f:
            head = []
            for line in f:
                if not line.startswith("#"):
                    break
                head.append(line)
        return "".join(head), pd.read_csv(path, skiprows=len(head), dtype=str, keep_default_na=False)

    def wrote(self, name):
        return os.path.exists(os.path.join(self.out, name + ".csv"))


# ---- Berkeley Lab: the utility-scale solar data file ----------------------------------------------------------------------------

LBNL = "https://eta-publications.lbl.gov"
OLD_PAGE = LBNL + "/publications/us-utility-scale-solar-2025-data"
OLD_FILE = LBNL + "/sites/default/files/2025-10/2025_utility-scale_solar_data_update.xlsx"
NEW_FILE = LBNL + "/sites/default/files/2026-10/2026_utility-scale_solar_data.xlsm"
WIND_FILE = LBNL + "/sites/default/files/2026-08/wind_data.xlsx"
OLD_WIND_PAGE = LBNL + "/publications/land-based-wind-energy-technology-0"
SOLAR_LIST, WIND_LIST = LBNL + "/research-areas/utility-scale-solar", LBNL + "/research-areas/land-based-wind-market-report"


def book(sheets):
    b = openpyxl.Workbook()
    b.remove(b.active)
    for name, rows in sheets.items():
        s = b.create_sheet(name)
        for r in rows:
            s.append(r)
    out = io.BytesIO()
    b.save(out)
    return out.getvalue()


def link(url, words):
    return f'<a href="{url.replace(LBNL, "")}">{words}</a>'


SOLAR_2025 = link(OLD_PAGE, "U.S. Utility-Scale Solar, 2025 Data Update") + link(OLD_FILE, "Data file")
SOLAR_2026 = link(LBNL + "/publications/us-utility-scale-solar-2026-edition", "U.S. Utility-Scale Solar, 2026 Edition") + link(NEW_FILE, "Data file")
ANOTHER = link(LBNL + "/publications/hybrid-power-plants-2027", "Hybrid Power Plants: 2027 Status") + link(LBNL + "/sites/default/files/2027-08/hybrids.xlsx", "Data file")
SOLAR_2027 = link(LBNL + "/publications/us-utility-scale-solar-2027-edition", "U.S. Utility-Scale Solar, 2027 Edition") + link(LBNL + "/sites/default/files/2027.pdf", "Slides")


def pv_only(year, contracts, also=None):
    """The PV-only sheet of an edition in `year` dollars; contracts: [(day, MW, price)]."""
    rows = [["Levelized PPA prices", None, None, f"{year} $/MWh", f"{also} $/MWh" if also else None], [f"Notes: Prices are levelized, in {year} dollars."],
            ["PPA Execution Date", "Capacity (MW)", "Term (years)"] + PPA.REGIONS + [None, "Hawaii", "West", "Central", "Northeast", "Southeast"]]
    for day, mw, price in contracts:
        r = [day, mw, 20] + [NA] * 10 + [None] + [NA] * 5
        r[3], r[15] = price, price
        rows.append(r)
    return rows


def projects(year, rows):
    """The project sheet of the edition whose values are `year`'s; rows: [{heading: value}]."""
    heads = ["Project Name", "Solar COD", "Latitude", "Longitude", "Solar Capacity MW-AC"] + [h.replace("2024", str(year)) for h in SOLAR.FIELDS]
    heads += [f"{y} Capacity Factor" for y in range(2008, year + 1)]
    return [heads] + [[r.get(h) for h in heads] for r in rows]


def project(eia, name, year, ppa, factor):
    return {"EIA ID": eia, "Project Name": name, "Solar COD": f"{year}-06-30", "State": "TX", "Latitude": "31.5", "Longitude": "-102.1", "Solar Capacity MW-AC": "150",
            "Solar Tech Main": "PV", f"Levelized PV PPA {year}$/MWh": ppa, f"{year} Capacity Factor": factor}


def hybrid(rows):
    """The hybrid sheet; rows: [(day, plant, year added, EIA id, MW, PV price, price)]."""
    out = [[None] * len(HYBRID.HEAD), [h or None for h in HYBRID.HEAD]]
    for day, plant, added, eia, mw, pv, price in rows:
        r = [None] * len(HYBRID.HEAD)
        for i, v in ((2, day), (7, "CA"), (8, plant), (9, added), (10, eia), (11, mw), (13, mw / 2), (24, pv), (28, price)):
            r[i] = v
        out.append(r)
    return out


class SolarDataFile(Feed):
    WIND = book({"Wind PPAs by Plant": [["Levelized wind PPA prices"], ["PPA Execution Date", "Capacity (MW)", "Term (years)", "Region", "Macro Region", "Real 2025$/MWh"],
                                        [dt.datetime(2020, 5, 1), 100, 20, "SPP", "Central", 22.5]]})
    WINDS = link(LBNL + "/publications/land-based-wind-2026", "Land-Based Wind Market Report: 2026 Edition") + link(WIND_FILE, "Data file")
    PV = "PPA Price by Project (PV only)"

    def publisher(self, new, old=None, listed=SOLAR_2027 + SOLAR_2026 + ANOTHER + SOLAR_2025):
        return {SOLAR_LIST: listed.encode(), OLD_PAGE: SOLAR_2025.encode(), OLD_FILE: old or new, NEW_FILE: new,
                WIND_LIST: self.WINDS.encode(), OLD_WIND_PAGE: self.WINDS.encode(), WIND_FILE: self.WIND}

    def test_the_newest_edition_with_a_file_is_read(self):
        old = book({self.PV: pv_only(2024, [(dt.datetime(2023, 3, 2), 50, 30.0)])})
        new = book({self.PV: pv_only(2025, [(dt.datetime(2023, 3, 2), 50, 30.6), (dt.datetime(2026, 4, 1), 80, 41.0)])})
        self.assertEqual(self.run_feed(PPA, self.publisher(new, old)), 0, self.said)
        head, t = self.table("lbnl_ppa_prices")
        solar = t[t.x_technology == "solar"]
        self.assertEqual(sorted(solar.event_date), ["2023-03-02", "2026-04-01"])
        self.assertEqual((set(solar.x_dollar_year), set(solar.source_url)), ({"2025"}, {NEW_FILE}))
        self.assertIn("U.S. Utility-Scale Solar, 2026 Edition", head)
        self.assertIn("Prices are levelized, in 2025 dollars.", head)
        self.assertEqual(t[t.x_technology == "wind"].price.tolist(), ["22.5"])

    def test_a_sheet_of_two_dollar_years_stops(self):
        two = book({self.PV: pv_only(2025, [(dt.datetime(2023, 3, 2), 50, 30.6)], also=2024)})
        self.assertEqual(self.run_feed(PPA, self.publisher(two)), 1)
        self.assertIn("dollar years, not one", self.said)
        self.assertFalse(self.wrote("lbnl_ppa_prices"))

    def test_the_projects_keep_an_earlier_years_columns(self):
        old = book({"Individual_Project_Data": projects(2024, [project("100", "Sun One", 2024, "30.5", "0.24")])})
        new = book({"Individual_Project_Data": projects(2025, [project("100", "Sun One", 2025, "31.1", "0.25"), project("200", "Sun Two", 2025, "40.2", "0.27")])})
        self.assertEqual(self.run_feed(SOLAR, self.publisher(old, old, SOLAR_2025)), 0, self.said)
        _, held = self.table("lbnl_solar_projects")
        self.assertEqual(self.run_feed(SOLAR, self.publisher(new, old)), 0, self.said)
        _, t = self.table("lbnl_solar_projects")
        self.assertEqual(list(t.columns)[:len(held.columns)], list(held.columns))
        self.assertTrue(all(c.startswith("x_") for c in t.columns[len(held.columns):]), list(t.columns))
        one, two = (t.set_index("entity_id").loc[f"lbnl_solar:{i}"] for i in ("100", "200"))
        self.assertEqual((one.ppa_2024_usd_mwh, one.x_ppa_2025_usd_mwh, one.x_cf_2025), ("30.5", "31.1", "0.25"))
        self.assertEqual((two.ppa_2024_usd_mwh, two.x_ppa_2025_usd_mwh, two["name"]), ("", "40.2", "Sun Two"))
        self.assertEqual(set(t.source_url), {NEW_FILE})

    CONTRACTS = [(dt.datetime(2021, m, 1), 100 + m, 30.0 + m) for m in range(1, 5)] + [(dt.datetime(2025, m, 1), 200 + m, 50.0 + m) for m in range(1, 5)]

    def hybrids(self, older):
        """Four rows of the 2025 edition, their PV prices the PV-only ones divided by `older`, and four the 2026 edition added."""
        return book({self.PV: pv_only(2025, self.CONTRACTS), "PV+Battery Hybrid PPA Price": hybrid(
            [(d, f"Plant_{mw}", 2025 if d.year < 2025 else 2026, str(mw), mw, round(p / older, 4) if d.year < 2025 else p, p + 10) for d, mw, p in self.CONTRACTS])})

    def test_the_hybrids_dollar_year_is_each_rows_own(self):
        self.assertEqual(self.run_feed(HYBRID, self.publisher(self.hybrids(1.02))), 0, self.said)
        head, t = self.table("lbnl_hybrid_ppa_prices")
        self.assertEqual(t.groupby(t.event_date.str[:4]).x_dollar_year.unique().map(list).to_dict(), {"2021": ["2024"], "2025": ["2025"]})
        self.assertIn("2026 Edition", head)

    def test_hybrid_prices_far_from_the_pv_only_ones_stop(self):
        self.assertEqual(self.run_feed(HYBRID, self.publisher(self.hybrids(1.3))), 1)
        self.assertIn("not as read", self.said)


# ---- Berkeley Lab: Tracking the Sun ---------------------------------------------------------------------------------------------

class TrackingTheSun(Feed):
    def test_the_newest_edition_of_the_lake_is_read(self):
        top = "https://oedi-data-lake.s3.amazonaws.com/?list-type=2&prefix=tracking-the-sun/"
        publisher = {top + "&delimiter=/": b"<CommonPrefixes><Prefix>tracking-the-sun/2024/</Prefix></CommonPrefixes><CommonPrefixes><Prefix>tracking-the-sun/2025/</Prefix></CommonPrefixes>"}
        for y in ("2024", "2025"):
            key = f"tracking-the-sun/{y}/state=AZ/part-0.parquet"
            publisher[f"{top}{y}/"] = f"<IsTruncated>false</IsTruncated><Key>{key}</Key>".encode()
            publisher["https://oedi-data-lake.s3.amazonaws.com/" + key] = y.encode()

        def frame(content, state):
            y = content.decode()
            return pd.DataFrame([[f"{y}-05-01", 6.0, 21000.0, "RES", -1.0]], columns=TTS.COLS), 1
        with patch.object(TTS, "read_file", frame):
            self.assertEqual(self.run_feed(TTS, publisher), 0, self.said)
        head, t = self.table("lbnl_tracking_the_sun")
        self.assertEqual(set(t.ts_utc), {"2025-01-01T00:00:00Z"})
        self.assertIn("the 2025 public data file", head)


# ---- the Census Bureau: the Quarterly Services Survey ---------------------------------------------------------------------------

def survey(quarters, written="Thursday, 10-Dec-26 09:01:57 EST"):
    """The survey's dataset in the Census Bureau's form: electric power's revenue in the quarters named, 100,000 the first."""
    parts = {"CATEGORIES": ["cat_idx,cat_code,cat_desc,cat_indent", '1,22T,"22: Utilities",0', '2,2211T,"2211: Electric Power",1', '3,22121T,"2212: Gas",1',
                            '4,2213T,"2213: Water",1', '5,518T,"518: Data Processing, Hosting, and Related Services",1'],
             "DATA TYPES": ["dt_idx,dt_code,dt_desc,dt_unit", '1,QREV,"Total Revenue",MLN$'],
             "ERROR TYPES": ["et_idx,err_code,err_desc,err_unit", '1,E_QREV,"Coefficient Of Variation For Total Revenue",PCT'],
             "GEO LEVELS": ["geo_idx,geo_code,geo_desc", '1,US,"U.S. Total"'],
             "TIME PERIODS": ["per_idx,per_name"] + [f"{i},{q}" for i, q in enumerate(quarters, 1)],
             "DATA UPDATED ON": [written] if written else [],
             "DATA": ["per_idx,cat_idx,dt_idx,et_idx,geo_idx,is_adj,val"] + [f"{i},2,1,0,1,0,{100000 + i}" for i in range(1, len(quarters) + 1)]}
    return "\n\n".join("\n".join([k] + v) for k, v in parts.items() if v).encode()


def zipped(files):
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w") as z:
        for name, body in files.items():
            z.writestr(name, body)
    return b.getvalue()


class QuarterlyServices(Feed):
    NEW = "https://www.census.gov/econ_getzippedfile/?programCode=QSS"
    OLD = "https://www2.census.gov/services/qss/2024/qss-mf-24.csv"
    TABLE = "census_qss_utilities_hosting_quarterly"

    def publisher(self, **files):
        return {self.OLD: survey(["Q3-2024", "Q4-2024"]), self.NEW: zipped({"/README": b"read me", **{k + ".csv": v for k, v in files.items()}})}

    def test_the_current_releases_dataset_is_read(self):
        self.assertEqual(self.run_feed(QSS, self.publisher(QSS_mf=survey(["Q3-2024", "Q4-2024", "Q1-2025", "Q3-2026"]))), 0, self.said)
        head, t = self.table(self.TABLE)
        self.assertEqual((t.ts_utc.max(), t.value.astype(float).max(), len(t)), ("2026-07-01T00:00:00Z", 100004e6, 4))
        self.assertEqual((set(t.source), set(t.vintage)), ({"census:qss_benchmark"}, {"2026-12-10T14:01:57Z"}))
        self.assertIn("the release of 2026-12-10", head)

    def test_a_zip_of_two_datasets_or_no_day_stops(self):
        for files in ({"a": survey(["Q3-2026"]), "b": survey(["Q3-2026"])}, {"a": survey(["Q3-2026"], written="")}):
            self.assertEqual(self.run_feed(QSS, self.publisher(**files)), 1)
            self.assertFalse(self.wrote(self.TABLE))


# ---- the Federal Reserve: the G.17 ----------------------------------------------------------------------------------------------

class IndustrialProduction(Feed):
    def release(self, base):
        """Both files of a release whose indexes average 100 in `base`; the years about it are 3 a year away."""
        def lines(code, title, step):
            return [f'"{code}: {title}"'] + [f'"{code}"  {y}  ' + "  ".join(f"{100 + step * (y - base) + (1 if m % 2 else -1):.4f}" for m in range(12)) for y in range(2015, 2026)]
        ip_sa = lines("B50001", "Total index", 1) + lines("G2211A2", "Electric and gas utilities NAICS=2211,2", 3)
        return {FRB.FILES["production"][0]: "\n".join(ip_sa).encode(),
                FRB.FILES["utilization"][0]: b'"G2211A2: Electric and gas utilities NAICS=2211,2"\n"G2211A2"  2025  71.1  71.2'}

    def test_the_header_names_the_base_the_figures_show(self):
        for base in (2017, 2022):
            self.assertEqual(self.run_feed(FRB, self.release(base)), 0, self.said)
            head, t = self.table("frb_utility_output_monthly")
            self.assertIn(f"the G.17 release's base {base} = 100", head)
            self.assertEqual(set(t.unit), {"index", "pct"})

    def test_no_base_year_stops(self):
        self.assertEqual(self.run_feed(FRB, self.release(2030)), 1)
        self.assertIn("base year does not read", self.said)


# ---- EPA: the Toxics Release Inventory ------------------------------------------------------------------------------------------

class ToxicsInventory(Feed):
    FORM = {"YEAR": "2025", "TRIFD": "PLANTX", "DOC_CTRL_NUM": "77", "FACILITY NAME": "PLANT X", "ST": "TX", "INDUSTRY SECTOR CODE": "2211", "INDUSTRY SECTOR": "Electric Utilities",
            "CHEMICAL": "Ammonia", "TRI CHEMICAL/COMPOUND ID": "0007664417", "CSC": "NO", "FORM TYPE": "R", "UNIT OF MEASURE": "Pounds", "TOTAL RELEASES": "120.5",
            "ON-SITE RELEASE TOTAL": "100.5", "OFF-SITE RELEASE TOTAL": "20"}

    def file(self, added):
        """A year's file with EPA's numbering: `added` puts "49. CSC" in, and one more on every number after it."""
        heads = []
        for h in sorted(TRI.KEEP, key=lambda k: int(k.split(".")[0])):
            n, name = int(h.split(".")[0]), h.split(". ", 1)[1]
            if added and n == 49:
                heads.append(("49. CSC", "CSC"))
            heads.append((f"{n + (1 if added and n >= 49 else 0)}. {name}", name))
        return pd.DataFrame([[self.FORM.get(name, "") for _, name in heads]], columns=[h for h, _ in heads])

    def test_a_column_added_moves_no_figure(self):
        url = TRI.URL.format(year=2025)
        for added in (False, True):
            self.assertEqual(self.run_feed(TRI, {url: self.file(added).to_csv(index=False).encode()}, "--first-year", "2025", "--last-year", "2025"), 0, self.said)
            _, t = self.table("epa_tri_energy_releases_annual")
            self.assertEqual(t.set_index("variable").value.astype(float).to_dict(), {"total_releases": 120.5, "on_site_release_total": 100.5, "off_site_release_total": 20.0})
            self.assertEqual((set(t.x_form_type), set(t.unit)), ({"R"}, {"lb"}))

    def test_a_name_given_twice_stops(self):
        d = self.file(False).assign(**{"128. TOTAL RELEASES": "9"})
        self.assertEqual(self.run_feed(TRI, {TRI.URL.format(year=2025): d.to_csv(index=False).encode()}, "--first-year", "2025", "--last-year", "2025"), 1)
        self.assertIn("TOTAL RELEASES", self.said)

    def test_a_form_revised_under_a_new_number_leaves_the_table(self):
        url, years = TRI.URL.format(year=2025), ("--first-year", "2025", "--last-year", "2025")
        first = self.file(True)
        self.assertEqual(self.run_feed(TRI, {url: first.to_csv(index=False).encode()}, *years), 0, self.said)
        revised = first.replace({"77": "78", "120.5": "130.5"})
        self.assertEqual(self.run_feed(TRI, {url: revised.to_csv(index=False).encode()}, *years), 0, self.said)
        head, t = self.table("epa_tri_energy_releases_annual")
        self.assertEqual(t[t.variable == "total_releases"].value.astype(float).tolist(), [130.5])  # not 120.5 beside it
        self.assertIn("1 forms (3 rows) held before are no longer in EPA's files", head)

    def test_the_last_year_is_the_last_epa_has_posted(self):
        last = (dt.date.today() - dt.timedelta(days=638)).year
        self.run_feed(TRI, {}, "--first-year", str(last))
        self.assertEqual(self.asked, [TRI.URL.format(year=last)])


# ---- the NRC: new reactors ------------------------------------------------------------------------------------------------------

class NewReactors(Feed):
    WAS = "/facilities-safety/new-reactors/advanced-reactors/who-were-working-with"
    NOW = "/licensing-applications/new-reactor-licensing/advanced-reactors/who-were-working-with"

    def page(self, who, day):
        rows = "".join(f"<tr><td>{k}:</td><td>{v}</td></tr>" for k, v in (("Who", who), ("What", "Application for a construction permit"), ("When", day), ("Where", "Calhoun County, Texas")))
        return f"<html><head><title>{who} | Nuclear Regulatory Commission</title></head><body><main><table>{rows}</table></main></body></html>".encode()

    def test_a_moved_project_is_found_once_under_its_old_id(self):
        host, was, now = "https://www.nrc.gov", self.WAS + "/advanced-reactor-application-projects", self.NOW + "/advanced-reactor-app-proj"
        # the list as the NRC has it since it moved: every project by its new address, some of them by the old one too
        listing = "".join(f'<li><a href="{h}">{w}</a></li>' for h, w in ((now + "/alpha-energy", "Alpha"), (now + "/unit-1-work-authorization-app", "Unit 1"), (now + "/beta-energy", "Beta"),
                                                                        (was + "/unit-1-work-authorization-application", "Unit 1"), (was + "/alpha-energy", "Alpha")))
        listing = f"<html><body><main><ul>{listing}</ul></main></body></html>".encode()
        pre = ("<html><body><main><table><thead><tr>" + "".join(f"<th>{t}</th>" for t in NRC.TECHNOLOGIES) + "</tr></thead><tbody><tr><td><a href='/x/gamma'>Gamma</a></td>"
               + "<td></td>" * 4 + "</tr></tbody></table></main></body></html>").encode()
        alpha, unit, beta = self.page("Alpha Energy", "March 31, 2025"), self.page("Unit Owner", "April 2, 2025"), self.page("Beta Energy", "October 20, 2026")
        publisher = {host + was: listing, host + now: listing, host + self.WAS + "/pre-application-activities": pre, host + self.NOW + "/pre-app-activities": pre,
                     host + was + "/alpha-energy": alpha, host + now + "/alpha-energy": alpha, host + now + "/beta-energy": beta,
                     host + was + "/unit-1-work-authorization-application": unit, host + now + "/unit-1-work-authorization-app": unit}
        self.assertEqual(self.run_feed(NRC, publisher), 0, self.said)
        _, t = self.table("nrc_new_reactor_applications")
        self.assertEqual(t.event_id.tolist(), ["nrc_app:alpha-energy", "nrc_app:unit-1-work-authorization-application", "nrc_app:beta-energy"])
        self.assertEqual(sorted(self.asked), sorted(host + p for p in (now, now + "/alpha-energy", now + "/unit-1-work-authorization-app", now + "/beta-energy", self.NOW + "/pre-app-activities")))


# ---- DOE: the GRIP grants and the LNG export applications -----------------------------------------------------------------------

class EnergyDepartment(Feed):
    ROW = {"Applicant/Selectee": "Utility A", "Project": "Line B", "Federal Cost Share": "$1,000,000", "Recipient Cost Share": "$2,500,000", "Status": "Awarded", "Round": "Second",
           "program": "Smart Grid Grants", "Locations": "TX", "StateFull": "Texas", "keywords": ""}

    @staticmethod
    def program(second):
        return f"<h3>Second Funding Opportunity</h3><p>On {second}, the Department announced</p><h3>First Funding Opportunity</h3><p>On October 18, 2023, the Department announced</p>".encode()

    def test_a_program_page_taken_down_is_read_from_the_saved_copy(self):
        gone = GRIP.PROGRAMS["Smart Grid Grants"]
        settings = json.dumps({"datatableRows": [self.ROW]})
        publisher = {GRIP.PAGE: f'<html><script type="application/json" data-drupal-selector="drupal-settings-json">{settings}</script></html>'.encode()}
        publisher.update({u: self.program("August 6, 2024") for u in GRIP.PROGRAMS.values() if u != gone})
        self.assertEqual(self.run_feed(GRIP, publisher, saved={gone: self.program("October 18, 2024")}), 0, self.said)
        head, t = self.table("doe_grip_selections")
        self.assertEqual((t.event_date.tolist(), t.x_dates_from.tolist()), (["2024-10-18"], [gone]))
        self.assertIn("The Smart Grid Grants page is gone from DOE's site (HTTP 404)", head)
        os.remove(os.path.join(self.out, "doe_grip_selections.csv"))
        self.assertEqual(self.run_feed(GRIP, publisher), 1)  # no copy: no date is guessed
        self.assertFalse(self.wrote("doe_grip_selections"))

    def test_the_lng_list_is_asked_where_it_now_is(self):
        self.assertEqual(self.run_feed(LNG, {}), 1)
        self.assertEqual(self.asked, ["https://www.energy.gov/hgeo/articles/summary-lng-export-applications-lower-48-states"])


# ---- NOAA: the climate divisions ------------------------------------------------------------------------------------------------

class ClimateDivisions(Feed):
    def test_the_folder_is_asked_where_it_now_is(self):
        folder = "https://www.ncei.noaa.gov/monitoring-content/data/us/climdiv/monthly/current/"

        def line(element, year, value):
            return f"0410{element}{year}" + f"{value:7.2f}" * 12
        names = {"climdiv-tmpcst-v1.0.0-20261207": line("02", "2025", 60.5), "climdiv-pcpnst-v1.0.0-20261207": line("01", "2025", 2.5),
                 "climdiv-norm-tmpcst-v1.0.0-20261207": line("02", "0031", 59.0), "climdiv-norm-pcpnst-v1.0.0-20261207": line("01", "0031", 2.25)}
        publisher = {folder + n: body.encode() for n, body in names.items()}
        publisher[folder] = "".join(f'<a href="{n}">{n}</a>' for n in names).encode()
        self.assertEqual(self.run_feed(CLIMDIV, publisher), 0, self.said)
        _, t = self.table("noaa_climdiv_state_monthly")
        self.assertEqual((len(t), set(t.entity), set(t.vintage)), (24, {"noaa_climdiv:041"}, {"2026-12-07T00:00:00Z"}))



# ---- NOAA: the weather of EIA's regions -----------------------------------------------------------------------------------------

class RegionWeather(Feed):
    """Two stations of one region, five hours behind UTC, held to 7 November 2026 14:00; the data service answers to the 9th."""
    PEOPLE = {"111111-00001": 600, "222222-00002": 400}
    HOURS, REGIONS = "noaa_region_station_hourly_2026", "region_weather_hourly"

    @staticmethod
    def celsius(wban, hour):
        return 10 + hour.hour / 2 + (1 if wban == "00002" else 0)

    def hold(self, name, rows):
        os.makedirs(self.out, exist_ok=True)
        with open(os.path.join(self.out, name + ".csv"), "w", encoding="utf-8", newline="") as f:
            f.write("# held\n")
            pd.DataFrame(rows).to_csv(f, index=False, lineterminator="\n")

    def setUp(self):
        super().setUp()
        self.silent, self.warmer = {"00001": {"2026-11-08T10:00:00Z", "2026-11-08T11:00:00Z"}, "00002": {f"2026-11-09T0{h}:00:00Z" for h in range(1, 6)}}, 0
        hours = [(h, h.strftime("%Y-%m-%dT%H:%M:%SZ")) for h in pd.date_range("2026-10-01T00:00:00Z", "2026-11-07T14:00:00Z", freq="h")]
        same = {"variable": "temperature_f", "unit": "degF", "freq": "PT1H"}
        rows = [{"entity": "noaa:" + s, "variable": "temperature_f", "ts_utc": ts, "value": round(self.celsius(s[-5:], h) * 1.8 + 32, 2), "unit": "degF", "freq": "PT1H",
                 "source": "noaa:lcd_v2"} for h, ts in hours for s in self.PEOPLE]
        rows[0]["value"] = 99.99  # 1 October, before the days read again: stays as held
        self.late = "2026-10-20T05:00:00Z"  # a report that had not come in when the table was made
        self.hold(self.HOURS, [r for r in rows if (r["entity"], r["ts_utc"]) != ("noaa:222222-00002", self.late)])
        self.hold(self.REGIONS, [{"entity": "eia930:NY", "ts_utc": ts, "value": 50.0, "source": "erw:region_weather_hourly", "x_stations": 2, **same} for _, ts in hours if ts != self.late])
        self.hold("noaa_region_stations", [{"node": s, "x_region": "NY", "x_population_2025": n, "x_lst_offset": -5} for s, n in self.PEOPLE.items()])

    def answer(self, url, timeout=0):
        self.asked.append(url)
        q = dict(p.split("=", 1) for p in url.split("?")[1].split("&"))
        lines = ["STATION,DATE,REPORT_TYPE,HourlyDryBulbTemperature,HourlyDewPointTemperature"]
        for t in pd.date_range(q["startDate"], q["endDate"], freq="h") + pd.Timedelta(minutes=53):  # local standard time, seven minutes before the hour
            hour = t + pd.Timedelta(minutes=7, hours=5)
            if hour.strftime("%Y-%m-%dT%H:%M:%SZ") not in self.silent[q["stations"][-5:]]:
                lines.append(f'{q["stations"]},{t:%Y-%m-%dT%H:%M:%S},FM-15,{self.celsius(q["stations"][-5:], hour) + self.warmer:.1f},5.0')
        return "\n".join(lines).encode()

    def extend(self):
        with patch.object(REGION, "get", self.answer), patch.object(REGION, "END", dt.date(2026, 11, 9)):
            return self.run_feed(REGION, {}, "--extend")

    def test_the_newest_hours_join_the_held_ones(self):
        self.assertEqual(self.extend(), 0, self.said)
        self.assertEqual(len(self.asked), 2)  # one a station
        _, h = self.table(self.HOURS)
        _, r = self.table(self.REGIONS)
        h["value"], r["value"] = h.value.astype(float), r.value.astype(float)
        one, two = (h[h.entity == "noaa:" + s].set_index("ts_utc").value for s in self.PEOPLE)
        self.assertEqual((one["2026-10-01T00:00:00Z"], one.index.max(), two[self.late]), (99.99, "2026-11-10T05:00:00Z", round(13.5 * 1.8 + 32, 2)))
        self.assertEqual((one["2026-11-08T10:00:00Z"], "2026-11-09T03:00:00Z" in two.index), (59.0, False))  # two hours between measured ones, and five
        r = r.set_index("ts_utc").value
        self.assertEqual((r["2026-10-01T00:00:00Z"], r["2026-11-09T12:00:00Z"]), (50.0, round((16 + 0.4) * 1.8 + 32, 2)))  # as held; the mean by population
        self.assertEqual(("2026-11-09T03:00:00Z" in r.index, self.late in r.index, r.index.is_unique, r.index.is_monotonic_increasing), (False, True, True, True))

    def test_a_station_held_for_an_hour_is_not_judged_by_it(self):
        path = os.path.join(self.out, self.HOURS + ".csv")
        t = pd.read_csv(path, skiprows=1, dtype=str)
        t = t[(t.entity != "noaa:222222-00002") | (t.ts_utc < "2026-10-08") | (t.ts_utc == "2026-10-15T09:00:00Z")]
        t.loc[(t.entity == "noaa:222222-00002") & (t.ts_utc == "2026-10-15T09:00:00Z"), "value"] = "1.23"
        self.hold(self.HOURS, t)
        self.assertEqual(self.extend(), 0, self.said)
        h = self.table(self.HOURS)[1].set_index(["entity", "ts_utc"]).value.astype(float)
        self.assertEqual(h["noaa:222222-00002", "2026-10-15T09:00:00Z"], round(15.5 * 1.8 + 32, 2))

    def test_hours_that_no_longer_read_the_same_are_not_joined(self):
        self.warmer = 5
        before = self.table(self.HOURS)[1]
        self.assertEqual(self.extend(), 1)
        self.assertIn("read the same today", self.said)
        self.assertTrue(before.equals(self.table(self.HOURS)[1]))

    def test_a_station_silent_all_this_while_stops_nothing(self):
        t = self.table(self.HOURS)[1]
        self.hold(self.HOURS, t[(t.entity != "noaa:222222-00002") | (t.ts_utc < "2026-10-05")])
        self.silent["00002"] = {h.strftime("%Y-%m-%dT%H:%M:%SZ") for h in pd.date_range("2026-10-01", "2026-11-11", freq="h")}
        self.assertEqual(self.extend(), 0, self.said)
        h = self.table(self.HOURS)[1]
        self.assertEqual(h.groupby("entity").ts_utc.max().to_dict(), {"noaa:111111-00001": "2026-11-10T05:00:00Z", "noaa:222222-00002": "2026-10-04T23:00:00Z"})


if __name__ == "__main__":
    unittest.main()
