"""Research answer: the share of a grid's net generation that came from wind or from solar, over a year or a month.

Chain 840 (part D2, the sixty's i03, refused until now: the generation-mix answer reads states, and Texas is not ERCOT).
EIA's Hourly Electric Grid Monitor (Form EIA-930), its six-month files as the warehouse holds them: the balancing
authority's net generation from wind and from solar (eia930_ba_wind_solar_hourly) and its total net generation
(eia930_ba_supply_hourly), each hour, both the adjusted column where EIA prints one. The share is the period's wind (or
solar) MWh over its net generation MWh, over the hours in which both are held. The question names the grid (ERCOT, CAISO
or the Southwest Power Pool), the source and a year (or a month with its year); with no period, the latest whole year
held. The period's hours are those of the grid's local standard time (ERCOT and SPP UTC-6, CAISO UTC-8), and it is
answered only when both series hold at least 99 percent of its hours (the card says which days lack hours; an hour not
held is not filled). Net generation is the generation inside the grid; power it imports is not in it.
"""

import os
import re

import pandas as pd

from research_common import HOUR_OF_DAY, NoData, callout, do_file, fmt, header_retrieved, named_month, read_table, table_line

NAME = "wind_solar_share"
TITLE = "WIND OR SOLAR, AS A SHARE OF A GRID'S GENERATION"
ASKS = "What share of the electricity generated on ERCOT, CAISO or the Southwest Power Pool came from wind or from solar, in a year (or a month named)?"
MATCH = [("wind", "solar"), ("ercot", "caiso", "spp", "southwest power pool"), ("share", "percent", "proportion", "fraction", "how much of")]
AVOID = ("capacity", "curtail", "forecast", "price", "carbon", "co2", "emission", "installed", "batter", "demand", "load") + HOUR_OF_DAY      # chain 840 (BW33): an hour of the day is not the period's figure
PLACES = {"texas", "ercot", "caiso", "california", "spp", "southwest power pool"}
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True
TABLES = ["eia930_ba_wind_solar_hourly", "eia930_ba_supply_hourly"]
GRIDS = {"ERCO": ("ERCOT", -6, ("ercot",)), "CISO": ("CAISO", -8, ("caiso",)), "SWPP": ("the Southwest Power Pool", -6, ("spp", "southwest power pool"))}
CSV_NAME = "erw_2026_research_wind_solar_share.csv"


def read_question(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    named = [ba for ba, (_, _, words) in GRIDS.items() if any(f" {w} " in q for w in words)]
    if len(named) != 1:
        raise NoData("the question names no grid this answer reads (ERCOT, CAISO or the Southwest Power Pool), or more than one")
    src = [s for s in ("wind", "solar") if f" {s} " in q]
    if len(src) != 1:
        raise NoData("the question names neither wind nor solar, or both; this answer reads one")
    if " this year " in q or " this month " in q:
        raise NoData("the period named is not over; this answer reads a whole year or month")
    month = named_month(question)
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if not month and len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one")
    return named[0], src[0], month, (years[0] if years and not month else None)


def hourly(table, ba, var, off, in_dir, per_row=True):
    d = read_table(table, in_dir, usecols=["entity", "variable", "ts_utc", "value"] + (["retrieved_at"] if per_row else []),
                   keep=lambda c: (c["entity"] == f"eia930:{ba}") & (c["variable"] == var))
    if not per_row:      # eia930_ba_supply_hourly has no retrieved_at column: its header's retrieval time
        d = d.assign(retrieved_at=header_retrieved(table, in_dir))
    t = pd.to_datetime(d["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ", utc=True)
    return d.assign(local=(t + pd.Timedelta(hours=off)).dt.tz_localize(None), v=d["value"].astype(float)).drop_duplicates("local")


def compute(in_dir=None, question=None):
    ba, src, month, year = read_question(question)
    name, off, _ = GRIDS[ba]
    s = hourly("eia930_ba_wind_solar_hourly", ba, f"net_generation_{src}_mw", off, in_dir)
    g = hourly("eia930_ba_supply_hourly", ba, "net_generation_mw", off, in_dir, per_row=False)
    if s.empty or g.empty:
        raise NoData(f"no {src} or no net generation is held for {name}")
    j = s[["ts_utc", "local", "v", "retrieved_at"]].merge(g[["local", "v", "retrieved_at"]], on="local", suffixes=("_src", "_net"))
    need = lambda p: pd.date_range(p.start_time, p.end_time.normalize() + pd.Timedelta(days=1), freq="h", inclusive="left")   # noqa: E731
    if month or year:
        per = pd.Period(month, "M") if month else pd.Period(year, "Y")
        kind = "the month named" if month else "the year named"
    else:
        now = pd.Timestamp.now(tz="UTC").year
        ys = [y for y in sorted(set(j["local"].dt.year)) if y < now
              and j["local"].dt.year.eq(y).sum() >= 0.99 * len(need(pd.Period(str(y), "Y")))]
        if not ys:
            raise NoData(f"no whole year of {src} and net generation is held for {name}")
        per, kind = pd.Period(str(ys[-1]), "Y"), "no period was named: the latest whole year held"
    label = per.strftime("%B %Y") if month else str(per.year)
    hours = need(per)
    x = j[(j["local"] >= hours[0]) & (j["local"] <= hours[-1])].sort_values("local")
    if len(x) < 0.99 * len(hours):
        raise NoData(f"the tables hold both {src} and net generation for {len(x):,} of the {len(hours):,} hours of {label} on {name}, under 99 percent")
    lacking = sorted({h.strftime("%d %B").lstrip("0") for h in hours.difference(pd.DatetimeIndex(x["local"]))})
    rows = [{"grid": name, "source": src, "hour_utc": r["ts_utc"], "source_mw": r["v_src"], "net_generation_mw": r["v_net"],
             "table": f"{TABLES[0]}; {TABLES[1]}", "read": max(r["retrieved_at_src"], r["retrieved_at_net"])} for _, r in x.iterrows()]
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "name": name, "src": src, "label": label, "kind": kind,
                  "hours_in_period": len(hours), "lacking": lacking, "monthly": not month,
                  "asks": f"What share of the electricity generated on {name} in {label} came from {src}? ({kind})"}


def numbers(rows):
    a = sum(r["source_mw"] for r in rows)
    b = sum(r["net_generation_mw"] for r in rows)
    return {"hours": len(rows), "source_gwh": round(a / 1000, 6), "net_generation_gwh": round(b / 1000, 6), "share_pct": round(a / b * 100, 6)}


def card(rows, meta, n):
    whole = n["hours"] == meta["hours_in_period"]
    sub = (f"In {meta['label']}, {meta['src']} generated {fmt(n['source_gwh'], 0)} GWh on {meta['name']}, {fmt(n['share_pct'], 1)}% of the "
           f"{fmt(n['net_generation_gwh'], 0)} GWh of net generation in the grid")
    gap = "" if whole else (f" The tables lack {meta['hours_in_period'] - n['hours']} hours of {meta['label']}, on {', '.join(meta['lacking'][:8])}"
                            f"{' and other days' if len(meta['lacking']) > 8 else ''}; those hours are left out of both sums, not filled.")
    why = (f"EIA-930's six-month files: {meta['name']}'s net generation from {meta['src']} and its total net generation, each hour of {meta['label']} in "
           f"local standard time ({meta['kind']}), the adjusted values where EIA prints them, summed over the hours both hold.{gap} Net generation is "
           "generated inside the grid: imports are not in it, and the share is not one of the power the grid's customers used.")
    chart = None
    if meta["monthly"]:
        by = {}
        for r in rows:
            k = (pd.Timestamp(r["hour_utc"]) + pd.Timedelta(hours=GRIDS_OFF.get(meta["name"], 0))).strftime("%Y-%m")
            a, b = by.get(k, (0.0, 0.0))
            by[k] = (a + r["source_mw"], b + r["net_generation_mw"])
        ms = sorted(by)
        chart = {"kind": "bars_free", "x": ms, "x_label": f"Month of {meta['label']}, {meta['name']}",
                 "series": [{"name": f"{meta['src'].title()} as a share of net generation, %", "type": "bar", "unit": "%",
                             "values": [round(by[m][0] / by[m][1] * 100, 1) for m in ms]}], "y_left_label": "%", "decimals": 1}
    out = {"title": TITLE, "subtitle": sub, "why": why,
           "callouts": [callout(f"{meta['name']}, {meta['src']}", meta["label"], f"{fmt(n['share_pct'], 1)}%", "of net generation", f"{fmt(n['net_generation_gwh'], 0)} GWh")]}
    if chart:
        out["chart"] = chart
    return out


GRIDS_OFF = {v[0]: v[1] for v in GRIDS.values()}

PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, wind_solar_share). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
print("hours=%%d" %% len(d))
print("source_gwh=%%.3f" %% (d["source_mw"].sum() / 1000))
print("net_generation_gwh=%%.3f" %% (d["net_generation_mw"].sum() / 1000))
print("share_pct=%%.6f" %% (d["source_mw"].sum() / d["net_generation_mw"].sum() * 100))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, wind_solar_share: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring source_mw net_generation_mw, replace force",
        'display "hours=" _N',
        "egen a = total(source_mw)",
        "egen b = total(net_generation_mw)",
        'display "source_gwh=" %14.3f a[1] / 1000',
        'display "net_generation_gwh=" %14.3f b[1] / 1000',
        'display "share_pct=" %9.6f a[1] / b[1] * 100',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)
EXAMPLE = 'What share of the electricity generated on ERCOT came from wind in 2025?'


# chain 910 (session 23148, the fourteenth thirty's pc04, a growth investor's "What share of the electricity generated on ERCOT's grid came
# from solar in 2025, against 2023?", refused for naming two years). Two years named, and no month, are each read as one year is (both
# tables, the grid's local standard time, 99 percent of the year's hours), and set one against the other: the later year's share first, the
# earlier beside it, and the change in percentage points. The rows of each year are marked in the file. Its first real figure is for chain
# 900 to read on the desktop: the two EIA-930 tables are not on the old laptop
_compute_148 = compute
_numbers_148 = numbers
_card_148 = card


def compute(in_dir=None, question=None):      # noqa: F811
    q = question or ""
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if len(years) != 2 or named_month(question):
        return _compute_148(in_dir, question)      # three years or more stay refused there, as more than one year
    out, metas = [], {}
    for tag, keep, drop in (("a", years[0], years[1]), ("b", years[1], years[0])):
        rows, meta = _compute_148(in_dir, re.sub(rf"\b{drop}\b", " ", q))
        for r in rows:
            r["period"] = tag
            r["year"] = keep
        out += rows
        metas[tag] = meta
    meta = dict(metas["b"])
    meta.update({"two": (metas["a"], metas["b"]), "kind": "two years named: the later set against the earlier",
                 "asks": f"What share of the electricity generated on {meta['name']} came from {meta['src']} in {years[1]}, against {years[0]}?"})
    return out, meta


def numbers(rows):      # noqa: F811
    out = _numbers_148(rows)
    if not rows or "period" not in rows[0]:
        return out
    for tag in ("a", "b"):
        x = [r for r in rows if r["period"] == tag]
        a, b = sum(r["source_mw"] for r in x), sum(r["net_generation_mw"] for r in x)
        out.update({f"year_{tag}": int(x[0]["year"]), f"hours_{tag}": len(x), f"source_gwh_{tag}": round(a / 1000, 6),
                    f"net_generation_gwh_{tag}": round(b / 1000, 6), f"share_pct_{tag}": round(a / b * 100, 6)})
    out["change_pp"] = round(out["share_pct_b"] - out["share_pct_a"], 6)
    return out


def card(rows, meta, n):      # noqa: F811
    if not meta.get("two"):
        return _card_148(rows, meta, n)
    ma, mb = meta["two"]
    out = _card_148([r for r in rows if r["period"] == "b"], mb, {"hours": n["hours_b"], "source_gwh": n["source_gwh_b"],
                                                                  "net_generation_gwh": n["net_generation_gwh_b"], "share_pct": n["share_pct_b"]})
    ch = n["change_pp"]
    way = (f"up {fmt(abs(ch), 1)} percentage points" if ch > 0 else f"down {fmt(abs(ch), 1)} percentage points" if ch < 0 else "the same share")
    out["subtitle"] += (f", against {fmt(n['share_pct_a'], 1)}% in {n['year_a']} ({fmt(n['source_gwh_a'], 0)} GWh of {fmt(n['net_generation_gwh_a'], 0)}): "
                        f"{way}")
    gap = ("" if n["hours_a"] == ma["hours_in_period"] else
           f" The tables lack {ma['hours_in_period'] - n['hours_a']} hours of {n['year_a']}; those hours are left out of both of its sums, not filled.")
    out["why"] += (f" {n['year_a']} is read the same way and set beside it; the change is the later share less the earlier, in percentage "
                   f"points.{gap}")
    out["chart"] = {"kind": "bars_free", "x": [str(n["year_a"]), str(n["year_b"])], "x_label": f"Year, {meta['name']}",
                    "series": [{"name": f"{meta['src'].title()} as a share of net generation, %", "type": "bar", "unit": "%",
                                "values": [round(n["share_pct_a"], 1), round(n["share_pct_b"], 1)]}], "y_left_label": "%", "decimals": 1}
    out["callouts"] = [callout(f"{meta['name']}, {meta['src']}", str(n["year_a"]), f"{fmt(n['share_pct_a'], 1)}%", str(n["year_b"]),
                               f"{fmt(n['share_pct_b'], 1)}%", "of net generation")]
    return out


PY = PY + '''if "period" in d.columns:      # session 23148: two years, each its own sums
    s = {}
    for tag in ("a", "b"):
        x = d[d["period"] == tag]
        s[tag] = x["source_mw"].sum() / x["net_generation_mw"].sum() * 100
        print("hours_%s=%d" % (tag, len(x)))
        print("source_gwh_%s=%.3f" % (tag, x["source_mw"].sum() / 1000))
        print("net_generation_gwh_%s=%.3f" % (tag, x["net_generation_mw"].sum() / 1000))
        print("share_pct_%s=%.6f" % (tag, s[tag]))
    print("change_pp=%.6f" % (s["b"] - s["a"]))
'''


# chain 910 (session 23195, the seventeenth thirty's sb02, "What fraction of the wind MW that sought ERCOT interconnection during 2020 had
# been withdrawn as of year-end 2025?"): a share of what sought interconnection, or withdrew from a queue, is the queue's, not a share of
# the grid's output
AVOID = AVOID + ("interconnect", "queue", "withdr")
