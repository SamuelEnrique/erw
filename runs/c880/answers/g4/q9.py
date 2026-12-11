import pandas as pd
D = r"C:\Users\Shared\Documents\erw-w3\runs\c880\answers\g4\\"
cols = ["entity", "variable", "ts_utc", "value"]
tex = pd.read_csv(D + "tex_rows.csv", header=None, usecols=[0, 1, 2, 3], names=cols)
tex["t"] = pd.to_datetime(tex.ts_utc, utc=True).dt.tz_convert("America/Chicago")
tex = tex[tex.t.dt.hour == 18]
tex["mon"] = tex.t.dt.strftime("%Y-%m")
tex = tex[tex.mon.isin(["2025-07", "2025-12"])]
w = tex.pivot_table(index=["mon", "t"], columns="variable", values="value")
print("hours per month", w.groupby(level=0).size().to_dict())
print("hours with any missing fuel", w.isna().any(axis=1).sum())
w["total"] = w.sum(axis=1)
m = w.groupby(level=0).mean()
print("mean MW at 6-7 pm Central\n", m.round(0).T)
sh = m.div(m.total, axis=0) * 100
print("share of net generation, percent\n", sh.round(1).T)
print("storage min/max MW at 18h by month", w.groupby(level=0).net_generation_storage_mw.agg(["min", "max"]))
# route 2 for wind, solar and total: the balancing authority tables (ERCO)
ws = pd.read_csv(D + "erco_ws.csv", header=None, usecols=[0, 1, 2, 3], names=cols)
ng = pd.read_csv(D + "erco_ng.csv", header=None, usecols=[0, 1, 2, 3], names=cols)
b = pd.concat([ws, ng])
b["t"] = pd.to_datetime(b.ts_utc, utc=True).dt.tz_convert("America/Chicago")
b = b[b.t.dt.hour == 18]
b["mon"] = b.t.dt.strftime("%Y-%m")
b = b[b.mon.isin(["2025-07", "2025-12"])]
bw = b.pivot_table(index=["mon", "t"], columns="variable", values="value")
print("route2 hours", bw.groupby(level=0).size().to_dict())
bm = bw.groupby(level=0).mean()
print("route2 mean MW\n", bm.round(0).T)
print("route2 wind share", (bm.net_generation_wind_mw / bm.net_generation_mw * 100).round(1).to_dict())
print("route2 solar share", (bm.net_generation_solar_mw / bm.net_generation_mw * 100).round(1).to_dict())
