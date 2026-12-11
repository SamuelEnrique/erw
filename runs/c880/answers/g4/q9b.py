import pandas as pd
D = r"C:\Users\Shared\Documents\erw-w3\runs\c880\answers\g4\\"
cols = ["entity", "variable", "ts_utc", "value"]
def prep(files):
    x = pd.concat([pd.read_csv(D + f, header=None, usecols=[0, 1, 2, 3], names=cols) for f in files])
    x["t"] = pd.to_datetime(x.ts_utc, utc=True).dt.tz_convert("America/Chicago")
    x = x[(x.t.dt.hour == 18) & (x.t.dt.strftime("%Y-%m") == "2025-12")]
    return x.pivot_table(index="t", columns="variable", values="value")
r = prep(["tex_rows.csv"])
b = prep(["erco_ws.csv", "erco_ng.csv"])
alld = pd.date_range("2025-12-01 18:00", "2025-12-31 18:00", freq="D", tz="America/Chicago")
print("December evenings missing from region table:", [str(d.date()) for d in alld if d not in r.index])
print("December evenings missing from BA tables:", [str(d.date()) for d in alld if d not in b.index])
common = r.index.intersection(b.index)
r2 = r.loc[common]; b2 = b.loc[common]
print("common hours", len(common))
print("region total vs BA net generation, mean MW", r2.sum(axis=1).mean().round(0), b2.net_generation_mw.mean().round(0))
print("wind share region", (r2.net_generation_wind_mw.mean() / r2.sum(axis=1).mean() * 100).round(2), "BA", (b2.net_generation_wind_mw.mean() / b2.net_generation_mw.mean() * 100).round(2))
print("wind share BA all 30", (b.net_generation_wind_mw.mean() / b.net_generation_mw.mean() * 100).round(2))
