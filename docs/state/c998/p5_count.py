#!/usr/bin/env python3
"""Chain 998: what EIA's yearly power plant file (Form EIA-860, final 2025) holds of power made at datacenters.

    p5_count.py runs/c998/p5_count/eia8602025.zip [TABLES]      prints the counts; writes nothing

The zip is https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip (released 10 September 2026 as final 2025 data; the copy was fetched by the ERW on 23 October 2026).
TABLES is the ERW's warehouse/output folder: when given, EIA's monthly list (vintage November 2026) and the 2025 generation of Form EIA-923 are read from it for the same plants.
Two ways to find a datacenter's plant, never added without saying so:
  code   the Plant sheet's "Primary Purpose (NAICS Code)" begins with 518 (computing infrastructure, data processing, web hosting)
  name   the plant's or the operator's name holds "data center", "compute center" or a datacenter firm's name of the list NAMES below, under any other code. A reading of names: it misses every plant whose name does not
         tell (Bloom's units at a bank, a telephone company), and it is therefore a floor of what the file holds.
Kind: solar, battery, fuel cell, gas, oil engine, biomass, nuclear, by EIA's prime mover and first fuel. Status: EIA's codes (OP operating, SB standby or backup, OA and OS out of service).
What the form leaves out stands in its instructions, in the same zip: plants under 1 MW in all, plants not connected to the grid, and what changed after 31 December 2025."""
import collections
import csv
import io
import os
import re
import sys
import zipfile

import openpyxl

NAMES = re.compile(r"data ?cent(er|re)|compute cent(er|re)|equinix|\beqx|coresite|digital fairfield|\bebay\b|cologix|\bqts\b|cyrusone|vantage data|\bxai\b|coreweave|crusoe|project matador|aep - hilliard|tallgrass - cheyenne", re.I)
KIND = {"PV": "solar", "BA": "battery", "FC": "fuel cell"}


def sheet(z, book, name):
    it = openpyxl.load_workbook(io.BytesIO(z.read(book)), read_only=True)[name].iter_rows(values_only=True)
    next(it)
    head = next(it)
    return [dict(zip(head, r)) for r in it if r[2] is not None]


def kind(mover, fuel):
    return KIND.get(mover) or {"NG": "gas", "DFO": "oil engine", "WDS": "biomass", "NUC": "nuclear"}.get(fuel, f"{mover}/{fuel}")


def table(path):
    with open(path, encoding="utf-8", newline="") as f:
        at = f.tell()
        while f.readline().startswith("#"):
            at = f.tell()
        f.seek(at)
        yield from csv.DictReader(f)


def show(title, units):
    """units: (plant code, plant name, state, sheet, status, kind, mw)"""
    print(f"\n== {title}: {len({u[0] for u in units})} plants, {len(units)} generators")
    s = collections.defaultdict(lambda: [set(), 0, 0.0])
    for u in units:
        c = s[u[3:6]]
        c[0].add(u[0])
        c[1] += 1
        c[2] += u[6]
    for k, (p, n, mw) in sorted(s.items()):
        print(f"   {k[0]:22} {k[1]:3} {k[2]:11} {len(p):3} plants {n:4} generators {mw:9.1f} MW")


def main(path, tables=None):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    z = zipfile.ZipFile(path)
    plants = {p["Plant Code"]: p for p in sheet(z, "2___Plant_Y2025.xlsx", "Plant")}
    code = {c for c, p in plants.items() if str(p["Primary Purpose (NAICS Code)"] or "").strip().startswith("518")}
    name = {c for c, p in plants.items() if NAMES.search(f"{p['Plant Name']} | {p['Utility Name']}")} - code
    units = []
    for s in ("Operable", "Proposed", "Retired and Canceled"):
        for g in sheet(z, "3_1_Generator_Y2025.xlsx", s):
            c = g["Plant Code"]
            if c in code or c in name:
                units.append((c, plants[c]["Plant Name"], g["State"], s, g["Status"], kind(g["Prime Mover"], g["Energy Source 1"]), float(g["Nameplate Capacity (MW)"] or 0)))
    print(len(plants), "plants in the file")
    show("code 518", [u for u in units if u[0] in code])
    show("name, under another code", [u for u in units if u[0] in name])
    both = [u for u in units if u[3] == "Operable"]
    main_ = [u for u in both if u[4] == "OP" and u[5] in ("fuel cell", "gas")]
    show("both ways, operating units that burn or convert gas (the nearest to power made on site as supply)", main_)
    show("both ways, standby oil engines", [u for u in both if u[4] == "SB" and u[5] == "oil engine"])
    print("\nplant by plant, operable and proposed")
    rows = collections.defaultdict(float)
    for u in units:
        if u[3] != "Retired and Canceled":
            rows[u[:6]] += u[6]
    for k, mw in sorted(rows.items()):
        print(f"   {k[0]:6} {'code' if k[0] in code else 'name'} {k[1][:44]:44} {k[2]} {k[3]:9} {k[4]:3} {k[5]:10} {mw:8.1f}")
    if not tables:
        return
    ids = {str(c) for c in code | name}
    for t in ("operating", "planned"):
        got = [(r["plant_id"], r["name"], r["state"], t, r["eia_status"], kind(r["prime_mover"], r["energy_source"]), float(r["capacity_mw"] or 0)) for r in table(os.path.join(tables, f"eia860m_{t}_generators.csv"))
               if r["plant_id"] in ids or NAMES.search(f"{r['name']} | {r['operator']}")]
        show(f"monthly list, November 2026, {t}", got)
        new = collections.defaultdict(float)
        for u in got:
            if u[0] not in ids:
                new[u[:6]] += u[6]
        for k, mw in sorted(new.items()):
            print("   not in the yearly file:", *k, round(mw, 1))
    gen, fuel = collections.defaultdict(float), {str(u[0]) for u in main_}
    for r in table(os.path.join(tables, "eia923_plant_fuel_monthly.csv")):
        p = r["entity"].split(":")[1]
        if p in fuel and r["variable"] == "net_generation" and r["ts_utc"][:4] == "2025" and r["entity"].split(":")[2] == "FC":
            gen[p] += float(r["value"])
    print(f"\n2025 net generation of the operating fuel cells (EIA-923): {len(gen)} plants, {sum(gen.values()):,.0f} MWh, {sum(gen.values()) / 8760:.1f} MW on average")
    for p, v in sorted(gen.items()):
        print("  ", p, plants[int(p)]["Plant Name"], f"{v:,.0f} MWh")


if __name__ == "__main__":
    main(*sys.argv[1:])
