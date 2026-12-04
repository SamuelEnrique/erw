"""Energy Research Warehouse (ERW), chain 810 (session 12602, desktop window 2, 4 December 2026): seven more findings for
Research's queue, one for each day from 18 to 24 December 2026 (part D of the chain), by the rules of build_queue.py
beside it, whose reading, checking and testing this file uses unchanged:

  way A   the shortlisted draft's own reproduce script (docs/findings/<family>/<slug>.reproduce.py), run here on the
          table as read today
  way B   this file's own computation, written apart from the draft's

and the two must agree or no finding is written. None is about a battery. No chart type repeats within any seven days of
the queue: these seven take the chart parts of 4 to 10 December again in another order, and the line.

The tables are read from the data machine's own warehouse tables (warehouse/output on lab-desktop, the tables the
warehouse publishes), copied without their comment lines by runs/c810w2/cache_tables.py; the laptop's fourteen were read
from Redivis's draft. No model is called. No table is written.

    python docs/reviews/scv-2026-12-04/research-queue/build_more.py --cache <folder of <table>.next.csv files>

Adds the seven to site/data/findings/daily/findings.json (every one approved: false; the fourteen are left as they are)
and writes checks_more.json beside this file.
"""
import argparse
import datetime
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("build_queue", HERE / "build_queue.py")
bq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bq)
EIA, agree, reproduce, read, facts, r, rows_csv, year_of = bq.EIA, bq.agree, bq.reproduce, bq.read, bq.facts, bq.r, bq.rows_csv, bq.year_of
START = datetime.date(2026, 12, 18)
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def f_henry_hub_moves():
    fid, table = "henry_hub_daily_move", "eia_fuel_spot_prices"
    a = reproduce("prices/henry-hub-volatility-us-henry-hub.reproduce.py", bq.path_of(table))
    d = read(table, keep=lambda c: (c["entity"] == "eia:henry_hub") & (c["variable"] == "spot_price"))
    d = d[d["value"] > 0].sort_values("ts_utc")
    v = d["value"].to_numpy()
    yrs = d["ts_utc"].str[:4].astype(int).to_numpy()
    move = np.abs(v[1:] / v[:-1] - 1.0) * 100.0          # each day's move from the trading day before, counted in its own year
    b = pd.Series(move).groupby(yrs[1:]).median()
    n = pd.Series(move).groupby(yrs[1:]).size()
    last_full = int(d["ts_utc"].max()[:4]) - 1            # the year now running is not a full year
    years = [int(y) for y in b.index if y <= last_full]
    for y in years:
        agree(fid, f"{y}", a[y][0], b[y], "the draft's reproduce script", "this file: numpy over the sorted closes")
        agree(fid, f"{y} days", a[y][1], n[y], "the draft's reproduce script", "this file", tol=0)
    pts = [{"label": str(y), "value": r(b[y], 3)} for y in years]
    f = facts(table)
    return {
        "id": fid, "topic": "natural gas", "years": len(years), "series": [p["value"] for p in pts],
        "title": f"Henry Hub gas price, median daily move, {years[0]}-{years[-1]}",
        "chart": {"type": "line", "fmt": {"decimals": 2, "suffix": "%"}, "points": pts, "zero": True},
        "source": f"Source: {EIA}, Henry Hub natural gas spot price, daily. ERW table {table}. Each trading day's move from the day before, in percent of the day before, without its sign; the median of the year's moves.",
        "sentence": f"Henry Hub's spot gas price moved a median {pts[-1]['value']:.2f} percent a day in {years[-1]}, against {pts[0]['value']:.2f} percent a day in {years[0]}.",
        "table": [table], "publisher": EIA, **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year", "median_absolute_daily_move_pct", "trading_days"], [[p["label"], p["value"], int(n[int(p["label"])])] for p in pts]),
    }


def f_solar_southwest():
    fid, table = "solar_share_arizona_new_mexico", "eia_state_generation_monthly"
    a = reproduce("regions/solar-share-st-sw-sun.reproduce.py", bq.path_of(table))
    ents = [f"eia:generation:{s}:{k}" for s in ("AZ", "NM") for k in ("ALL", "SUN")]
    d = read(table, keep=lambda c: (c["variable"] == "net_generation") & c["entity"].isin(ents))
    d["year"], d["key"] = year_of(d), d["entity"].str.split(":").str[2] + ":" + d["entity"].str.split(":").str[3]
    t = d.pivot_table(index="year", columns="key", values="value", aggfunc="sum")
    # a state with no utility-scale solar row in a year generated none that EIA reports (New Mexico before 2011): the
    # draft sums the rows there are, so this file counts the missing state's solar as nothing too
    t[["AZ:SUN", "NM:SUN"]] = t[["AZ:SUN", "NM:SUN"]].fillna(0.0)
    months =d[d["entity"].str.endswith(":ALL")].groupby(["year", "key"])["ts_utc"].nunique().unstack()
    years = [int(y) for y in t.index if months.loc[y].min() == 12 and months.loc[y].notna().all()]
    b = {y: 100.0 * (t.loc[y, "AZ:SUN"] + t.loc[y, "NM:SUN"]) / (t.loc[y, "AZ:ALL"] + t.loc[y, "NM:ALL"]) for y in years}
    for y in years:
        agree(fid, f"{y}", a[y][0], b[y], "the draft's reproduce script", "this file: a pivot of the four series, summed by year")
    steps = [{"label": str(y), "value": r(b[y], 3)} for y in years]
    f = facts(table)
    return {
        "id": fid, "topic": "generation mix", "years": len(years), "series": [s["value"] for s in steps],
        "title": f"Solar share of Arizona and New Mexico power, {years[0]}-{years[-1]}",
        "chart": {"type": "grid100", "fmt": {"decimals": 1, "suffix": "%"}, "steps": steps, "of": "of net generation"},
        "source": f"Source: {EIA}, Electric Power Monthly (Form EIA-923), net generation by state, utility-scale solar and all sources. ERW table {table}. Arizona and New Mexico together, the core of EIA's Southwest region; years with all twelve months of both states.",
        "sentence": f"Utility-scale solar made {steps[-1]['value']:.1f} percent of the net generation of Arizona and New Mexico in {years[-1]}, against {steps[0]['value']:.1f} percent in {years[0]}.",
        "table": [table], "publisher": EIA, **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year", "solar_share_of_net_generation_pct"], [[s["label"], s["value"]] for s in steps]),
    }


def f_uranium_price():
    fid, table = "uranium_price_us_reactors", "eia_uranium_marketing_annual"
    a = reproduce("coal_uranium_metals/uranium-price-us-uranium-price.reproduce.py", bq.path_of(table))
    d = read(table, keep=lambda c: c["entity"].eq("eia_uranium:us") & c["variable"].eq("price_purchased_total"))
    d["year"] = year_of(d)
    if d["year"].duplicated().any():
        raise SystemExit(f"{fid}: a year holds two rows")
    b = dict(zip(d["year"], d["value"]))
    years = sorted(int(y) for y in b)
    for y in years:
        agree(fid, f"{y}", a[y][0], b[y], "the draft's reproduce script", "this file: the year's one row")
    pts = [{"label": str(y), "value": r(b[y], 2)} for y in years]
    f = facts(table)
    return {
        "id": fid, "topic": "nuclear", "years": len(years), "series": [p["value"] for p in pts],
        "title": f"Uranium price paid by US reactors, USD a pound, {years[0]}-{years[-1]}",
        "chart": {"type": "columns", "fmt": {"decimals": 0}, "points": pts, "mark": pts[-1]["label"]},
        "source": f"Source: {EIA}, Uranium Marketing Annual Report, weighted average price of uranium purchased by owners and operators of US civilian nuclear reactors. ERW table {table}. USD per pound of U3O8 equivalent, nominal.",
        "sentence": f"Owners and operators of US reactors paid USD {pts[-1]['value']:.2f} a pound for uranium in {years[-1]}, against USD {pts[0]['value']:.2f} in {years[0]}.",
        "table": [table], "publisher": EIA, **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year", "price_usd_per_lb_u3o8e"], [[p["label"], p["value"]] for p in pts]),
    }


def f_eu_solar_months():
    fid, table = "eu_solar_share_by_month", "eurostat_electricity_monthly"
    a = reproduce("world_power/eu-share-solar-eu-eu27-2020.reproduce.py", bq.path_of(table))
    d = read(table, keep=lambda c: c["entity"].eq("eurostat_elec:EU27_2020") & c["variable"].isin(["net_production:RA400", "net_production:TOTAL"]))
    d["year"], d["month"] = year_of(d), d["ts_utc"].str[5:7].astype(int)
    m = d.pivot_table(index=["year", "month"], columns="variable", values="value", aggfunc="sum").dropna()
    counts = m.reset_index().groupby("year")["month"].nunique()
    years = [int(y) for y in counts.index if counts[y] == 12]
    rows, cells = [], []
    for y in years:
        mm = m.loc[y]
        share = 100.0 * mm["net_production:RA400"].sum() / mm["net_production:TOTAL"].sum()
        agree(fid, f"{y}", a[y][0], share, "the draft's reproduce script", "this file: the year's twelve months summed from the month grid")
        rows.append(str(y))
        cells.append([r(100.0 * mm.loc[k, "net_production:RA400"] / mm.loc[k, "net_production:TOTAL"], 2) for k in range(1, 13)])
    yearly = [r(a[y][0], 3) for y in years]
    flat = [(v, rows[i], MONTHS[j]) for i, row in enumerate(cells) for j, v in enumerate(row)]
    top = max(flat)
    f = facts(table)
    return {
        "id": fid, "topic": "world power", "years": len(years), "series": yearly,
        "title": f"Solar share of EU27 electricity by month, {years[0]}-{years[-1]}",
        "chart": {"type": "heat", "fmt": {"decimals": 0, "suffix": "%"}, "rows": rows, "cols": MONTHS, "values": cells,
                  "ticks": [{"at": j, "label": MONTHS[j]} for j in range(0, 12, 2)], "low": float(np.floor(min(v for v, _, _ in flat))), "high": float(np.ceil(top[0]))},
        "source": f"Source: Eurostat, net electricity production by source, monthly (nrg_cb_pem), the European Union of 27. ERW table {table}. Solar photovoltaic as a percent of all net production; years with all twelve months.",
        "sentence": f"Solar made {yearly[-1]:.1f} percent of the European Union's net electricity production in {years[-1]}, against {yearly[0]:.1f} percent in {years[0]}; its highest month was {top[2]} {top[1]}, at {top[0]:.1f} percent.",
        "table": [table], "publisher": "Eurostat (Statistical Office of the European Union)", **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year", *[f"{m.lower()}_pct" for m in MONTHS], "year_pct"], [[rows[i], *cells[i], yearly[i]] for i in range(len(rows))]),
    }


def f_us_gas_exports():
    fid, table = "us_dry_gas_exports", "eia_world_oil_gas_annual"
    a = reproduce("gas/wog-gas-exports-wog-usa.reproduce.py", bq.path_of(table))
    d = read(table, keep=lambda c: c["variable"].eq("exports") & c["entity"].str.startswith("eia_intl:USA:"))
    d = d[d["entity"].str.split(":").str[2] == "26"]
    d["year"] = year_of(d)
    d = d[d["year"] >= 1980]
    if d["year"].duplicated().any():
        raise SystemExit(f"{fid}: a year holds two rows")
    b = dict(zip(d["year"], d["value"]))
    years = sorted(int(y) for y in b)
    for y in years:
        agree(fid, f"{y}", a[y][0], b[y], "the draft's reproduce script", "this file: the year's one row, read by its code")
    pts = [{"label": str(y), "value": r(b[y], 1)} for y in years]
    f = facts(table)
    return {
        "id": fid, "topic": "natural gas", "years": len(years), "series": [p["value"] for p in pts],
        "title": f"U.S. dry natural gas exports, billion cubic feet, {years[0]}-{years[-1]}",
        "chart": {"type": "area", "fmt": {"decimals": 0}, "points": pts},
        "source": f"Source: {EIA}, International Energy Statistics, dry natural gas exports, the United States (pipeline and LNG). ERW table {table}. Billion cubic feet a year.",
        "sentence": f"The United States exported {pts[-1]['value']:,.0f} billion cubic feet of dry natural gas in {years[-1]}, against {pts[0]['value']:,.0f} billion in {years[0]}.",
        "table": [table], "publisher": EIA, **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year", "dry_gas_exports_bcf"], [[p["label"], p["value"]] for p in pts]),
    }


def f_gas_heat_rate():
    fid, table = "gas_fleet_fuel_per_mwh", "eia923_plant_fuel_annual"
    a = reproduce("generation_pipeline/gas-heat-rate-hr-gas-us.reproduce.py", bq.path_of(table))
    d = read(table, keep=lambda c: c["entity"].str.contains(r"^eia923:[^:]+:NG:", regex=True) & c["variable"].isin(["net_generation", "fuel_consumed"]))
    d["year"] = year_of(d)
    gen = d[d["variable"] == "net_generation"].groupby("year")["value"].sum()
    fuel = d[d["variable"] == "fuel_consumed"].groupby("year")["value"].sum()
    years = [int(y) for y in gen.index if gen[y] > 0 and fuel.get(y, 0) > 0]
    b = {y: fuel[y] * 1e6 / gen[y] for y in years}
    for y in years:
        agree(fid, f"{y}", a[y][0], b[y], "the draft's reproduce script", "this file: the two sums, read by a pattern on the fuel code")
    pts = [{"label": str(y), "value": r(b[y], 3)} for y in years]
    f = facts(table)
    return {
        "id": fid, "topic": "generation", "years": len(years), "series": [p["value"] for p in pts],
        "title": f"Fuel burned per MWh by the U.S. gas fleet, {years[0]}-{years[-1]}",
        "chart": {"type": "stairs", "fmt": {"decimals": 2, "suffix": " MMBtu"}, "points": pts, "base": pts[0]["label"]},
        "source": f"Source: {EIA}, Form EIA-923, fuel consumed and net generation by plant, natural gas. ERW table {table}. The gas-fired fleet's fuel (MMBtu) over its net generation (MWh), the United States.",
        "sentence": f"The US gas-fired fleet burned {pts[-1]['value']:.2f} MMBtu of fuel for each MWh it generated in {years[-1]}, against {pts[0]['value']:.2f} MMBtu in {years[0]}.",
        "table": [table], "publisher": EIA, **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year", "mmbtu_per_mwh"], [[p["label"], p["value"]] for p in pts]),
    }


def f_enrichment_origin():
    # first written on the uranium bought by origin (us-origin-uranium), whose report withholds 2019, 2020 and 2022: the
    # stacked chart drew 2018 to 2023 as neighbours, so the enrichment bought, which the report gives every year, replaced it
    fid, table = "enrichment_bought_by_origin", "eia_uranium_marketing_annual"
    a = reproduce("coal_uranium_metals/us-enrichment-share-us-enrich-origin.reproduce.py", bq.path_of(table))
    d = read(table, keep=lambda c: c["entity"].eq("eia_uranium:us") & c["variable"].isin(["enrichment_total", "enrichment_us_origin", "enrichment_foreign_origin"]))
    d["year"] = year_of(d)
    t = d.pivot_table(index="year", columns="variable", values="value", aggfunc="first").dropna()
    years = [int(y) for y in t.index if t.loc[y, "enrichment_total"] > 0]
    us = {y: 100.0 * t.loc[y, "enrichment_us_origin"] / t.loc[y, "enrichment_total"] for y in years}
    fo = {y: 100.0 * t.loc[y, "enrichment_foreign_origin"] / t.loc[y, "enrichment_total"] for y in years}
    for y in years:
        agree(fid, f"{y}", a[y][0], us[y], "the draft's reproduce script", "this file: the year's two rows, read side by side")
        if abs(us[y] + fo[y] - 100.0) > 0.5:
            raise SystemExit(f"{fid}: {y}: US and foreign origin make {us[y] + fo[y]:.2f} percent, not the whole")
    x = [str(y) for y in years]
    f = facts(table)
    return {
        "id": fid, "topic": "nuclear", "years": len(years), "series": [r(us[y], 3) for y in years],
        "title": f"Enrichment bought for US reactors, by origin, {years[0]}-{years[-1]}",
        "chart": {"type": "stack", "fmt": {"decimals": 1, "suffix": "%"}, "x": x,
                  "series": [{"name": "US origin", "values": [r(us[y], 3) for y in years]}, {"name": "Foreign origin", "values": [r(fo[y], 3) for y in years]}], "mark": "US origin"},
        "source": f"Source: {EIA}, Uranium Marketing Annual Report, enrichment services purchased by owners and operators of US civilian nuclear reactors, by origin of the enrichment. ERW table {table}. Percent of the separative work units bought.",
        "sentence": f"Enrichment done in the United States was {us[years[-1]]:.1f} percent of the enrichment bought for US reactors in {years[-1]}, against {us[years[0]]:.1f} percent in {years[0]}.",
        "table": [table], "publisher": EIA, **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year", "us_origin_pct", "foreign_origin_pct"], [[str(y), r(us[y], 3), r(fo[y], 3)] for y in years]),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    args = ap.parse_args()
    bq.CACHE = Path(args.cache)
    made = [f_henry_hub_moves(), f_solar_southwest(), f_uranium_price(), f_eu_solar_months(), f_us_gas_exports(), f_gas_heat_rate(), f_enrichment_origin()]
    tests, new = {}, []
    for i, f in enumerate(made):
        years, series = f.pop("years"), f.pop("series")
        if years is not None:
            if years < bq.MIN_YEARS:
                raise SystemExit(f"{f['id']}: a finding over time on {years} full years; the floor is {bq.MIN_YEARS}")
            tests[f["id"]] = {"years": years, **bq.sign_flip(series)}
        if not f["source"].startswith("Source: "):
            raise SystemExit(f"{f['id']}: the source line does not begin with its label")
        # a chart over years draws its years as neighbours: a year the report withholds would vanish from the axis
        c = f["chart"]
        labels = c.get("x") or [p["label"] for p in c.get("points", c.get("steps", []))]
        if labels and all(s.isdigit() for s in labels) and [int(s) for s in labels] != list(range(int(labels[0]), int(labels[-1]) + 1)):
            raise SystemExit(f"{f['id']}: its years skip one: {labels}")
        if len(f["title"]) > 60:
            raise SystemExit(f"{f['id']}: the title is {len(f['title'])} characters")
        retrieved = f.pop("retrieved")
        new.append({"id": f["id"], "date": (START + datetime.timedelta(days=i)).isoformat(), "approved": False, "topic": f["topic"], "title": f["title"], "chart": f["chart"],
                    "source": f["source"], "sentence": f["sentence"], "table": f["table"], "publisher": f["publisher"], "read": f["read"], "retrieved": retrieved, "csv": f["csv"]})
    have = json.loads(bq.OUT.read_text(encoding="utf-8"))
    ids = {f["id"] for f in new}
    kept = [f for f in have if f["id"] not in ids and f["date"] < START.isoformat()]
    if len(kept) != 14:
        raise SystemExit(f"the queue held {len(kept)} findings before 18 December, not the fourteen")
    allf = kept + new
    types = [f["chart"]["type"] for f in allf]
    for i in range(len(types)):
        week = types[i:i + 7]
        if len(set(week)) != len(week):
            raise SystemExit(f"a chart repeats within seven days from {allf[i]['date']}: {week}")
    bq.OUT.write_text(json.dumps(allf, indent=1, ensure_ascii=True) + "\n", encoding="utf-8")
    (HERE / "checks_more.json").write_text(json.dumps({"built": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "tests": tests, "drafts_then_and_today": bq.THEN, "checks": bq.CHECKS}, indent=1) + "\n", encoding="utf-8")
    for m in bq.THEN:
        if m["moved"]:
            print(f"moved since the draft: {m['draft']} {m['year']}: the draft gave {m['draft_gave']}, its script gives {m['today']} on the table as read today")
    by = {}
    for c in bq.CHECKS:
        by[c["finding"]] = by.get(c["finding"], 0) + 1
    for f in new:
        t = tests.get(f["id"])
        print(f"{f['date']} {f['id']:34s} {f['chart']['type']:10s} {by.get(f['id'], 0):4d} figures agree both ways" + (f"; sign-flip p {t['p']} on {t['changes']} yearly changes ({t['how']})" if t else ""))
        print("   ", f["title"])
        print("   ", f["sentence"])
    print(f"{len(new)} findings added, {len(bq.CHECKS)} figures checked both ways; the queue now holds {len(allf)}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
