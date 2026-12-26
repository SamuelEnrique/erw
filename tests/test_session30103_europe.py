"""Session 30103 (chain 970): five European feeds that go on following their publishers.

Energy Research Warehouse (ERW). Pages, workbooks and files built here (made up for the test, not the publishers'):
  DESNZ's regional electricity and gas consumption: the newest workbook the GOV.UK page links is the one read, whichever edition
    that is, and the files beside it (.ods, not weather corrected, distributions, strategic authorities) are not taken for it;
  Statistics Austria's energy balances: the newest edition found by the words of its link; the years taken from the file; the
    2025 edition's layout (a title and its years in one row, other words, a dot for no figure) read to the ids and nodes held; the
    waste that stands in the fuelwood row put back only while the file's own Fuelwood sheet says so;
  Eurostat's nuclear facilities: a newest year of zeros alone is not there yet;
  Eurostat's electricity consumption: a value Eurostat withdraws leaves the table.
No network, no key, no table of warehouse/output.

    python -m unittest tests.test_session30103_europe -v
"""

import io
import os
import shutil
import sys
import tempfile
import unittest
from unittest import mock

import openpyxl
import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import desnz_subnational_consumption as ELE  # noqa: E402
import desnz_subnational_gas_consumption as GAS  # noqa: E402
import eurostat_electricity_consumption as CONS  # noqa: E402
import eurostat_nuclear_facilities as NUC  # noqa: E402
import iso_prices as ip  # noqa: E402
import statat_energy_balance as AT  # noqa: E402

MEDIA = "https://assets.publishing.service.gov.uk/media/"
REGIONS = ["North East", "North West", "Yorkshire and The Humber", "East Midlands", "West Midlands", "East", "London", "South East",
           "South West"]
DASH = chr(0x2013)      # the en dash of Statistics Austria's titles


def read(path):
    return pd.read_csv(path, comment="#", dtype={"entity": str, "variable": str}, keep_default_na=False)


class Run(unittest.TestCase):
    """A connector's main() run into a temporary folder, on files served here."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        for name in ("OUT_DIR", "LOG_DIR", "RAW_DIR", "METADATA_DIR", "STATUS_DIR"):
            self.addCleanup(setattr, ip, name, getattr(ip, name))
        for name in ("dir", "manifest"):
            self.addCleanup(setattr, ip.RAW, name, getattr(ip.RAW, name))
        self.addCleanup(setattr, AT, "YEARS", AT.YEARS)
        ip.RAW_DIR = os.path.join(self.tmp, "raw")

    def run_main(self, module, serve, *args):
        """The table main() wrote, its header, and the addresses it asked, in order."""
        asked = []

        def fetch(connector, url, log, **kw):
            asked.append(url)
            return serve(url), {"retrieved_at": "2026-12-25T00:00:00Z"}
        with mock.patch.object(ip, "fetch_raw", fetch), mock.patch("sys.stdout", io.StringIO()):
            self.assertEqual(module.main([*args, "--out-dir", self.tmp]), 0)
        path = os.path.join(self.tmp, module.NAME + ".csv")
        with open(path, encoding="utf-8") as f:
            head = "".join(x for x in f if x.startswith("#"))
        return read(path), head, asked


# ---- DESNZ ------------------------------------------------------------------------------------------------------------------

def release_page(kind, *editions):
    """A GOV.UK release page: the workbook of each edition, and the files that stand beside it."""
    names = [f"Subnational_{kind}_consumption_statistics_2005-{y}.xlsx" for y in editions]
    names += [f"Subnational_{kind}_consumption_statistics_2005-2031.ods", f"Domestic_{kind}_distribution_2015-2031.xlsx",
              f"Subnational_{kind}_consumption_statistics_non_weather_corrected_2015-2031.xlsx",
              f"Strategic_authority_{kind}_2015-2031.xlsx"]
    return "".join(f'<a class="govuk-link" href="{MEDIA}{i:024x}/{n}">{n}</a>\n' for i, n in enumerate(names))


def workbook(last, notes):
    """An edition of the years 2023 to `last`: Great Britain's GWh say which edition they are of."""
    wb = openpyxl.Workbook()
    wb.active.title = "Cover sheet"
    more = ["Notes"] if notes else []
    for y in range(2023, last + 1):
        ws = wb.create_sheet(str(y))
        ws.append(["Code", "Country or region", "Local authority"] + more
                  + ["Number of meters (thousands): All meters", "Total consumption (GWh): All meters"])
        for area, meters, gwh in [("Great Britain (inc unallocated)", 40, last), ("England", 27, 90)] + [(r, 3, 10) for r in REGIONS]:
            ws.append(["K", area, "All local authorities"] + [None] * len(more) + [meters, gwh])
    f = io.BytesIO()
    wb.save(f)
    return f.getvalue()


class Desnz(Run):
    CASES = ((ELE, "electricity", False, "desnz_sub", "desnz:subnational_electricity_consumption_2005_2024"),
             (GAS, "gas", True, "desnz_subgas", "desnz:subnational_gas_consumption_2005_2024"))

    def test_the_newest_edition_on_the_page(self):
        for module, kind, *_ in self.CASES:
            for editions in ((2024, 2025), (2026, 2025)):
                url = module.link_of(release_page(kind, *editions))
                self.assertTrue(url.endswith(f"/Subnational_{kind}_consumption_statistics_2005-{max(editions)}.xlsx"), url)

    def test_no_single_newest_edition_stops(self):
        for module, kind, *_ in self.CASES:
            for editions in ((), (2025, 2025)):                              # none; two files of the newest year
                with self.assertRaises(RuntimeError):
                    module.link_of(release_page(kind, *editions))

    def test_main_reads_what_the_page_links(self):
        for module, kind, notes, prefix, source in self.CASES:
            def serve(url):
                return release_page(kind, 2024, 2025).encode() if url == module.PAGE else workbook(int(url[-9:-5]), notes)
            t, head, asked = self.run_main(module, serve, "--fresh")
            self.assertEqual(t.ts_utc.max(), "2025-01-01T00:00:00Z")
            gb = t[(t.entity == f"{prefix}:great_britain_inc_unallocated:consumption_total")].set_index("ts_utc").value
            self.assertEqual(gb["2023-01-01T00:00:00Z"], 2025000.0)          # the newest edition's figure of an old year
            self.assertEqual(asked[0], module.PAGE)
            self.assertEqual(set(t.source_url), {asked[1]})
            self.assertEqual(set(t.source), {source})                        # the id stays, though it names the first edition
            self.assertIn("2023 to 2025", head)
            self.assertNotIn("2024", head.replace(source, ""))


# ---- Statistics Austria -----------------------------------------------------------------------------------------------------

def balance(last=2025, new=True, wood=8.0, years=None, extra=None):
    """The Electricity sheet's rows, laid out as the 2025 edition (new) or as the first."""
    years = years or [float(y) for y in range(1970, last + 1)]
    n = len(years)
    row = lambda label, v, dots=0: [label] + ([("." if new else 0.0)] * dots + [float(v)] * (n - dots))
    title = lambda words, *old: [[f"{words} {DASH} in MWh"] + years, []] if new else [*old[:-1], old[-1] + years]
    say = lambda a, b: a if new else b
    rows = [["Austria"], []] + title("Energy balances", ["in MWh"], [None])
    rows += [row(say("Indigenous primary production", "Indigenious primary production"), 0), row("Imports", 20),
             row(say("Stock changes1", "Stock changes"), 0),
             row(say("Recycling/products transferred", "Recycling/Prod. Trans."), 0, 29), row("Exports", 30),
             row("Gross inland consumption", -10), row("Transformation input", 0), row("Coke oven", 0, n),
             row("Transformation output", 110), row("Power plants", 110), row(say("Main activity producers", "Public plants"), 110),
             row("from natural gas", 50), row("from renewables", 8)]
    fuels = [row("from fuelwood", wood if new else 0, 35), row("from wood pellets", 0, 35),
             row(say("from renewable municipal waste", "from municipal waste renewable"), 8 - wood if new else 8, 35)]
    rows += fuels + [row(say("from other biogas", "from other wind"), 0, 35), row("from hydropower", 52),
                     row(say("from hydropower 1-10 MW", "from hydropower 1 - 10 MW"), 52, 35), row("Autoproducers", 0)]
    if extra:
        rows.append(row(extra, 0))
    rows += [row("Energy sector use", 6), row("Transport losses", 4), row("Non energy use", 0), row("Final energy use", 90), []]
    rows += title("Final energy consumption by sector", ["Final energy use by sectors"], ["in MWh"], [None])
    given = {"Iron and Steel": 50, "Railways": 10, "Residential": 30, "Industry": 50, "Transport": 10, "Other Sectors": 30}
    now = {"Non Ferrous Metals": "Non-ferrous metals", "Non Metalic Minerals": "Non-metallic minerals",
           "Food Tobacco and Beverages": "Food, tobacco and beverages", "Pulp Paper and Print": "Pulp, paper and print",
           "Non Specified Industry": "Non-specified industry"}
    rows += [row(now.get(s, s.capitalize()) if new else s, given.get(s, 0)) for s in AT.SECTORS] + [[]]
    if new:
        rows += title("Energy sector use")
        rows += [row({"Coke ovens": "Coke oven", "Blast furnaces": "Blast furnace"}.get(b, b), 6 if b.startswith("Electricity") else 0,
                     n if b == "Total" else 20) for b in AT.BRANCHES]
    else:
        rows += [["Energy sector use"], ["in MWh"] + [None] * 29 + years[29:]]
        rows += [[b] + [None] * 29 + [6.0 if b.startswith(("Electricity", "Total")) else 0.0] * (n - 29) for b in AT.BRANCHES]
    return rows


def fuelwood(burned=0.0, n=56):
    """The first rows of the Fuelwood sheet: what its power plants burned."""
    return [[f"Austria {DASH} Fuelwood"], [], ["Transformation input"] + [75.0] * n, ["Charcoal production"] + [75.0] * n,
            ["Power plants"] + [burned] * n, ["Main activity producers"] + [burned] * n, ["Autoproducers"] + [0.0] * n]


class Austria(Run):
    WASTE = "statat_ele:power_plants:public_plants:renewables:municipal_waste_renewable"
    WOOD = "statat_ele:power_plants:public_plants:renewables:fuelwood"

    def frame(self, rows, wood=None):
        vals, sec, br = AT.parse_sheet(rows)
        moved = AT.waste_not_wood(vals, wood or fuelwood())
        AT.check(vals, sec, br)
        return AT.rows_of(vals, sec, br, dict(source="s", source_url="u", retrieved_at="r", vintage="v"))[0], moved

    def test_the_link_by_its_words(self):
        a = '<a href="{}" target="_blank" class="l"> <span class="i"></span> <span>{}</span> </a>'
        monthly = a.format("/fileadmin/pages/99/MEle2026.ods", "Table: Monthly electricity statistics (.ods)")
        old = a.format("https://www.statistik.at/fileadmin/pages/99/energy_balances_austria_1970-2024_data.ods",
                       "Table: Energy balances Austria 1970-2024 (.ods)")
        new = a.format("/fileadmin/pages/99/EnergyBalancesAustria.ods", "Table: Energy balances Austria 1970&ndash;2025 (.ods)")
        self.assertEqual(AT.link_of(monthly + new + old), "https://www.statistik.at/fileadmin/pages/99/EnergyBalancesAustria.ods")
        self.assertTrue(AT.link_of(old + monthly).endswith("energy_balances_austria_1970-2024_data.ods"))
        for page in (monthly, new + new.replace("EnergyBalancesAustria", "Other")):
            with self.assertRaises(RuntimeError):
                AT.link_of(page)

    def test_the_years_are_the_files_own(self):
        t = AT.rows_of(*AT.parse_sheet(balance(2025, new=False)), {})[0]     # the first layout, one year on
        self.assertEqual((t.ts_utc.min()[:4], t.ts_utc.max()[:4]), ("1970", "2025"))
        gap = [float(y) for y in range(1970, 2026) if y != 1999]
        with self.assertRaises(RuntimeError):
            AT.parse_sheet(balance(years=gap, new=False))

    def test_the_new_layout_gives_the_ids_and_nodes_held(self):
        old, _ = self.frame(balance(2024, new=False))
        new, moved = self.frame(balance(2025))
        self.assertTrue(moved)
        key = lambda t: set(zip(t.entity, t.variable, t.node))
        self.assertEqual(key(new), key(old))
        self.assertEqual(new.ts_utc.max()[:4], "2025")
        y = lambda t, e: sorted(t[t.entity == e].ts_utc.str[:4])
        size = "statat_ele:power_plants:public_plants:hydropower:hydropower_1_10_mw"
        self.assertEqual((y(old, size)[0], y(new, size)[0]), ("1970", "2005"))   # the first edition's 0 is a dot now: no row
        self.assertEqual(y(new, "statat_ele:branch:electricity_chp_and_heat_plants")[0], "1990")
        self.assertEqual(set(new.value), set(old.value) - {0.0})

    def test_waste_in_the_fuelwood_row(self):
        t, moved = self.frame(balance())
        self.assertTrue(moved)
        self.assertEqual(set(t[t.entity == self.WASTE].value), {8.0})
        self.assertNotIn(self.WOOD, set(t.entity))
        t, moved = self.frame(balance(), fuelwood(burned=30.0))              # these plants do burn wood: the row is what it says
        self.assertFalse(moved)
        self.assertEqual((set(t[t.entity == self.WOOD].value), self.WASTE in set(t.entity)), ({8.0}, False))
        t, moved = self.frame(balance(wood=0.0))                             # the publisher mends its rows: nothing to do
        self.assertFalse(moved)
        self.assertEqual(set(t[t.entity == self.WASTE].value), {8.0})
        with self.assertRaises(RuntimeError):
            self.frame(balance(), [["Transformation input", 1.0]])           # no such row in the Fuelwood sheet

    def test_stops(self):
        self.frame(balance())                                                # as it is, the sheet reads; with a fault it does not
        with self.assertRaises(RuntimeError):
            self.frame(balance(extra="from moonlight"))
        rows = balance()
        at = next(i for i, r in enumerate(rows) if r and r[0] == "Electricity, CHP and heat plants")
        rows[at] = [rows[at][0]] + ["."] * 20 + [9.0] * 36                   # the branches no longer make the balance's 6
        with self.assertRaises(RuntimeError):
            self.frame(rows)


# ---- Eurostat ---------------------------------------------------------------------------------------------------------------

class Nuclear(unittest.TestCase):
    NAMES = {k: k.lower() for k in [*NUC.ITEMS, *NUC.NOT_WRITTEN]}

    def build(self, *rows):
        lines = [",".join(NUC.HEADER)] + [f"ESTAT:NRG_INF_NUC(1.0),11/12/26 23:00:00,A,PRD_NUCH,KTOE,{g},{y},{v},," for g, y, v in rows]
        return NUC.build("\n".join(lines).encode(), self.NAMES, "u", "r", "")

    def test_a_newest_year_of_zeros_alone_is_not_there_yet(self):
        t, counts = self.build(("TR", 1990, 0), ("FR", 2024, 90000), ("TR", 2024, 0), ("FR", 2025, 91000), ("TR", 2025, 0), ("TR", 2026, 0),
                               ("TR", 2027, 0))
        self.assertEqual(t.ts_utc.max()[:4], "2025")
        self.assertEqual(t.ts_utc.min()[:4], "1990")                         # an early year of zeros stays: it is over
        self.assertEqual((counts["zero"], counts["early"]), (3, 2))
        t, counts = self.build(("FR", 2025, 91000), ("TR", 2026, 0), ("FI", 2026, 8000))
        self.assertEqual((len(t), t.ts_utc.max()[:4], counts["early"]), (3, "2026", 0))


class Consumption(Run):
    def test_a_withdrawn_value_leaves_the_table(self):
        items = {"FC": 27, "STATDIFF": 1, "AFC": 28}

        def edition(*areas):
            rows = [(g, k, y, items.get(k, 0)) for g, y in areas for k in CONS.ITEMS]
            data = "\n".join([",".join(CONS.HEADER)] + [f"D,17/12/26 23:00:00,A,{k},E7000,GWH,{g},{y},{v},," for g, k, y, v in rows])
            names = "\n".join(f"{k}\t{'Final consumption' if k == 'FC' else k.lower()}" for k in CONS.ITEMS)
            return lambda url: (names if url == CONS.CODES_URL else data).encode()
        eu = "eurostat_electricity_consumption:EU27_2020"
        t, _, _ = self.run_main(CONS, edition(("DK", 2024), ("EU27_2020", 2024), ("DK", 2025), ("EU27_2020", 2025)))
        self.assertEqual(t[t.entity == eu].ts_utc.max()[:4], "2025")
        t, head, _ = self.run_main(CONS, edition(("DK", 2024), ("EU27_2020", 2024), ("DK", 2025)))    # the total of 2025 is withdrawn
        self.assertEqual((t.ts_utc.max()[:4], t[t.entity == eu].ts_utc.max()[:4]), ("2025", "2024"))
        self.assertIn("one snapshot", head)


if __name__ == "__main__":
    unittest.main()
