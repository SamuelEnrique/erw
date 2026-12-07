#!/usr/bin/env python3
"""Part D, item D2 (chain 805): data request 2 of docs/reviews/analysis-model-audit-2026-11-26.md.

Solar's, wind's and natural gas's mean output as a percent of installed capacity in the 100 used hours of the year with
(a) the highest net load, as grid_stress_yearly defines its tightest hours, and (b) the highest demand, for ERCOT and
for CAISO. Everything but the choice of the 100 hours is the table's: the hours, the hour filter, the capacity.

    python d2_compute.py            # every basis; prints the checks and the figures; writes d2_result.csv

No file outside runs/c805/partd/ is written. No request is made. Nothing is imported from the repository: the pure
functions are COPIED here from the worktree (C:/Users/Shared/Documents/erw-w2, branch wip/c805-dec6), because their
modules import the connectors' module (which makes folders and holds the writers). Each copy names its origin:

    header_rows                      warehouse/connectors/iso_prices.py header_rows
    screen, _local                   warehouse/derived/impossible_hours.py (JUMP, RANGE)
    true_hours, caiso_hours          warehouse/derived/caiso_join.py (JOIN, LATE_FROM, LATE_TO, OWN, ALL)
    grouped, flags, own_impossible, caiso_gap, caiso_own, the body of hours_of
                                     warehouse/derived/mix_profile.py (FIRST, TOLERANCE, MAIN, BALANCE, GROUPS, OWN)
    capacity, used_hours (grid_rows lines 192 to 234), the tight block (grid_rows lines 276 to 289)
                                     warehouse/derived/mix_stress.py (TIGHT, NEAR, FUELS)

The one change: tight = y.nlargest(TIGHT, "net") in the table; here also y.nlargest(TIGHT, "demand").

Bases (the hourly input):
    wb20261004    the per-BA EIA-930 workbook of 4 October 2026, the file the stored table was built from (its header
                  names it), as d2_workbook.py wrote it out: d2_wb_<ba>_20261004.csv
    wb20261130    the newest workbook on this disk (30 November 2026): d2_wb_<ba>_20261130.csv
    csv20261206   ERCOT only: the warehouse's hourly CSV tables of 6 December 2026, as d2_extract.py cut them:
                  eia930_ba_demand_hourly (demand_mw), eia930_ba_supply_hourly (net_generation_mw, total_interchange_mw),
                  eia930_ba_wind_solar_hourly (wind, solar), eia930_region_fuel_hourly region TEX (the other sources)
Capacity for every basis: eia860m_operating_generators and eia860m_retired_generators_all as they stand in
C:/Users/Shared/Documents/erw/warehouse/output today.
"""
import datetime as dt
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
RUN_AT = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# mix_profile.py
FIRST = "2019-01"
TOLERANCE = 0.05
MAIN = 0.05
BALANCE = 0.20
GRIDS = {"caiso": dict(ba="CISO", tz="America/Los_Angeles", name="CAISO"), "ercot": dict(ba="ERCO", tz="America/Chicago", name="ERCOT")}
GROUPS = {"natural_gas": ["NG"], "coal": ["COL"], "nuclear": ["NUC"], "wind": ["WND", "WNB"], "solar": ["SUN", "SNB"], "hydro": ["WAT"],
          "storage": ["BAT", "PS", "OES", "UES"], "other": ["OIL", "GEO", "OTH", "UNK"]}
OWN_GROUPS = {"natural_gas": ["natural_gas_mw"], "coal": ["coal_mw"], "nuclear": ["nuclear_mw"], "wind": ["wind_mw"], "solar": ["solar_mw"],
              "hydro": ["large_hydro_mw", "small_hydro_mw"], "storage": ["batteries_mw"], "other": ["biogas_mw", "biomass_mw", "geothermal_mw", "other_mw"]}
SOURCES = list(GROUPS)
HISTORY = "caiso_fuel_supply_history"
GAP_MONTHS = ("2019-10", "2020-08")
NEGATIVE_MW, NIGHT_SOLAR_MW, STUCK_SOLAR_MW = 5.0, 100.0, 1000.0
# caiso_join.py
JOIN = "2025-12-16T08:00:00Z"
LATE_FROM = "2023-10-31T23:00:00Z"
LATE_TO = "2025-12-02T23:00:00Z"
CJ_OWN = ["batteries_mw", "biogas_mw", "biomass_mw", "coal_mw", "geothermal_mw", "large_hydro_mw", "natural_gas_mw",
          "nuclear_mw", "other_mw", "small_hydro_mw", "solar_mw", "wind_mw"]
CJ_ALL = CJ_OWN + ["imports_mw"]
# impossible_hours.py
JUMP = 0.25
RANGE = (1 / 3, 3.0)
# mix_stress.py
OPERATING, RETIRED = "eia860m_operating_generators", "eia860m_retired_generators_all"
FUELS = ["natural_gas", "coal", "nuclear", "wind", "solar", "hydro", "storage"]
TIGHT = 100
NEAR = 0.9
REPORT = ["solar", "wind", "natural_gas"]     # stress.py: tight_solar, tight_wind, tight_gas


def p(*a):
    print(*a)
    sys.stdout.flush()


def header_rows(path):
    with open(path, encoding="utf-8") as f:
        n = 0
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    return n


def mtime(path):
    return dt.datetime.fromtimestamp(os.stat(path).st_mtime, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---- impossible_hours.py ------------------------------------------------------------------------------------------
def _local(d, jump):
    v = d.where(d > 0)
    around = pd.concat([v.shift(k) for k in (-2, -1, 1, 2)], axis=1).median(axis=1)
    ok = v.notna() & ~((v - around).abs() > jump * around)
    return around, v.where(ok)


def screen(d, jump=JUMP, rng=RANGE):
    _, kept = _local(d, jump)
    if rng is None or not kept.notna().any():
        return kept
    med = kept.median()
    return kept.where((kept >= rng[0] * med) & (kept <= rng[1] * med))


# ---- caiso_join.py ------------------------------------------------------------------------------------------------
def true_hours(x):
    a, b = pd.Timestamp(LATE_FROM), pd.Timestamp(LATE_TO)
    late = (x.index >= a) & (x.index < b)
    moved = x[late].copy()
    moved.index = moved.index - pd.Timedelta(hours=1)
    kept = x[~late]
    moved = moved[~moved.index.isin(kept.index)]
    return pd.concat([kept, moved]).sort_index()


def caiso_hours():
    path = f"{OUT}/caiso_fuel_supply.csv"
    f = pd.read_csv(path, skiprows=header_rows(path), usecols=["entity", "variable", "ts_utc", "value"])
    if set(f["entity"]) != {"caiso:ISO"}:
        raise RuntimeError(f"caiso_fuel_supply: entities {sorted(set(f['entity']))}, expected caiso:ISO alone")
    w = f.pivot(index="ts_utc", columns="variable", values="value")
    missing = [c for c in CJ_ALL if c not in w]
    if missing:
        raise RuntimeError(f"caiso_fuel_supply: no {missing}")
    w = w.dropna(subset=CJ_ALL)
    w["net_generation_mwh"] = w[CJ_OWN].sum(axis=1)
    return w


# ---- mix_profile.py -----------------------------------------------------------------------------------------------
def grouped(d, groups):
    out = pd.DataFrame(index=d.index)
    for k in ("demand", "net_generation", "interchange"):
        out[k] = d[k] if k in d else np.nan
    for g, codes in groups.items():
        have = [c for c in codes if c in d]
        out[g] = d[have].sum(axis=1, min_count=1) if have else np.nan
    return out


def eia_hourly_from_extract(ba, label):
    """mix_profile.eia_hourly, from the workbook's hours as d2_workbook.py wrote them (the same columns, the same dating)."""
    path = os.path.join(HERE, f"d2_wb_{ba.lower()}_{label}.csv")
    d = pd.read_csv(path)
    d["ts"] = pd.to_datetime(d["ts_utc"], utc=True)
    d = d.drop(columns="ts_utc").drop_duplicates("ts").set_index("ts").sort_index()
    if ba == "CISO":
        d = true_hours(d)
    d["demand"] = screen(d["demand"])
    return grouped(d, GROUPS)


def caiso_own():
    w = caiso_hours()
    w.index = pd.to_datetime(w.index, utc=True)
    w = w[w.index >= pd.Timestamp(JOIN)]
    d = w.rename(columns={"net_generation_mwh": "net_generation"})
    d["demand"] = np.nan
    d["interchange"] = -d["imports_mw"]
    return grouped(d, OWN_GROUPS)


def own_impossible(w, tz):
    never_negative = ["natural_gas_mw", "coal_mw", "nuclear_mw", "geothermal_mw", "biomass_mw", "biogas_mw", "large_hydro_mw", "small_hydro_mw"]
    local = w.index.tz_convert(tz)
    negative = (w[never_negative] < -NEGATIVE_MW).any(axis=1)
    night = pd.Series((local.hour >= 22) | (local.hour < 4), index=w.index) & (w["solar_mw"] > NIGHT_SOLAR_MW)
    step = pd.Series(w.index, index=w.index).diff() == pd.Timedelta(hours=1)
    stuck = step & (w["solar_mw"].diff() == 0) & (w["solar_mw"] > STUCK_SOLAR_MW)
    clock = pd.date_range(w.index.min(), w.index.max(), freq="h")
    screened = screen(w["net_generation"].reindex(clock)).reindex(w.index).isna()
    return negative | night | stuck | screened


def caiso_gap():
    path = f"{OUT}/{HISTORY}.csv"
    f = pd.read_csv(path, skiprows=header_rows(path), usecols=["entity", "variable", "ts_utc", "value"], dtype={"entity": "category", "variable": "category"})
    if set(f["entity"].unique()) != {"caiso:ISO"}:
        raise RuntimeError(f"{HISTORY}: entities {sorted(set(f['entity'].unique()))}, expected caiso:ISO alone")
    f = f[(f["ts_utc"] >= "2019-09-30") & (f["ts_utc"] < "2020-09-02")]      # the gap's months and a day each side (memory); cut exactly below
    w = f.pivot(index="ts_utc", columns="variable", values="value").dropna(subset=CJ_ALL)
    w.index = pd.to_datetime(w.index, utc=True)
    tz = GRIDS["caiso"]["tz"]
    a, b = pd.Timestamp(f"{GAP_MONTHS[0]}-01", tz=tz), (pd.Period(GAP_MONTHS[1]) + 1).to_timestamp().tz_localize(tz)
    w = w[(w.index >= a) & (w.index < b)].copy()
    w["net_generation"] = w[CJ_OWN].sum(axis=1)
    bad = own_impossible(w, tz)
    w = w[~bad].copy()
    w["demand"] = np.nan
    w["interchange"] = -w["imports_mw"]
    return grouped(w, OWN_GROUPS), a, b, int(bad.sum())


def flags(x, grid):
    total = x[SOURCES].sum(axis=1, min_count=1)
    tol = TOLERANCE            # LOOSE holds PJM only
    share = x[SOURCES].clip(lower=0).sum() / x[SOURCES].clip(lower=0).sum().sum()
    main = [k for k in SOURCES if share[k] >= MAIN]
    x["unreported"] = x[main].isna().any(axis=1) & x["net_generation"].notna()
    x["held"] = x["net_generation"].notna() & (x["net_generation"] > 0) & total.notna() \
        & ((total - x["net_generation"]).abs() <= tol * x["net_generation"]) & ~x["unreported"]
    return tol, main


def finish_hours(grid, x):
    """The tail of mix_profile.hours_of: from January 2019 local, the held flag, the local day, month and hour."""
    g = GRIDS[grid]
    x = x[x.index >= pd.Timestamp(f"{FIRST}-01", tz=g["tz"]).tz_convert("UTC")].copy()
    tol, main = flags(x, grid)
    local = x.index.tz_convert(g["tz"])
    x["day"] = local.strftime("%Y-%m-%d")
    x["month"] = local.strftime("%Y-%m")
    x["hour"] = local.hour
    n = len(x)
    p(f"  {grid}: {n:,} hours from {x.index.min():%Y-%m-%d} to {x.index.max():%Y-%m-%dT%H:%MZ}, {int(x['held'].sum()):,} held, {n - int(x['held'].sum()):,} not "
      f"(net generation blank or not positive, the sources off it by more than {tol:.0%}, or, {int(x['unreported'].sum()):,} of them, a main source blank: {', '.join(main)})")
    return x


def hours_of_workbook(grid, label):
    """mix_profile.hours_of on the workbook's hours."""
    g = GRIDS[grid]
    x = eia_hourly_from_extract(g["ba"], label)
    x["side"] = "eia930"
    if grid == "caiso":
        own = caiso_own()
        own["demand"] = x["demand"].reindex(own.index)
        own["side"] = "caiso"
        eia = x[x.index < pd.Timestamp(JOIN)]
        filled, a, b, impossible = caiso_gap()
        filled["demand"] = x["demand"].reindex(filled.index)
        filled["side"] = "caiso"
        own = own[own.index <= x.index.max()]     # the stored table's own supply ended with its run; here the join's hours stop where the workbook stops
        x = pd.concat([eia[(eia.index < a) | (eia.index >= b)], filled, own]).sort_index()
        p(f"  caiso: the months of the hydro gap from CAISO's own supply ({len(filled):,} hours of {HISTORY}; {impossible:,} left out as impossible); CAISO's own from the join, {len(own):,} hours")
    return finish_hours(grid, x)


def read_x(name):
    path = os.path.join(HERE, f"d2_x_{name}.csv")
    return pd.read_csv(path, dtype=str, keep_default_na=False)


def hours_of_csv_ercot():
    """ERCOT's hours from the warehouse's CSV tables, in the frame mix_profile.eia_hourly gives: one row a clock hour,
    a value the table does not hold is a blank."""
    def series(d, var):
        s = d[d["variable"] == var]
        dup = int(s.duplicated("ts_utc").sum())
        if dup:
            p(f"    {var}: {dup} hours held twice; the first kept")
            s = s.drop_duplicates("ts_utc")
        v = pd.to_numeric(s["value"], errors="coerce")
        return pd.Series(v.values, index=pd.to_datetime(s["ts_utc"], utc=True))

    dem = read_x("eia930_ba_demand_hourly")
    dem = dem[dem["entity"] == "eia930:ERCO"]
    b = dem[dem["variable"] == "demand_mw"]["x_basis"].value_counts().to_dict()
    p(f"    eia930_ba_demand_hourly, eia930:ERCO demand_mw: {int((dem['variable'] == 'demand_mw').sum()):,} rows; x_basis {b}")
    sup = read_x("eia930_ba_supply_hourly")
    sup = sup[sup["entity"] == "eia930:ERCO"]
    p(f"    eia930_ba_supply_hourly, eia930:ERCO: {sup['variable'].value_counts().to_dict()}; x_basis {sup['x_basis'].value_counts().to_dict()}")
    ws = read_x("eia930_ba_wind_solar_hourly")
    ws = ws[ws["entity"] == "eia930:ERCO"]
    p(f"    eia930_ba_wind_solar_hourly, eia930:ERCO: {ws['variable'].value_counts().to_dict()}")
    tex = read_x("eia930_region_fuel_hourly")
    p(f"    eia930_region_fuel_hourly, eia930:TEX: {tex['variable'].value_counts().to_dict()}; x_bas (authorities summed) {tex['x_bas'].value_counts().to_dict()}")
    cols = {"demand": series(dem, "demand_mw"), "net_generation": series(sup, "net_generation_mw"), "interchange": series(sup, "total_interchange_mw"),
            "wind": series(ws, "net_generation_wind_mw"), "solar": series(ws, "net_generation_solar_mw")}
    for k in ("natural_gas", "coal", "nuclear", "hydro", "storage", "other"):
        cols[k] = series(tex, f"net_generation_{k}_mw")
    lo = min(s.index.min() for s in cols.values())
    hi = max(s.index.max() for s in cols.values())
    clock = pd.date_range(lo, hi, freq="h")
    d = pd.DataFrame({k: s.reindex(clock) for k, s in cols.items()}, index=clock)
    # the region's own wind and solar against the authority's (a check that region TEX is ERCO alone)
    for k in ("wind", "solar"):
        r = series(tex, f"net_generation_{k}_mw").reindex(clock)
        both = r.notna() & d[k].notna()
        p(f"    {k}: region TEX and authority ERCO both held in {int(both.sum()):,} hours; differing in {int((both & (r != d[k])).sum()):,}")
    d["demand"] = screen(d["demand"])
    out = d[["demand", "net_generation", "interchange"] + SOURCES].copy()
    out["side"] = "eia930"
    return finish_hours("ercot", out)


# ---- mix_stress.py ------------------------------------------------------------------------------------------------
def capacity(bas):
    cols = ["balancing_authority", "technology_group", "nameplate_mw", "operating_year", "operating_month"]

    def read(name, c):
        path = f"{OUT}/{name}.csv"
        return pd.read_csv(path, skiprows=header_rows(path), usecols=c, dtype=str, keep_default_na=False)

    op = read(OPERATING, cols).assign(end="")
    rt = read(RETIRED, cols + ["status_date"])
    rt = rt.assign(end=rt["status_date"].str[:7]).drop(columns="status_date")
    u = pd.concat([op, rt], ignore_index=True)
    u = u[u["balancing_authority"].isin(bas) & u["technology_group"].isin(FUELS)].copy()   # the table reads seven authorities; two are read here
    u["mw"] = pd.to_numeric(u["nameplate_mw"], errors="coerce")
    u = u[u["mw"] > 0]
    y, m = pd.to_numeric(u["operating_year"], errors="coerce"), pd.to_numeric(u["operating_month"], errors="coerce").fillna(1)
    u["start"] = [f"{int(a):04d}-{int(b):02d}" if a == a else "0000-00" for a, b in zip(y, m)]
    months = pd.period_range(FIRST, pd.Timestamp.now(tz="UTC").strftime("%Y-%m"), freq="M").strftime("%Y-%m")
    out = {}
    for (ba, fuel), g in u.groupby(["balancing_authority", "technology_group"]):
        out[(ba, fuel)] = pd.Series([float(g.loc[(g["start"] <= mo) & ((g["end"] == "") | (g["end"] > mo)), "mw"].sum()) for mo in months], index=months)
    return out


def used_hours(grid, x, caps):
    """mix_stress.grid_rows, lines 192 to 234: the hours the table uses, with net load. Nothing changed."""
    g = GRIDS[grid]
    ba, tz = g["ba"], g["tz"]
    d = x[x["held"] & x["demand"].notna()].copy()
    d["year"] = d.index.tz_convert(tz).year
    eia = d["side"] == "eia930"
    tested = eia & d["interchange"].notna()
    closes = (d["demand"] - (d["net_generation"] - d["interchange"])).abs() <= BALANCE * d["demand"]
    ratio = d["demand"] / d["net_generation"]
    ok_ratio = ratio[tested & closes]
    lo, hi = (ok_ratio.quantile(0.005), ok_ratio.quantile(0.995)) if len(ok_ratio) else (0.0, np.inf)
    unbalanced = (tested & ~closes) | (eia & ~tested & ~ratio.between(lo, hi))
    prev = d[["net_generation", "wind", "solar"]].shift(1)
    stale = (d.index.to_series().diff() == pd.Timedelta(hours=1)).values & (d[["net_generation", "wind", "solar"]].fillna(-1.0) == prev.fillna(-1.0)).all(axis=1).values \
        & (d["net_generation"] > 0).values
    p(f"  {grid}: of {len(d):,} held hours with a demand, {int(unbalanced.sum()):,} not used because EIA's own balance does not close "
      f"({int((eia & ~tested).sum()):,} hours with interchange blank, demand over net generation outside {lo:.2f} to {hi:.2f}) and "
      f"{int((stale & ~unbalanced.values).sum()):,} because the hour repeats the hour before to the MW")
    d = d[~unbalanced.values & ~stale].copy()
    d["cap_ws"] = 0.0
    d["ws"] = 0.0
    reported, dropped = {}, 0
    keep = pd.Series(True, index=d.index)
    for k in ("wind", "solar"):
        for year, y in d.groupby("year"):
            if not (y[k].fillna(0.0) > 0).any():
                continue
            reported.setdefault(year, []).append(k)
            blank = y.index[y[k].isna()]
            keep[blank] = False
            dropped += len(blank)
            d.loc[y.index, "ws"] += y[k].clip(lower=0).fillna(0.0)
            if (ba, k) in caps:
                d.loc[y.index, "cap_ws"] += caps[(ba, k)].reindex(y["month"]).values
    d = d[keep].copy()
    if dropped:
        p(f"  {grid}: {dropped:,} held hours not used: wind or solar blank in a year that reports it")
    d["storage"] = d["storage"].fillna(0.0)
    d["net"] = d["demand"] - d["ws"]
    return d


def tight_block(y, by, ba, caps):
    """mix_stress.grid_rows, lines 276 to 289, with the column the 100 hours are chosen by as an argument ("net" is
    the table's). Returns the 100 hours and, by fuel, (mean MW, mean capacity MW, share of capacity pct)."""
    tight = y.nlargest(TIGHT, by)
    out = {}
    for fuel in FUELS:
        if not (y[fuel].fillna(0.0) > 0).any():
            continue
        mw = tight[fuel].clip(lower=0).fillna(0.0).mean()
        if fuel in ("hydro", "storage") or (ba, fuel) not in caps:
            continue
        cap = caps[(ba, fuel)].reindex(tight["month"]).values
        if not np.isfinite(cap).all() or (cap <= 0).any():
            continue
        out[fuel] = (float(mw), float(cap.mean()), 100.0 * float((tight[fuel].clip(lower=0).fillna(0.0).values / cap).mean()))
    return tight, out


def stored_table():
    path = f"{OUT}/grid_stress_yearly.csv"
    t = pd.read_csv(path, skiprows=header_rows(path), usecols=["entity", "variable", "ts_utc", "value", "retrieved_at", "x_at"], dtype=str, keep_default_na=False)
    t = t[t["entity"].isin(["iso:ercot", "iso:caiso"])].copy()      # the other grids' rows are not read further
    t["year"] = t["ts_utc"].str[:4].astype(int)
    t["value"] = pd.to_numeric(t["value"])
    dup = int(t.duplicated(["entity", "variable", "year"]).sum())
    p(f"grid_stress_yearly.csv: modified {mtime(path)}; {len(t):,} rows of iso:ercot and iso:caiso; retrieved_at {sorted(t['retrieved_at'].unique())}; keys held twice: {dup}")
    return {(r.entity[4:], r.variable, r.year): (r.value, r.x_at) for r in t.itertuples()}


def hours_line(tight, tz):
    c = pd.Series(tight.index.tz_convert(tz).hour).value_counts().sort_index()
    return " ".join(f"{int(h):02d}:{int(n)}" for h, n in c.items())


def months_line(tight, tz):
    c = pd.Series(tight.index.tz_convert(tz).month).value_counts().sort_index()
    return " ".join(f"{int(h):02d}:{int(n)}" for h, n in c.items())


def run(grid, basis, x, caps, stored, results):
    g = GRIDS[grid]
    ba, tz = g["ba"], g["tz"]
    d = used_hours(grid, x, caps)
    last = x.index.max()
    p(f"\n  {g['name']}, basis {basis}: by year. 'table' is grid_stress_yearly's stored value; 'net' the 100 used hours of highest net load (the table's rule, recomputed); "
      f"'demand' the 100 used hours of highest demand. Shares are percent of installed capacity.")
    for year, y in d.groupby("year"):
        a = pd.Timestamp(f"{year}-01-01", tz=tz)
        b = min(pd.Timestamp(f"{year + 1}-01-01", tz=tz), last.tz_convert(tz) + pd.Timedelta(hours=1))
        due = int(round((b - a) / pd.Timedelta(hours=1)))
        part = b < pd.Timestamp(f"{year + 1}-01-01", tz=tz)
        if len(y) < NEAR * due:
            p(f"  {year}: {len(y):,} of {due:,} hours used: under nine tenths, not written by the table's rule; no figure")
            continue
        s = lambda v: stored.get((grid, v, year), (None, ""))  # noqa: E731
        tn, fn = tight_block(y, "net", ba, caps)
        td, fd = tight_block(y, "demand", ba, caps)
        both = len(set(tn.index) & set(td.index))
        f3 = lambda v: "none" if v is None else f"{v:,.3f}"  # noqa: E731
        note = ""
        if part:
            end = (b - pd.Timedelta(hours=1)).tz_convert("UTC").strftime("%Y-%m-%dT%H:%MZ")
            note = f" (part year, to the hour starting {end})"
        p(f"\n  {year}{note}: hours used {len(y):,} of {due:,} due (table hours_held {f3(s('hours_held')[0])}, hours_in_year {f3(s('hours_in_year')[0])})")
        p(f"    peak demand {y['demand'].max():,.0f} MW at {y['demand'].idxmax():%Y-%m-%dT%H:%MZ} (table {f3(s('peak_demand_mw')[0])} at {s('peak_demand_mw')[1]}); "
          f"peak net load {y['net'].max():,.0f} MW at {y['net'].idxmax():%Y-%m-%dT%H:%MZ} (table {f3(s('net_load_peak_mw')[0])} at {s('net_load_peak_mw')[1]})")
        p(f"    mean net load of the 100 net-load hours {tn['net'].mean():,.3f} MW (table tight_net_load_mw {f3(s('tight_net_load_mw')[0])}); of the 100 demand hours: net load {td['net'].mean():,.3f}, demand {td['demand'].mean():,.3f}; demand of the net-load hours {tn['demand'].mean():,.3f}")
        p(f"    hours in both sets: {both} of {TIGHT}")
        p(f"    local hour of day ({tz}), hour:count  net load: {hours_line(tn, tz)}")
        p(f"    local hour of day ({tz}), hour:count  demand:   {hours_line(td, tz)}")
        p(f"    local month, month:count              net load: {months_line(tn, tz)}")
        p(f"    local month, month:count              demand:   {months_line(td, tz)}")
        for fuel in REPORT:
            st_share, st_cap, st_mw = s(f"tight_{fuel}_share_of_capacity_pct")[0], s(f"capacity_{fuel}_mw")[0], s(f"tight_{fuel}_mw")[0]
            if fuel not in fn or fuel not in fd:
                p(f"    {fuel}: no figure (the source is not reported in the year, or no capacity)")
                continue
            diff = None if st_share is None else fn[fuel][2] - st_share
            p(f"    {fuel:<12} table share {f3(st_share)} (MW {f3(st_mw)}, capacity {f3(st_cap)}) | net share {fn[fuel][2]:.3f} (MW {fn[fuel][0]:,.3f}, capacity {fn[fuel][1]:,.3f})"
              f"{'' if diff is None else f', net less table {diff:+.3f}'} | demand share {fd[fuel][2]:.3f} (MW {fd[fuel][0]:,.3f}, capacity {fd[fuel][1]:,.3f})")
            results.append(dict(grid=grid, basis=basis, year=year, part_year=int(part), fuel=fuel, hours_used=len(y), hours_due=due,
                                table_share_pct="" if st_share is None else st_share, net_load_share_pct=round(fn[fuel][2], 3), demand_share_pct=round(fd[fuel][2], 3),
                                net_load_capacity_mw=round(fn[fuel][1], 3), demand_capacity_mw=round(fd[fuel][1], 3),
                                net_load_fuel_mw=round(fn[fuel][0], 3), demand_fuel_mw=round(fd[fuel][0], 3), hours_in_both_sets=both,
                                net_load_hours_local=hours_line(tn, tz), demand_hours_local=hours_line(td, tz)))
    return d


def compare_hours(a, b, la, lb):
    """Two bases' hours of one grid, hour by hour: how many differ in demand, wind and solar (revised data)."""
    idx = a.index.intersection(b.index)
    p(f"\n  {la} against {lb}: {len(idx):,} hours in both")
    for k in ("demand", "net_generation", "interchange", "wind", "solar", "natural_gas"):
        x, y = a.loc[idx, k], b.loc[idx, k]
        both = x.notna() & y.notna()
        differ = both & (x != y)
        one = x.notna() ^ y.notna()
        by_year = pd.Series(idx.year)[differ.values].value_counts().sort_index().to_dict()
        big = (x - y).abs()[differ].max() if differ.any() else 0.0
        p(f"    {k:<15} both held {int(both.sum()):,}; differing {int(differ.sum()):,} (largest {big:,.0f} MW; by UTC year {by_year}); held in one only {int(one.sum()):,}")
    for k in ("held",):
        x, y = a.loc[idx, k], b.loc[idx, k]
        p(f"    held flag differs in {int((x != y).sum()):,} hours")


def main():
    p("run at", RUN_AT)
    stored = stored_table()
    for name in (OPERATING, RETIRED):
        path = f"{OUT}/{name}.csv"
        with open(path, encoding="utf-8") as f:
            lines = [next(f).strip() for _ in range(3)]
        p(f"{name}.csv: modified {mtime(path)}; header: {' | '.join(ln[:140] for ln in lines)}")
    caps = capacity({"ERCO", "CISO"})
    for k in sorted(caps):
        if k[1] in REPORT:
            c = caps[k]
            p(f"  capacity {k[0]} {k[1]}: " + ", ".join(f"{m} {c[m]:,.1f}" for m in ("2019-01", "2019-12", "2022-12", "2024-12", "2025-12") if m in c.index) + f", {c.index[-1]} {c.iloc[-1]:,.1f} MW")
    results = []
    kept = {}
    p("\n==== ERCOT ====")
    for basis in ("wb20261004", "wb20261130"):
        p(f"\n-- ERCOT, basis {basis}: the workbook's hours (d2_wb_erco_{basis[2:]}.csv)")
        x = hours_of_workbook("ercot", basis[2:])
        kept[basis] = x
        run("ercot", basis, x, caps, stored, results)
    p("\n-- ERCOT, basis csv20261206: the warehouse's hourly CSV tables (d2_x_*.csv)")
    x = hours_of_csv_ercot()
    kept["csv20261206"] = x
    run("ercot", "csv20261206", x, caps, stored, results)
    p("\n-- ERCOT: the three bases hour by hour")
    compare_hours(kept["wb20261004"], kept["wb20261130"], "wb20261004", "wb20261130")
    compare_hours(kept["wb20261130"], kept["csv20261206"], "wb20261130", "csv20261206")
    compare_hours(kept["wb20261004"], kept["csv20261206"], "wb20261004", "csv20261206")
    kept.clear()
    p("\n==== CAISO ====")
    for basis in ("wb20261004", "wb20261130"):
        p(f"\n-- CAISO, basis {basis}: the workbook's hours (d2_wb_ciso_{basis[2:]}.csv), CAISO's own supply in the hydro gap and from the join")
        x = hours_of_workbook("caiso", basis[2:])
        run("caiso", basis, x, caps, stored, results)
    r = pd.DataFrame(results)
    dst = os.path.join(HERE, "d2_result.csv")
    srcs = ["eia930_ba_demand_hourly", "eia930_ba_supply_hourly", "eia930_ba_wind_solar_hourly", "eia930_region_fuel_hourly", "grid_stress_yearly", OPERATING, RETIRED,
            "caiso_fuel_supply", HISTORY]
    head = [
        "# Part D, item D2 (chain 805): data request 2 of docs/reviews/analysis-model-audit-2026-11-26.md. A fuel's mean output as a percent of its installed capacity in the "
        "100 used hours of the year with the highest net load (the rule of grid_stress_yearly, recomputed) and in the 100 used hours with the highest demand. Same hours, "
        "same hour filter, same capacity; only the choice of the 100 hours differs. An internal working file, not a warehouse table.",
        "# Columns: table_share_pct is grid_stress_yearly's stored tight_<fuel>_share_of_capacity_pct (retrieved 2026-10-06T09:50:58Z); net_load_share_pct and demand_share_pct are "
        "computed here; the capacities are the mean installed MW over each set's hours (by each hour's month); the hour lists are local hour:count. part_year 1: the year is not whole.",
        "# Basis: wb20261004 the EIA-930 per-BA workbook of 2026-10-04 (warehouse/raw/eia930_emissions/20261004T021545Z/, the stored table's own input); wb20261130 the workbook of "
        "2026-11-30 (warehouse/raw/eia930_emissions/20261130T185957Z/); csv20261206 (ERCOT only) the hourly CSV tables named below. CAISO: the workbook, with caiso_fuel_supply_history "
        "in the hydro gap and caiso_fuel_supply from the join, as the table's builder reads them.",
        "# Source tables in C:/Users/Shared/Documents/erw/warehouse/output and their modification times (UTC): " + "; ".join(f"{n}.csv {mtime(f'{OUT}/{n}.csv')}" for n in srcs),
        f"# Computed {RUN_AT} by runs/c805/partd/d2_compute.py (after d2_extract.py and d2_workbook.py); its printed output is d2_compute.out",
    ]
    with open(dst, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(head) + "\n")
        r.to_csv(f, index=False, lineterminator="\n")
    p(f"\nwrote {dst}: {len(r)} rows")
    # the draft's sentence, both ways (ERCOT, the stored table's own input)
    e = r[(r["grid"] == "ercot") & (r["basis"] == "wb20261004") & (r["fuel"] == "solar")].set_index("year")
    p("\nDraft 3's sentence (docs/findings/markets_operations/tight-solar-ercot-tight-solar.md), ERCOT, basis wb20261004:")
    p(f"  as it reads (table): {e.loc[2025, 'table_share_pct']:.1f} percent in 2025 against {e.loc[2019, 'table_share_pct']:.1f} percent in 2019")
    p(f"  hours by net load, recomputed: {e.loc[2025, 'net_load_share_pct']:.1f} percent in 2025 against {e.loc[2019, 'net_load_share_pct']:.1f} percent in 2019")
    p(f"  hours by demand: {e.loc[2025, 'demand_share_pct']:.1f} percent in 2025 against {e.loc[2019, 'demand_share_pct']:.1f} percent in 2019")
    return 0


if __name__ == "__main__":
    sys.exit(main())
