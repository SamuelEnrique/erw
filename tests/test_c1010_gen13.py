"""Chain 1010, item GEN-13: the register of source faults says how often ERCOT's solar output stands above the listed
nameplate, why, and which tables and page it touches.

Energy Research Warehouse (ERW). The entry eia930_ercot_solar_above_nameplate said "on two days" and that no table or
page held the ratio. The owner's list (chain 1010, GEN-13): solar output passes the listed nameplate in 1,426 hours on
337 days since July 2018, by up to 18 percent; the cause; the tables and the page it touches; rebuild the json; read
EIA-860M from its open address.

  1. the register's entry: the count, the cause, the tables and the page, and the register is sound;
  2. the site's copy says what the register says;
  3. the figures the entry types are the files': the hours in the page's snapshot (the builder's own count), the
     plants' figures in the generator page's fleet file;
  4. where the tables are on the machine (ERW_TABLES_DIR) and EIA-860M is still the month the entry names: the count
     made again from the two tables (skipped otherwise).

    python -m unittest tests.test_c1010_gen13 -v
"""

import csv
import json
import os
import sys
import unittest
from datetime import datetime
from zoneinfo import ZoneInfo

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TABLES = os.environ.get("ERW_TABLES_DIR", "")
ID = "eia930_ercot_solar_above_nameplate"
EM = chr(0x2014)
VINTAGE = "2026-11"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def flat(v):
    return " ".join(str(v if v is not None else "").split())


def entry():
    return next(f for f in yaml.safe_load(src("warehouse", "faults", "faults.yaml"))["faults"] if f["id"] == ID)


class TheRegister(unittest.TestCase):
    def test_the_count_and_its_size(self):
        e = entry()
        ev = flat(e["evidence"])
        self.assertIn("the output passes the listed nameplate in 1,426 hours on 337 days, by up to 18 percent", ev)
        self.assertIn("1.1783 of nameplate on 21 May 2020", ev)
        self.assertIn("1,426 hours on 337 days", flat(e["title"]))
        self.assertEqual((e["first"], e["last"]), ("2020-05-02", "2026-09-12"))
        self.assertIn("July 2018", ev)

    def test_eia_860m_is_read_from_its_open_address(self):
        ev = flat(entry()["evidence"])
        self.assertIn("https://www.eia.gov/electricity/data/eia860m/xls/november_generator2026.xlsx", ev)
        self.assertNotIn("/archive/", ev)

    def test_the_cause(self):
        ev = flat(entry()["evidence"])
        self.assertIn("the output counts plants that EIA-860M does not yet list as operating, and the megawatts do not", ev)

    def test_the_tables_and_the_page(self):
        e = entry()
        tables = [t.strip() for t in flat(e["tables"]).split(";") if t.strip()]
        self.assertEqual(tables, ["eia930_ba_wind_solar_hourly", "eia860m_operating_generators", "eia860m_retired_generators", "merchant_revenue_monthly"])
        self.assertIn("/cost-of-power/seller", flat(e["resolution_reason"]))
        self.assertEqual(e["resolution"], "open")
        self.assertEqual(e["status"], "held_as_published")

    def test_what_session_72_recorded_stands(self):
        ev = flat(entry()["evidence"])
        self.assertIn("1.0429 of nameplate on 2023-08-10 and 1.0318 on 2026-08-29", ev)
        self.assertIn("session 72", flat(entry()["recorded_in"]))

    def test_the_register_is_sound(self):
        sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
        import data_faults as df
        import pandas as pd
        faults = df.read_register()
        tables = set(pd.read_csv(df.COVERAGE, dtype=str, keep_default_na=False)["table"])
        sources = set(pd.read_csv(df.SOURCES, dtype=str, keep_default_na=False)["source"])
        self.assertEqual(df.check(faults, tables, sources), [])
        self.assertNotIn(EM, src("warehouse", "faults", "faults.yaml"))


class TheSitesCopy(unittest.TestCase):
    def test_it_says_what_the_register_says(self):
        e = entry()
        row = next(r for r in json.loads(src("site", "data", "data_faults.json"))["rows"] if r["id"] == ID)
        for k in ("title", "evidence", "erw_does", "open", "resolution_reason", "dates_note", "recorded_in"):
            self.assertEqual(row[k], flat(e[k]), k)
        self.assertEqual(row["tables"], [t.strip() for t in flat(e["tables"]).split(";") if t.strip()])
        self.assertEqual((row["first"], row["last"]), (e["first"], e["last"]))


class TheFiguresAreTheFiles(unittest.TestCase):
    def test_the_hours_are_the_snapshots_own_count(self):
        snap = json.loads(src("site", "data", "merchant_snapshot.json"))
        self.assertEqual(snap["isos"]["ercot"]["over_nameplate"]["solar"], 1426)

    def test_the_plants_figures_are_the_fleet_files(self):
        ev = flat(entry()["evidence"])
        c = json.loads(src("site", "data", "seller_fleet_check.json"))["cases"]["ercot"]["solar"]
        y = next(x for x in c["years"] if x["year"] == "2025")
        w = next(x for x in c["windows"] if (x["from"], x["to"]) == ("2025-01", "2025-12"))
        self.assertIn(f"In 2025, {100 * y['before_listing_mwh'] / y['fleet_mwh']:.1f} percent of ERCOT's solar output in EIA-923 "
                      f"({y['before_listing_mwh'] / 1e6:.1f} of {y['fleet_mwh'] / 1e6:.1f} million MWh) was made by {y['before_listing_plants']} plants", ev)
        self.assertIn(f"made {w['mwh'] / w['mw']:,.0f} MWh per MW of their own nameplate in 2025", ev)
        months = json.loads(src("site", "data", "merchant_snapshot.json"))["isos"]["ercot"]["months"]
        page = sum(months[f"2025-{k:02d}"]["solar"]["energy_per_mw"] for k in range(1, 13))
        self.assertIn(f"the fleet's output over the listed nameplate gives {page:,.0f}", ev)


def table(name, keep):
    """The rows of a table as dicts; the header's comment lines skipped at the top only."""
    lines = []
    with open(os.path.join(TABLES, name + ".csv"), encoding="utf-8", newline="") as f:
        top = True
        for line in f:
            if top and line.startswith("#"):
                continue
            if top:
                top = False
                lines.append(line)
            elif keep(line):
                lines.append(line)
    return list(csv.DictReader(lines))


@unittest.skipUnless(TABLES and os.path.exists(os.path.join(TABLES, "eia930_ba_wind_solar_hourly.csv")), "the tables are not on this machine (ERW_TABLES_DIR)")
class TheCountMadeAgain(unittest.TestCase):
    def test_1426_hours_on_337_days_up_to_18_percent(self):
        gens = []
        vintages = set()
        for name in ("eia860m_operating_generators", "eia860m_retired_generators"):
            for r in table(name, lambda line: ",ERCO," in line):
                if r["balancing_authority"] != "ERCO" or r["energy_source"] != "SUN":
                    continue
                if name == "eia860m_operating_generators":
                    vintages.add(r["vintage"])
                try:
                    start = f"{int(float(r['operating_year'])):04d}-{int(float(r['operating_month'])):02d}"
                except ValueError:
                    continue
                gens.append((start, (r.get("retirement_date") or "")[:7] or None, float(r["nameplate_mw"])))
        if vintages != {VINTAGE}:
            self.skipTest(f"EIA-860M on this machine is {sorted(vintages)}, not the {VINTAGE} the entry names: EIA revises the list")
        cap = {}

        def mw(month):
            if month not in cap:
                # operating at the start of the month: the first of its operating month is on or before it, and it is
                # not retired or retires after it (warehouse/derived/merchant_revenue.py, capacity)
                cap[month] = sum(n for s, ret, n in gens if s <= month and (ret is None or ret > month))
            return cap[month]

        tz = ZoneInfo("America/Chicago")
        hours, days, top = 0, set(), 0.0
        mark = "eia930:ERCO,net_generation_solar_mw,"
        seen = set()
        with open(os.path.join(TABLES, "eia930_ba_wind_solar_hourly.csv"), encoding="utf-8") as f:
            for line in f:
                if not line.startswith(mark):
                    continue
                p = line.split(",", 4)
                ts = p[2]
                if ts in seen or ts > "2026-12-28T05:00:00Z" or p[3] == "":
                    continue
                seen.add(ts)
                local = datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=ZoneInfo("UTC")).astimezone(tz)
                m = mw(local.strftime("%Y-%m"))
                if m > 0 and float(p[3]) / m > 1:
                    hours += 1
                    days.add(local.strftime("%Y-%m-%d"))
                    top = max(top, float(p[3]) / m)
        self.assertEqual((hours, len(days)), (1426, 337))
        self.assertEqual(round(top, 4), 1.1783)
        self.assertEqual((min(days), max(days)), ("2020-05-02", "2026-09-12"))


if __name__ == "__main__":
    unittest.main()
