"""Chain 920, Part B, route 1: answer the forty year-end questions from the ERW tables.

Reads only tables whose verdict in docs/licenses.md is public, from the data machine's
warehouse/output (read-only). For each question it writes, beside this file:

  qNN.csv  the rows the answer rests on (table, entity, variable, ts_utc, value, role, label)
  qNN.py   reprints every figure from qNN.csv alone (written from the spec below)
  qNN.do   the same in Stata (not run here)

and answers.json with every figure, the sentence and the tables' read days. The second
route, count_csv.py, recounts each headline figure from the source tables with the csv
module alone. No model is called. Usage:

  python build.py [--out <warehouse/output>]
"""
import argparse, json, math, os, sys
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"


def nhead(path):
    n = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#"):
                n += 1
            else:
                break
    return n


def header(table):
    """The table's provenance lines that say when it was read and what it holds."""
    p = f"{OUT}/{table}.csv"
    keep = []
    with open(p, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            low = line.lower()
            if low.startswith(("# retrieved", "# file holds", "# source", "# appended", "# rebuilt")):
                keep.append(line.rstrip("\n")[:400])
    return keep


def read(table, usecols=None, chunks=False):
    p = f"{OUT}/{table}.csv"
    return pd.read_csv(p, skiprows=nhead(p), usecols=usecols,
                       chunksize=(2_000_000 if chunks else None), low_memory=False)


# ---------------------------------------------------------------- the generic spec
# A figure is one of:
#   [op, name, role]           op in sum, mean, val, max, min, count, argmax, argmin
#   [op, name, a, b]           op in pct ((a/b-1)*100), share (a/b*100), diff (a-b), ratio (a/b)
#   ["rank", name, role, label] rank of the row with that label among the role's rows, 1 = lowest
#   ["scale", name, a, k]      a * k
# argmax and argmin give the label of the row with the highest (lowest) value.

def compute(rows, spec):
    by = {}
    for r in rows:
        by.setdefault(r["role"], []).append(r)
    f = {}
    for s in spec:
        op, name = s[0], s[1]
        if op in ("sum", "mean", "val", "max", "min", "count", "argmax", "argmin"):
            vals = [float(r["value"]) for r in by[s[2]]]
            if op == "sum": f[name] = sum(vals)
            elif op == "mean": f[name] = sum(vals) / len(vals)
            elif op == "val":
                assert len(vals) == 1, (name, len(vals)); f[name] = vals[0]
            elif op == "max": f[name] = max(vals)
            elif op == "min": f[name] = min(vals)
            elif op == "count": f[name] = len(vals)
            elif op == "argmax":
                f[name] = max(by[s[2]], key=lambda r: float(r["value"]))["label"]
            elif op == "argmin":
                f[name] = min(by[s[2]], key=lambda r: float(r["value"]))["label"]
        elif op == "pct": f[name] = (f[s[2]] / f[s[3]] - 1) * 100
        elif op == "share": f[name] = f[s[2]] / f[s[3]] * 100
        elif op == "diff": f[name] = f[s[2]] - f[s[3]]
        elif op == "ratio": f[name] = f[s[2]] / f[s[3]]
        elif op == "scale": f[name] = f[s[2]] * s[3]
        elif op == "rank":
            key = [float(r["value"]) for r in by[s[2]] if r["label"] == s[3]]
            assert len(key) == 1, (name, s[3])
            f[name] = 1 + sum(1 for r in by[s[2]] if float(r["value"]) < key[0])
        else:
            raise ValueError(op)
    return f


PY_TEMPLATE = '''"""Reprint the figures of question {qid} of chain 920 from {qid}.csv alone.

{question}
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python {qid}.py [{qid}.csv]
"""
import csv, os, sys

SPEC = {spec}
EXPECTED = {expected}


def rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        lines = [l for l in f if not l.startswith("#")]
    return list(csv.DictReader(lines))


def compute(rows, spec):
{compute_body}

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "{qid}.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{{k}} = {{v}}" + ("" if ok else f"   EXPECTED {{e}}"))
    sys.exit(1 if bad else 0)
'''


def compute_source():
    import inspect
    src = inspect.getsource(compute)
    body = src.split("\n", 1)[1]
    return body


def stata_name(i):
    return f"f{i}"


def do_file(qid, question, spec, expected, nskip):
    L = [f"* Reprint the figures of question {qid} of chain 920 from {qid}.csv (Stata; not run here).",
         f"* {question}",
         f"* The csv's first {nskip} lines are its provenance comment; its header is line {nskip + 1}.",
         f'import delimited using "{qid}.csv", clear varnames({nskip + 1}) rowrange({nskip + 2}) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)',
         "destring value, replace force",
         ]
    idx = {}
    for i, s in enumerate(spec, 1):
        op, name = s[0], s[1]
        v = stata_name(i)
        idx[name] = v
        exp = expected[name]
        L.append(f"* {v} = {name}; expected {exp}")
        if op in ("sum", "mean", "val", "max", "min", "count"):
            L.append(f'quietly summarize value if role == "{s[2]}"')
            stat = {"sum": "r(sum)", "mean": "r(mean)", "val": "r(mean)", "max": "r(max)", "min": "r(min)", "count": "r(N)"}[op]
            if op == "val":
                L.append('assert r(N) == 1')
            L.append(f"scalar {v} = {stat}")
            L.append(f'display "{name} = " %20.6f {v}')
        elif op in ("argmax", "argmin"):
            L.append(f'quietly summarize value if role == "{s[2]}"')
            st = "r(max)" if op == "argmax" else "r(min)"
            L.append(f'levelsof label if role == "{s[2]}" & value == {st}, local({v}) clean')
            L.append(f'display "{name} = `{v}\'"')
        elif op in ("pct", "share", "diff", "ratio"):
            a, b = idx[s[2]], idx[s[3]]
            expr = {"pct": f"({a}/{b}-1)*100", "share": f"{a}/{b}*100", "diff": f"{a}-{b}", "ratio": f"{a}/{b}"}[op]
            L.append(f"scalar {v} = {expr}")
            L.append(f'display "{name} = " %20.6f {v}')
        elif op == "scale":
            L.append(f"scalar {v} = {idx[s[2]]}*{s[3]}")
            L.append(f'display "{name} = " %20.6f {v}')
        elif op == "rank":
            L.append(f'quietly summarize value if role == "{s[2]}" & label == "{s[3]}"')
            L.append("scalar key = r(mean)")
            L.append(f'quietly count if role == "{s[2]}" & value < key')
            L.append(f"scalar {v} = r(N) + 1")
            L.append(f'display "{name} = " %20.0f {v}')
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- helpers
def rowsof(df, table, role, label_col=None, label=None):
    out = []
    for r in df.itertuples(index=False):
        lab = label if label is not None else (getattr(r, label_col) if label_col else "")
        out.append({"table": table, "entity": r.entity, "variable": r.variable, "ts_utc": r.ts_utc,
                    "value": r.value, "role": role, "label": str(lab)})
    return out


def dayrows(series, table, entity, variable, role, days, label_fmt="%Y-%m-%d"):
    out = []
    for d in days:
        d = pd.Timestamp(d)
        out.append({"table": table, "entity": entity, "variable": variable,
                    "ts_utc": d.strftime("%Y-%m-%dT00:00:00Z"), "value": float(series.loc[d]),
                    "role": role, "label": d.strftime(label_fmt)})
    return out


def hours_in_eastern_day(d):
    d = pd.Timestamp(d)
    a = pd.Timestamp(d.date()).tz_localize("America/New_York")
    b = pd.Timestamp((d + pd.Timedelta(days=1)).date()).tz_localize("America/New_York")
    return int(round((b - a).total_seconds() / 3600))


def ordinal(n):
    n = int(n)
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def dayname(d):
    d = pd.Timestamp(d)
    return f"{d.day} {d:%B %Y}"


THU_DEC25 = ["2025-12-04", "2025-12-11", "2025-12-18"]
SUN_DEC25 = ["2025-12-07", "2025-12-14", "2025-12-21"]
REGIONS = {"CAL": "California", "CAR": "the Carolinas", "CENT": "the Central plains", "FLA": "Florida",
           "MIDA": "the Mid-Atlantic", "MIDW": "the Midwest", "NE": "New England", "NW": "the Northwest",
           "NY": "New York", "SE": "the Southeast", "SW": "the Southwest", "TEN": "Tennessee", "TEX": "Texas"}

A = {}   # question id -> answer record
CSVROWS = {}


def answer(qid, question, sentence, spec, rows, tables, careful, status="answered", note=""):
    f = compute(rows, spec) if rows else {}
    A[qid] = {"id": qid, "question": question, "status": status, "sentence": sentence,
              "figures": f, "spec": spec, "tables": tables, "careful": careful, "note": note}
    CSVROWS[qid] = rows
    return f


def refuse(qid, question, why, tables):
    A[qid] = {"id": qid, "question": question, "status": "refused", "sentence": why,
              "figures": {}, "spec": [], "tables": tables, "careful": "", "note": ""}
    CSVROWS[qid] = []


# ---------------------------------------------------------------- the data
def load():
    D = {}
    d = read("eia930_daily_demand", usecols=["entity", "variable", "ts_utc", "value"])
    d = d[d.variable == "demand_mwh"].copy()
    d["day"] = pd.to_datetime(d.ts_utc.str[:10]); d["e"] = d.entity.str[7:]
    D["daily"] = d.pivot(index="day", columns="e", values="value")
    parts = []
    for ch in read("eia930_ba_demand_hourly", usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        parts.append(ch[ch.variable == "demand_mw"][["entity", "ts_utc", "value"]])
    h = pd.concat(parts)
    D["erco_h"] = h[h.entity == "eia930:ERCO"].copy()
    g = h.groupby("ts_utc").agg(mw=("value", "sum"), n=("entity", "size")).reset_index()
    g["t"] = pd.to_datetime(g.ts_utc, utc=True)
    g["et"] = g.t.dt.tz_convert("America/New_York")
    D["us48_h"] = g
    D["us48_h_bas"] = h
    return D


def main():
    D = load()
    daily = D["daily"]; us = daily["US48"]
    T_DAILY = "eia930_daily_demand"

    # ---------------- Q1
    q = "Does the country use less electricity on Christmas Day than on an ordinary December day, and by how much?"
    rows = dayrows(us, T_DAILY, "eia930:US48", "demand_mwh", "xmas", ["2025-12-25"]) \
        + dayrows(us, T_DAILY, "eia930:US48", "demand_mwh", "thu", THU_DEC25) \
        + dayrows(us, T_DAILY, "eia930:US48", "demand_mwh", "sun", SUN_DEC25)
    spec = [["val", "xmas_mwh", "xmas"], ["mean", "thu_mean_mwh", "thu"], ["mean", "sun_mean_mwh", "sun"],
            ["pct", "xmas_vs_thu_pct", "xmas_mwh", "thu_mean_mwh"], ["pct", "xmas_vs_sun_pct", "xmas_mwh", "sun_mean_mwh"]]
    f = answer("q01", q, "", spec, rows, [T_DAILY],
               "Weather moves a December day more than the holiday does: the three Thursdays were colder or warmer than Christmas. EIA's day is the Eastern day.")
    A["q01"]["sentence"] = (f"On Christmas Day 2025 (a Thursday) the lower 48 states used {f['xmas_mwh']/1e6:.2f} million MWh, "
                            f"{-f['xmas_vs_thu_pct']:.1f}% less than the average of the three ordinary Thursdays of 4, 11 and 18 December "
                            f"and {-f['xmas_vs_sun_pct']:.1f}% less than the three Sundays of 7, 14 and 21 December.")

    # ---------------- Q2 (hourly, Eastern time)
    g = D["us48_h"]
    q = "When is the busiest hour on Christmas Day: the morning of the presents, the dinner, or the evening?"
    rows = []
    for role, days in (("xmas", ["2025-12-25"]), ("thu", THU_DEC25)):
        for dd in days:
            s = g[g.et.dt.strftime("%Y-%m-%d") == dd]
            assert len(s) == 24 and s.n.min() == s.n.max(), (dd, len(s))
            for r in s.itertuples():
                rows.append({"table": "eia930_ba_demand_hourly", "entity": f"sum of {r.n} balancing authorities",
                             "variable": "demand_mw", "ts_utc": r.ts_utc, "value": float(r.mw),
                             "role": f"{role}_{dd}" if role == "thu" else role,
                             "label": r.et.strftime("%Y-%m-%d %H:00 ET")})
    spec = [["argmax", "xmas_peak_hour", "xmas"], ["max", "xmas_peak_mw", "xmas"], ["argmin", "xmas_low_hour", "xmas"]]
    for dd in THU_DEC25:
        spec += [["argmax", f"thu_{dd}_peak_hour", f"thu_{dd}"], ["max", f"thu_{dd}_peak_mw", f"thu_{dd}"]]
    f = answer("q02", q, "", spec, rows, ["eia930_ba_demand_hourly"],
               "Hours are Eastern time for the whole lower 48: the Pacific's evening falls three hours later on the clock. The national sum is the sum of every balancing authority's demand, which matches EIA's own US48 daily total within 0.2% on Christmas 2025.")
    A["q02"]["sentence"] = (f"The busiest hour of Christmas Day 2025 was the hour from {f['xmas_peak_hour'][11:16]} Eastern time ({f['xmas_peak_mw']/1e3:.0f} GW), "
                            f"the same evening hour as on each ordinary Thursday of December ({', '.join(f[f'thu_{d}_peak_hour'][11:16] for d in THU_DEC25)}): "
                            "the dinner does not move the national peak, the dark does.")

    # ---------------- Q3
    q = "Was last Christmas on the grid quieter or busier than the Christmas before?"
    xd = [f"{y}-12-25" for y in range(2019, 2026)]
    rows = []
    for dd in xd:
        rows += dayrows(us, T_DAILY, "eia930:US48", "demand_mwh", "x" + dd[:4], [dd])
    spec = [["val", f"xmas_{y}", f"x{y}"] for y in range(2019, 2026)] + [["pct", "2025_vs_2024_pct", "xmas_2025", "xmas_2024"]]
    f = answer("q03", q, "", spec, rows, [T_DAILY],
               "Christmas 2022 fell in Winter Storm Elliott, which made it one of the year's busiest days; the day's demand follows the weather first.")
    A["q03"]["sentence"] = (f"Quieter: Christmas 2025 used {f['xmas_2025']/1e6:.2f} million MWh against {f['xmas_2024']/1e6:.2f} million on Christmas 2024 "
                            f"({f['2025_vs_2024_pct']:+.1f}%). The busiest Christmas of the seven was 2022, in Winter Storm Elliott ({f['xmas_2022']/1e6:.2f} million).")

    # ---------------- Q4 ERCOT price
    p = read("ercot_hub_prices_daily", usecols=["entity", "variable", "ts_utc", "value"])
    p["day"] = pd.to_datetime(p.ts_utc.str[:10])
    D["ercot_daily"] = p
    hb = p[p.entity == "ercot:HB_HUBAVG"].pivot(index="day", columns="variable", values="value")
    D["hb"] = hb
    q = "Is electricity cheaper on Christmas Day?"
    rows = dayrows(hb.rt_mean, "ercot_hub_prices_daily", "ercot:HB_HUBAVG", "rt_mean", "xmas", ["2025-12-25"]) \
        + dayrows(hb.rt_mean, "ercot_hub_prices_daily", "ercot:HB_HUBAVG", "rt_mean", "thu", THU_DEC25)
    spec = [["val", "xmas_usd_mwh", "xmas"], ["mean", "thu_mean_usd_mwh", "thu"], ["pct", "xmas_vs_thu_pct", "xmas_usd_mwh", "thu_mean_usd_mwh"],
            ["scale", "xmas_cents_kwh", "xmas_usd_mwh", 0.1], ["scale", "thu_cents_kwh", "thu_mean_usd_mwh", 0.1]]
    f = answer("q04", q, "", spec, rows, ["ercot_hub_prices_daily"],
               "This is the wholesale price in Texas (ERCOT's hub average, real time), not a household's bill, which is fixed by contract. The three Thursdays differ a lot (USD 54.83, 30.17 and 20.06).")
    A["q04"]["sentence"] = (f"In Texas, wholesale power on Christmas Day 2025 averaged {f['xmas_cents_kwh']:.1f} cents a kilowatt-hour, "
                            f"against {f['thu_cents_kwh']:.1f} cents on December's three ordinary Thursdays: {-f['xmas_vs_thu_pct']:.0f}% cheaper. A household's bill did not move.")

    # ---------------- Q5 wind+solar share on Christmas (regions complete on all four days)
    q = "On Christmas Day does more of the power come from wind and sun?"
    fuels = ["coal", "natural_gas", "nuclear", "wind", "solar", "hydro", "storage", "other"]
    want_days = ["2025-12-25"] + THU_DEC25
    lo = pd.Timestamp("2025-12-04T05:00:00Z"); hi = pd.Timestamp("2025-12-26T05:00:00Z")
    parts = []
    for ch in read("eia930_region_fuel_hourly", usecols=["entity", "variable", "ts_utc", "value", "ba"], chunks=True):
        t = pd.to_datetime(ch.ts_utc, utc=True)
        parts.append(ch[(t >= lo) & (t < hi)])
    rf = pd.concat(parts)
    rf["et"] = pd.to_datetime(rf.ts_utc, utc=True).dt.tz_convert("America/New_York").dt.strftime("%Y-%m-%d")
    rf = rf[rf.et.isin(want_days)]
    cnt = rf.groupby(["ba", "et", "variable"]).size().unstack("variable")
    need = [f"net_generation_{x}_mw" for x in fuels]
    complete = []
    for ba in sorted(rf.ba.unique()):
        ok = all(dd in cnt.loc[ba].index and all(cnt.loc[(ba, dd)].get(v, 0) == 24 for v in need) for dd in want_days)
        if ok:
            complete.append(ba)
    rf = rf[rf.ba.isin(complete) & rf.variable.isin(need)]
    agg = rf.groupby(["et", "variable"]).value.sum().unstack("variable")
    rows = []
    for dd in want_days:
        role = "xmas" if dd == "2025-12-25" else "thu"
        for v in need:
            rows.append({"table": "eia930_region_fuel_hourly", "entity": "sum of regions " + " ".join(complete),
                         "variable": v.replace("_mw", "_mwh_day"), "ts_utc": dd + "T05:00:00Z", "value": float(agg.loc[dd, v]),
                         "role": role + ("_ws" if v in ("net_generation_wind_mw", "net_generation_solar_mw") else "_all"), "label": dd})
    # all = every fuel including wind and solar; build sums
    for r in list(rows):
        if r["role"].endswith("_ws"):
            rows.append(dict(r, role=r["role"][:-3] + "_all"))
    spec = [["sum", "xmas_ws", "xmas_ws"], ["sum", "xmas_all", "xmas_all"], ["sum", "thu_ws", "thu_ws"], ["sum", "thu_all", "thu_all"],
            ["share", "xmas_ws_share", "xmas_ws", "xmas_all"], ["share", "thu_ws_share", "thu_ws", "thu_all"],
            ["diff", "share_diff_pts", "xmas_ws_share", "thu_ws_share"]]
    f = answer("q05", q, "", spec, rows, ["eia930_region_fuel_hourly"],
               f"Only the regions whose every hour and fuel is held on all four days are summed ({', '.join(complete)}); the others are left out. A windy or still day moves the share far more than the holiday. Wind and solar rows appear twice in the csv by design: once as their own role and once in the day's total.",
               note="regions summed: " + ", ".join(complete))
    A["q05"]["sentence"] = (f"A little more: on Christmas Day 2025 wind and sun made {f['xmas_ws_share']:.1f}% of the power in the regions held whole, "
                            f"against {f['thu_ws_share']:.1f}% on December's ordinary Thursdays; the wind that day decides it, not the holiday.")

    # ---------------- Q6 CO2 per MWh on Christmas
    ci = read("carbon_intensity_daily", usecols=["entity", "variable", "ts_utc", "value"])
    ci["d"] = pd.to_datetime(ci.ts_utc.str[:10])
    cu = ci[(ci.entity == "eia930:US48") & (ci.variable == "intensity_generation")].set_index("d").value
    q = "Is each unit of power cleaner on Christmas Day?"
    rows = dayrows(cu, "carbon_intensity_daily", "eia930:US48", "intensity_generation", "xmas", ["2025-12-25"]) \
        + dayrows(cu, "carbon_intensity_daily", "eia930:US48", "intensity_generation", "thu", THU_DEC25)
    spec = [["val", "xmas_kg_mwh", "xmas"], ["mean", "thu_kg_mwh", "thu"], ["pct", "xmas_vs_thu_pct", "xmas_kg_mwh", "thu_kg_mwh"]]
    f = answer("q06", q, "", spec, rows, ["carbon_intensity_daily"],
               "The day is the UTC day. The Thursdays' mean is a plain mean of three daily rates. Less coal and gas burn when demand falls, so the rate falls; wind that day matters as much.")
    A["q06"]["sentence"] = (f"Yes: on Christmas Day 2025 each megawatt-hour made in the lower 48 carried {f['xmas_kg_mwh']:.0f} kg of CO2, "
                            f"{-f['xmas_vs_thu_pct']:.0f}% less than on December's ordinary Thursdays ({f['thu_kg_mwh']:.0f} kg).")

    # ---------------- Q7 New Year's midnight
    q = "Does anything show on the grid at midnight on New Year's Eve?"
    rows = []
    nights = ["2025-12-17", "2025-12-18", "2025-12-19", "2025-12-20", "2025-12-21", "2025-12-22", "2025-12-23", "2025-12-26",
              "2025-12-27", "2025-12-28", "2025-12-29", "2025-12-30"]
    def night_rows(dd, role):
        a = pd.Timestamp(dd + " 23:00").tz_localize("America/New_York")
        out = []
        for k, tag in ((0, "h23"), (1, "h00")):
            t = a + pd.Timedelta(hours=k)
            s = g[g.et == t]
            assert len(s) == 1, (dd, k)
            r = s.iloc[0]
            out.append({"table": "eia930_ba_demand_hourly", "entity": f"sum of {r.n} balancing authorities", "variable": "demand_mw",
                        "ts_utc": r.ts_utc, "value": float(r.mw), "role": f"{role}_{tag}", "label": t.strftime("%Y-%m-%d %H:00 ET")})
        return out
    rows += night_rows("2025-12-31", "nye")
    for dd in nights:
        rows += night_rows(dd, "ord")
    spec = [["val", "nye_2300", "nye_h23"], ["val", "nye_0000", "nye_h00"], ["pct", "nye_drop_pct", "nye_0000", "nye_2300"],
            ["sum", "ord_2300", "ord_h23"], ["sum", "ord_0000", "ord_h00"], ["pct", "ord_drop_pct", "ord_0000", "ord_2300"]]
    f = answer("q07", q, "", spec, rows, ["eia930_ba_demand_hourly"],
               "The table is hourly: a minute at midnight cannot be seen in it. The ordinary nights are the twelve other nights of 17 to 30 December 2025 but Christmas Eve and Christmas night.")
    A["q07"]["sentence"] = (f"Not in an hourly record: from the hour before midnight to the hour after, demand fell {-f['nye_drop_pct']:.1f}% on New Year's Eve 2025, "
                            f"against {-f['ord_drop_pct']:.1f}% on an ordinary late-December night. The stroke of midnight leaves no mark an hour wide.")

    # ---------------- Q8 / Q9 quietest days (average MW an hour of the Eastern day)
    def avg_rows(years, role_fmt):
        out = []
        for d, v in us.items():
            if d.year in years and not math.isnan(v):
                hrs = hours_in_eastern_day(d)
                out.append({"table": T_DAILY, "entity": "eia930:US48", "variable": f"demand_mwh / {hrs} hours",
                            "ts_utc": d.strftime("%Y-%m-%dT00:00:00Z"), "value": v / hrs,
                            "role": role_fmt.format(y=d.year), "label": d.strftime("%Y-%m-%d %a")})
        return out
    q = "Is New Year's Day the quietest day of the year on the grid?"
    rows = avg_rows(range(2019, 2026), "y{y}")
    spec = [["argmin", f"quietest_{y}", f"y{y}"] for y in range(2019, 2026)]
    spec += [["rank", f"nyd_{y}_rank", f"y{y}", pd.Timestamp(f"{y}-01-01").strftime("%Y-%m-%d %a")] for y in range(2019, 2026)]
    spec += [["count", "days_2025", "y2025"]]
    f = answer("q08", q, "", spec, rows, [T_DAILY],
               "A day is ranked by its average demand an hour, so the spring day with 23 hours and the autumn day with 25 are not ranked by their length. Easter falls in spring, when neither heating nor cooling runs: the calm weather does much of the work, the holiday the rest.")
    easter = {2019: "2019-04-21", 2020: "2020-04-12", 2021: "2021-04-04", 2022: "2022-04-17", 2023: "2023-04-09", 2024: "2024-03-31", 2025: "2025-04-20"}
    n_e = sum(1 for y in range(2019, 2026) if f[f"quietest_{y}"][:10] == easter[y])
    A["q08"]["note"] = f"Easter Sunday was the quietest day in {n_e} of the 7 years 2019 to 2025 (Easter dates as written in this script)."
    A["q08"]["figures"]["easter_quietest_years"] = n_e
    A["q08"]["sentence"] = (f"No. New Year's Day ranked between {min(f[f'nyd_{y}_rank'] for y in range(2019,2026))} and {max(f[f'nyd_{y}_rank'] for y in range(2019,2026))} "
                            f"of the 365 days, quietest first. The quietest day of the year was Easter Sunday in {n_e} of the seven years 2019 to 2025.")

    q = "Which is quieter on the grid, Christmas Day or New Year's Day?"
    rows = avg_rows([2025], "y{y}") + avg_rows([2026], "y{y}")
    spec = [["rank", "xmas2025_rank", "y2025", "2025-12-25 Thu"], ["rank", "easter2025_rank", "y2025", "2025-04-20 Sun"],
            ["argmin", "quietest_2025", "y2025"], ["count", "days_2025", "y2025"],
            ["rank", "nyd2026_rank", "y2026", "2026-01-01 Thu"], ["count", "days_2026", "y2026"]]
    f = answer("q09", q, "", spec, rows, [T_DAILY],
               "2026's days are counted to EIA's newest day in the table; the year is not over. Ranks by average demand an hour of the Eastern day.")
    A["q09"]["sentence"] = (f"Christmas. Christmas Day 2025 was the {ordinal(f['xmas2025_rank'])} quietest day of 2025 on the lower 48's grid; "
                            f"New Year's Day 2026 ranks {ordinal(f['nyd2026_rank'])} of 2026's {f['days_2026']} days so far. Neither is the quietest: that was Easter Sunday ({f['quietest_2025'][:10]}).")

    # ---------------- Q10 regions on Christmas
    q = "Which part of the country slows down most on Christmas?"
    rows = []; spec = []
    for rg in REGIONS:
        rows += dayrows(daily[rg], T_DAILY, f"eia930:{rg}", "demand_mwh", f"{rg}_xmas", ["2025-12-25"])
        rows += dayrows(daily[rg], T_DAILY, f"eia930:{rg}", "demand_mwh", f"{rg}_thu", THU_DEC25)
        spec += [["val", f"{rg}_xmas", f"{rg}_xmas"], ["mean", f"{rg}_thu", f"{rg}_thu"], ["pct", f"{rg}_pct", f"{rg}_xmas", f"{rg}_thu"]]
    f = answer("q10", q, "", spec, rows, [T_DAILY],
               "EIA's regions, not states. The South's drop is partly weather: a mild Christmas against colder Thursdays. EIA's regions New York and New England are the grids of two operators whose own data the ERW holds under a license it does not have; these are EIA's figures (an open ruling, landing request row LA3).")
    order = sorted(REGIONS, key=lambda r: f[f"{r}_pct"])
    A["q10"]["sentence"] = (f"The Southeast: on Christmas Day 2025 demand fell {-f[order[0]+'_pct']:.0f}% in {REGIONS[order[0]]} and {-f[order[1]+'_pct']:.0f}% in {REGIONS[order[1]]} "
                            f"against December's ordinary Thursdays, but only {-f[order[-1]+'_pct']:.0f}% in {REGIONS[order[-1]]} and {-f[order[-2]+'_pct']:.0f}% in {REGIONS[order[-2]]}.")

    # ---------------- Q11 / Q29 gasoline
    fp = read("eia_retail_fuel_prices", usecols=["entity", "variable", "ts_utc", "value"])
    fp["d"] = pd.to_datetime(fp.ts_utc.str[:10])
    reg = fp[fp.entity == "eia:EMM_EPMR_PTE_NUS_DPG"].set_index("d").value
    newest = reg.index.max()
    q = "What does a gallon of gas cost for the drive home this Christmas, against last Christmas?"
    xmas_wk = pd.Timestamp("2025-12-22")
    same_wk = newest - pd.Timedelta(days=364)
    rows = dayrows(reg, "eia_retail_fuel_prices", "eia:EMM_EPMR_PTE_NUS_DPG", "retail_price", "now", [newest]) \
        + dayrows(reg, "eia_retail_fuel_prices", "eia:EMM_EPMR_PTE_NUS_DPG", "retail_price", "xmas25", [xmas_wk]) \
        + dayrows(reg, "eia_retail_fuel_prices", "eia:EMM_EPMR_PTE_NUS_DPG", "retail_price", "yearago", [same_wk])
    spec = [["val", "now_usd_gal", "now"], ["val", "xmas2025_usd_gal", "xmas25"], ["val", "yearago_usd_gal", "yearago"],
            ["diff", "now_minus_xmas2025", "now_usd_gal", "xmas2025_usd_gal"], ["diff", "now_minus_yearago", "now_usd_gal", "yearago_usd_gal"]]
    f = answer("q11", q, "", spec, rows, ["eia_retail_fuel_prices"],
               "EIA's US average for regular gasoline, weekly. The newest week held is the week of 7 December 2026; Christmas week 2026 is not published yet.")
    A["q11"]["sentence"] = (f"Regular gasoline cost ${f['now_usd_gal']:.3f} a gallon in the week of {dayname(newest)}, "
                            f"{100*f['now_minus_xmas2025']:.0f} cents more than in Christmas week 2025 (${f['xmas2025_usd_gal']:.3f}).")

    q = "Is gasoline cheaper over the whole year than last year?"
    rows = []; spec = []
    for y in range(1991, 2027):
        s = reg[(reg.index.year == y) & (reg.index <= pd.Timestamp(f"{y}-12-08"))]
        rows += [{"table": "eia_retail_fuel_prices", "entity": "eia:EMM_EPMR_PTE_NUS_DPG", "variable": "retail_price",
                  "ts_utc": d.strftime("%Y-%m-%dT00:00:00Z"), "value": float(v), "role": f"y{y}", "label": d.strftime("%Y-%m-%d")}
                 for d, v in s.items()]
        spec.append(["mean", f"mean_{y}", f"y{y}"])
    spec += [["diff", "2026_minus_2025", "mean_2026", "mean_2025"], ["pct", "2026_vs_2025_pct", "mean_2026", "mean_2025"]]
    f = answer("q29", q, "", spec, rows, ["eia_retail_fuel_prices"],
               "Each year is counted from its first week to the week of 8 December, so that 2026 (whose newest week is 7 December) is set against the same weeks. Dollars of each year, not adjusted for inflation.")
    means = {y: f[f"mean_{y}"] for y in range(1991, 2027)}
    rk = sorted(means, key=lambda y: -means[y])
    A["q29"]["figures"]["rank_2026_dearest"] = rk.index(2026) + 1
    A["q29"]["figures"]["dearest_year"] = rk[0]
    A["q29"]["sentence"] = (f"No, dearer: regular gasoline averaged ${f['mean_2026']:.2f} a gallon in 2026, {100*f['2026_minus_2025']:.0f} cents more than in 2025 (${f['mean_2025']:.2f}), "
                            f"the dearest year of the {len(means)} held but {rk[0]} (dollars of each year).")

    # ---------------- Q12 refused
    refuse("q12", "Is it cheaper to heat a home this winter than last?",
           "Refused: the table of heating oil and propane prices (eia_heating_fuel_prices_weekly) was last read on 22 October 2026, and its newest week is 19 October, before the winter; the monthly gas price table by state (eia_gas_prices_state_monthly) was last read on 21 October 2026. This winter is not in the warehouse.",
           ["eia_heating_fuel_prices_weekly", "eia_gas_prices_state_monthly"])

    # ---------------- Q13 / Q14 household price by state, weighted by residential sales
    rp = read("eia_retail_electricity_prices", usecols=["entity", "variable", "ts_utc", "value"])
    rp = rp[rp.entity.str.endswith(":RES")].copy()
    rp["st"] = rp.entity.str.split(":").str[2]; rp["d"] = pd.to_datetime(rp.ts_utc.str[:10])
    sl = read("eia_retail_sales_monthly", usecols=["entity", "variable", "ts_utc", "value"])
    sl = sl[(sl.variable == "retail_sales") & sl.entity.str.endswith(":RES")].copy()
    sl["st"] = sl.entity.str.split(":").str[2]; sl["d"] = pd.to_datetime(sl.ts_utc.str[:10])
    STATES = sorted([s for s in rp.st.unique() if len(s) == 2 and s != "US"])
    months25 = pd.date_range("2025-01-01", "2025-09-01", freq="MS"); months26 = pd.date_range("2026-01-01", "2026-09-01", freq="MS")
    P = rp.pivot(index="d", columns="st", values="value"); S = sl.pivot(index="d", columns="st", values="value")
    D["P"], D["S"] = P, S
    rows = []; spec = []; ok_states = []
    for st in STATES + ["US"]:
        have = all(m in P.index and not pd.isna(P.loc[m, st]) and m in S.index and st in S.columns and not pd.isna(S.loc[m, st]) for m in list(months25) + list(months26))
        if not have:
            continue
        ok_states.append(st)
        for yy, months in (("25", months25), ("26", months26)):
            for m in months:
                rows.append({"table": "eia_retail_electricity_prices", "entity": f"eia:retail_price:{st}:RES", "variable": "retail_price x sales",
                             "ts_utc": m.strftime("%Y-%m-%dT00:00:00Z"), "value": float(P.loc[m, st]) * float(S.loc[m, st]),
                             "role": f"{st}_pq{yy}", "label": st})
                rows.append({"table": "eia_retail_sales_monthly", "entity": f"eia:retail_sales:{st}:RES", "variable": "retail_sales",
                             "ts_utc": m.strftime("%Y-%m-%dT00:00:00Z"), "value": float(S.loc[m, st]),
                             "role": f"{st}_q{yy}", "label": st})
        spec += [["sum", f"{st}_pq25", f"{st}_pq25"], ["sum", f"{st}_q25", f"{st}_q25"], ["sum", f"{st}_pq26", f"{st}_pq26"], ["sum", f"{st}_q26", f"{st}_q26"],
                 ["ratio", f"{st}_p25", f"{st}_pq25", f"{st}_q25"], ["ratio", f"{st}_p26", f"{st}_pq26", f"{st}_q26"], ["pct", f"{st}_pct", f"{st}_p26", f"{st}_p25"]]
    q13 = "In which state did household electricity get dearest fastest, and did it fall anywhere?"
    f = answer("q13", q13, "", spec, rows, ["eia_retail_electricity_prices", "eia_retail_sales_monthly"],
               "January to September of each year, the newest month EIA has published being September 2026. Each state's price is weighted by its households' own monthly use (the residential sales). Dollars of each year, not adjusted for inflation. A state whose nine months are not all held is left out.",
               note="states held whole: " + str(len([s for s in ok_states if s != 'US'])))
    pct = {st: f[f"{st}_pct"] for st in ok_states if st != "US"}
    order = sorted(pct, key=pct.get)
    fell = [s for s in order if pct[s] < 0]
    A["q13"]["figures"]["n_states_fell"] = len(fell)
    A["q13"]["figures"]["fastest"] = order[-1]
    A["q13"]["sentence"] = (f"Fastest in {order[-1]} (+{pct[order[-1]]:.1f}%), then {order[-2]} (+{pct[order[-2]]:.1f}%) and {order[-3]} (+{pct[order[-3]]:.1f}%), January to September 2026 against the same months of 2025; "
                            f"it fell in {len(fell)} of {len(pct)}: " + ", ".join(f"{s} ({pct[s]:.1f}%)" for s in fell) + ".")
    A["q14"] = None
    rows14 = [r for r in rows if r["label"] == "US"]
    spec14 = [s for s in spec if s[1].startswith("US_")] + [["scale", "US_c25", "US_p25", 0.1], ["scale", "US_c26", "US_p26", 0.1], ["diff", "US_cents_more", "US_c26", "US_c25"]]
    f = answer("q14", "How much more does a household pay for a kilowatt-hour than a year ago, nationally?", "", spec14, rows14,
               ["eia_retail_electricity_prices", "eia_retail_sales_monthly"],
               "January to September; dollars of each year, not adjusted for inflation; weighted by monthly residential sales.")
    A["q14"]["sentence"] = (f"{f['US_c26']:.2f} cents a kilowatt-hour on average from January to September 2026, against {f['US_c25']:.2f} cents in the same months of 2025: "
                            f"{f['US_cents_more']:.2f} cents more, {f['US_pct']:+.1f}%.")

    # ---------------- generation mix by state (Q15, Q16, Q19, Q25, Q30, Q40, map M2)
    m = read("state_generation_mix_monthly", usecols=["entity", "variable", "ts_utc", "value"])
    m["st"] = m.entity.str[4:]; m["d"] = pd.to_datetime(m.ts_utc.str[:10])
    m["v"] = m.variable.str.replace("net_generation_", "").str.replace("_mwh", "")
    m = m[m.v != "not_itemized"]
    FUELS = sorted(m.v.unique())
    def ytd(y, last=9):
        s = m[(m.d >= f"{y}-01-01") & (m.d <= f"{y}-{last:02d}-01")]
        return s
    a26, a25 = ytd(2026), ytd(2025)
    D["mix"] = m
    def mixrows(st_list, fuels_wanted, years=(2025, 2026), last=9, roles=None):
        out = []
        for y in years:
            s = ytd(y, last)
            s = s[s.st.isin(st_list)]
            for r in s.itertuples():
                role = f"{r.st}_{y}_{r.v}" if r.v in fuels_wanted else f"{r.st}_{y}_rest"
                out.append({"table": "state_generation_mix_monthly", "entity": r.entity, "variable": r.variable, "ts_utc": r.ts_utc,
                            "value": float(r.value), "role": role, "label": r.st})
                out.append({"table": "state_generation_mix_monthly", "entity": r.entity, "variable": r.variable, "ts_utc": r.ts_utc,
                            "value": float(r.value), "role": f"{r.st}_{y}_total", "label": r.st})
        return out
    MIXSTATES = sorted([s for s in m.st.unique() if len(s) == 2])
    # Q15 solar share by state
    rows = mixrows(MIXSTATES, ["solar"])
    have_roles = {r["role"] for r in rows}
    SOLSTATES = [st for st in MIXSTATES if f"{st}_2025_solar" in have_roles and f"{st}_2026_solar" in have_roles]
    NOSOL = [st for st in MIXSTATES if st not in SOLSTATES]
    spec = []
    for st in SOLSTATES:
        spec += [["sum", f"{st}_s25", f"{st}_2025_solar"], ["sum", f"{st}_t25", f"{st}_2025_total"], ["sum", f"{st}_s26", f"{st}_2026_solar"], ["sum", f"{st}_t26", f"{st}_2026_total"],
                 ["share", f"{st}_sh25", f"{st}_s25", f"{st}_t25"], ["share", f"{st}_sh26", f"{st}_s26", f"{st}_t26"], ["diff", f"{st}_pts", f"{st}_sh26", f"{st}_sh25"]]
    f = answer("q15", "Which state gets the largest share of its electricity from the sun, and which grew that share most this year?", "", spec, rows,
               ["state_generation_mix_monthly"],
               "Power made in the state, January to September (EIA's newest month is September 2026); solar here is what EIA counts by state, mostly large plants. The District of Columbia makes very little power of its own, so a few rooftops move its share a lot.")
    A["q15"]["note"] = "left out, no solar row in the table for one of the two years: " + ", ".join(NOSOL)
    sh = {s: f[f"{s}_sh26"] for s in SOLSTATES}; pts = {s: f[f"{s}_pts"] for s in SOLSTATES}
    o = sorted(sh, key=lambda s: -sh[s]); o2 = sorted(pts, key=lambda s: -pts[s])
    o_nodc = [s for s in o if s != "DC"]; o2_nodc = [s for s in o2 if s != "DC"]
    A["q15"]["sentence"] = (f"{o_nodc[0]} ({sh[o_nodc[0]]:.1f}%), just ahead of {o_nodc[1]} ({sh[o_nodc[1]]:.1f}%), January to September 2026 (the District of Columbia, which makes little power, {sh['DC']:.1f}%). "
                            f"The largest gain among the states was {o2_nodc[0]}, from {f[o2_nodc[0]+'_sh25']:.1f}% to {sh[o2_nodc[0]]:.1f}%.")

    # Q16 solar vs coal, US and states; Texas history
    rows = []
    for y in range(2015, 2027):
        s = m[(m.d >= f"{y}-01-01") & (m.d <= f"{y}-09-01") & (m.st.isin(["US", "TX"])) & (m.v.isin(["solar", "coal"]))]
        rows += [{"table": "state_generation_mix_monthly", "entity": r.entity, "variable": r.variable, "ts_utc": r.ts_utc, "value": float(r.value),
                  "role": f"{r.st}_{y}_{r.v}", "label": r.st} for r in s.itertuples()]
    spec = []
    for st in ["US", "TX"]:
        for y in range(2015, 2027):
            spec += [["sum", f"{st}_{y}_solar", f"{st}_{y}_solar"], ["sum", f"{st}_{y}_coal", f"{st}_{y}_coal"]]
        spec += [["ratio", f"{st}_2026_solar_over_coal", f"{st}_2026_solar", f"{st}_2026_coal"]]
    f = answer("q16", "Did the US make more electricity from the sun than from coal this year?", "", spec, rows, ["state_generation_mix_monthly"],
               "January to September of each year. EIA's state figures are mostly large plants; rooftop solar is not all in them. The last three months of the year are not in the table yet; in Texas the sun makes less and coal more in winter.")
    tx_first = [y for y in range(2015, 2027) if f[f"TX_{y}_solar"] > f[f"TX_{y}_coal"]]
    A["q16"]["figures"]["tx_years_solar_beat_coal"] = tx_first
    A["q16"]["sentence"] = (f"Not nationally: {f['US_2026_solar']/1e6:.0f} million MWh from the sun against {f['US_2026_coal']/1e6:.0f} million from coal, January to September 2026. "
                            f"But in Texas the sun beat coal for the first time: {f['TX_2026_solar']/1e6:.1f} million MWh against {f['TX_2026_coal']/1e6:.1f} million (in 2015: {f['TX_2015_solar']/1e6:.1f} against {f['TX_2015_coal']/1e6:.1f}).")

    # Q19, Q25, Q30, Q40: national mix by fuel
    rows = []
    for y in (2024, 2025, 2026):
        s = m[(m.d >= f"{y}-01-01") & (m.d <= f"{y}-09-01") & (m.st == "US")]
        rows += [{"table": "state_generation_mix_monthly", "entity": r.entity, "variable": r.variable, "ts_utc": r.ts_utc, "value": float(r.value),
                  "role": f"{y}_{r.v}", "label": r.v} for r in s.itertuples()]
        rows += [{"table": "state_generation_mix_monthly", "entity": r.entity, "variable": r.variable, "ts_utc": r.ts_utc, "value": float(r.value),
                  "role": f"{y}_total", "label": r.v} for r in s.itertuples()]
    base = []
    for y in (2024, 2025, 2026):
        base += [["sum", f"{y}_{v}", f"{y}_{v}"] for v in FUELS] + [["sum", f"{y}_total", f"{y}_total"]]
    chg = [["diff", f"{v}_added", f"2026_{v}", f"2025_{v}"] for v in FUELS] + [["pct", f"{v}_pct", f"2026_{v}", f"2025_{v}"] for v in FUELS]
    shares = [["share", f"{y}_{v}_share", f"{y}_{v}", f"{y}_total"] for y in (2025, 2026) for v in FUELS]
    spec = base + chg + shares + [["pct", "total_pct", "2026_total", "2025_total"], ["pct", "coal_2025_vs_2024_pct", "2025_coal", "2024_coal"]]
    tabs = ["state_generation_mix_monthly"]
    car = "January to September of each year (EIA's newest month is September 2026). EIA's national figures by fuel, mostly large plants."
    f = answer("q19", "Did natural gas lose ground to sun and wind this year, or grow too?", "", spec, rows, tabs, car)
    A["q19"]["sentence"] = (f"It grew too: gas made {f['natural_gas_pct']:.1f}% more power, January to September 2026 against 2025, and held its share ({f['2025_natural_gas_share']:.1f}% then {f['2026_natural_gas_share']:.1f}%); "
                            f"wind and sun rose from {f['2025_wind_share']+f['2025_solar_share']:.1f}% to {f['2026_wind_share']+f['2026_solar_share']:.1f}%, and coal fell from {f['2025_coal_share']:.1f}% to {f['2026_coal_share']:.1f}%.")
    f = answer("q25", "Did coal make a comeback this year?", "", spec, rows, tabs, car)
    A["q25"]["sentence"] = (f"No: coal made {-f['coal_pct']:.1f}% less power in January to September 2026 than in the same months of 2025, after rising {f['coal_2025_vs_2024_pct']:.1f}% in 2025.")
    f = answer("q30", "Did nuclear power make more or less electricity this year?", "", spec, rows, tabs, car)
    A["q30"]["sentence"] = (f"A little more: {f['nuclear_pct']:.1f}% more, {f['2026_nuclear']/1e6:.0f} million MWh in January to September 2026; its share fell to {f['2026_nuclear_share']:.1f}% because total output grew {f['total_pct']:.1f}%.")
    f = answer("q40", "Which source of power grew most this year, measured by electricity made?", "", spec, rows, tabs, car)
    added = {v: f[f"{v}_added"] for v in FUELS}
    o = sorted(added, key=lambda v: -added[v])
    A["q40"]["figures"]["order"] = o
    nice = {"solar": "the sun", "natural_gas": "natural gas", "wind": "wind", "hydro": "water", "nuclear": "nuclear", "coal": "coal", "oil_and_other": "oil and other", "other_renewables": "other renewables"}
    A["q40"]["sentence"] = (f"The sun: {added['solar']/1e6:+.1f} million MWh ({f['solar_pct']:+.1f}%), January to September 2026 against 2025; then {nice[o[1]]} ({added[o[1]]/1e6:+.1f} million) "
                            f"and {nice[o[2]]} ({added[o[2]]/1e6:+.1f} million). Coal fell most ({added['coal']/1e6:+.1f} million).")

    # ---------------- Q17 / Q18 batteries
    sb = read("storage_buildout_monthly", usecols=["entity", "variable", "ts_utc", "value"])
    sb["d"] = pd.to_datetime(sb.ts_utc.str[:10])
    us_b = sb[(sb.entity == "us:total") & (sb.variable == "battery_operating_mw")].set_index("d").value
    newest_b = us_b.index.max()
    pts_b = [newest_b, newest_b - pd.DateOffset(years=1), newest_b - pd.DateOffset(years=2)]
    rows = []
    for k, d0 in enumerate(pts_b):
        rows += dayrows(us_b, "storage_buildout_monthly", "us:total", "battery_operating_mw", f"t{k}", [d0])
    spec = [["val", "fleet_now_mw", "t0"], ["val", "fleet_1y_mw", "t1"], ["val", "fleet_2y_mw", "t2"],
            ["diff", "added_last12_mw", "fleet_now_mw", "fleet_1y_mw"], ["diff", "added_prior12_mw", "fleet_1y_mw", "fleet_2y_mw"],
            ["pct", "fleet_growth_pct", "fleet_now_mw", "fleet_1y_mw"]]
    f = answer("q17", "How many big batteries were added to the grid this year, against last year?", "", spec, rows, ["storage_buildout_monthly"],
               f"The fleet at the end of {newest_b:%B %Y}, EIA's newest monthly inventory (EIA-860M), against a year and two years before. Megawatts of power a battery can give at once, not hours of storage.")
    A["q17"]["sentence"] = (f"{f['added_last12_mw']:,.0f} MW in the twelve months to {newest_b:%B %Y}, against {f['added_prior12_mw']:,.0f} MW in the twelve months before: "
                            f"the US fleet grew {f['fleet_growth_pct']:.0f}%, to {f['fleet_now_mw']:,.0f} MW.")
    g8 = read("eia860m_operating_generators", usecols=["entity_id", "state", "technology_group", "nameplate_mw", "operating_year", "operating_month", "vintage"])
    D["g8"] = g8
    inv = g8.vintage.iloc[0]
    lastm = int(inv[5:7])
    bt = g8[g8.technology_group == "storage"]
    rows = []
    for r in bt.itertuples():
        if r.state in ("TX", "CA", "AZ") or (r.operating_year in (2025, 2026) and r.operating_month <= lastm):
            ym = int(r.operating_year) * 100 + int(r.operating_month)
            roles = []
            if r.operating_year == 2026 and r.operating_month <= lastm: roles.append(f"add26_{r.state}")
            if r.operating_year == 2025 and r.operating_month <= lastm: roles.append(f"add25_{r.state}")
            if r.state in ("TX", "CA"):
                roles.append(f"fleet_{r.state}")
                if ym <= 202512: roles.append(f"fleet25_{r.state}")
            for ro in roles:
                rows.append({"table": "eia860m_operating_generators", "entity": r.entity_id, "variable": "nameplate_mw",
                             "ts_utc": f"{int(r.operating_year)}-{int(r.operating_month):02d}-01T00:00:00Z", "value": float(r.nameplate_mw), "role": ro, "label": r.state})
    states_add = sorted({r["label"] for r in rows if r["role"].startswith("add26_")})
    spec = [["sum", f"add26_{s}", f"add26_{s}"] for s in states_add]
    spec += [["sum", "fleet_TX", "fleet_TX"], ["sum", "fleet_CA", "fleet_CA"], ["sum", "fleet25_TX", "fleet25_TX"], ["sum", "fleet25_CA", "fleet25_CA"],
             ["ratio", "tx_over_ca_added", "add26_TX", "add26_CA"]]
    f = answer("q18", "Which state added the most grid batteries this year?", "", spec, rows, ["eia860m_operating_generators"],
               f"Batteries switched on from January to {pd.Timestamp(inv+'-01'):%B} {inv[:4]}, by the month EIA gives for each, from EIA's inventory of {pd.Timestamp(inv+'-01'):%B %Y}; nameplate megawatts. By state, not by grid: California's grid operator holds less than the state does.")
    adds = {s: f[f"add26_{s}"] for s in states_add}
    o = sorted(adds, key=lambda s: -adds[s])
    A["q18"]["figures"]["order"] = o[:6]
    A["q18"]["sentence"] = (f"Texas: {adds['TX']:,.0f} MW switched on from January to {pd.Timestamp(inv+'-01'):%B} 2026, {f['tx_over_ca_added']:.1f} times California's {adds['CA']:,.0f} MW; "
                            f"Texas now holds {f['fleet_TX']:,.0f} MW against California's {f['fleet_CA']:,.0f} MW (at the end of 2025: {f['fleet25_TX']:,.0f} against {f['fleet25_CA']:,.0f}).")

    # ---------------- Q20 / Q21 demand growth Jan-Nov
    rows = []; spec = []
    for rg in ["US48"] + list(REGIONS):
        s = daily[rg]
        days26 = [d for d in pd.date_range("2026-01-01", "2026-11-30") if not pd.isna(s.get(d))]
        both = [d for d in days26 if not pd.isna(s.get(d - pd.DateOffset(years=1)))]
        for d in both:
            rows.append({"table": T_DAILY, "entity": f"eia930:{rg}", "variable": "demand_mwh", "ts_utc": d.strftime("%Y-%m-%dT00:00:00Z"), "value": float(s[d]), "role": f"{rg}_26", "label": rg})
            d5 = d - pd.DateOffset(years=1)
            rows.append({"table": T_DAILY, "entity": f"eia930:{rg}", "variable": "demand_mwh", "ts_utc": d5.strftime("%Y-%m-%dT00:00:00Z"), "value": float(s[d5]), "role": f"{rg}_25", "label": rg})
        spec += [["sum", f"{rg}_26", f"{rg}_26"], ["sum", f"{rg}_25", f"{rg}_25"], ["pct", f"{rg}_pct", f"{rg}_26", f"{rg}_25"], ["count", f"{rg}_days", f"{rg}_26"]]
    car = "1 January to 30 November of each year, on the days held for both years (a day missing in either is left out of both: EIA's US48 day is missing for 30 October, 5 and 6 November 2026, so those dates are left out of 2025 too). Weather is not removed: a hot summer raises a year's use."
    f = answer("q20", "Did the country use more electricity this year than last, and where did use grow most?", "", spec, rows, [T_DAILY], car)
    usy = {}
    for y in range(2019, 2027):
        usy[y] = float(us[f"{y}-01-01":f"{y}-11-30"].sum())
    A["q20"]["figures"]["us48_jan_nov_by_year"] = usy
    gr = {rg: f[f"{rg}_pct"] for rg in REGIONS}
    o = sorted(gr, key=lambda r: -gr[r])
    A["q20"]["sentence"] = (f"More: the lower 48 used {f['US48_pct']:.1f}% more power from January to November 2026 than in the same months of 2025, the most in the eight years held; "
                            f"use grew most in {REGIONS[o[0]]} ({gr[o[0]]:+.1f}%) and {REGIONS[o[1]]} ({gr[o[1]]:+.1f}%).")
    f = answer("q21", "Which part of the grid grew its demand most this year?", "", spec, rows, [T_DAILY], car)
    A["q21"]["sentence"] = (f"{REGIONS[o[0]]} ({gr[o[0]]:+.1f}%), then {REGIONS[o[1]]} ({gr[o[1]]:+.1f}%), January to November 2026 against 2025; the Mid-Atlantic, home of Virginia's data centers, grew {gr['MIDA']:+.1f}%, "
                            f"and {REGIONS[o[-1]]} fell ({gr[o[-1]]:+.1f}%).")

    # ---------------- Q22 curtailment
    c = read("iso_curtailment_monthly", usecols=["entity", "variable", "ts_utc", "value"])
    c["d"] = pd.to_datetime(c.ts_utc.str[:10])
    rows = []
    for r in c.itertuples():
        if r.entity == "caiso:ISO" and r.variable in ("curtailed_solar_mwh", "curtailed_wind_mwh") and r.d.month <= 11 and r.d.year in (2024, 2025, 2026):
            rows.append({"table": "iso_curtailment_monthly", "entity": r.entity, "variable": r.variable, "ts_utc": r.ts_utc, "value": float(r.value), "role": f"ca{r.d.year}", "label": "CAISO"})
        if r.entity == "caiso:ISO" and r.variable in ("share_curtailed_mwh", "share_output_mwh") and r.d.month <= 10 and r.d.year in (2025, 2026):
            rows.append({"table": "iso_curtailment_monthly", "entity": r.entity, "variable": r.variable, "ts_utc": r.ts_utc, "value": float(r.value), "role": f"{r.variable}_{r.d.year}", "label": "CAISO"})
        if r.entity == "spp:SPP" and r.variable in ("curtailed_solar_mwh", "curtailed_wind_mwh") and r.d.month <= 11 and r.d.year in (2025, 2026):
            rows.append({"table": "iso_curtailment_monthly", "entity": r.entity, "variable": r.variable, "ts_utc": r.ts_utc, "value": float(r.value), "role": f"spp{r.d.year}", "label": "SPP"})
    spec = [["sum", "ca2024", "ca2024"], ["sum", "ca2025", "ca2025"], ["sum", "ca2026", "ca2026"], ["pct", "ca_pct", "ca2026", "ca2025"],
            ["sum", "cur25", "share_curtailed_mwh_2025"], ["sum", "out25", "share_output_mwh_2025"], ["sum", "cur26", "share_curtailed_mwh_2026"], ["sum", "out26", "share_output_mwh_2026"],
            ["share", "ca_share25", "cur25", "out25"], ["share", "ca_share26", "cur26", "out26"],
            ["sum", "spp2025", "spp2025"], ["sum", "spp2026", "spp2026"], ["pct", "spp_pct", "spp2026", "spp2025"]]
    f = answer("q22", "Did the grid throw away more wind and solar power this year than last?", "", spec, rows, ["iso_curtailment_monthly"],
               "Only two grids publish it and are held: California's operator (CAISO) and the Southwest Power Pool. The rest of the country is not counted. Totals are January to November; the share turned away is January to October (CAISO's newest month with its output).")
    A["q22"]["sentence"] = (f"In California, yes: its grid operator turned away {f['ca2026']/1e6:.1f} million MWh of wind and solar from January to November 2026, {f['ca_pct']:+.0f}% on 2025, "
                            f"{f['ca_share26']:.1f}% of what it could have made (2025: {f['ca_share25']:.1f}%). In the Southwest Power Pool {f['spp_pct']:+.0f}%. No other grid is counted.")

    # ---------------- Q23 CO2 rate
    cm = read("carbon_intensity_monthly", usecols=["entity", "variable", "ts_utc", "value"])
    cm["d"] = pd.to_datetime(cm.ts_utc.str[:10])
    rows = []; spec = []
    for r in cm.itertuples():
        if r.entity == "eia930:US48" and r.variable == "intensity_generation" and r.d.month <= 10 and r.d.year >= 2019:
            rows.append({"table": "carbon_intensity_monthly", "entity": r.entity, "variable": r.variable, "ts_utc": r.ts_utc, "value": float(r.value), "role": f"y{r.d.year}", "label": r.d.strftime("%Y-%m")})
    for y in range(2019, 2027):
        spec += [["mean", f"mean_{y}", f"y{y}"], ["count", f"n_{y}", f"y{y}"]]
    spec += [["pct", "2026_vs_2025_pct", "mean_2026", "mean_2025"]]
    f = answer("q23", "Did US electricity get cleaner this year: less CO2 for each unit of power?", "", spec, rows, ["carbon_intensity_monthly"],
               "The plain mean of the monthly rates, January to October of each year (October is the newest whole month), EIA-930's estimate for the lower 48; not weighted by each month's output.")
    lows = min(range(2019, 2026), key=lambda y: f[f"mean_{y}"])
    A["q23"]["sentence"] = (f"Yes: each megawatt-hour made in the lower 48 carried {f['mean_2026']:.0f} kg of CO2 on average from January to October 2026, {-f['2026_vs_2025_pct']:.1f}% less than in 2025 ({f['mean_2025']:.0f} kg), "
                            f"the lowest of the eight years held (the lowest before was {lows}, {f[f'mean_{lows}']:.0f} kg).")
    refuse("q24", "Which state's electricity got cleaner fastest this year, and did any get dirtier?",
           "Refused: the warehouse's CO2 by state (eia_power_co2_state_annual) ends with 2024; no table holds a state's CO2 for 2026.",
           ["eia_power_co2_state_annual"])

    # ---------------- Q26, Q27, Q34, Q35 ERCOT prices
    rows = []; spec = []
    for y in (2024, 2025, 2026):
        s = hb[(hb.index.year == y) & (hb.index.month <= 11)].rt_mean.dropna()
        rows += [{"table": "ercot_hub_prices_daily", "entity": "ercot:HB_HUBAVG", "variable": "rt_mean", "ts_utc": d.strftime("%Y-%m-%dT00:00:00Z"), "value": float(v), "role": f"y{y}", "label": d.strftime("%Y-%m-%d")} for d, v in s.items()]
        spec += [["mean", f"mean_{y}", f"y{y}"], ["count", f"days_{y}", f"y{y}"]]
    spec += [["pct", "2026_vs_2025_pct", "mean_2026", "mean_2025"]]
    f = answer("q26", "Was wholesale power in Texas cheaper or dearer this year than last?", "", spec, rows, ["ercot_hub_prices_daily"],
               "ERCOT's hub average, real time, the mean of daily means, January to November. Wholesale, not a household's bill.")
    A["q26"]["sentence"] = (f"About the same: USD {f['mean_2026']:.2f} a megawatt-hour on average from January to November 2026 against USD {f['mean_2025']:.2f} in 2025 ({f['2026_vs_2025_pct']:+.1f}%), "
                            f"{f['mean_2026']/10:.1f} and {f['mean_2025']/10:.1f} cents a kilowatt-hour.")
    rows = []; spec = []
    for hub in ("HB_WEST", "HB_HOUSTON"):
        s = p[(p.entity == "ercot:" + hub) & (p.variable == "rt_hours_below_zero")].set_index("day").value
        for y in range(2019, 2027):
            x = s[(s.index.year == y) & (s.index.month <= 11)].dropna()
            rows += [{"table": "ercot_hub_prices_daily", "entity": "ercot:" + hub, "variable": "rt_hours_below_zero", "ts_utc": d.strftime("%Y-%m-%dT00:00:00Z"), "value": float(v), "role": f"{hub}_{y}", "label": d.strftime("%Y-%m-%d")} for d, v in x.items()]
            spec.append(["sum", f"{hub}_{y}", f"{hub}_{y}"])
    f = answer("q27", "Were there more hours this year when power in Texas was free or cost less than nothing?", "", spec, rows, ["ercot_hub_prices_daily"],
               "Real-time hours priced below zero, counted by 15-minute interval (four intervals make an hour), 1 January to 30 November. West Texas is where the wind and sun are; Houston is where the people are.")
    A["q27"]["sentence"] = (f"In West Texas, many more: {f['HB_WEST_2026']:,.0f} hours below zero from January to November 2026 against {f['HB_WEST_2025']:,.0f} in 2025 ({f['HB_WEST_2026']/24:.0f} days' worth); "
                            f"in Houston fewer, {f['HB_HOUSTON_2026']:.0f} against {f['HB_HOUSTON_2025']:.0f}.")
    rows = []
    for y in (2024, 2025, 2026):
        s = hb[hb.index.year == y]
        rows += [{"table": "ercot_hub_prices_daily", "entity": "ercot:HB_HUBAVG", "variable": "rt_mean", "ts_utc": d.strftime("%Y-%m-%dT00:00:00Z"), "value": float(v), "role": f"mean{y}", "label": d.strftime("%Y-%m-%d")} for d, v in s.rt_mean.dropna().items()]
        rows += [{"table": "ercot_hub_prices_daily", "entity": "ercot:HB_HUBAVG", "variable": "rt_max", "ts_utc": d.strftime("%Y-%m-%dT00:00:00Z"), "value": float(v), "role": f"max{y}", "label": d.strftime("%Y-%m-%d")} for d, v in s.rt_max.dropna().items()]
    spec = []
    for y in (2024, 2025, 2026):
        spec += [["max", f"dearest_day_{y}", f"mean{y}"], ["argmax", f"dearest_day_{y}_date", f"mean{y}"], ["max", f"dearest_interval_{y}", f"max{y}"], ["argmax", f"dearest_interval_{y}_date", f"max{y}"],
                 ["min", f"cheapest_day_{y}", f"mean{y}"], ["argmin", f"cheapest_day_{y}_date", f"mean{y}"], ["mean", f"mean_day_{y}", f"mean{y}"]]
    f = answer("q34", "What was the dearest hour of the year for power in Texas, and when was it?", "", spec, rows, ["ercot_hub_prices_daily"],
               "ERCOT's hub average, real time. The dearest interval is a 15-minute price; the dearest day is the day's mean. 2026 is held to 13 December.")
    A["q34"]["sentence"] = (f"In the cold, not the heat: the dearest day of 2026 in Texas was {pd.Timestamp(f['dearest_day_2026_date']):%d %B} (USD {f['dearest_day_2026']:.0f} a megawatt-hour on average, "
                            f"{f['dearest_day_2026']/f['mean_day_2026']:.0f} times the year's ordinary day), and the dearest quarter hour {pd.Timestamp(f['dearest_interval_2026_date']):%d %B} (USD {f['dearest_interval_2026']:,.0f}).")
    f = answer("q35", "What was the cheapest day of the year for power in Texas?", "", spec, rows, ["ercot_hub_prices_daily"],
               "ERCOT's hub average, real time, the day's mean; 2026 to 13 December.")
    A["q35"]["sentence"] = (f"{pd.Timestamp(f['cheapest_day_2026_date']):%d %B %Y}: USD {f['cheapest_day_2026']:.2f} a megawatt-hour on average, a third of a cent a kilowatt-hour, against USD {f['mean_day_2026']:.2f} on the year's average day.")

    # ---------------- Q28 built and retired
    rt = read("eia860m_retired_generators", usecols=["entity_id", "state", "technology_group", "nameplate_mw", "retirement_date", "vintage"])
    rows = []
    for r in g8.itertuples():
        if r.operating_year == 2026 and r.operating_month <= lastm:
            rows.append({"table": "eia860m_operating_generators", "entity": r.entity_id, "variable": "nameplate_mw", "ts_utc": f"2026-{int(r.operating_month):02d}-01T00:00:00Z", "value": float(r.nameplate_mw), "role": "on26", "label": str(r.technology_group)})
        if r.operating_year == 2025 and r.operating_month <= lastm:
            rows.append({"table": "eia860m_operating_generators", "entity": r.entity_id, "variable": "nameplate_mw", "ts_utc": f"2025-{int(r.operating_month):02d}-01T00:00:00Z", "value": float(r.nameplate_mw), "role": "on25", "label": str(r.technology_group)})
    for r in rt.itertuples():
        if str(r.retirement_date)[:4] == "2026" and int(str(r.retirement_date)[5:7]) <= lastm:
            rows.append({"table": "eia860m_retired_generators", "entity": r.entity_id, "variable": "nameplate_mw", "ts_utc": str(r.retirement_date)[:10] + "T00:00:00Z", "value": float(r.nameplate_mw), "role": "off26", "label": str(r.technology_group)})
            if r.technology_group == "coal":
                rows.append(dict(rows[-1], role="off26_coal"))
    spec = [["count", "units_on26", "on26"], ["sum", "mw_on26", "on26"], ["count", "units_on25", "on25"], ["sum", "mw_on25", "on25"],
            ["count", "units_off26", "off26"], ["sum", "mw_off26", "off26"], ["ratio", "mw_on_per_off", "mw_on26", "mw_off26"]]
    f = answer("q28", "How many power plants were switched on this year, and how many closed?", "", spec, rows, ["eia860m_operating_generators", "eia860m_retired_generators"],
               f"Generating units (a plant has one or more), January to {pd.Timestamp(inv+'-01'):%B} 2026, by the month EIA gives, from EIA's inventory of {pd.Timestamp(inv+'-01'):%B %Y}. The retired list holds the units EIA lists as retired in its newest inventory; a unit retired and later removed from EIA's list is not counted. No coal unit is in 2026's retirements.")
    A["q28"]["figures"]["coal_units_off26"] = sum(1 for r in rows if r["role"] == "off26_coal")
    A["q28"]["sentence"] = (f"{f['units_on26']:,.0f} generating units ({f['mw_on26']/1e3:,.1f} GW) were switched on from January to {pd.Timestamp(inv+'-01'):%B} 2026, and {f['units_off26']:,.0f} ({f['mw_off26']/1e3:,.1f} GW) closed: "
                            f"{f['mw_on_per_off']:.0f} megawatts built for each one closed, and no coal unit closed.")

    # ---------------- Q31 ERCOT record, Q38 US48 peak
    e = D["erco_h"].copy(); e["y"] = e.ts_utc.str[:4].astype(int)
    e["date"] = e.ts_utc.str[:10]
    idx = e.groupby(["y", "date"]).value.idxmax()
    em = e.loc[idx]
    rows = [{"table": "eia930_ba_demand_hourly", "entity": "eia930:ERCO", "variable": "demand_mw (the day's highest hour)", "ts_utc": r.ts_utc, "value": float(r.value), "role": f"y{r.y}", "label": r.ts_utc} for r in em.itertuples() if r.y >= 2019]
    spec = [["max", f"peak_{y}", f"y{y}"] for y in range(2019, 2027)] + [["argmax", "peak_2026_hour", "y2026"], ["argmax", "peak_2024_hour", "y2024"], ["pct", "2026_vs_2024_pct", "peak_2026", "peak_2024"]]
    f = answer("q31", "Did Texas set a new record for electricity use this year?", "", spec, rows, ["eia930_ba_demand_hourly"],
               "ERCOT's demand as EIA publishes it (adjusted), hourly; each day's highest hour is kept in the csv. Hours are UTC: 22:00 UTC is 5 pm in Texas in summer.")
    prev = max(f[f"peak_{y}"] for y in range(2019, 2026))
    A["q31"]["sentence"] = (f"Yes, by a wide margin: {f['peak_2026']:,.0f} MW in the hour from {f['peak_2026_hour'][11:13]}:00 UTC on {pd.Timestamp(f['peak_2026_hour'][:10]):%d %B} 2026, "
                            f"{(f['peak_2026']/prev-1)*100:.1f}% above the old record of {prev:,.0f} MW (2024).")
    g2 = D["us48_h"].copy(); g2["y"] = g2.t.dt.year; g2["date"] = g2.ts_utc.str[:10]
    nmode = g2.groupby("y").n.agg(lambda x: x.mode()[0])
    idx = g2.groupby(["y", "date"]).mw.idxmax()
    gm = g2.loc[idx]
    rows = [{"table": "eia930_ba_demand_hourly", "entity": f"sum of {r.n} balancing authorities", "variable": "demand_mw (the day's highest hour)", "ts_utc": r.ts_utc, "value": float(r.mw), "role": f"y{r.y}", "label": r.ts_utc} for r in gm.itertuples() if r.y >= 2019]
    spec = [["max", f"peak_{y}", f"y{y}"] for y in range(2019, 2027)] + [["argmax", f"peak_{y}_hour", f"y{y}"] for y in range(2019, 2027)]
    f = answer("q38", "What was the year's busiest hour on the whole US grid, and was it in summer or winter?", "", spec, rows, ["eia930_ba_demand_hourly"],
               "The sum of every balancing authority's hourly demand as EIA publishes it. 2020's highest hour (13 July) stands far above the years around it and is likely one authority's faulty hour; it was not checked here.")
    A["q38"]["sentence"] = (f"Summer: {f['peak_2026']/1e3:,.0f} GW in the hour from {f['peak_2026_hour'][11:13]}:00 UTC on {pd.Timestamp(f['peak_2026_hour'][:10]):%d %B} 2026 (5 pm on the East Coast), "
                            f"a little below 2025's {f['peak_2025']/1e3:,.0f} GW ({pd.Timestamp(f['peak_2025_hour'][:10]):%d %B}).")

    # ---------------- Q32 wind and sun records (Texas, California)
    rr = read("generation_mix_records", usecols=["entity", "variable", "ts_utc", "value", "x_period", "x_side"])
    rows = []
    for r in rr.itertuples():
        if r.entity in ("iso:ercot", "iso:caiso") and r.variable == "year_wind_solar_share_max_pct":
            rows.append({"table": "generation_mix_records", "entity": r.entity, "variable": r.variable, "ts_utc": r.ts_utc, "value": float(r.value), "role": f"{r.entity[4:]}_{r.x_period}", "label": f"{r.ts_utc} ({r.x_side})"})
    spec = []
    for gname in ("ercot", "caiso"):
        for y in range(2019, 2027):
            spec.append(["val", f"{gname}_{y}", f"{gname}_{y}"])
        spec.append(["argmax", f"{gname}_2026_hour", f"{gname}_2026"])
    f = answer("q32", "What was the largest share of the country's power that wind and sun supplied in a single hour this year?", "", spec, rows, ["generation_mix_records"],
               "For the whole country the warehouse holds no complete hourly mix (some regions' hours are missing in 2026), so the question is answered for Texas and California only. California's figure is from EIA-930 to mid-December 2025 and from CAISO's own supply data after, a change of source that can move a record.")
    A["q32"]["sentence"] = (f"For the whole country the warehouse cannot say. In Texas, {f['ercot_2026']:.1f}% of one hour's power came from wind and sun ({pd.Timestamp(f['ercot_2026_hour'][:10]):%d %B %Y}; record before: {f['ercot_2025']:.1f}% in 2025); "
                            f"in California {f['caiso_2026']:.1f}% ({pd.Timestamp(f['caiso_2026_hour'][:10]):%d %B %Y}).")

    # ---------------- Q33 batteries' highest hour
    parts = []
    for ch in read("eia930_region_fuel_hourly", usecols=["entity", "variable", "ts_utc", "value", "ba"], chunks=True):
        parts.append(ch[(ch.ba == "tex") & (ch.variable.isin(["net_generation_storage_mw"]))])
    st_ = pd.concat(parts); st_["y"] = st_.ts_utc.str[:4].astype(int); st_["date"] = st_.ts_utc.str[:10]
    idx = st_.groupby(["y", "date"]).value.idxmax()
    sm = st_.loc[idx]
    rows = [{"table": "eia930_region_fuel_hourly", "entity": r.entity, "variable": "net_generation_storage_mw (the day's highest hour)", "ts_utc": r.ts_utc, "value": float(r.value), "role": f"tx{r.y}", "label": r.ts_utc} for r in sm.itertuples() if r.y in (2025, 2026)]
    spec = [["max", "tx_2025", "tx2025"], ["max", "tx_2026", "tx2026"], ["argmax", "tx_2026_hour", "tx2026"], ["pct", "tx_pct", "tx_2026", "tx_2025"]]
    f0 = compute(rows, spec)
    hr = f0["tx_2026_hour"]
    dem = read("eia930_region_hourly", usecols=["entity", "variable", "ts_utc", "value", "ba"], chunks=True)
    dv = None
    for ch in dem:
        x = ch[(ch.ba == "tex") & (ch.variable == "demand_mw") & (ch.ts_utc == hr)]
        if len(x):
            dv = x.iloc[0]
    rows.append({"table": "eia930_region_hourly", "entity": dv.entity, "variable": "demand_mw", "ts_utc": dv.ts_utc, "value": float(dv.value), "role": "tx_demand_at_peak", "label": dv.ts_utc})
    cb = read("caiso_battery_storage", usecols=["entity", "variable", "ts_utc", "value"])
    cb = cb[cb.variable == "batteries_mw"]
    cb["y"] = cb.ts_utc.str[:4].astype(int); cb["date"] = cb.ts_utc.str[:10]
    idx = cb.groupby(["y", "date"]).value.idxmax()
    cbm = cb.loc[idx]
    rows += [{"table": "caiso_battery_storage", "entity": r.entity, "variable": "batteries_mw (the day's highest 5 minutes)", "ts_utc": r.ts_utc, "value": float(r.value), "role": f"ca{r.y}", "label": r.ts_utc} for r in cbm.itertuples() if r.y == 2026]
    spec += [["val", "tx_demand_at_peak", "tx_demand_at_peak"], ["share", "tx_share_of_demand", "tx_2026", "tx_demand_at_peak"],
             ["max", "ca_2026", "ca2026"], ["argmax", "ca_2026_time", "ca2026"]]
    f = answer("q33", "What was the most power batteries gave the grid in one hour this year, in California and in Texas?", "", spec, rows,
               ["eia930_region_fuel_hourly", "eia930_region_hourly", "caiso_battery_storage"],
               "Texas: EIA-930's hourly battery output for the Texas region, held from mid-2024. California: the grid operator's own 5-minute battery output, held from August 2025, so 2025 has no whole year to compare. Hours are UTC: 00:00 UTC on 3 September is 7 pm on 2 September in Texas.")
    loc = pd.Timestamp(f["tx_2026_hour"]).tz_convert("America/Chicago")
    A["q33"]["sentence"] = (f"In Texas, {f['tx_2026']:,.0f} MW in the hour from {loc.hour % 12 or 12} {'pm' if loc.hour >= 12 else 'am'} on {dayname(loc.tz_localize(None))} (Texas time), {f['tx_share_of_demand']:.0f}% of the power Texas used that hour, up {f['tx_pct']:.0f}% on 2025's highest ({f['tx_2025']:,.0f} MW); "
                            f"in California {f['ca_2026']:,.0f} MW ({f['ca_2026_time'][:10]}).")

    # ---------------- Q36 California's cleanest day
    cis = ci[(ci.entity == "eia930:CISO") & (ci.variable == "intensity_generation")]
    rows = [{"table": "carbon_intensity_daily", "entity": r.entity, "variable": r.variable, "ts_utc": r.ts_utc, "value": float(r.value), "role": f"y{r.d.year}", "label": r.ts_utc[:10]} for r in cis.itertuples() if r.d.year in (2025, 2026)]
    spec = [["min", "cleanest_2026", "y2026"], ["argmin", "cleanest_2026_day", "y2026"], ["mean", "mean_2026", "y2026"], ["min", "cleanest_2025", "y2025"], ["argmin", "cleanest_2025_day", "y2025"],
            ["share", "cleanest_vs_mean_pct", "cleanest_2026", "mean_2026"]]
    f = answer("q36", "Was there a day this year when California's grid ran close to entirely on clean power?", "", spec, rows, ["carbon_intensity_daily"],
               "CO2 per megawatt-hour made by the California operator's area (EIA-930), UTC days, to the table's newest day (it was rebuilt on 2 December). A day at a fifth of the usual rate is not a day without gas: the night still burns it.")
    A["q36"]["sentence"] = (f"Not entirely: California's cleanest day of 2026 was {pd.Timestamp(f['cleanest_2026_day']):%d %B}, at {f['cleanest_2026']:.0f} kg of CO2 a megawatt-hour, "
                            f"{f['cleanest_vs_mean_pct']:.0f}% of the year's average day ({f['mean_2026']:.0f} kg).")

    # ---------------- Q37 hottest month
    cl = read("noaa_climdiv_state_monthly", usecols=["entity", "variable", "ts_utc", "value", "node", "x_mean_1901_2000"])
    cus = cl[(cl.node == "Contiguous United States") & (cl.variable == "temp_avg")]
    rows = [{"table": "noaa_climdiv_state_monthly", "entity": r.entity, "variable": r.variable, "ts_utc": r.ts_utc, "value": float(r.value), "role": f"y{r.ts_utc[:4]}", "label": r.ts_utc[:7]} for r in cus.itertuples() if r.ts_utc[:4] in ("2025", "2026")]
    rows += [{"table": "noaa_climdiv_state_monthly", "entity": r.entity, "variable": "x_mean_1901_2000", "ts_utc": r.ts_utc, "value": float(r.x_mean_1901_2000), "role": "normal_" + r.ts_utc[:7], "label": r.ts_utc[:7]} for r in cus.itertuples() if r.ts_utc[:7] == "2026-07"]
    rows += [{"table": "noaa_climdiv_state_monthly", "entity": r.entity, "variable": r.variable, "ts_utc": r.ts_utc, "value": float(r.value), "role": "jul_" + r.ts_utc[:4], "label": r.ts_utc[:7]} for r in cus.itertuples() if r.ts_utc[5:7] == "07"]
    spec = [["max", "hottest_2026_f", "y2026"], ["argmax", "hottest_2026_month", "y2026"], ["val", "jul2026_normal_f", "normal_2026-07"], ["diff", "above_normal_f", "hottest_2026_f", "jul2026_normal_f"],
            ["max", "hottest_july_f", "jul_2026"], ["max", "hottest_2025_f", "y2025"]]
    f = answer("q37", "What was the hottest month of the year, and did it bring the year's busiest hour on the grid?", "", spec, rows, ["noaa_climdiv_state_monthly", "eia930_ba_demand_hourly"],
               "NOAA's average temperature of the contiguous states, monthly; the table was last read on 23 October 2026 and its newest month is September. The busiest hours are question 38's and 31's.")
    A["q37"]["sentence"] = (f"July: {f['hottest_2026_f']:.1f} degrees Fahrenheit across the lower 48, {f['above_normal_f']:.1f} degrees above the 20th-century July. The national busiest hour came early in it (2 July) and Texas's record in it (22 July).")

    # ---------------- Q39 data center construction
    cc = read("census_c30_construction_monthly", usecols=["entity", "variable", "ts_utc", "value"])
    dcs = cc[(cc.entity == "census_c30:private:data_center") & (cc.variable == "value_put_in_place")]
    newest_c = dcs.ts_utc.max()
    lastc = int(newest_c[5:7])
    rows = [{"table": "census_c30_construction_monthly", "entity": r.entity, "variable": r.variable, "ts_utc": r.ts_utc, "value": float(r.value), "role": f"y{r.ts_utc[:4]}", "label": r.ts_utc[:7]}
            for r in dcs.itertuples() if int(r.ts_utc[:4]) >= 2019 and int(r.ts_utc[5:7]) <= lastc]
    spec = [["sum", f"sum_{y}", f"y{y}"] for y in range(2019, 2027)] + [["pct", "2026_vs_2025_pct", "sum_2026", "sum_2025"]]
    f = answer("q39", "Did spending on building data centers set a record this year?", "", spec, rows, ["census_c30_construction_monthly"],
               f"The Census Bureau's value put in place, private data centers, January to {pd.Timestamp(newest_c[:10]):%B} of each year, dollars of each year, not seasonally adjusted. The table was last read on 24 October 2026; its newest month is {pd.Timestamp(newest_c[:10]):%B %Y}, and recent months are revised.")
    unit = cc[cc.entity == "census_c30:private:data_center"].iloc[0] if False else None
    A["q39"]["sentence"] = (f"Yes, so far: USD {f['sum_2026']/1e9:,.1f} billion put in place from January to {pd.Timestamp(newest_c[:10]):%B} 2026, {f['2026_vs_2025_pct']:+.0f}% on the same months of 2025, the most of the years held.")

    # ---------------- write everything
    write_all()


def write_all():
    meta_tables = {}
    for qid, a in sorted(A.items()):
        if a is None:
            continue
        rows = CSVROWS.get(qid) or []
        for t in a["tables"]:
            if t not in meta_tables:
                try:
                    meta_tables[t] = header(t)
                except FileNotFoundError:
                    meta_tables[t] = ["(table not on this machine)"]
        if a["status"] == "refused":
            continue
        lines = [f"# Chain 920, question {qid}: {a['question']}",
                 "# Rows read by docs/state/c920/answers/build.py from the ERW tables below (data machine's warehouse/output, read-only, 15 December 2026)."]
        for t in a["tables"]:
            for h in meta_tables[t][:3]:
                lines.append(f"# {t}: {h[2:]}")
        nskip = len(lines)
        import csv as _csv, io
        buf = io.StringIO()
        w = _csv.DictWriter(buf, fieldnames=["table", "entity", "variable", "ts_utc", "value", "role", "label"], lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: (repr(float(r[k])) if k == "value" else r[k]) for k in w.fieldnames})
        with open(os.path.join(HERE, f"{qid}.csv"), "w", encoding="utf-8", newline="") as f:
            f.write("\n".join(lines) + "\n" + buf.getvalue())
        exp = {k: (v if isinstance(v, str) else float(v)) for k, v in compute(read_back(qid), a["spec"]).items()}
        with open(os.path.join(HERE, f"{qid}.py"), "w", encoding="utf-8", newline="\n") as f:
            f.write(PY_TEMPLATE.format(qid=qid, question=a["question"], spec=json.dumps(a["spec"]), expected=json.dumps(exp, ensure_ascii=False),
                                       compute_body=compute_source()))
        with open(os.path.join(HERE, f"{qid}.do"), "w", encoding="utf-8", newline="\n") as f:
            f.write(do_file(qid, a["question"], a["spec"], exp, nskip))
    out = {"built": pd.Timestamp.now(tz="UTC").strftime("%Y-%m-%dT%H:%M:%SZ"), "tables": meta_tables,
           "answers": [a for k, a in sorted(A.items()) if a is not None]}
    with open(os.path.join(HERE, "answers.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))


def read_back(qid):
    import csv as _csv
    with open(os.path.join(HERE, f"{qid}.csv"), encoding="utf-8", newline="") as f:
        lines = [l for l in f if not l.startswith("#")]
    return list(_csv.DictReader(lines))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=OUT)
    OUT = ap.parse_args().out
    main()
