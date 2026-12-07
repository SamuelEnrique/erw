"""D7, item 3, a second route for the two drafts: the same measure from EIA-930's HOURLY rows, summed to days here.

The hunt's measure reads EIA's daily tables (a day is EIA's own sum over the Eastern day). This script does not use
them to build the measure: it sums the hourly demand and total interchange of ERCOT (ERCO) and CAISO (CISO) to days
itself, from the extracts another reader left in this folder (d2_x_eia930_ba_demand_hourly.csv, variable demand_mw;
d2_x_eia930_ba_supply_hourly.csv, variable total_interchange_mw; cut by d2_extract.py from the warehouse tables of
6 December 2026 18:37 UTC, every row of the two entities, the columns as they stand). Those files are read, not changed.

Step 1 finds how EIA's day is cut, by trying four ways to sum hours to a day and counting the days that equal the daily
table's value: the timestamp as the hour's start or its end, the day in Eastern clock time (with daylight saving) or
in Eastern standard time all year.
Step 2 recomputes the measure with the best way: a day counts when every hour of it is held for both variables; the
fault rule, the 5 percent of days with the highest demand and the ratio as in d7_3a_stress.py.
"""
import datetime as dt
import math

import pandas as pd

HERE = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd/"
OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
HUNT = "C:/Users/Shared/Documents/erw/runs/hunt/2026-12-05/"
DRAFT = {"caiso": "scan-hunt-b0e45172c6b7", "ercot": "scan-hunt-cff83bb684c8"}
BAS = {"eia930:CISO": "caiso", "eia930:ERCO": "ercot"}
print("run at", dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))


def hourly(name, variable):
    d = pd.read_csv(HERE + f"d2_x_{name}.csv", dtype=str, keep_default_na=False,
                    usecols=["entity", "variable", "ts_utc", "value", "x_basis", "x_value_reported", "x_value_adjusted"])
    d = d[(d["variable"] == variable) & d["entity"].isin(list(BAS))].copy()
    for c in ("value", "x_value_reported", "x_value_adjusted"):
        d[c] = pd.to_numeric(d[c], errors="coerce")
    d["ts"] = pd.to_datetime(d["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ", utc=True)
    dup = int(d.duplicated(["entity", "ts_utc"]).sum())
    print(f"{name} {variable}: {len(d):,} rows, {dup} second rows of an hour, no number {int(d['value'].isna().sum())}, basis {d['x_basis'].value_counts().to_dict()}")
    print("   value equals x_value_adjusted where adjusted is held:", int((d["value"] == d["x_value_adjusted"]).sum()), "of", int(d["x_value_adjusted"].notna().sum()),
          "| value equals x_value_reported:", int((d["value"] == d["x_value_reported"]).sum()), "of", int(d["x_value_reported"].notna().sum()))
    return d.drop_duplicates(["entity", "ts_utc"])


def daily(name, variable):
    p = OUT + name + ".csv"
    n = 0
    with open(p, encoding="utf-8", errors="replace") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    parts = []
    for ch in pd.read_csv(p, skiprows=n, dtype=str, usecols=["entity", "variable", "ts_utc", "value"], chunksize=200_000, keep_default_na=False):
        ch = ch[ch["entity"].isin(list(BAS)) & (ch["variable"] == variable)]
        if len(ch):
            parts.append(ch)
    d = pd.concat(parts, ignore_index=True)
    d["value"] = pd.to_numeric(d["value"], errors="coerce")
    d = d.dropna(subset=["value"]).drop_duplicates(["entity", "ts_utc"])
    d["day"] = d["ts_utc"].str[:10]
    return d.set_index(["entity", "day"])["value"]


def to_days(h, col, start, tz):
    """Sum hours to days. start: the timestamp is the hour's start (True) or its end (False). tz: 'America/New_York' or 'EST'."""
    t = h["ts"] if start else h["ts"] - pd.Timedelta(hours=1)
    local = t.dt.tz_convert(tz) if tz != "EST" else (t - pd.Timedelta(hours=5)).dt.tz_localize(None)
    g = pd.DataFrame({"entity": h["entity"].values, "day": local.dt.strftime("%Y-%m-%d").values, "v": h[col].values}).dropna(subset=["v"])
    out = g.groupby(["entity", "day"])["v"].agg(["sum", "size"])
    return out


hd = hourly("eia930_ba_demand_hourly", "demand_mw")
hi = hourly("eia930_ba_supply_hourly", "total_interchange_mw")
dd = daily("eia930_daily_demand", "demand_mwh")
di = daily("eia930_daily_total_interchange", "total_interchange_mwh")

print("\nStep 1. How EIA's day is cut: days of 2019 to 2025 on which my sum of hours equals the daily table's value (to 0.5 MWh)")
print("variable | column summed | timestamp is the hour's | day in | days compared | equal | share")
best = {}
for label, h, dly in (("demand", hd, dd), ("total interchange", hi, di)):
    for col in ("value", "x_value_reported", "x_value_adjusted"):
        for start in (True, False):
            for tz in ("America/New_York", "EST"):
                s = to_days(h, col, start, tz)
                j = s.join(dly.rename("daily"), how="inner")
                j = j[(j.index.get_level_values("day") >= "2019-01-01") & (j.index.get_level_values("day") <= "2025-12-31")]
                eq = int(((j["sum"] - j["daily"]).abs() <= 0.5).sum())
                print(f"{label} | {col} | {'start' if start else 'end'} | {tz} | {len(j)} | {eq} | {eq / len(j):.4f}")
                if label not in best or eq > best[label][0]:
                    best[label] = (eq, col, start, tz, len(j))
for k, v in best.items():
    print(f"best for {k}: column {v[1]}, timestamp the hour's {'start' if v[2] else 'end'}, day in {v[3]}: {v[0]} of {v[4]} days equal")

print("\nStep 2. The measure from hourly rows summed to days by the best way of step 1")
_, col_d, start_d, tz_d, _ = best["demand"]
_, col_i, start_i, tz_i, _ = best["total interchange"]
sd, si = to_days(hd, col_d, start_d, tz_d), to_days(hi, col_i, start_i, tz_i)


def hours_of(day, tz):
    if tz == "EST":
        return 24
    a = pd.Timestamp(day, tz=tz)
    return int(((a + pd.Timedelta(days=1)).tz_convert("UTC").tz_localize(None).normalize().tz_localize("UTC").tz_convert(tz).normalize() - a) / pd.Timedelta(hours=1)) if False else \
        int((pd.Timestamp((pd.Timestamp(day) + pd.Timedelta(days=1)).strftime("%Y-%m-%d"), tz=tz) - a) / pd.Timedelta(hours=1))


for e, region in BAS.items():
    a = sd.loc[e].rename(columns={"sum": "demand", "size": "hd"})
    b = si.loc[e].rename(columns={"sum": "ti", "size": "hi"})
    a = a[a["demand"] > 0]
    a["year"] = a.index.str[:4].astype(int)
    a["need"] = [hours_of(d, tz_d) for d in a.index]
    whole = a[a["hd"] == a["need"]].copy()
    med = whole.groupby("year")["demand"].transform("median")
    whole = whole[(whole["demand"] >= med / 3) & (whole["demand"] <= med * 3)]
    b["need"] = [hours_of(d, tz_i) for d in b.index]
    bw = b[b["hi"] == b["need"]]
    j = whole.join(bw[["ti"]], how="inner")
    print(f"\n{region} ({e}): days with every hour of demand {len(whole)} of {len(a)}; with every hour of interchange {len(bw)} of {len(b)}; both {len(j)}")
    draft = pd.read_csv(HUNT + DRAFT[region] + ".csv", skiprows=4)
    dv = dict(zip(draft["year"], draft["value"]))
    dn = dict(zip(draft["year"], draft["n_observations"]))
    print("year | days that count (hourly route) | k | measure from hourly rows | the draft's value (daily tables) | difference | the draft's n | same to the printed 1 decimal")
    for y, s in j.groupby("year"):
        if y < 2019:
            continue
        n = len(s)
        k = max(1, int(math.ceil(0.05 * n)))
        top = s.sort_values("demand", ascending=False, kind="stable").head(k)
        v = -top["ti"].sum() / top["demand"].sum() * 100
        print(f"{y} | {n} | {k} | {v:.6f} | {dv.get(y, float('nan')):.6f} | {v - dv.get(y, float('nan')):+.6f} | {dn.get(y, float('nan')):.0f} | "
              f"{'yes' if f'{v:,.1f}' == f'{dv.get(y, float(1e9)):,.1f}' else 'NO'}")
