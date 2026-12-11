"""Research answer: where curtailment of wind and solar rose fastest in the last two years, among the grids held.

The grids whose curtailment the warehouse holds by month are CAISO and SPP (iso_curtailment_monthly, derived from each
operator's own curtailment reports; ERCOT's is not in it). For each, wind and solar curtailed (curtailed_wind_mwh plus
curtailed_solar_mwh, MWh) are added over the twelve months that end with the latest month both grids hold, and over the
twelve months that end two years before it. The rise is the later total against the earlier one, in MWh and in percent.
A month a grid does not hold is not filled: a window that misses a month is named and its total is not compared.
"""

import os

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "curtailment_rise_grids"
TITLE = "WHERE CURTAILMENT ROSE FASTEST"
ASKS = "Where did curtailment of wind and solar rise fastest in the last two years, among the grids held?"
MATCH = [("curtail",), ("rise", "rose", "fastest", "grow", "grew", "increase", "where", "most")]
# chain 825 (the laptop's row FV7): the places and the measures this answer covers; a question naming another is refused (engine.pick)
PLACES = {"caiso", "california", "spp", "southwest power pool"}
COVERS = set()
SPANS = True      # chain 840: "the last two years" is its own question
TABLES = ["iso_curtailment_monthly"]
GRIDS = [("caiso:ISO", "CAISO"), ("spp:SPP", "SPP")]
READS = {"iso_curtailment_monthly": ["CAISO", "SPP"]}      # row FV11: the table holds these two grids
CSV_NAME = "erw_2026_research_curtailment_rise_grids.csv"


def months_back(ym, k):
    y, m = int(ym[:4]), int(ym[5:7])
    m -= k
    while m <= 0:
        m += 12
        y -= 1
    return f"{y:04d}-{m:02d}"


def compute(in_dir=None):
    d = read_table("iso_curtailment_monthly", in_dir, keep=lambda c: c["entity"].isin([g for g, _ in GRIDS]) & c["variable"].isin(["curtailed_wind_mwh", "curtailed_solar_mwh"]))
    if d.empty:
        raise NoData("no monthly curtailment rows for CAISO or SPP")
    import pandas as pd
    now_month = pd.Timestamp.now(tz="UTC").strftime("%Y-%m")
    d = d[d["ts_utc"].str[:7] < now_month]      # the month under way is not a whole month
    held = {}
    for _, r in d.iterrows():
        held.setdefault((r["entity"], r["ts_utc"][:7]), {})[r["variable"]] = (float(r["value"]), r["retrieved_at"])
    last = min(max(m for (e, m) in held if e == g) for g, _ in GRIDS)      # the latest month both grids hold
    late = [months_back(last, k) for k in range(11, -1, -1)]
    early = [months_back(m, 24) for m in late]
    rows = []
    for g, words in GRIDS:
        for window, months in (("later", late), ("earlier", early)):
            for m in months:
                v = held.get((g, m), {})
                wind, solar = v.get("curtailed_wind_mwh"), v.get("curtailed_solar_mwh")
                rows.append({"grid": words, "entity": g, "window": window, "month": m,
                             "wind_mwh": None if wind is None else round(wind[0], 3), "solar_mwh": None if solar is None else round(solar[0], 3),
                             "total_mwh": None if wind is None or solar is None else round(wind[0] + solar[0], 3),
                             "table": "iso_curtailment_monthly", "read": max(x[1] for x in (wind, solar) if x) if (wind or solar) else None})
    meta = {"tables": [table_line(t, in_dir) for t in TABLES], "later": (late[0], late[-1]), "earlier": (early[0], early[-1])}
    return rows, meta


def numbers(rows):
    out = {}
    for _, words in GRIDS:
        k = words.lower()
        for window in ("later", "earlier"):
            part = [r for r in rows if r["grid"] == words and r["window"] == window]
            whole = all(r["total_mwh"] is not None for r in part) and len(part) == 12
            out[f"{k}_{window}_mwh"] = round(sum(r["total_mwh"] for r in part), 3) if whole else None
            out[f"{k}_{window}_from"], out[f"{k}_{window}_to"] = part[0]["month"], part[-1]["month"]
        a, b = out[f"{k}_earlier_mwh"], out[f"{k}_later_mwh"]
        out[f"{k}_rise_mwh"] = round(b - a, 3) if a is not None and b is not None else None
        out[f"{k}_rise_pct"] = round((b - a) / a * 100, 2) if a and b is not None else None
    rises = [(w, out[f"{w.lower()}_rise_pct"]) for _, w in GRIDS if out[f"{w.lower()}_rise_pct"] is not None]
    fastest = max(rises, key=lambda x: x[1]) if rises else (None, None)
    out["fastest_grid"], out["fastest_rise_pct"] = fastest
    return out


def card(rows, meta, n):
    f = n["fastest_grid"]
    other = [w for _, w in GRIDS if w != f][0]
    lf, lt = n[f"{f.lower()}_later_from"], n[f"{f.lower()}_later_to"]
    ef, et = n[f"{f.lower()}_earlier_from"], n[f"{f.lower()}_earlier_to"]
    sub = (f"Of the grids held, curtailment of wind and solar rose fastest in {f}: {fmt(n[f'{f.lower()}_later_mwh'] / 1e6, 2)} million MWh in the twelve months "
           f"to {lt}, {fmt(n['fastest_rise_pct'], 0)}% more than the {fmt(n[f'{f.lower()}_earlier_mwh'] / 1e6, 2)} million MWh two years before")
    o = other.lower()
    why = (f"Wind and solar output curtailed, added over {lf} to {lt} against {ef} to {et}: {f} {fmt(n[f'{f.lower()}_earlier_mwh'], 0)} MWh to "
           f"{fmt(n[f'{f.lower()}_later_mwh'], 0)} MWh ({fmt(n[f'{f.lower()}_rise_pct'], 1)}%); {other} {fmt(n[f'{o}_earlier_mwh'], 0)} MWh to "
           f"{fmt(n[f'{o}_later_mwh'], 0)} MWh ({fmt(n[f'{o}_rise_pct'], 1)}%). The warehouse holds monthly curtailment for these two grids only; "
           "ERCOT's is not among them. A rise in curtailed MWh says how much output was turned away, not why.")
    months = sorted({r["month"] for r in rows})
    chart = {"kind": "bars_free", "x": months, "x_label": "Month",
             "series": [{"name": f"{w}, wind and solar curtailed, thousand MWh", "type": "bar", "unit": "thousand MWh",
                         "values": [next((round(r["total_mwh"] / 1000, 1) for r in rows if r["grid"] == w and r["month"] == m and r["total_mwh"] is not None), None) for m in months]}
                        for _, w in GRIDS],
             "y_left_label": "thousand MWh curtailed", "decimals": 1}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{w} curtailed, twelve months", n[f"{w.lower()}_earlier_to"], f"{fmt(n[f'{w.lower()}_earlier_mwh'] / 1e6, 2)} million MWh",
                                 n[f"{w.lower()}_later_to"], f"{fmt(n[f'{w.lower()}_later_mwh'] / 1e6, 2)} million MWh") for _, w in GRIDS]
            + [callout("Rise over two years", other, f"{fmt(n[f'{o}_rise_pct'], 1)}%", f, f"{fmt(n['fastest_rise_pct'], 1)}%")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, curtailment_rise_grids). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
best = None
for grid, part in d.groupby("grid"):
    a = part.loc[part["window"] == "earlier", "total_mwh"].sum()
    b = part.loc[part["window"] == "later", "total_mwh"].sum()
    pct = (b - a) / a * 100
    print("%%s_earlier_mwh=%%.3f" %% (grid.lower(), a))
    print("%%s_later_mwh=%%.3f" %% (grid.lower(), b))
    print("%%s_rise_pct=%%.2f" %% (grid.lower(), pct))
    if best is None or pct > best[1]:
        best = (grid, pct)
print("fastest_grid=%%s" %% best[0])
print("fastest_rise_pct=%%.2f" %% best[1])
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, curtailment_rise_grids: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring total_mwh, replace force",
        "collapse (sum) total_mwh, by(grid window)",
        "reshape wide total_mwh, i(grid) j(window) string",
        "gen double rise_pct = (total_mwhlater - total_mwhearlier) / total_mwhearlier * 100",
        "list grid total_mwhearlier total_mwhlater rise_pct, noobs",
        "gsort -rise_pct",
        "display \"fastest_grid=\" grid[1]",
        "display \"fastest_rise_pct=\" %9.2f rise_pct[1]",
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's rows BW37 and BW39): one word turned; BW37 (2, 3): a fall, or one source alone, is not where it rose
AVOID = tuple(globals().get("AVOID", ())) + (" fell", " fall", "declin", " drop", "decreas", " alone", " only")
