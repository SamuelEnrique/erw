"""Chain 1003, first reader, slug events_heat: my own recount of the four summer event pages.
events_heat.py extract   the hours needed, out of the big EIA-930 tables, to runs/c1003/tmp/events_heat/
events_heat.py daily     every daily row of event_window_daily (demand, comparisons, net generation, CO2) against my own
events_heat.py country   every cell of 'The whole country' against my own sums from the region tables
events_heat.py study     the regressions, by numpy, from the hours
events_heat.py faults    the right figure for each fault of the report
No price of a held grid is read or written here."""
import json, os, sys
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("POLARS_MAX_THREADS", "2")
import numpy as np
import polars as pl

ROOT = "C:/Users/Shared/Documents/erw-c1003/"
OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
TMP = ROOT + "runs/c1003/tmp/events_heat/"
EV = {"caiso_heat_2020": ("2020-08-10", "2020-08-24", {"CISO": "America/Los_Angeles"}),
      "caiso_heat_2022": ("2022-08-31", "2022-09-09", {"CISO": "America/Los_Angeles"}),
      "ercot_heat_2023": ("2023-08-01", "2023-09-10", {"ERCO": "America/Chicago"}),
      "east_heat_2025": ("2025-06-20", "2025-06-28", {"PJM": "America/New_York", "NYIS": "America/New_York", "ISNE": "America/New_York", "MISO": "Etc/GMT+5"})}


def days(a, b):
    a, b = date.fromisoformat(a), date.fromisoformat(b)
    return [a + timedelta(d) for d in range((b - a).days + 1)]


def spans():
    e = pl.lit(False)
    for a, b, _ in EV.values():
        for off in (0, 364, 728):
            lo = date.fromisoformat(a) - timedelta(off + 1); hi = date.fromisoformat(b) - timedelta(off - 2)
            e = e | ((pl.col("ts_utc") >= str(lo)) & (pl.col("ts_utc") < str(hi) + "T99"))
    return e


def extract():
    jobs = {"ba": ("eia930_ba_demand_hourly", (pl.col("variable") == "demand_mw") & pl.col("ba").is_in(["ciso", "erco", "pjm", "nyis", "isne", "miso", "swpp"]),
                   ["entity", "ts_utc", "value", "x_basis", "x_value_reported", "x_value_adjusted"], False),
            "region": ("eia930_region_hourly", pl.col("variable") != "demand_forecast_mw", ["entity", "variable", "ts_utc", "value", "x_basis"], True),
            "fuel": ("eia930_region_fuel_hourly", pl.lit(True), ["entity", "variable", "ts_utc", "value"], True),
            "pair": ("eia930_region_pair_hourly", pl.lit(True), None, True)}
    for name in (sys.argv[2:] or jobs):
        t, cond, cols, cut = jobs[name]
        q = pl.scan_csv(OUT + t + ".csv", comment_prefix="#", infer_schema_length=0).filter(cond & (spans() if cut else pl.lit(True)))
        df = (q.select(cols) if cols else q).collect(engine="streaming")
        df.write_parquet(TMP + name + ".parquet")
        print(name, df.shape, df.columns)


def day_col(tz):
    return pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ", time_zone="UTC").dt.convert_time_zone(tz).dt.date().cast(pl.String)


def grid_days(ba, tz):
    d = pl.read_parquet(TMP + "ba.parquet").filter(pl.col("entity") == "eia930:" + ba).with_columns(pl.col("value").cast(pl.Float64), day=day_col(tz))
    return d.group_by("day").agg(n=pl.col("value").count(), s=pl.col("value").sum(), hi=pl.col("value").max(), lo=pl.col("value").min(), at=pl.col("ts_utc").sort_by("value").last())


def daily():
    page = pl.read_csv(OUT + "event_window_daily.csv", comment_prefix="#", infer_schema_length=0).with_columns(pl.col("value").cast(pl.Float64), day=pl.col("ts_utc").str.slice(0, 10))
    for ev, (a, b, grids) in EV.items():
        for ba, tz in grids.items():
            g = {r["day"]: r for r in grid_days(ba, tz).filter(pl.col("n") >= 24).to_dicts()}
            mine = {}
            for d in days(a, b):
                k = str(d)
                base = [g[str(d - timedelta(o))] for o in (364, 728) if str(d - timedelta(o)) in g]
                for o in (0, 364, 728):
                    r = g.get(str(d - timedelta(o)))
                    if r:
                        for v, f in (("demand_mwh", "s"), ("demand_max_mw", "hi"), ("demand_min_mw", "lo")): mine[(v, str(d - timedelta(o)))] = r[f]
                if k in g and base:
                    mine[("demand_max_pct_vs_baseline", k)] = (g[k]["hi"] / np.mean([x["hi"] for x in base]) - 1) * 100
                    mine[("demand_pct_vs_baseline", k)] = (g[k]["s"] / np.mean([x["s"] for x in base]) - 1) * 100
            p = {(r["variable"], r["day"]): r["value"] for r in page.filter((pl.col("event") == ev) & (pl.col("entity") == "eia930:" + ba)).to_dicts()}
            tested = [k for k in p if k in mine]
            off = [(k, round(p[k], 2), round(mine[k], 2)) for k in tested if abs(p[k] - mine[k]) > 1e-2]
            print(ev, ba, "rows on the page table", len(p), "tested", len(tested), "differ", len(off), "| mine only:", [k for k in mine if k not in p][:8], "| page only demand:", [k for k in p if k not in mine and k[0].startswith("demand_m")][:8])
            for x in sorted(off, key=lambda x: x[0][1])[:14]: print("   ", x)
            top = max((d for d in days(a, b) if str(d) in g), key=lambda d: g[str(d)]["hi"])
            print("   highest hour:", g[str(top)]["hi"], "at", g[str(top)]["at"], "(hour start, UTC)")


REG = {"California": "CAL", "Carolinas": "CAR", "Central": "CENT", "Florida": "FLA", "Mid-Atlantic": "MIDA", "Midwest": "MIDW", "New England": "NE", "Northwest": "NW",
       "New York": "NY", "Southeast": "SE", "Southwest": "SW", "Tennessee": "TEN", "Texas": "TEX", "Canada": "CAN", "Mexico": "MEX"}


def window(ev):
    a, b, _ = EV[ev]
    lo = datetime.fromisoformat(a).replace(tzinfo=ZoneInfo("America/New_York")).astimezone(timezone.utc)
    hi = (datetime.fromisoformat(b) + timedelta(1)).replace(tzinfo=ZoneInfo("America/Los_Angeles")).astimezone(timezone.utc)
    return [lo + timedelta(hours=i) for i in range(int((hi - lo).total_seconds() // 3600))]


def z(t): return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def table(name, first, last):
    """the page's own text between two lines, one list of cells a row starting at a region's name"""
    t = open(ROOT + "runs/c1003/pages/events_" + name + ".txt", encoding="utf8").read()
    i = t.index(first); return [x.strip() for x in t[i:t.index(last, i)].split("\n")]


def num(s):
    s = s.replace(",", "").replace("+", "")
    try: return float(s)
    except ValueError: return None


def lookup(name, keys):
    d = pl.read_parquet(TMP + name + ".parquet").filter(pl.col("value").is_not_null() & (pl.col("value") != "")).with_columns(pl.col("value").cast(pl.Float64))
    return {tuple(r[:-1]): r[-1] for r in d.select(keys + ["value"]).iter_rows()}


def pair_of(D, key, hrs, shift=0):
    """event, baseline (mean of the offsets held) by hour, where both are held"""
    out = []
    for t in hrs:
        e = D.get(key + (z(t + timedelta(hours=shift)),)); b = [D.get(key + (z(t - timedelta(days=o)),)) for o in (364, 728)]
        b = [x for x in b if x is not None]
        out.append((t, e, float(np.mean(b)) if b else None))
    return out


def country():
    R = lookup("region", ["entity", "variable", "ts_utc"]); F = lookup("fuel", ["entity", "variable", "ts_utc"])
    print("region variables", sorted({k[1] for k in R}), "\nfuel variables", sorted({k[1] for k in F}))
    for ev in EV:
        hrs = window(ev); bad = 0; n = 0
        L = table(ev, "Demand, GWh", "Generation by source, the event less"); L = L[L.index("Hours held") + 1:]
        for i in range(0, len(L) - 8, 9):
            c = L[i:i + 9]; code = REG.get(c[0])
            if not code or c[1] == "not held": continue
            d = pair_of(R, ("eia930:" + code, "demand_mw"), hrs); b2 = [(t, e, b) for t, e, b in d if e is not None and b is not None]
            s = sum(x[1] for x in b2); sb = sum(x[2] for x in b2); top = max((x for x in d if x[1] is not None), key=lambda x: x[1])
            ni = [x for x in pair_of(R, ("eia930:" + code, "total_interchange_mw"), hrs) if x[1] is not None and x[2] is not None]
            mine = [s / 1e3, (s / sb - 1) * 100, top[1], top[0].strftime("%Y-%m-%d %H:00 UTC"), top[2], -np.mean([x[1] for x in ni]) if ni else None, -np.mean([x[2] for x in ni]) if ni else None]
            for j, m in enumerate(mine):
                pg = c[j + 1]; n += 1
                ok = pg == m if isinstance(m, str) else (m is not None and num(pg) is not None and abs(num(pg) - m) <= (0.051 if j < 2 else 0.51))
                if not ok: bad += 1; print("  DIFF", ev, c[0], j, pg, m)
        L = table(ev, "Natural gas\nCoal", "Fewer hours than the window"); L = L[9:]
        for i in range(0, len(L) - 9, 10):
            c = L[i:i + 10]; code = REG.get(c[0])
            if not code: print("   parse", c[:3]); break
            for j, lab in enumerate(["natural_gas", "coal", "nuclear", "wind", "solar", "hydro"]):
                d = [x for x in pair_of(F, ("eia930:" + code, FV[lab]), hrs) if x[1] is not None and x[2] is not None]
                if num(c[j + 1]) is None: continue
                m = sum(x[1] - x[2] for x in d) / 1e3; n += 1
                if abs(m - num(c[j + 1])) > 0.06: bad += 1; print("  DIFF", ev, c[0], lab, c[j + 1], round(m, 1), "hours", len(d))
            d = [x for x in pair_of(R, ("eia930:" + code, "net_generation_mw"), hrs) if x[1] is not None and x[2] is not None]
            if num(c[9]) is not None:
                m = sum(x[1] - x[2] for x in d) / 1e3; n += 1
                if abs(m - num(c[9])) > 0.06: bad += 1; print("  DIFF", ev, c[0], "net gen", c[9], round(m, 1))
        print(ev, "cells", n, "differ", bad, "window hours", len(hrs))


FV = {k: "net_generation_" + k + "_mw" for k in ("natural_gas", "coal", "nuclear", "wind", "solar", "hydro")}


def ols(rows, temp=False):
    """rows: (day, kind, y, hdd, cdd); kind event or baseline. My own: event dummy, six weekdays, two baseline-year codes; HC1."""
    yrs = sorted({d[:4] for d, k, *_ in rows if k == "b"}); X = []; Y = []
    for d, k, y, h, c in rows:
        wd = date.fromisoformat(d).weekday()
        r = [1.0, 1.0 if k == "e" else 0.0] + [1.0 if wd == w else 0.0 for w in range(1, 7)]
        for q in yrs[:-1]: r.append(0.0 if k == "e" else 1.0 if d[:4] == q else -1.0 if d[:4] == yrs[-1] else 0.0)
        if temp: r += [h, h * h, c, c * c]
        X.append(r); Y.append(y)
    X = np.array(X); Y = np.array(Y); keep = [i for i in range(X.shape[1]) if np.any(X[:, i] != 0)]; X = X[:, keep]
    q = np.linalg.pinv(X.T @ X); b = q @ X.T @ Y; e = Y - X @ b; n, k = X.shape
    V = q @ (X.T * e ** 2) @ X @ q * n / (n - k); i = keep.index(1); se = V[i, i] ** 0.5
    ev = np.array([r[1] == "e" for r in rows]); cf = float(np.mean(Y[ev]) - b[i])
    return b[i], b[i] - 1.96 * se, b[i] + 1.96 * se, cf, n


def study():
    pg = pl.read_csv(OUT + "event_window_daily.csv", comment_prefix="#", infer_schema_length=0).with_columns(pl.col("value").cast(pl.Float64), day=pl.col("ts_utc").str.slice(0, 10))
    for ev, (a, b, grids) in EV.items():
        for ba, tz in grids.items():
            mine = {r["day"]: r["s"] for r in grid_days(ba, tz).filter(pl.col("n") >= 24).to_dicts()}
            held = set(pg.filter((pl.col("event") == ev) & (pl.col("entity") == "eia930:" + ba) & (pl.col("variable") == "demand_mwh"))["day"])
            w = pg.filter((pl.col("event") == ev) & (pl.col("ba") == ba.lower()) & pl.col("variable").is_in(["hdd_65f", "cdd_65f"])).group_by("day", "variable").agg(pl.col("value").mean(), n=pl.len())
            T = {(r["day"], r["variable"]): r["value"] for r in w.to_dicts()}
            rows = []
            for d in days(a, b):
                for o in (0, 364, 728):
                    k = str(d - timedelta(o))
                    if k in mine and k in held: rows.append((k, "b" if o else "e", mine[k], T.get((k, "hdd_65f")), T.get((k, "cdd_65f"))))
            r = ols(rows); print(ev, ba, "effect %.2f (%.2f to %.2f) expected %.2f pct %.2f n %d" % (*r[:4], r[0] / r[3] * 100, r[4]))
            rt = [x for x in rows if x[3] is not None]
            if rt:
                r = ols(rt, True); print("   with temperature %.2f (%.2f to %.2f) n %d" % (*r[:3], r[4]))
                bc = max(x[4] for x in rt if x[1] == "b"); bh = max(x[3] for x in rt if x[1] == "b"); e = [x for x in rt if x[1] == "e"]
                print("   baseline cdd max %.1f hdd max %.1f; event days hotter %d colder %d of %d; event max cdd %.1f hdd %.1f" % (bc, bh, sum(x[4] > bc for x in e), sum(x[3] > bh for x in e), len(e), max(x[4] for x in e), max(x[3] for x in e)))


def scan(t, cond, cols=("entity", "variable", "ts_utc", "value")):
    d = pl.scan_csv(OUT + t + ".csv", comment_prefix="#", infer_schema_length=0).filter(cond).select(cols).collect(engine="streaming")
    return {(r[0].split(":")[1], r[1], r[2]): float(r[3]) for r in d.iter_rows() if r[3]}


def faults():
    """the right figure for each fault of the report"""
    R = lookup("region", ["entity", "variable", "ts_utc"]); F = lookup("fuel", ["entity", "variable", "ts_utc"])
    B = scan("eia930_ba_demand_hourly", (pl.col("variable") == "demand_mw") & pl.col("x_region").is_in(["CAL", "CENT"]) & spans())
    S = scan("spp_mtlf_hourly", (pl.col("variable") == "load_actual_mw") & spans()); C = scan("caiso_fuel_supply_history", spans())
    C |= scan("caiso_fuel_supply", (pl.col("ts_utc") >= "2025-06-19") & (pl.col("ts_utc") < "2025-07-01"))
    H1 = timedelta(hours=1); late = lambda t, lo: lo <= z(t) < "2025-12-02T22"
    def cal(t, mend):   # California: CAISO read an hour earlier, the other four authorities as they are
        v = [B.get((b, "demand_mw", z(t + H1 if b == "CISO" and mend and late(t, "2022-06-14T07") else t))) for b in ("CISO", "LDWP", "BANC", "IID", "TIDC")]
        return None if None in v else sum(v)
    def spp(t, mend):   # Central: SPP's own load where EIA's stands over 2,000 MW from it
        v = R.get(("eia930:CENT", "demand_mw", z(t))); a, b = S.get(("SPP", "load_actual_mw", z(t))), B.get(("SWPP", "demand_mw", z(t)))
        return v + a - b if mend and None not in (v, a, b) and abs(a - b) > 2000 else v
    for ev in EV:
        for name, f in (("California", cal), ("Central", spp)):
            for mend in (0, 1):
                x = [(t, f(t, mend), [f(t - timedelta(o), mend) for o in (364, 728)]) for t in window(ev)]; x = [(t, e, sum(b) / 2) for t, e, b in x if e is not None and None not in b]
                top = max(x, key=lambda r: r[1]); print(ev, name, "mended  " if mend else "as filed", "GWh %.1f, %+.2f percent, highest %.0f at %s, baseline %.0f" % (sum(r[1] for r in x) / 1e3, (sum(r[1] for r in x) / sum(r[2] for r in x) - 1) * 100, top[1], z(top[0]), top[2]))
    w = window("caiso_heat_2020"); hs = lambda t: C[("ISO", "large_hydro_mw", z(t))] + C[("ISO", "small_hydro_mw", z(t))]
    fd = sum(F[("eia930:CAL", "net_generation_hydro_mw", z(t))] - sum(F[("eia930:CAL", "net_generation_hydro_mw", z(t - timedelta(o)))] for o in (364, 728)) / 2 for t in w)
    gap = sum(hs(t) for t in w if z(t) < "2020-08-24T17"); print("California's hydro, August 2020, GWh less the baseline: as filed %.1f; with CAISO's own in the empty hours %.1f; put back %.1f" % (fd / 1e3, (fd + gap) / 1e3, gap / 1e3))
    for d in range(14, 20):
        t0 = datetime(2020, 8, d, tzinfo=ZoneInfo("America/Los_Angeles")).astimezone(timezone.utc)
        n = {i: B[("CISO", "demand_mw", z(t0 + i * H1))] - C[("ISO", "solar_mw", z(t0 + i * H1))] - C[("ISO", "wind_mw", z(t0 + i * H1))] for i in range(24)}; i = max(n, key=n.get)
        g = max(range(24), key=lambda j: B[("CISO", "demand_mw", z(t0 + j * H1))]); print("  %d August: highest demand %.0f at %d:00; highest demand less solar and wind %.0f at %d:00 PDT" % (d, B[("CISO", "demand_mw", z(t0 + g * H1))], g, n[i], i))
    w = window("east_heat_2025"); chg = {}
    for o in (0, 364, 728):
        h = [(max(0, -C[("ISO", "batteries_mw", z(t - timedelta(o)))]), C[("ISO", "natural_gas_mw", z(t - timedelta(o)))], F[("eia930:CAL", "net_generation_natural_gas_mw", z(t - timedelta(o) + (H1 if late(t - timedelta(o), "2023-11-01T07") else 0 * H1)))]) for t in w if ("ISO", "batteries_mw", z(t - timedelta(o))) in C]
        chg[o] = np.mean(h, axis=0); print("June window,", o, "days before: batteries charging %.0f MW, CAISO's gas %.0f, EIA's California gas %.0f, hours %d" % (*chg[o], len(h)))


if __name__ == "__main__":
    {"extract": extract, "daily": daily, "country": country, "study": study, "faults": faults}[sys.argv[1]]()
