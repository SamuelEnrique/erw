"""Chain 760, five-tools data requests 73, 75, 76 and 77 (the old laptop's grid-views and board audits of 28 November).

73  CAISO SP15's day-ahead price in price_congestion_hourly against iso_dam_hub_prices, hour by hour, 1 to 21 October 2026
75  eia930_ba_demand_hourly: hours where EIA's adjusted value differs from the reported value, the seven grids, July 2018 on
76  ERCOT's real-time intervals of 16 November 2026 (ERCOT's operating day) by hub, in iso_rtm_hub_prices and in
    ercot_all_hub_prices_history
77  iso_trader_daily's ERCOT and CAISO rows for 12 to 26 November 2026, written whole to a CSV beside this script
Reads warehouse/output only; writes audit_requests_73_77.txt's figures to stdout and audit_request_77_trader_daily.csv.
"""
import os
import sys

import pandas as pd

ROOT = r"C:\Users\Shared\Documents\erw"
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import iso_prices as ip  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def read(name, cols, keep=None):
    p = os.path.join(ip.OUT_DIR, name + ".csv")
    fh = open(p, "rb")
    for _ in range(ip.header_rows(p)):
        fh.readline()
    parts = []
    for c in pd.read_csv(fh, usecols=cols, dtype=str, keep_default_na=False, chunksize=1_000_000):
        parts.append(c if keep is None else c[keep(c)])
    fh.close()
    return pd.concat(parts, ignore_index=True)


# 73
lo, hi = "2026-10-01T07:00:00Z", "2026-10-22T07:00:00Z"
pc = read("price_congestion_hourly", ["entity", "variable", "ts_utc", "value"],
          keep=lambda c: (c.entity == "caiso:TH_SP15_GEN-APND") & (c.ts_utc >= lo) & (c.ts_utc < hi))
print("73: price_congestion_hourly variables for SP15:", sorted(pc.variable.unique()))
lmp = pc[pc.variable.str.contains("lmp")]
dam = read("iso_dam_hub_prices", ["entity", "variable", "ts_utc", "value"],
           keep=lambda c: (c.entity == "caiso:TH_SP15_GEN-APND") & (c.ts_utc >= lo) & (c.ts_utc < hi))
j = lmp[["ts_utc", "value"]].merge(dam[["ts_utc", "value"]], on="ts_utc", suffixes=("_pc", "_dam"))
j["d"] = (pd.to_numeric(j.value_pc) - pd.to_numeric(j.value_dam)).abs()
print(f"73: hours in price_congestion_hourly {lmp.ts_utc.nunique()}, in iso_dam_hub_prices {dam.ts_utc.nunique()}, in both "
      f"{len(j)}; equal to the cent {int((j.d < 0.005).sum())}; largest difference {j.d.max():.4f} USD/MWh at "
      f"{j.loc[j.d.idxmax(), 'ts_utc'] if len(j) else None}; means {pd.to_numeric(j.value_pc).mean():.4f} and "
      f"{pd.to_numeric(j.value_dam).mean():.4f}")
for r in j[j.d >= 0.005].sort_values("ts_utc").itertuples():
    print(f"73:   {r.ts_utc}: price_congestion_hourly {r.value_pc}, iso_dam_hub_prices {r.value_dam}")
only_pc = sorted(set(lmp.ts_utc) - set(dam.ts_utc))
only_dam = sorted(set(dam.ts_utc) - set(lmp.ts_utc))
print(f"73: hours only in price_congestion_hourly {len(only_pc)} {only_pc[:5]}; only in iso_dam_hub_prices {len(only_dam)} {only_dam[:5]}")

# 75
seven = {"eia930:CISO", "eia930:ERCO", "eia930:SWPP", "eia930:MISO", "eia930:PJM", "eia930:NYIS", "eia930:ISNE"}
d = read("eia930_ba_demand_hourly", ["entity", "variable", "ts_utc", "x_value_reported", "x_value_adjusted"],
         keep=lambda c: c.entity.isin(seven) & (c.variable == "demand_mw"))
both = d[(d.x_value_reported != "") & (d.x_value_adjusted != "")]
diff = both[(pd.to_numeric(both.x_value_reported) - pd.to_numeric(both.x_value_adjusted)).abs() > 0.5]
print(f"75: hours {len(d):,}; with both values {len(both):,}; differing by more than 0.5 MW {len(diff):,}")
for e, g in diff.groupby("entity"):
    n = len(both[both.entity == e])
    print(f"75:   {e}: {len(g):,} of {n:,} hours ({len(g) / n * 100:.2f} percent); by year "
          + ", ".join(f"{y} {k}" for y, k in g.ts_utc.str.slice(0, 4).value_counts().sort_index().items()))

# 76: ERCOT's operating day 16 November 2026 is 06:00 UTC on the 16th to 06:00 UTC on the 17th
lo, hi = "2026-11-16T06:00:00Z", "2026-11-17T06:00:00Z"
rt = read("iso_rtm_hub_prices", ["entity", "variable", "ts_utc"],
          keep=lambda c: c.entity.str.startswith("ercot:") & (c.ts_utc >= lo) & (c.ts_utc < hi))
print("76: iso_rtm_hub_prices, ERCOT, 16 November:", rt.groupby("entity").ts_utc.nunique().to_dict() or "no interval")
hh = read("ercot_all_hub_prices_history", ["entity", "variable", "ts_utc"],
          keep=lambda c: (c.variable == "spp_rtm") & (c.ts_utc >= lo) & (c.ts_utc < hi))
print("76: ercot_all_hub_prices_history, real time, 16 November:", hh.groupby("entity").ts_utc.nunique().to_dict() or "no interval")
for name, frame in (("iso_rtm_hub_prices", rt), ("ercot_all_hub_prices_history", hh)):
    if len(frame):
        print(f"76:   {name} first and last interval held that day: {frame.ts_utc.min()} {frame.ts_utc.max()}")

# 77
td = read("iso_trader_daily", ["entity", "variable", "ts_utc", "value", "unit", "market", "node"],
          keep=lambda c: c.entity.str.startswith(("ercot:", "caiso:")) & (c.ts_utc >= "2026-11-12") & (c.ts_utc < "2026-11-27"))
out = os.path.join(HERE, "audit_request_77_trader_daily.csv")
td.sort_values(["entity", "variable", "ts_utc"]).to_csv(out, index=False)
print(f"77: {len(td):,} rows of iso_trader_daily (ERCOT and CAISO, 12 to 26 November) written to {os.path.basename(out)}; "
      f"days by entity: {td.groupby('entity').ts_utc.nunique().to_dict()}")
