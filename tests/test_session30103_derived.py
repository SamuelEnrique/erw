"""Session 30103 (chain 970): the derived tables built once, made able to be rebuilt by the nightly refresh
(warehouse/refresh_due.py). generator_pipeline_by_grid keeps the months the table already holds and takes a move only
from the workbook of the month directly before; price_years puts its trial's table in place and never writes through the
link the refresh leaves there; mix_stress takes a source EIA's file begins to give within a year (New York's solar,
November 2026) from the next year on. And two connectors: abs_suriname_electricity takes the newest edition on ABS's list,
statcan_energy_balance keeps the id of a fuel Statistics Canada renamed. Small tables, pages and workbooks written here;
no request, no key, nothing of warehouse/output."""
import importlib.util
import io
import os
import tempfile
import unittest
import zipfile
from unittest import mock

import numpy as np
import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DASHES = (chr(0x2013), chr(0x2014))


def load(name, folder="derived"):
    spec = importlib.util.spec_from_file_location(name + "_30103", os.path.join(ROOT, "warehouse", folder, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def planned(rows, vintage):
    return pd.DataFrame([dict(plant_id=p, generator_id=g, balancing_authority=ba, state=st, energy_source=fuel, eia_status=status,
                              planned_operation_date=f"{year}-06-01", nameplate_mw=mw, name="A plant", operator="An owner", vintage=vintage)
                         for p, g, ba, st, fuel, status, year, mw in rows])


NOVEMBER = [("3", "A", "PJM", "VA", "MWH", "P", 2027, "20.0"), ("5", "A", "ERCO", "TX", "SUN", "P", 2028, "75.0")]
OCTOBER = [("1", "A", "ERCO", "TX", "SUN", "U", 2026, 100.0), ("3", "A", "PJM", "VA", "MWH", "P", 2026, 20.0)]


def workbook(path, rows, operating):
    """A generator workbook of EIA's shape: a title line, then the headings, on the Planned and Operating sheets."""
    import openpyxl
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Planned"
    ws.append(["Inventory of Planned Generators"])
    ws.append(["Entity Name", "Plant ID", "Plant Name", "Plant State", "Generator ID", "Nameplate Capacity (MW)", "Energy Source Code",
               "Status", "Planned Operation Year", "Balancing Authority Code"])
    for p, g, ba, st, fuel, status, year, mw in rows:
        ws.append(["An owner", int(p), "A plant", st, g, mw, fuel, f"({status}) in EIA's words", year, ba])
    op = wb.create_sheet("Operating")
    op.append(["Inventory of Operating Generators"])
    op.append(["Plant ID", "Generator ID"])
    for p, g in operating:
        op.append([int(p), g])
    os.makedirs(os.path.dirname(path), exist_ok=True)
    wb.save(path)


class ThePipelineKeepsItsMonths(unittest.TestCase):
    """EIA's next list replaces the snapshot tables, so a month's cells and moves are nowhere else once it has come."""

    def setUp(self):
        self.m = load("generator_pipeline_by_grid")
        self.d = tempfile.TemporaryDirectory()
        self.out, self.raw = os.path.join(self.d.name, "output"), os.path.join(self.d.name, "raw")
        os.makedirs(self.out)
        os.makedirs(self.raw)
        self.put("eia860m_planned_generators", planned(NOVEMBER, "2026-11"))
        self.put("eia860m_operating_generators", pd.DataFrame([dict(plant_id="1", generator_id="A", vintage="2026-11")]))
        # what the table holds: September's cell, the move into it from August, and one written for November before
        h = [("eia860m_pipeline:ERCO:TX:WND:P:2027", "planned_mw", "2026-09", 50.0, "MW", ""),
             ("eia860m_pipeline:US", "entered_count", "2026-09", 3.0, "count", "2026-08"),
             ("eia860m_pipeline:ERCO:TX:WND:P:2027", "planned_mw", "2026-11", 9.0, "MW", "")]
        self.held = pd.DataFrame([dict(entity=e, variable=v, ts_utc=f"{mon}-01T00:00:00Z", value=x, unit=u, freq="P1M", geo="US", market="", node="",
                                       source=self.m.SOURCE, source_url="", retrieved_at="2026-11-06T08:20:13Z", vintage=mon, x_ba="", x_state="",
                                       x_energy_source="", x_status="", x_planned_year="", x_from_vintage=f) for e, v, mon, x, u, f in h])[self.m.COLS]

    def tearDown(self):
        self.d.cleanup()

    def put(self, name, frame):
        with open(os.path.join(self.out, name + ".csv"), "w", encoding="utf-8", newline="") as f:
            f.write("# a test table\n")
            frame.to_csv(f, index=False, lineterminator="\n")

    def book(self, month, rows=OCTOBER, operating=()):
        workbook(os.path.join(self.raw, "20261101T000000Z", f"20261101T000001.000000Z_00004_{month}_generator2026.xlsx"), rows, operating)

    def build(self):
        return self.m.build(self.out, self.raw, stamp="2026-12-25T00:00:00Z")

    def test_a_month_already_held_stays_as_it_was_written(self):
        self.put(self.m.NAME, self.held)
        t, info = self.build()
        september = t[t["vintage"] == "2026-09"]
        self.assertEqual(sorted(zip(september["variable"], september["value"])), [("entered_count", 3.0), ("planned_mw", 50.0)])
        self.assertEqual(set(september["retrieved_at"]), {"2026-11-06T08:20:13Z"})
        self.assertEqual(info["kept"], ["2026-09"])

    def test_this_month_is_made_anew(self):
        self.put(self.m.NAME, self.held)
        t, _ = self.build()
        now = t[(t["vintage"] == "2026-11") & (t["variable"] == "planned_mw")]
        self.assertEqual(dict(zip(now["entity"], now["value"])), {"eia860m_pipeline:ERCO:TX:SUN:P:2028": 75.0, "eia860m_pipeline:PJM:VA:MWH:P:2027": 20.0})
        self.assertEqual(set(now["retrieved_at"]), {"2026-12-25T00:00:00Z"})
        self.assertFalse(t.duplicated(["entity", "variable", "ts_utc"]).any())

    def test_an_older_workbook_gives_no_move(self):
        self.book("august")
        self.assertEqual(self.m.earlier("2026-11", self.raw), (None, None))
        t, info = self.build()
        self.assertTrue(t[t["x_from_vintage"] != ""].empty)
        self.assertNotIn("moves", info)

    def test_the_month_before_gives_the_moves_and_its_own_cells(self):
        self.book("october", operating=())
        self.put(self.m.NAME, self.held)
        t, info = self.build()
        us = t[(t["entity"] == "eia860m_pipeline:US") & (t["vintage"] == "2026-11") & t["variable"].str.endswith("_count")]
        self.assertEqual(dict(zip(us["variable"], us["value"])),
                         {"entered_count": 1, "online_count": 1, "left_count": 0, "status_moved_count": 0, "slipped_count": 1})
        self.assertEqual(set(us["x_from_vintage"]), {"2026-10"})
        self.assertEqual(sorted(set(t["vintage"])), ["2026-09", "2026-10", "2026-11"])
        # the same month built again without that workbook: the moves already written stay
        self.put(self.m.NAME, t)
        for base, _, files in os.walk(self.raw):
            for f in files:
                os.remove(os.path.join(base, f))
        again, _ = self.build()
        self.assertEqual(len(again), len(t))
        self.assertEqual(sorted(again["variable"]), sorted(t["variable"]))

    def test_the_first_month_of_a_year(self):
        self.assertEqual(self.m.month_before("2027-01"), "2026-12")

    def test_the_header_says_which_months(self):
        self.put(self.m.NAME, self.held)
        trial = os.path.join(self.d.name, "trial")
        saved = {k: getattr(self.m.ip, k) for k in ("OUT_DIR", "LOG_DIR", "RAW_DIR", "METADATA_DIR", "STATUS_DIR")}
        try:
            self.m.ip.OUT_DIR = self.out
            with mock.patch.object(self.m, "earlier", lambda before, raw=None: (None, None)):
                self.assertEqual(self.m.main(["--out-dir", trial]), 0)
        finally:
            for k, v in saved.items():
                setattr(self.m.ip, k, v)
        with open(os.path.join(trial, self.m.NAME + ".csv"), encoding="utf-8") as f:
            head = [line for line in f if line.startswith("#")]
        self.assertTrue(any("kept as earlier builds of this table wrote them: 2026-09." in line for line in head), head)
        self.assertTrue(any(line.startswith("# Moves 2026-10 to 2026-11: none, the workbook of the month before is not held.") for line in head), head)


class PriceYearsPutsItsTableInPlace(unittest.TestCase):
    """The refresh links the held table into the trial's folder: a table opened there to write would be the held one."""

    def test_the_held_table_is_not_written_through(self):
        m = load("price_years")
        res = dict(rows=[dict(entity="ercot:HB_HUBAVG", tool="battery", config="foresight_4h", window="last_12", kind="last_12", grid="ercot", node="HB_HUBAVG",
                              value=71.25, unit="USD/kW-year", leftOut=[], months=12, complete=True, **{"from": "2025-11", "to": "2026-10"})],
                   proofs=[], inputs=dict(snapshot="2026-11-01", datacenter="2026-11-01"))
        with tempfile.TemporaryDirectory() as d:
            out, logs = os.path.join(d, "stage"), os.path.join(d, "logs")
            os.makedirs(out)
            held = os.path.join(d, "held.csv")
            with open(held, "w", encoding="utf-8") as f:
                f.write("# the held table\nentity\n")
            os.link(held, os.path.join(out, m.NAME + ".csv"))
            saved = m.ip.LOG_DIR
            try:
                m.ip.LOG_DIR = logs
                with mock.patch.object(m, "compute", lambda log=print: (res, {"ercot": {"uri": ["2021-02-15"]}}, {"ercot": "a test"})):
                    self.assertEqual(m.main(["--out-dir", out]), 0)
            finally:
                m.ip.LOG_DIR = saved
            with open(held, encoding="utf-8") as f:
                self.assertEqual(f.read(), "# the held table\nentity\n")
            with open(os.path.join(out, m.NAME + ".csv"), encoding="utf-8") as f:
                self.assertIn("battery_foresight_4h_last_12", f.read())
            self.assertEqual(os.listdir(out), [m.NAME + ".csv"])


class ASourceThatBeginsWithinAYear(unittest.TestCase):
    """mix_stress: zeros before the file first gives a source are hours not reported, and stand against no capacity."""

    def rows(self, first_day_of_solar):
        m = load("mix_stress")
        index = pd.date_range("2026-01-01T05:00:00Z", periods=24 * 59, freq="h")      # January and February, New York's time
        local = index.tz_convert("America/New_York")
        x = pd.DataFrame({"demand": 1000.0 + 10.0 * local.hour, "wind": 300.0}, index=index)
        x["solar"] = np.where((local.hour >= 8) & (local.hour < 16) & (local.dayofyear >= first_day_of_solar), 200.0, 0.0)
        x["coal"], x["nuclear"], x["hydro"], x["storage"] = 0.0, 200.0, 0.0, 0.0
        x["natural_gas"] = x["demand"] - x["wind"] - x["solar"] - 200.0
        x["other"] = (np.arange(len(x)) % 2) * 0.5                                     # no hour repeats the one before
        x["net_generation"] = x[m.mp.SOURCES].sum(axis=1)
        x["interchange"], x["side"], x["held"] = 0.0, "eia930", True
        x["day"], x["month"], x["hour"] = local.strftime("%Y-%m-%d"), local.strftime("%Y-%m"), local.hour
        caps = {("NYIS", k): pd.Series(v, index=["2026-01", "2026-02"]) for k, v in (("wind", 1000.0), ("solar", 3000.0))}
        none = pd.Series(dtype=float)
        said = []
        return {r["variable"]: r["value"] for r in m.grid_rows("nyiso", x, caps, none, none, "t", said.append)}, said

    def test_its_zeros_before_are_not_set_against_its_capacity(self):
        t, said = self.rows(first_day_of_solar=40)                                     # 9 February
        self.assertEqual((t["wind_reported"], t["solar_reported"]), (1, 0))
        self.assertEqual(t["wind_solar_capacity_mw"], 1000.0)
        self.assertEqual(t["calm_hours"], 0)                                           # 300 MW of 1,000, every hour
        self.assertFalse([k for k in t if k.startswith(("tight_solar", "capacity_solar"))])
        self.assertTrue(any("solar is first above zero in 2026-02" in s for s in said))

    def test_a_source_given_from_the_first_month_counts_as_before(self):
        t, said = self.rows(first_day_of_solar=1)
        self.assertEqual((t["wind_reported"], t["solar_reported"]), (1, 1))
        self.assertEqual(t["wind_solar_capacity_mw"], 4000.0)
        self.assertEqual(t["calm_hours"], 59 * 16)                                     # the dark hours: 300 MW of 4,000
        self.assertIn("tight_solar_mw", t)
        self.assertFalse(any("first above zero" in s for s in said))


def edition(day, title, address):
    return (f'<tr class="row-2 even">\n\t<td class="column-1">{day}</td><td class="column-2"></td><td class="column-3">{title}</td><td class="column-4">Lucht en  Afval</td>'
            f'<td class="column-5"><a href="{address}">download</a></td><td class="column-6">Milieustatistieken / <br />\nKlimaat </td>\n</tr>\n')


FILES = "https://statistics-suriname.org/wp-content/uploads/"
LISTED = [edition("17/12/26", "ABS 12e Milieustatistieken publicatie / 12th Environment Statistics Publication", FILES + "2026/12/twelve.pdf"),
          edition("24/08/26", "Milieu Statistieken /Environment Statistics", FILES + "2026/08/updates.docx"),
          edition("31/12/24", "11e  Milieu Statistieken Publicatie / 11th Environment Statistics Publication", FILES + "2024/12/eleven.pdf"),
          edition("31/08/23", "Climate Change Statistics and Indicators (2023)", FILES + "2023/08/climate.pdf")]


class SurinamesNextEdition(unittest.TestCase):
    """abs_suriname_electricity: the newest edition on ABS's own list, its tables by their words (figures made up here)."""

    def setUp(self):
        self.m = load("abs_suriname_electricity", "connectors")

    def test_the_newest_numbered_edition_is_taken(self):
        page = "".join(["<table>"] + LISTED + ["</table>"]).encode()
        self.assertEqual(self.m.newest(page), (12, "2026-12-17", FILES + "2026/12/twelve.pdf"))
        self.assertEqual(self.m.newest("".join(LISTED[1:]).encode()), (11, "2024-12-31", FILES + "2024/12/eleven.pdf"))

    def test_a_list_that_does_not_say_which_stops_the_run(self):
        twice = LISTED + [edition("18/12/26", "12e Milieustatistieken publicatie", FILES + "2026/12/another.pdf")]
        for page in ("<html>no list today</html>", "".join(twice)):
            with self.assertRaises(RuntimeError):
                self.m.newest(page.encode())

    def test_the_tables_are_found_by_their_words(self):
        years = "2025 2026"
        texts = [["Tabel 7.3: Elektriciteitsvraag (kWh), 2025-2026", "Table 7.3: Electricity Demand (kWh), 2025-2026", "Categorie/ Category " + years,
                  "Huishoudens/ Residential 600,000,000 700,000,500", "Bedrijven/Commercial 200,000,000 200,000,000", "Industrieel/Industrial 400,000,000 450,000,000",
                  "Anders/Other 20,000,000 25,000,000", "Totaal/Total 1,220,000,000 1,375,000,500", "Bron: N.V. EnergieBedrijven Suriname/ Source: Suriname Energy Company"],
                 ["Tabel 7.10: Geselecteerde energiedata van EnergieBedrijven Suriname (EBS), 2025-2026", years, "Billion 1,300 1,400",
                  "Net Consumptie/ Net Consumption 1,200 1,350", "Bron/Source: N.V. EnergieBedrijven Suriname/ Suriname Energy Company"],
                 ["Tabel 7.11: Elektriciteitsopwekking door Staatsolie Maatschappij Suriname, 2025-2026", "2025# 2026", "Energie productie/ Energy production", "MWh 460 1,404",
                  "Tout Lui Faut Thermal Power Plant t.b.v. EBS/", "GWh 300 250", "Afobaka Hydro Operations t.b.v. EPAR (EBS)/", "GWh 900 1,050", "Bron/Source: Staatsolie"]]
        t = self.m.parse_texts(texts, dict(source="s", source_url="u", retrieved_at="r", vintage="v"))
        got = {(e, v, ts[:4]): (x, no) for e, v, ts, x, no in zip(t["entity"], t["variable"], t["ts_utc"], t["value"], t["x_table"])}
        self.assertEqual(len(t), 10 + 4 + 6)                                           # and no row of a capacity table this edition has not
        self.assertEqual(got[("abs_sr:ebs:residential", "demand", "2026")], (700000.5, "7.3"))
        self.assertEqual(got[("abs_sr:ebs", "net_generation", "2026")], (1400000.0, "7.10"))
        self.assertEqual(got[("abs_sr:staatsolie:saramacca_backup", "generation", "2026")], (1404.0, "7.11"))
        self.assertEqual(got[("abs_sr:staatsolie:afobaka_hydro", "generation", "2026")], (1050000.0, "7.11"))
        for k in range(3):                                                             # each of the three must be there
            with self.assertRaises(RuntimeError):
                self.m.parse_texts(texts[:k] + texts[k + 1:], dict(source="s", source_url="u", retrieved_at="r", vintage="v"))


class APeakAgainstACapacityReadLater(unittest.TestCase):
    """grid_peak_vs_capacity: on 26 December 2026 the rows made with November's generators still bore the date the peaks were
    read, 4 October, and the live set refused them as older than its own of August's generators."""

    def test_the_later_of_the_two_reads_dates_the_rows(self):
        m = load("grid_peak_vs_capacity")
        def dates(peak_read, list_read):
            peaks = pd.DataFrame([dict(entity=f"eia930:{ba}", variable="peak_demand_mw", ts_utc="2025-01-01T00:00:00Z", value="100", retrieved_at=peak_read,
                                       x_at="2025-07-01T21:00:00Z") for ba in m.GRIDS.values()])
            gens = pd.DataFrame([dict(state="TX", balancing_authority=ba, net_summer_mw="150", operating_year="2020", energy_source="NG", vintage="2026-11",
                                      retrieved_at=list_read) for ba in m.GRIDS.values()])
            return set(m.build(peaks, gens, "u")["retrieved_at"])
        self.assertEqual(dates("2026-10-04T17:15:46Z", "2026-12-25T15:42:12Z"), {"2026-12-25T15:42:12Z"})
        self.assertEqual(dates("2027-01-03T16:39:26Z", "2026-12-25T15:42:12Z"), {"2027-01-03T16:39:26Z"})


class AFuelStatisticsCanadaRenamed(unittest.TestCase):
    """statcan_energy_balance: the same vectors under a longer name since the file of 10 November 2026."""

    def test_it_keeps_the_id_it_is_held_under(self):
        m = load("statcan_energy_balance", "connectors")
        lines = ["REF_DATE,GEO,DGUID,Fuel type,Supply and demand characteristics,UOM,UOM_ID,SCALAR_FACTOR,SCALAR_ID,VECTOR,COORDINATE,VALUE,STATUS,SYMBOL,TERMINATED,DECIMALS"]
        for fuel in ("Primary electricity, hydro, nuclear, and other renewables", "Secondary electricity, thermal"):
            lines.append(f'2025,Alberta,,"{fuel}",Production,Terajoules,283,units,0,v1,1.1.1,3600,,,,0')
        b = io.BytesIO()
        with zipfile.ZipFile(b, "w") as z:
            z.writestr("25100029.csv", "\n".join(lines))
            z.writestr("25100029_MetaData.csv", "meta")
        out = m.parse(b.getvalue(), {}, {})
        self.assertEqual([r["entity"] for r in out], ["statcan_eb:ab:primary_electricity_hydro_and_nuclear", "statcan_eb:ab:secondary_electricity_thermal"])
        self.assertEqual(out[0]["x_fuel"], "Primary electricity, hydro, nuclear, and other renewables")      # the publisher's words of the day


class TheFilesOfThisSession(unittest.TestCase):
    def test_no_dash(self):
        for f in ("derived/generator_pipeline_by_grid", "derived/price_years", "derived/mix_stress", "derived/grid_peak_vs_capacity", "connectors/abs_suriname_electricity", "connectors/statcan_energy_balance"):
            with open(os.path.join(ROOT, "warehouse", *(f + ".py").split("/")), encoding="utf-8") as h:
                text = h.read()
            self.assertFalse([d for d in DASHES if d in text], f)


if __name__ == "__main__":
    unittest.main()
