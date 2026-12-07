"""D7, item 3, a check under the two drafts: are the stress days whole days?

For ERCOT (ERCO) and CAISO (CISO), each full year 2019 to 2025: the stress days as the hunt's measure picks them from
the daily tables (d7_3a_stress.py's rules, restated here), and for each of those days how many hours of demand and of
total interchange the hourly tables hold (the extracts d2_x_eia930_ba_demand_hourly.csv and
d2_x_eia930_ba_supply_hourly.csv, timestamps the hour's start, the day in Eastern clock time: d7_3b_hourly.py, step 1)
and whether the daily value equals the sum of the hours held. A daily value over fewer than the day's hours is a
partial day. Also: the days of each year the daily interchange table holds that are not whole in the hourly table.
"""
import datetime as dt
import math

import pandas as pd

HERE = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd/"
OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
BAS = {"eia930:CISO": "caiso", "eia930:ERCO": "ercot"}
TZ = "America/New_York"
print("run at", dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))


def hourly(name, variable):
    d = pd.read_csv(HERE + f"d2_x_{name}.csv", dtype=str, keep_default_na=False, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d["variable"] == variable) & d["entity"].isin(list(BAS))].copy()
    d["value"] = pd.to_numeric(d["value"], errors="coerce")
    d = d.dropna(subset=["value"]).drop_duplicates(["entity", "ts_utc"])
    local = pd.to_datetime(d["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ", utc=True).dt.tz_convert(TZ)
    d["day"] = local.dt.strftime("%Y-%m-%d")
    return d.groupby(["entity", "day"])["value"].agg(["sum", "size"])


def daily(name, variable):
    p = OUT + name + ".csv"
    n = 0
    with open(p, encoding="utf-8", errors="replace") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    parts = []
    for ch in pd.read_csv(p, skiprows=n, dtype=str, usecols=["entity", "variable", "ts_utc", "value", "source"], chunksize=200_000, keep_default_na=False):
        ch = ch[ch["entity"].isin(list(BAS)) & (ch["variable"] == variable)]
        if len(ch):
            parts.append(ch)
    d = pd.concat(parts, ignore_index=True)
    d["value"] = pd.to_numeric(d["value"], errors="coerce")
    d = d.dropna(subset=["value"]).drop_duplicates(["entity", "ts_utc"])
    d["day"] = d["ts_utc"].str[:10]
    return d.set_index(["entity", "day"])[["value", "source"]]


def need(day):
    a = pd.Timestamp(day, tz=TZ)
    b = pd.Timestamp((pd.Timestamp(day) + pd.Timedelta(days=1)).strftime("%Y-%m-%d"), tz=TZ)
    return int((b - a) / pd.Timedelta(hours=1))


hd, hi = hourly("eia930_ba_demand_hourly", "demand_mw"), hourly("eia930_ba_supply_hourly", "total_interchange_mw")
dd, di = daily("eia930_daily_demand", "demand_mwh"), daily("eia930_daily_total_interchange", "total_interchange_mwh")
print("sources of the daily interchange rows of the two authorities:", di["source"].value_counts().to_dict())

for e, region in BAS.items():
    d = dd.loc[e].copy()
    d = d[d["value"] > 0]
    d["year"] = d.index.str[:4].astype(int)
    med = d.groupby("year")["value"].transform("median")
    d = d[(d["value"] >= med / 3) & (d["value"] <= med * 3)]
    t = di.loc[e]
    j = d.join(t["value"].rename("ti"), how="inner").join(t["source"].rename("ti_source"))
    Hd, Hi = hd.loc[e], hi.loc[e]
    print("\n" + "=" * 100)
    print(region, e)
    print("year | days that count | of them: whole day of hourly interchange | part of a day | no hour at all | daily value equals the sum of the hours held "
          "(whole days) | (part days) | stress days k | stress days whole in hourly interchange | part | none | stress days whole in hourly demand")
    for y, s in j.groupby("year"):
        if y > 2025:
            continue
        hrs = Hi["size"].reindex(s.index).fillna(0).astype(int)
        sums = Hi["sum"].reindex(s.index)
        nd = pd.Series([need(x) for x in s.index], index=s.index)
        whole, none = hrs == nd, hrs == 0
        part = ~whole & ~none
        eq = (sums - s["ti"]).abs() <= 0.5
        k = max(1, int(math.ceil(0.05 * len(s))))
        top = s.sort_values("value", ascending=False, kind="stable").head(k)
        tw, tn = whole.reindex(top.index), none.reindex(top.index)
        hdem = Hd["size"].reindex(top.index).fillna(0).astype(int)
        print(f"{y} | {len(s)} | {int(whole.sum())} | {int(part.sum())} | {int(none.sum())} | {int((eq & whole).sum())} of {int(whole.sum())} | {int((eq & part).sum())} of {int(part.sum())} | "
              f"{k} | {int(tw.sum())} | {int((~tw & ~tn).sum())} | {int(tn.sum())} | {int((hdem == nd.reindex(top.index)).sum())}")
        bad = top[~tw]
        for day, r in bad.iterrows():
            print(f"      stress day {day}: demand {r['value']:,.0f} MWh; daily interchange {r['ti']:,.0f} MWh ({r['ti_source']}); hourly interchange hours held {int(hrs[day])} of {int(nd[day])}, "
                  f"their sum {sums[day] if hrs[day] else float('nan'):,.0f}")
        # the measure on whole days only, and with part days' stress days dropped
        sw = s[whole]
        kw = max(1, int(math.ceil(0.05 * len(sw))))
        tw2 = sw.sort_values("value", ascending=False, kind="stable").head(kw)
        v_all = -top["ti"].sum() / top["value"].sum() * 100
        v_whole = -tw2["ti"].sum() / tw2["value"].sum() * 100
        print(f"      measure as the hunt computes it {v_all:.4f}; on the {len(sw)} days whole in hourly interchange ({kw} stress days) {v_whole:.4f}")
