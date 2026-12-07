#!/usr/bin/env python3
"""Part D, item D2 (chain 805): three checks behind d2_compute.py. Read only; prints; writes nothing.

1. Which hours one basis of ERCOT holds and another does not (d2_compute.out: 'held in one only 24').
2. Why today's installed capacity of wind and natural gas stands above the stored table's (capacity_<fuel>_mw): units
   that are in both inventory files (operating, vintage 2026-10, and every retired unit, vintage 2026-08).
3. The denominator itself: the highest hourly output of solar and of wind over the installed capacity of the hour's
   month, by year, over the used hours (a ratio above 100 percent means the inventory's capacity is short of the fleet
   that produced the hour).
"""
import sys

import pandas as pd

import d2_compute as c

p = c.p


def main():
    p("run at", c.RUN_AT)
    caps = c.capacity({"ERCO", "CISO"})

    p("\n== 1. ERCOT: hours held in one basis only")
    x = {"wb20261004": c.hours_of_workbook("ercot", "20261004"), "wb20261130": c.hours_of_workbook("ercot", "20261130"), "csv20261206": c.hours_of_csv_ercot()}
    names = list(x)
    for i in range(3):
        for j in range(i + 1, 3):
            a, b = x[names[i]], x[names[j]]
            idx = a.index.intersection(b.index)
            for k in ("demand", "solar", "natural_gas"):
                one = a.loc[idx, k].notna() ^ b.loc[idx, k].notna()
                hrs = idx[one.values]
                if not len(hrs):
                    continue
                runs, start, prev = [], hrs[0], hrs[0]
                for t in hrs[1:]:
                    if t - prev != pd.Timedelta(hours=1):
                        runs.append((start, prev))
                        start = t
                    prev = t
                runs.append((start, prev))
                p(f"  {names[i]} against {names[j]}, {k}: {len(hrs)} hours: " + "; ".join(
                    f"{s:%Y-%m-%dT%H:%MZ} to {e:%Y-%m-%dT%H:%MZ} ({names[i]} {'holds' if a.loc[s, k] == a.loc[s, k] else 'blank'}, {names[j]} {'holds' if b.loc[s, k] == b.loc[s, k] else 'blank'})"
                    for s, e in runs[:12]) + (" ..." if len(runs) > 12 else ""))
    for n in names:
        d = x[n]
        y26 = d[d.index.tz_convert("America/Chicago").year == 2026]
        raw_blank = y26["demand"].isna()
        p(f"  {n}: 2026 hours {len(y26):,}; demand blank after the screen in {int(raw_blank.sum())}; held {int(y26['held'].sum()):,}; "
          f"blank hours: {', '.join(t.strftime('%Y-%m-%dT%H:%MZ') for t in y26.index[raw_blank.values][:30])}")
    # the screen's part: the workbook's demand before the screen, in the hours a workbook basis leaves blank
    for label in ("20261004", "20261130"):
        raw = pd.read_csv(f"{c.HERE}/d2_wb_erco_{label}.csv", usecols=["ts_utc", "demand"])
        raw.index = pd.to_datetime(raw.pop("ts_utc"), utc=True)
        d = x[f"wb{label}"]
        y26 = d[(d.index.tz_convert("America/Chicago").year == 2026) & d["demand"].isna()]
        r = raw["demand"].reindex(y26.index)
        p(f"  wb{label}: of its {len(y26)} blank demand hours of 2026, the workbook itself is blank in {int(r.isna().sum())} and holds a value the screen refuses in {int(r.notna().sum())}")

    p("\n== 2. units in both inventory files, ERCO and CISO (operating vintage 2026-10; retired, vintage 2026-08)")
    cols = ["entity_id", "name", "balancing_authority", "technology_group", "nameplate_mw", "operating_year", "operating_month"]

    def read(name, extra=()):
        path = f"{c.OUT}/{name}.csv"
        return pd.read_csv(path, skiprows=c.header_rows(path), usecols=cols + list(extra), dtype=str, keep_default_na=False)

    op = read(c.OPERATING, ["vintage"])
    rt = read(c.RETIRED, ["status_date", "vintage"])
    p(f"  operating: {len(op):,} units, vintage {op['vintage'].value_counts().to_dict()}; retired: {len(rt):,} units, vintage {rt['vintage'].value_counts().to_dict()}")
    both = op.merge(rt, on="entity_id", suffixes=("_op", "_rt"))
    both = both[both["balancing_authority_op"].isin(["ERCO", "CISO"]) | both["balancing_authority_rt"].isin(["ERCO", "CISO"])]
    both["mw"] = pd.to_numeric(both["nameplate_mw_op"], errors="coerce")
    p(f"  units listed in both files with ERCO or CISO: {len(both)}")
    for (ba, fuel), g in both.groupby(["balancing_authority_op", "technology_group_op"]):
        p(f"    {ba} {fuel}: {len(g)} units, {g['mw'].sum():,.1f} MW in the operating file: " + "; ".join(
            f"{r.name_op} {r.entity_id} {r.mw:,.1f} MW (operating {r.operating_year_op}-{r.operating_month_op}; retired file status_date {r.status_date}, BA {r.balancing_authority_rt})" for r in g.itertuples())[:1500])
    # 2b. the operating file's header says (session 7016) a generator id EIA prints as NA is now read as that id: are
    # such units the constant difference from the stored capacity (ERCO natural gas 675.6 MW, wind 14.0 MW)?
    op2 = pd.read_csv(f"{c.OUT}/{c.OPERATING}.csv", skiprows=c.header_rows(f"{c.OUT}/{c.OPERATING}.csv"), dtype=str, keep_default_na=False,
                      usecols=["entity_id", "name", "generator_id", "balancing_authority", "technology_group", "nameplate_mw", "operating_year", "operating_month", "retrieved_at"])
    op2 = op2[op2["balancing_authority"].isin(["ERCO", "CISO"]) & op2["technology_group"].isin(c.REPORT)].copy()
    op2["mw"] = pd.to_numeric(op2["nameplate_mw"], errors="coerce")
    p(f"  operating file, ERCO and CISO solar, wind and gas units: {len(op2):,}; retrieved_at {op2['retrieved_at'].str[:10].value_counts().to_dict()}")
    na = op2[op2["generator_id"].isin(["NA", "N/A", "nan", ""])]
    for (ba, fuel), g in na.groupby(["balancing_authority", "technology_group"]):
        p(f"    generator id NA or blank, {ba} {fuel}: {len(g)} units, {g['mw'].sum():,.1f} MW: " + "; ".join(
            f"{r.name} {r.entity_id} {r.mw:,.1f} MW (operating {r.operating_year}-{r.operating_month})" for r in g.itertuples())[:1200])
    if not len(na):
        p("    no ERCO or CISO solar, wind or gas unit with a generator id NA or blank")
    # 2c. a retired unit with no retirement month has end "" in mix_stress.capacity and so counts in every month
    r2 = rt[rt["balancing_authority"].isin(["ERCO", "CISO"]) & rt["technology_group"].isin(c.REPORT)].copy()
    r2["mw"] = pd.to_numeric(r2["nameplate_mw"], errors="coerce")
    p(f"  retired file, ERCO and CISO solar, wind and gas units: {len(r2):,}; with a blank status_date: {int((r2['status_date'] == '').sum())}")
    late = r2[r2["status_date"] >= "2026-01"]
    for (ba, fuel), g in r2.groupby(["balancing_authority", "technology_group"]):
        g26 = g[g["status_date"] >= "2026-01"]
        p(f"    retired file {ba} {fuel}: {len(g)} units, {g['mw'].sum():,.1f} MW; retired from 2026-01: {len(g26)} units, {g26['mw'].sum():,.1f} MW; newest status_date {g['status_date'].max()}")
    for ba, grid in (("ERCO", "ercot"), ("CISO", "caiso")):
        for fuel in c.REPORT:
            cap = caps[(ba, fuel)]
            p(f"  today's capacity {ba} {fuel}, 2019-08 {cap['2019-08']:,.1f}, 2025-08 {cap['2025-08']:,.1f} MW")

    p("\n== 3. the highest hourly output over the installed capacity of the hour's month, used hours, by year")
    for grid, hours in (("ercot", x["wb20261004"]), ("caiso", None)):
        if hours is None:
            hours = c.hours_of_workbook("caiso", "20261004")
        d = c.used_hours(grid, hours, caps)
        ba = c.GRIDS[grid]["ba"]
        for fuel in ("solar", "wind"):
            cap = caps[(ba, fuel)].reindex(d["month"]).values
            r = 100.0 * d[fuel].clip(lower=0).fillna(0.0) / cap
            by = r.groupby(d["year"])
            p(f"  {grid} {fuel}: " + "; ".join(f"{y}: highest {v.max():.1f} pct, hours above 100 pct {int((v > 100).sum())}" for y, v in by))
    return 0


if __name__ == "__main__":
    sys.exit(main())
