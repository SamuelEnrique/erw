"""Chain 896 (session 18002): two tests of the marginal figure that use AVERT's own curve, not its 2023 month-hour means.

  A. The time zone of the RDF's hours and its load against EIA-930's Texas fossil generation in 2023 (the mapping check).
  B. AVERT's 2023 fleet curve applied at each hour's actual fossil load of the page's year (Nov 2025 to Oct 2026), from
     EIA-930's hourly Texas generation by fuel (eia930_region_fuel_hourly, eia930:TEX, read from the Redivis draft into
     runs/c896/cache/tex_fuel.csv by rq.py). This is AVERT's own displacement with only the load changed to this year's.
  C. The same year: the model's own dispatch for November and December 2023 (erw_2026_battery_dispatch.csv) against
     AVERT's 2023 rate of the very same hour, and against the month-hour means the page uses.

Inputs: runs/c896/audit_hours.csv (written by audit.py), the RDF, the cache. No model call. Usage:
  ../erw/.venv/Scripts/python.exe runs/c896/audit2.py > runs/c896/audit2.out 2>&1
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import audit as A  # noqa: E402


def curve_rate(L, month, edges, gen, co2_oz, co2_no, d):
    oz = (month >= 5) & (month <= 9)
    g1, g0 = np.interp(L, edges, gen), np.interp(L - d, edges, gen)
    c1 = np.where(oz, np.interp(L, edges, co2_oz), np.interp(L, edges, co2_no))
    c0 = np.where(oz, np.interp(L - d, edges, co2_oz), np.interp(L - d, edges, co2_no))
    return (c1 - c0) / (g1 - g0) * A.KG_PER_SHORT_TON


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    load, blocks = A.read_rdf(A.RDF)
    av, d, _, edges = A.avert_hourly(load, blocks)
    _, gen, _ = blocks["Data: Generation (MW)"]
    _, co2_oz, _ = blocks["Data: CO2 Ozone Season (Tons)"]
    _, co2_no, _ = blocks["Data: CO2 Not Ozone Season (Tons)"]

    f = pd.read_csv(HERE / "cache" / "tex_fuel.csv")
    f["ts"] = pd.to_datetime(f.ts_utc, utc=True)
    w = f.pivot_table(index="ts", columns="variable", values="value", aggfunc="first").sort_index()
    w.columns = [c.replace("net_generation_", "").replace("_mw", "") for c in w.columns]
    w["fossil"] = w.coal + w.natural_gas
    w["fossil_other"] = w.fossil + w.other.clip(lower=0)

    A.rule("A. The RDF's hours and load against EIA-930 Texas, 2023")
    for shift in (-7, -6, -5):
        t = pd.to_datetime(dict(year=av.year, month=av.month, day=av.day)) + pd.to_timedelta(av.hour, unit="h") - pd.Timedelta(hours=shift)
        t = t.dt.tz_localize("UTC")
        e = w.reindex(t)
        ok = e.fossil.notna().to_numpy()
        r = np.corrcoef(av.load_mw.to_numpy()[ok], e.fossil.to_numpy()[ok])[0, 1]
        k = av.load_mw.to_numpy()[ok].sum() / e.fossil.to_numpy()[ok].sum()
        ko = av.load_mw.to_numpy()[ok].sum() / e.fossil_other.to_numpy()[ok].sum()
        print(f"RDF hour as UTC{shift:+d}: {ok.sum()} hours matched; correlation with EIA coal+gas {r:.4f}; "
              f"RDF load / EIA coal+gas {k:.4f}; / coal+gas+other {ko:.4f}")
        if shift == -6:
            K = k
    print(f"scale used below: AVERT load = {K:.4f} x EIA coal+gas (UTC-6)")

    A.rule("B. AVERT's 2023 curve at the page's year's own fossil load")
    h = pd.read_csv(HERE / "audit_hours.csv")
    h["ts"] = pd.to_datetime(h.hour_utc, utc=True)
    e = w.reindex(h.ts)
    h["fossil"] = e.fossil.to_numpy()
    h["L"] = K * h.fossil
    lst = h.ts - pd.Timedelta(hours=6)
    h["lst_month"], h["lst_hour"] = lst.dt.month, lst.dt.hour
    print(f"hours with no EIA fossil value: {int(h.fossil.isna().sum())}; load beyond the RDF's edges: "
          f"below {int((h.L < edges[0] + d).sum())}, above {int((h.L > edges[-1]).sum())}")
    print(f"fossil load (AVERT units): 2023 mean {av.load_mw.mean():,.0f} MW; page's year mean {h.L.mean():,.0f} MW")
    hod23 = av.groupby("hour").load_mw.mean()
    hod26 = h.groupby("lst_hour").L.mean()
    print("mean fossil load by local standard hour, 2023 / page's year (GW): " +
          " ".join(f"{k}:{hod23[k] / 1000:.1f}/{hod26[k] / 1000:.1f}" for k in range(24)))
    h["marg_curve"] = curve_rate(h.L.to_numpy(), h.lst_month.to_numpy(), edges, gen, co2_oz, co2_no, d)
    h.loc[h.avg_live.isna() | h.L.isna(), "marg_curve"] = np.nan
    h["keep"] = h.keep.astype(bool) & ~h.local_day.isin(set(h.loc[h.marg_curve.isna() & ((h.charge_mw > 0) | (h.discharge_mw > 0)), "local_day"]))
    print(f"rate at this year's load: mean {np.nanmean(h.marg_curve):.1f} kg/MWh; 1/10/50/90/99 percentiles " +
          ", ".join(f"{np.nanpercentile(h.marg_curve, q):.0f}" for q in (1, 10, 50, 90, 99)))
    kk = h[h.keep]
    for lab, sel in (("charge", kk.charge_mw > 0), ("discharge", kk.discharge_mw > 0)):
        wt = kk.loc[sel, "charge_mw" if lab == "charge" else "discharge_mw"]
        print(f"  {lab} hours: energy-weighted fossil load {np.average(kk.loc[sel, 'L'], weights=wt):,.0f} MW")
    r1 = A.tons(h, "marg_curve", "B. AVERT's curve at this year's hourly fossil load (2023 fleet)")
    A.tons(h, "marg_own", "   the page's month-hour means, the same days")
    A.tons(h, "avg_live", "   the average rate, the same days")
    h["marg_curve_cut0"] = np.where(h.price_energy_usd_mwh <= 0, 0.0, h.marg_curve)
    h.loc[h.marg_curve.isna(), "marg_curve_cut0"] = np.nan
    A.tons(h, "marg_curve_cut0", "B'. the same, rate 0 where the hub price <= 0")

    A.rule("C. The same year: November and December 2023, the model's own dispatch")
    dp = pd.read_csv(A.DISPATCH_CSV, comment="#")
    dp = dp[dp.local_month.isin(["2023-11", "2023-12"])].copy()
    t = pd.to_datetime(dp.hour_utc, utc=True) - pd.Timedelta(hours=6)
    dp["month"], dp["day"], dp["hour"] = t.dt.month, t.dt.day, t.dt.hour
    exact = av.set_index(["month", "day", "hour"]).rate
    prof = av.groupby(["month", "hour"]).rate.mean()
    dp["exact"] = [exact.get((a, b, c), np.nan) for a, b, c in zip(dp.month, dp.day, dp.hour)]
    dp["prof"] = [prof.loc[(a, c)] for a, c in zip(dp.month, dp.hour)]
    bad = set(dp.loc[dp.exact.isna(), "local_day"])
    dp["keep"] = ~dp.local_day.isin(bad)
    dp["local_day"] = dp.local_day.astype(str)
    print(f"days {dp.local_day.nunique()}, left out {len(bad)} (an hour past 2023's end in standard time)")
    A.tons(dp, "exact", "C. AVERT 2023, the very hour")
    A.tons(dp, "prof", "C. AVERT 2023, month-hour means (the page's way)")
    dp["cut0"] = np.where(dp.price_energy_usd_mwh <= 0, 0.0, dp.exact)
    A.tons(dp, "cut0", "C. the very hour, rate 0 where the price <= 0")
    kc = dp[dp.keep]
    cc = np.corrcoef(kc.price_energy_usd_mwh, kc.exact)[0, 1]
    print(f"correlation of the hour's price with AVERT's rate of the same hour, Nov-Dec 2023: {cc:.3f}")
    h[["hour_utc", "L", "marg_curve"]].to_csv(HERE / "audit2_hours.csv", index=False)


if __name__ == "__main__":
    main()
