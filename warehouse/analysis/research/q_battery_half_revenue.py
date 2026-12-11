"""Research answer: the hours in which a 2-hour battery in Texas earned half of its revenue in the last full year.

A plain dispatch, stated so that anyone can redo it: a battery of 1 MW and 2 MWh at ERCOT's bus average (HB_BUSAVG, ERCOT's average over the hubs' buses, not the hub average HB_HUBAVG)
discharges once a day, in the day's two hours with the highest real-time price, each hour's price the mean of its four
15-minute settlement prices (ercot_all_hub_prices_history, market ercot_rtm), on the local (Central) clock. Its revenue
is what those 730 or so discharge hours are paid; charging cost, losses, ancillary services and outages are not counted,
and the battery is not optimised beyond the two dearest hours a day. The answer is the fewest discharge hours whose
payments add to half of the year's: the year's discharge hours sorted from the dearest down, counted until their running
sum reaches half. This is not the ERW battery tool's revenue, which dispatches against both prices and costs.
"""

import os

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "battery_half_revenue_texas"
TITLE = "WHERE A TEXAS 2-HOUR BATTERY EARNS HALF ITS REVENUE"
ASKS = "In which hours of the year does a 2-hour battery in Texas earn half of its revenue?"
MATCH = [("batter", "storage"), ("texas", "ercot"), ("half", "50%", "revenue", "earn"), ("hour",)]
# chain 825 (the laptop's row FV7): the places and the measures this answer covers; a question naming another is refused (engine.pick)
PLACES = {"texas", "ercot"}
COVERS = {"revenue", "earn", "price", "2-hour", "2 hour", "two-hour", "two hour"}
# chain 840 (the sixty questions, i02): the figure is the hours that earn half; "what did it earn per MW" is another
NEEDS = (" half ", "50%", " which hour", " what hour", " share ", "concentrat")
TABLES = ["ercot_all_hub_prices_history"]
HUB = "HB_BUSAVG"
TZ = "America/Chicago"
CSV_NAME = "erw_2026_research_battery_half_revenue_texas.csv"


def compute(in_dir=None):
    this_year = pd.Timestamp.now(tz=TZ).year
    year = this_year - 1
    h = read_table("ercot_all_hub_prices_history", in_dir, usecols=["ts_utc", "value", "market", "node", "year", "retrieved_at"],
                   keep=lambda c: (c["market"] == "ercot_rtm") & (c["node"] == HUB) & c["year"].isin([str(year - 1), str(year), str(year + 1)]))
    if h.empty:
        raise NoData(f"no real-time rows for {HUB}")
    h = h.drop_duplicates("ts_utc").copy()
    # the hour is floored on the UTC clock and then read on the Central one (its offsets are whole hours), so the
    # repeated hour of November's clock change is two hours, not one ambiguous one
    h["local_hour"] = pd.to_datetime(h["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ", utc=True).dt.floor("h").dt.tz_convert(TZ)
    h["value"] = h["value"].astype(float)
    h = h[h["local_hour"].dt.year == year]
    g = h.groupby("local_hour").agg(price=("value", "mean"), intervals=("value", "size"), read=("retrieved_at", "max")).reset_index()
    g["day"] = g["local_hour"].dt.strftime("%Y-%m-%d")
    g["hour"] = g["local_hour"].dt.hour
    g = g.sort_values(["day", "price", "local_hour"], ascending=[True, False, True])
    top = g.groupby("day").head(2).copy()
    top = top.sort_values(["price", "local_hour"], ascending=[False, True]).reset_index(drop=True)
    total = float(top["price"].sum())
    top["rank"] = range(1, len(top) + 1)
    top["running_share_pct"] = top["price"].cumsum() / total * 100
    rows = [{"rank": int(r["rank"]), "day": r["day"], "local_hour_start": int(r["hour"]), "month": int(r["day"][5:7]),
             "price_usd_mwh": round(float(r["price"]), 6), "revenue_usd": round(float(r["price"]), 6), "intervals": int(r["intervals"]),
             "running_share_pct": round(float(r["running_share_pct"]), 6), "table": "ercot_all_hub_prices_history",
             "node": HUB, "market": "ercot_rtm", "read": r["read"]} for _, r in top.iterrows()]
    meta = {"tables": [table_line(t_, in_dir) for t_ in TABLES], "year": year, "days": int(g["day"].nunique()), "hours_held": int(len(g)),
            "short_hours": int((g["intervals"] < 4).sum())}
    return rows, meta


def numbers(rows):
    total = sum(r["revenue_usd"] for r in rows)
    run, n_half = 0.0, 0
    for r in sorted(rows, key=lambda r: r["rank"]):
        run += r["revenue_usd"]
        n_half += 1
        if run >= total / 2:
            break
    half = [r for r in rows if r["rank"] <= n_half]
    days = len({r["day"] for r in half})
    by_month = {}
    for r in half:
        by_month[r["month"]] = by_month.get(r["month"], 0) + r["revenue_usd"]
    top_month = max(by_month, key=by_month.get)
    by_hour = {}
    for r in half:
        by_hour[r["local_hour_start"]] = by_hour.get(r["local_hour_start"], 0) + 1
    top_hour = max(by_hour, key=by_hour.get)
    return {"year": int(rows[0]["day"][:4]), "discharge_hours": len(rows), "revenue_total_usd": round(total, 2), "half_hours": n_half,
            "half_share_of_discharge_hours_pct": round(n_half / len(rows) * 100, 6), "half_days": days,
            "half_threshold_price": round(min(r["price_usd_mwh"] for r in half), 2), "top_price": round(max(r["price_usd_mwh"] for r in rows), 2),
            "half_top_month": top_month, "half_top_month_share_pct": round(by_month[top_month] / sum(by_month.values()) * 100, 6),
            "half_top_hour_start": top_hour, "half_top_hour_count": by_hour[top_hour]}


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def card(rows, meta, n):
    y = n["year"]
    sub = (f"In {y}, half of a 2-hour Texas battery's discharge revenue came from {fmt(n['half_hours'], 0)} of its {fmt(n['discharge_hours'], 0)} "
           f"discharge hours ({fmt(n['half_share_of_discharge_hours_pct'], 1)}%), on {fmt(n['half_days'], 0)} days")
    why = (f"Discharging in the two dearest real-time hours of each day at ERCOT's bus average (HB_BUSAVG), a 1 MW, 2 MWh battery was paid USD "
           f"{fmt(n['revenue_total_usd'], 0)} over {y}. Half of it came in the {fmt(n['half_hours'], 0)} hours priced at USD {fmt(n['half_threshold_price'], 2)} "
           f"per MWh or more; the dearest was USD {fmt(n['top_price'], 2)}. {MONTHS[n['half_top_month'] - 1]} held {fmt(n['half_top_month_share_pct'], 1)}% "
           f"of that half, and the hour starting {n['half_top_hour_start']:02d}:00 local was the most common ({fmt(n['half_top_hour_count'], 0)} of the hours). "
           "Charging cost, losses and ancillary services are not counted; the dispatch is the plain one the note states.")
    # the chart: the running share of the year's discharge revenue against the hours counted, dearest first
    # chain 840 (row BW1): a dozen ranks, so the frozen card labels its bottom axis without the labels touching
    step = max(1, len(rows) // 12)
    pts = [r for r in rows if r["rank"] % step == 0 or r["rank"] in (1, n["half_hours"], len(rows))]
    chart = {"kind": "lines", "x": [str(r["rank"]) for r in pts], "x_label": "Discharge hours counted, dearest first",
             "series": [{"name": "Share of the year's discharge revenue, %", "type": "line", "unit": "%", "values": [round(r["running_share_pct"], 2) for r in pts]}],
             "y_left_label": "percent of the year's discharge revenue", "decimals": 1,
             "mark": {"x": str(n["half_hours"]), "value": 50.0, "label": f"half: {n['half_hours']} hours"}}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Hours that earn half", "of", f"{fmt(n['discharge_hours'], 0)} hours", "half in", f"{fmt(n['half_hours'], 0)} hours"),
                         callout("Price at the half", "dearest hour", f"USD {fmt(n['top_price'], 2)}", "the half's cheapest", f"USD {fmt(n['half_threshold_price'], 2)}", "per MWh"),
                         callout("Where the half falls", "month", MONTHS[n["half_top_month"] - 1], "share of the half", f"{fmt(n['half_top_month_share_pct'], 1)}%")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, battery_half_revenue_texas). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip).sort_values("rank")
total = d["revenue_usd"].sum()
run = d["revenue_usd"].cumsum()
n_half = int((run < total / 2).sum()) + 1
half = d[d["rank"] <= n_half]
print("discharge_hours=%%d" %% len(d))
print("revenue_total_usd=%%.2f" %% total)
print("half_hours=%%d" %% n_half)
print("half_days=%%d" %% half["day"].nunique())
print("half_threshold_price=%%.2f" %% half["price_usd_mwh"].min())
print("top_price=%%.2f" %% d["price_usd_mwh"].max())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, battery_half_revenue_texas: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring rank price_usd_mwh revenue_usd, replace force",
        "sort rank",
        "egen double total = total(revenue_usd)",
        "gen double run = sum(revenue_usd)",
        "count if run < total / 2",
        "local half = r(N) + 1",
        "display \"discharge_hours=\" _N",
        "display \"revenue_total_usd=\" %12.2f total[1]",
        "display \"half_hours=\" `half'",
        "quietly summarize price_usd_mwh if rank <= `half'",
        "display \"half_threshold_price=\" %9.2f r(min)",
        "quietly summarize price_usd_mwh",
        "display \"top_price=\" %9.2f r(max)",
    ])


SOURCE_PATH = os.path.abspath(__file__)
