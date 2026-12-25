"""Chain 1003, first helper, /grid/caiso/alerts: a recount of the Flex Alert scorecard from the warehouse's tables with code of its own.
Nothing is imported from the builder. Read only. Run from the worktree: python docs/state/c1003/code/alerts.py
What it does: (1) alert days and hours from CAISO's notices; (2) hourly demand (EIA-930's CISO file) and weather (three airports); (3) one
least-squares fit a local hour on the days without an alert; (4) the page's figures set beside it; (5) the same with California's hours set right
(EIA's demand is stamped one hour late from 14 June 2022 to 2 December 2025) and with battery charging taken out of demand; (6) the days with a Flex
Alert apart from those without. The demand file is EIA's, the notices CAISO's, the weather NOAA's: all public."""
import csv, glob, json, re, sys
import numpy as np, pandas as pd, polars as pl

W = "C:/Users/Shared/Documents/erw/warehouse/"
TZ, ST = "America/Los_Angeles", {"SAC": .3, "FAT": .2, "LAX": .5}
KINDS = {"flex_alert", "eea_watch", "eea1", "eea2", "eea3", "alert", "warning", "stage1", "stage2", "stage3", "load_interruption"}
SPECS = {"minimal": [], "base": ["h24", "dew"], "base_prev24sq": ["h24", "h242", "dew"], "base_cdh_dew": ["h24", "dew", "cd"], "chosen": ["h24", "h242", "dew", "cd"]}


def table(name, cols=None, where=None):
    q = pl.scan_csv(W + "output/" + name + ".csv", comment_prefix="#", infer_schema_length=0)
    if where is not None: q = q.filter(where)
    if cols: q = q.select(cols)
    return q.collect().to_pandas()


def alert_days():
    """{day: (kinds, hours, basis)}; each notice covers each of its days with its clock window; an hour counts from 30 minutes."""
    n = table("caiso_grid_emergencies")
    n = n[n.event_type.isin(KINDS) & ~n.x_region.fillna("").str.contains("Southern|Northern")]
    n = n[n.x_start.fillna("") >= "2018-07-01"]
    got = {}
    for r in n.itertuples():
        a, b = pd.Timestamp(r.x_start), pd.Timestamp(r.x_end)
        lo, hi = a.hour * 60 + a.minute, b.hour * 60 + b.minute
        hi = 1440 if hi >= 1439 else hi
        hrs = {h for h in range(24) if min(hi, h * 60 + 60) - max(lo, h * 60) >= 30}
        for d in pd.date_range(a.normalize(), b.normalize()): got.setdefault(str(d.date()), []).append((r.event_type, hrs))
    out = {}
    for d, v in sorted(got.items()):
        kinds = sorted({k for k, _ in v})
        for basis, pick in (("flex", {"flex_alert"}), ("emergency", KINDS - {"flex_alert", "warning"}), ("warning", {"warning"})):
            hs = set().union(*[h for k, h in v if k in pick])
            if hs: out[d] = (kinds, sorted(hs), basis); break
    return out


def eia_demand(path=None):
    path = path or sorted(glob.glob(W + "raw/eia930_emissions/*/ciso_hours.csv"))[-1]
    x = pd.read_csv(path, comment="#", usecols=["ts_utc", "demand_mwh"])
    s = pd.Series(pd.to_numeric(x.demand_mwh, errors="coerce").values, index=pd.to_datetime(x.ts_utc, utc=True))
    s = s[~s.index.duplicated()].asfreq("h")
    p, q = s.shift(1), s.shift(-1)
    bad = (s < .3 * s.median()) | ((s > 1.2 * p) & (s > 1.2 * q)) | ((s < p / 1.2) & (s < q / 1.2))
    return s.mask(bad), int(bad.sum()), path


def hour_right(s, first="2022-06-14T07:00Z", last="2025-12-02T23:00Z"):
    """A value stamped from first to last belongs to the hour before."""
    a, b = pd.Timestamp(first), pd.Timestamp(last)
    late = s[(s.index >= a) & (s.index <= b)]
    out = s.copy(); out[(out.index >= a) & (out.index <= b)] = np.nan
    late.index = late.index - pd.Timedelta(hours=1)
    late = late[late.index >= a]
    out.update(late)
    return out


def charging():
    a = table("caiso_fuel_supply_history", ["ts_utc", "value"], pl.col("variable") == "batteries_mw")
    b = table("caiso_fuel_supply", ["ts_utc", "value"], (pl.col("variable") == "batteries_mw"))
    x = pd.concat([a, b]); x["t"] = pd.to_datetime(x.ts_utc, utc=True)
    s = x.assign(v=pd.to_numeric(x.value)).groupby("t").v.last()
    return (-s).clip(lower=0)


def weather():
    w = table("noaa_isd_hourly", ["entity", "variable", "ts_utc", "value"], pl.col("entity").is_in(["noaa:" + c for c in ST]))
    w["t"] = pd.to_datetime(w.ts_utc, utc=True).dt.round("h"); w["value"] = pd.to_numeric(w.value)
    f = {}
    for v, n in (("temperature_f", "T"), ("dew_point_f", "dew")):
        g = w[w.variable == v].pivot_table(index="t", columns="entity", values="value", aggfunc="mean")
        g = g.reindex(pd.date_range(g.index.min(), g.index.max(), freq="h")).interpolate(limit=2, limit_area="inside")
        f[n] = sum(g["noaa:" + c] * k for c, k in ST.items())
    f = pd.DataFrame(f); f["c"] = (f["T"] - 65).clip(lower=0); f["h24"] = f.c.shift(1).rolling(24, min_periods=20).mean()
    return f


def panel(load, wx):
    p = wx.join(load.rename("y"), how="inner"); loc = p.index.tz_convert(TZ)
    p["day"], p["h"], p["m"], p["yr"], p["dw"] = loc.strftime("%Y-%m-%d"), loc.hour, loc.month, loc.year, loc.dayofweek
    p = p[(p.day >= "2018-07-01") & (p.day <= "2025-10-31") & p.m.between(5, 10)].copy()
    from pandas.tseries.holiday import USFederalHolidayCalendar as H
    hol = set(H().holidays("2018-01-01", "2025-12-31").strftime("%Y-%m-%d"))
    p["c2"], p["h242"], p["cd"], p["hol"] = p.c ** 2, p.h24 ** 2, p.c * p.dew, p.day.isin(hol) * 1.
    good = p.dropna(subset=["y", "c", "h24", "dew"]).groupby("day").size()
    return p, set(good.index[good == 24])


class Fit:
    """The 24 hourly fits, kept as sums a week so that a bootstrap is quick."""
    def __init__(s, p, days, spec, years):
        s.cols = ["c", "c2"] + SPECS[spec]; s.years = years; s.q = p[p.day.isin(days)].sort_index()
        s.X, s.y = s.design(s.q), s.q.y.values
    def design(s, q):
        X = [np.ones(len(q))] + [q[c].values for c in s.cols] + [(q.dw == 5) * 1., (q.dw == 6) * 1., q.hol.values]
        X += [(q.m == m) * 1. for m in range(6, 11)] + [(q.yr == y) * 1. for y in s.years]
        return np.column_stack(X)
    def beta(s, w=None):
        B = {}
        for h in range(24):
            i = (s.q.h == h).values
            X, y = s.X[i], s.y[i]
            if w is not None:
                r = np.sqrt(w[i]); X, y = X * r[:, None], y * r
            B[h] = np.linalg.lstsq(X, y, rcond=None)[0]
        return B
    def pred(s, q, B):
        X = s.design(q); b = np.stack([B[h] for h in q.h]); return (X * b).sum(1)


def run(load, wx, al, spec="chosen", boot=0, seed=1, hot=None):
    p, full = panel(load, wx)
    train = sorted(full - set(al)); scored = [d for d in al if d in full]
    yrs = sorted(p[p.day.isin(train)].yr.unique())[1:]
    A = p[p.day.isin(scored)].copy(); A["al"] = [h in al[d][1] for d, h in zip(A.day, A.h)]
    F = Fit(p, train, spec, yrs); A["f"] = F.pred(A, F.beta()); A["cut"] = A.f - A.y
    tm = p[p.day.isin(train)].groupby("day")["T"].max().sort_values(ascending=False)
    hold = sorted(tm.index[:round(len(tm) * .1)])
    k = np.array(hold); np.random.default_rng(20261002).shuffle(k)          # the page's own split, so that the two can be set side by side
    parts = []
    for f in np.array_split(k, 5):
        G = Fit(p, sorted(set(train) - set(f)), spec, yrs); q = p[p.day.isin(f)].copy(); q["e"] = q.y - G.pred(q, G.beta()); parts.append(q)
    O = pd.concat(parts); E = O[O.h.between(16, 20)]
    a = A[A.al]
    out = dict(days=len(scored), missing=[d for d in al if d not in full], train=len(train), last_train=train[-1], hours=len(a), cut=a.cut.mean(), pct=100 * a.cut.sum() / a.f.sum(), mwh=a.cut.sum(),
               bias=E.e.mean(), rmse=(E.e ** 2).mean() ** .5, mape=100 * (E.e.abs() / E.y).mean(), hold=len(hold), thr=tm[hold].min(),
               over=int((A.groupby("day")["T"].max() >= tm[hold].min()).sum()))
    byday = a.groupby("day").agg(cut=("cut", "mean"), pct=("cut", "sum"), f=("f", "sum"), n=("cut", "size")); byday["pct"] = 100 * byday.pct / byday.f
    byday["T"] = A.groupby("day")["T"].max(); byday["hotter"] = [int((tm >= t - 1e-9).sum()) for t in byday["T"]]
    if boot:
        rng = np.random.default_rng(seed); R = O.pivot(index="day", columns="h", values="e"); R = (R - R.mean()).values
        iso = pd.to_datetime(F.q.day).dt.isocalendar(); wk = (iso.year * 100 + iso.week).values; u, inv = np.unique(wk, return_inverse=True)
        D = a.day.values; ud, di = np.unique(D, return_inverse=True); sims = np.empty((boot, len(a)))
        for b in range(boot):
            w = np.bincount(rng.integers(len(u), size=len(u)), minlength=len(u))[inv].astype(float)
            sims[b] = F.pred(a, F.beta(w)) + R[rng.integers(len(R), size=len(ud))][di, a.h.values] - a.y.values
        out["lo"], out["hi"] = np.percentile(sims.mean(1), [5, 95])
        byday["lo"] = [np.percentile(sims[:, D == d].mean(1), 5) for d in byday.index]; byday["hi"] = [np.percentile(sims[:, D == d].mean(1), 95) for d in byday.index]
        out["sims"], out["ah"] = sims, a
    return out, byday, A, O


if __name__ == "__main__":
    B = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    al, wx = alert_days(), weather()
    s, nbad, path = eia_demand(); print("demand file", path[-34:], "hours screened out", nbad)
    print("alert days by the notices", len(al), " without a Flex Alert:", [d for d, v in al.items() if "flex_alert" not in v[0]])
    right = hour_right(s); ch = charging(); less = right - ch.reindex(right.index)
    for nm, load in (("as filed", s), ("true hours", right), ("true hours, charging out", less)):
        for spec in SPECS:
            o, bd, A, O = run(load, wx, al, spec, B if spec in ("chosen", "base", "base_cdh_dew") or nm != "as filed" else 0)
            x = o.pop("sims", None); a = o.pop("ah", None)
            print(nm, "|", spec, {k: (round(float(v), 2) if isinstance(v, (float, np.floating)) else v) for k, v in o.items()})
            if spec == "chosen":
                bd.to_csv(f"runs/c1003/tmp/alerts/days_{nm.replace(' ', '_').replace(',', '')}.csv")
                if x is not None:
                    fl = np.array([al[d][2] == "flex" for d in a.day]); late = (a.day >= "2022-06-14").values
                    for t, i in (("hours of a Flex Alert", fl), ("days with no Flex Alert", ~fl), ("days before 14 June 2022", ~late), ("days after", late)):
                        z = x[:, i].mean(1); print("   ", t, len(set(a.day[i])), "days", int(i.sum()), "hours", round(a.cut[i].mean(), 1), np.percentile(z, [5, 95]).round(1))
                    for y, i in a.groupby(a.day.str[:4]).indices.items(): print("   ", y, len(set(a.day.values[i])), len(i), round(a.cut.values[i].mean(), 2), np.percentile(x[:, i].mean(1), [5, 95]).round(1))
