"""Chain 896 (portable-laptop window 3, session 18001): the battery tab's two CO2 figures recomputed without the site's code.

Inputs, each read independently of warehouse/derived/battery_carbon*.py:
  1. EPA AVERT's 2023 regional data file for Texas (runs/c896/dl_rdf/texas_2023_rdf.xlsx, fetched from EPA on
     11 December 2026; URL below). The hourly marginal rate is computed here from the RDF's unit tables with AVERT's
     displacement, by this script's own parser.
  2. EIA's hourly consumed intensity, carbon_intensity_hourly (eia930:ERCO, intensity_demand), read from the ERW live
     set (read-only transaction).
  3. The battery model's hourly dispatch, the public file site/public/battery/erw_2026_battery_carbon_marginal.csv
     (charge_mw, discharge_mw, day_left_out only: its two rate columns are read last, to compare, never to compute),
     and site/public/battery/erw_2026_battery_dispatch.csv for the hour's energy price.

No model is called. Nothing is written outside runs/c896/. Usage:
  ../erw/.venv/Scripts/python.exe runs/c896/audit.py > runs/c896/audit.out 2>&1
"""
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
RDF = HERE / "dl_rdf" / "texas_2023_rdf.xlsx"
RDF_URL = "https://www.epa.gov/system/files/documents/2024-04/avert-rdf-2023-epa_netgen_pmvocnh3-texas-20240223-2023.xlsx"
CARBON_CSV = ROOT / "site" / "public" / "battery" / "erw_2026_battery_carbon_marginal.csv"
DISPATCH_CSV = ROOT / "site" / "public" / "battery" / "erw_2026_battery_dispatch.csv"
KG_PER_SHORT_TON = 907.18474
RTE = 0.86
ETA = math.sqrt(RTE)
MW = 100


def rule(title):
    print()
    print("=" * 8, title)


# ---------------------------------------------------------------- 1. AVERT's hourly rate for Texas, 2023, from the RDF
def read_rdf(path):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    rows = list(wb["Data"].iter_rows(min_row=1, max_row=16351, min_col=1, max_col=67, values_only=True))
    load = pd.DataFrame([r[:6] for r in rows[3:8763]], columns=["hour_of_year", "year", "month", "day", "hour", "load_mw"])
    assert len(load) == 8760 and load.hour_of_year.iloc[0] == 1 and load.hour_of_year.iloc[-1] == 8760
    blocks = {}
    for i, r in enumerate(rows):
        name = r[7]
        if isinstance(name, str) and name.startswith("Data:"):
            t = rows[i + 2]                      # the block's column titles: unit fields, then the load bin edges
            assert t[14] == "Full Unit Name", (i, t[14])
            edges = np.array([float(v) for v in t[15:67] if v is not None])
            data = np.zeros(len(edges))
            units = 0
            for u in rows[i + 3:i + 2000]:
                vals = u[15:15 + len(edges)]
                if vals[0] is None:
                    continue
                data += np.array([float(v) for v in vals])
                units += 1
            blocks[name] = (edges, data, units)
    return load, blocks


def avert_hourly(load, blocks):
    eg, gen, n_units = blocks["Data: Generation (MW)"]
    eo, co2_oz, _ = blocks["Data: CO2 Ozone Season (Tons)"]
    en, co2_no, _ = blocks["Data: CO2 Not Ozone Season (Tons)"]
    assert np.array_equal(eg, eo) and np.array_equal(eg, en)
    L = load.load_mw.to_numpy(float)
    d = 0.005 * L.mean()
    oz = load.month.between(5, 9).to_numpy()
    g1, g0 = np.interp(L, eg, gen), np.interp(L - d, eg, gen)
    c1 = np.where(oz, np.interp(L, eg, co2_oz), np.interp(L, eg, co2_no))
    c0 = np.where(oz, np.interp(L - d, eg, co2_oz), np.interp(L - d, eg, co2_no))
    out = load.copy()
    out["d_gen_mwh"] = g1 - g0
    out["d_co2_kg"] = (c1 - c0) * KG_PER_SHORT_TON
    out["rate"] = out.d_co2_kg / out.d_gen_mwh
    out["gen_at_load"] = g1
    return out, d, n_units, eg


# ---------------------------------------------------------------- 2. the inputs of the dispatch side
def read_dispatch():
    cm = pd.read_csv(CARBON_CSV, comment="#")
    dp = pd.read_csv(DISPATCH_CSV, comment="#")
    dp = dp[dp.in_last_twelve == 1][["hour_utc", "hour_local", "hour_of_day", "price_energy_usd_mwh", "charge_mw", "discharge_mw",
                                     "award_regup_mw", "award_regdn_mw", "award_rrs_mw", "award_ecrs_mw", "award_nspin_mw"]]
    m = cm.merge(dp, on="hour_utc", how="left", suffixes=("", "_nov26"))
    return m


def read_intensity(lo, hi):
    from live import q
    rows = q("select ts_utc, value, retrieved_at from public.series where table_name = 'carbon_intensity_hourly' "
             "and entity = 'eia930:ERCO' and variable = 'intensity_demand' and ts_utc >= %s and ts_utc < %s", (lo, hi))
    df = pd.DataFrame(rows, columns=["ts", "value", "retrieved_at"])
    df["hour_utc"] = pd.to_datetime(df.ts, utc=True).dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    return df


# ---------------------------------------------------------------- 3. the sum, the page's rule written again
def tons(df, rate_col, label=None, quiet=False):
    """t CO2 avoided per MW over the kept days; day-end energy left out of the charge at the day's charge-weighted rate."""
    kept = df[df.keep]
    tot = 0.0
    left_t = 0.0
    left_mwh = 0.0
    ch = dis = ch_kg = dis_kg = 0.0
    for day, g in kept.groupby("local_day"):
        c, dd, r = g.charge_mw.to_numpy(), g.discharge_mw.to_numpy(), g[rate_col].to_numpy(float)
        soc_end = float(np.sum(ETA * c - dd / ETA))
        left = max(0.0, soc_end) / ETA
        cr = float(np.sum(c * r) / np.sum(c)) if c.sum() > 0 else 0.0
        tot += float(np.sum(dd * r) - np.sum(c * r) + left * cr)
        left_t += left * cr
        left_mwh += left
        ch += c.sum(); dis += dd.sum(); ch_kg += float(np.sum(c * r)); dis_kg += float(np.sum(dd * r))
    t = tot / 1000
    if not quiet:
        print(f"{label or rate_col}: {kept.local_day.nunique()} days kept; charged {ch:.4f} MWh/MW at {ch_kg / ch:.2f} kg/MWh; "
              f"discharged {dis:.4f} at {dis_kg / dis:.2f}; left at days' ends {left_mwh:.4f} MWh/MW ({left_t / 1000:.4f} t); "
              f"t avoided per MW {t:.4f}; for {MW} MW {t * MW:,.0f} t")
    return dict(t=t, ch=ch, dis=dis, ch_rate=ch_kg / ch, dis_rate=dis_kg / dis, left_mwh=left_mwh, left_t=left_t / 1000,
                days=kept.local_day.nunique())


# ---------------------------------------------------------------- 4. an energy-only dispatch of this script's own
def own_lp(prices, duration=4.0, cycles=1.0):
    """One day, 1 MW, perfect foresight, energy only: max sum p (d - c); soc_t = soc_{t-1} + eta c_t - d_t / eta in
    [0, duration], start empty; delivered energy at most cycles x duration. Returns charge, discharge."""
    T = len(prices)
    p = np.asarray(prices, float)
    obj = np.concatenate([p, -p])
    low = np.tril(np.ones((T, T)))
    A = np.vstack([np.hstack([ETA * low, -low / ETA]), np.hstack([-ETA * low, low / ETA]),
                   np.concatenate([np.zeros(T), np.ones(T)])[None, :]])
    b = np.concatenate([np.full(T, duration), np.zeros(T), [cycles * duration]])
    res = linprog(obj, A_ub=A, b_ub=b, bounds=[(0, 1)] * (2 * T), method="highs")
    if res.status != 0:
        raise RuntimeError(res.message)
    c, d = res.x[:T].copy(), res.x[T:].copy()
    both = np.minimum(c, d / RTE)
    both[p < 0] = 0
    c -= both; d -= both * RTE
    return np.clip(c, 0, 1), np.clip(d, 0, 1)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    rule("1. AVERT's 2023 Texas RDF, read by this script")
    print("file:", RDF_URL, "(fetched 2026-12-11)")
    load, blocks = read_rdf(RDF)
    for k, (e, v, n) in blocks.items():
        print(f"  block {k!r}: {len(e)} edges {e[0]:.0f} to {e[-1]:.0f} MW, {n} units")
    av, d, n_units, edges = avert_hourly(load, blocks)
    print(f"fossil load 2023: mean {load.load_mw.mean():,.0f} MW, min {load.load_mw.min():,.0f}, max {load.load_mw.max():,.0f}; displacement d = {d:,.1f} MW")
    print(f"generation at the hour's load against the load: mean ratio {np.mean(av.gen_at_load / load.load_mw):.4f}")
    uni = av.d_co2_kg.sum() / av.d_gen_mwh.sum()
    print(f"uniform displacement, the year: {uni:.2f} kg/MWh = {uni / 0.45359237:.2f} lb/MWh (method doc: 1,234.55 lb/MWh this way; EPA's uniform EE 1,293.73 at retail, 1,236.65 at generation)")
    print(f"hourly rate: mean {av.rate.mean():.1f} kg/MWh; percentiles 1/10/50/90/99: " +
          ", ".join(f"{av.rate.quantile(x):.0f}" for x in (0.01, 0.1, 0.5, 0.9, 0.99)) + f"; hours below zero {int((av.rate < 0).sum())}")
    prof = av.groupby(["month", "hour"]).rate.mean()
    print("hour-of-day mean (all months), local standard time, kg/MWh:")
    hod = av.groupby("hour").rate.mean()
    print("  " + " ".join(f"{h}:{v:.0f}" for h, v in hod.items()))
    spread = av.groupby(["month", "hour"]).rate.agg(["mean", "std", "min", "max"])
    print(f"within a month-hour cell: mean std {spread['std'].mean():.1f} kg/MWh; widest cell {(spread['max'] - spread['min']).max():.0f}")
    print("month means:", " ".join(f"{m}:{v:.0f}" for m, v in av.groupby("month").rate.mean().items()))
    # the rate as a function of fossil load: AVERT's curve, at the bin edges
    curve = pd.DataFrame({"load": np.linspace(edges[0] + d, edges[-1], 12)})
    print("AVERT's curve, non-ozone season, rate at a fossil load (MW: kg/MWh):")
    _, gen, _ = blocks["Data: Generation (MW)"]
    _, co2n, _ = blocks["Data: CO2 Not Ozone Season (Tons)"]
    for Lx in [10000, 15000, 20000, 25000, 30000, 35000, 40000, 45000, 50000, 55000, 60000]:
        r = (np.interp(Lx, edges, co2n) - np.interp(Lx - d, edges, co2n)) / (np.interp(Lx, edges, gen) - np.interp(Lx - d, edges, gen)) * KG_PER_SHORT_TON
        print(f"  {Lx:,}: {r:.0f}", end="")
    print()

    rule("2. The dispatch and the intensity")
    m = read_dispatch()
    print(f"model hours in the carbon file: {len(m)}; local days {m.local_day.nunique()}; months {m.local_month.min()} to {m.local_month.max()}")
    diff = (m.charge_mw - m.charge_mw_nov26).abs().max(), (m.discharge_mw - m.discharge_mw_nov26).abs().max()
    nmiss = int(m.charge_mw_nov26.isna().sum())
    print(f"against the dollars' file of 26 November (same hours): largest gap charge {diff[0]:.6f}, discharge {diff[1]:.6f}; hours not in it {nmiss}")
    ci = read_intensity("2025-10-31", "2026-11-02")
    print(f"live set intensity rows read: {len(ci)}; retrieved_at {ci.retrieved_at.min()} to {ci.retrieved_at.max()}")
    m = m.merge(ci[["hour_utc", "value"]].rename(columns={"value": "avg_live"}), on="hour_utc", how="left")
    both = m.dropna(subset=["avg_live", "average_kg_per_mwh"])
    print(f"live intensity against the file's column, {len(both)} hours: largest gap {np.abs(both.avg_live - both.average_kg_per_mwh).max():.4f} kg/MWh; "
          f"hours the file holds and the live set does not {int((m.avg_live.isna() & m.average_kg_per_mwh.notna()).sum())}; the reverse {int((m.avg_live.notna() & m.average_kg_per_mwh.isna()).sum())}")
    # the local standard hour of Texas: UTC-6
    ts = pd.to_datetime(m.hour_utc, utc=True) - pd.Timedelta(hours=6)
    m["lst_month"], m["lst_hour"], m["lst_day"] = ts.dt.month, ts.dt.hour, ts.dt.day
    m["marg_own"] = [prof.loc[(mo, h)] for mo, h in zip(m.lst_month, m.lst_hour)]
    hoy = av.set_index(["month", "day", "hour"]).rate
    m["marg_hoy"] = [hoy.get((mo, dy, h), np.nan) for mo, dy, h in zip(m.lst_month, m.lst_day, m.lst_hour)]
    m.loc[m.avg_live.isna(), ["marg_own", "marg_hoy"]] = np.nan
    gap = np.abs(m.marg_own - m.marginal_kg_per_mwh).max()
    print(f"this script's month-hour rate against the file's marginal column: largest gap {gap:.4f} kg/MWh")
    active = (m.charge_mw > 0) | (m.discharge_mw > 0)
    bad_days = set(m.loc[active & m.avg_live.isna(), "local_day"])
    m["keep"] = ~m.local_day.isin(bad_days)
    print(f"days left out (an active hour with no intensity): {len(bad_days)}: {sorted(bad_days)}; the file flags {m.loc[m.day_left_out == 1, 'local_day'].nunique()}")

    rule("3. The two figures, recomputed")
    a = tons(m, "avg_live", "average rate (EIA-930 consumed, live set)")
    mg = tons(m, "marg_own", "marginal rate (AVERT 2023, month x local standard hour, this script's parse)")
    print(f"page: +4,721 t (47.2056 t/MW) and -9,942 t (-99.4235 t/MW)")
    print(f"this script: {a['t'] * MW:+,.1f} t and {mg['t'] * MW:+,.1f} t")

    rule("4. Where the marginal figure comes from: losses against shifting")
    for lab, r in (("average", a), ("marginal", mg)):
        loss = (r["ch"] - r["dis"] - r["left_mwh"]) * r["ch_rate"] / 1000
        shift = r["dis"] * (r["dis_rate"] - r["ch_rate"]) / 1000
        print(f"{lab}: ratio discharge/charge rate {r['dis_rate'] / r['ch_rate']:.4f} (break-even {1 / (r['dis'] / (r['ch'] - r['left_mwh'])):.4f}); "
              f"losses {-loss:+.2f} t/MW, shifting {shift:+.2f} t/MW, approx sum {shift - loss:+.2f} (exact {r['t']:+.2f})")

    rule("5. The hours the dispatch uses")
    k = m[m.keep]
    by_h = k.groupby("lst_hour")[["charge_mw", "discharge_mw"]].sum()
    print("MWh per MW by local standard hour (charge / discharge):")
    print("  " + " ".join(f"{h}:{r.charge_mw:.0f}/{r.discharge_mw:.0f}" for h, r in by_h.iterrows()))
    tot_c = k.charge_mw.sum()
    for lo, hi, lab in ((-1e9, 0, "price <= 0"), (0, 10, "0 < price <= 10"), (10, 20, "10 < price <= 20"), (20, 1e9, "price > 20")):
        sel = (k.price_energy_usd_mwh > lo) & (k.price_energy_usd_mwh <= hi) if lo > -1e9 else (k.price_energy_usd_mwh <= hi)
        print(f"  charge in hours with {lab} (RTM hub average, the model's price): {k.loc[sel, 'charge_mw'].sum():.1f} MWh/MW, {k.loc[sel, 'charge_mw'].sum() / tot_c:.1%}")
    res_award = k[["award_regup_mw", "award_regdn_mw", "award_rrs_mw", "award_ecrs_mw", "award_nspin_mw"]].clip(lower=0).sum().sum()
    print(f"reserve awards (MW-hours per MW, all products) on kept days: {res_award:,.0f}; hours idle in energy: {int(((k.charge_mw == 0) & (k.discharge_mw == 0)).sum())} of {len(k)}")

    rule("6. Tests of the marginal figure")
    # 6a. the hour of the year instead of the month-hour mean
    tons(m, "marg_hoy", "6a. AVERT 2023 by the same calendar hour (not a mean)")
    # 6b. renewable on the margin when the price is at or below zero
    for cut in (0, 5, 10, 15):
        col = f"marg_cut{cut}"
        m[col] = np.where(m.price_energy_usd_mwh <= cut, 0.0, m.marg_own)
        m.loc[m.avg_live.isna(), col] = np.nan
        tons(m, col, f"6b. rate 0 where the hub price <= {cut} USD/MWh")
    # 6c. the share of the charge that would have to be zero-carbon for the sign to turn
    s_star = 1 - (mg["dis"] * mg["dis_rate"]) / ((mg["ch"] - mg["left_mwh"]) * mg["ch_rate"])
    print(f"6c. break-even: the figure is zero if {s_star:.1%} of the charging energy (net of the day-end energy) was met at zero CO2 at the margin, the rest at AVERT's rate")
    # 6d. round trip
    for rte in (0.86, 0.89, 0.92):
        print(f"6d. a round trip of {rte:.0%}: break-even ratio {1 / rte:.4f}; AVERT's ratio here {mg['dis_rate'] / mg['ch_rate']:.4f}; the average's {a['dis_rate'] / a['ch_rate']:.4f}")
    # 6e. a flat marginal rate (AVERT's year mean in the kept hours)
    flat = float(np.nanmean(m.loc[m.keep, "marg_own"]))
    m["marg_flat"] = np.where(m.avg_live.isna(), np.nan, flat)
    tons(m, "marg_flat", f"6e. one flat rate ({flat:.1f} kg/MWh): the losses alone")

    rule("7. This script's own energy-only dispatch (perfect foresight, 4 h, 86 percent, one cycle a day)")
    own = []
    for day, g in m.groupby("local_day"):
        p = g.price_energy_usd_mwh.to_numpy(float)
        if np.isnan(p).any():
            continue
        c, d = own_lp(p)
        own.append(pd.DataFrame({"hour_utc": g.hour_utc.to_numpy(), "c_own": c, "d_own": d}))
    own = pd.concat(own)
    m2 = m.merge(own, on="hour_utc", how="left")
    m2["charge_mw"], m2["discharge_mw"] = m2.c_own.fillna(0), m2.d_own.fillna(0)
    active2 = (m2.charge_mw > 1e-9) | (m2.discharge_mw > 1e-9)
    bad2 = set(m2.loc[active2 & m2.avg_live.isna(), "local_day"]) | set(m2.loc[m2.price_energy_usd_mwh.isna(), "local_day"])
    m2["keep"] = ~m2.local_day.isin(bad2)
    a2 = tons(m2, "avg_live", "7. own dispatch, average")
    g2 = tons(m2, "marg_own", "7. own dispatch, marginal")
    rev = float(np.nansum(m2.loc[m2.keep, "price_energy_usd_mwh"] * (m2.loc[m2.keep, "discharge_mw"] - m2.loc[m2.keep, "charge_mw"])))
    print(f"   its energy revenue on kept days: {rev:,.0f} USD/MW; days kept {m2.loc[m2.keep, 'local_day'].nunique()}")
    m2["marg_cut0"] = np.where(m2.price_energy_usd_mwh <= 0, 0.0, m2.marg_own)
    m2.loc[m2.avg_live.isna(), "marg_cut0"] = np.nan
    tons(m2, "marg_cut0", "7. own dispatch, marginal, rate 0 where the price <= 0")

    out = HERE / "audit_hours.csv"
    m[["hour_utc", "local_day", "keep", "charge_mw", "discharge_mw", "price_energy_usd_mwh", "avg_live", "marg_own", "marg_hoy"]].to_csv(out, index=False)
    print("\nhours written to", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
