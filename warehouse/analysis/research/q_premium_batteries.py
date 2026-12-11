"""Research answer: the Texas evening price premium, year by year, beside the battery power ERCOT had in operation.

The premium is the ERCOT peak premium method's `peak_minus_midday_median` at ERCOT's bus average (HB_BUSAVG, its average over the hubs' buses, not the hub average HB_HUBAVG): the median
real-time price from 16:00 to 21:00 local, less the median from 12:00 to 16:00, for each ERCOT operating year
(ercot_peak_premium_annual). The battery fleet is ERCOT's battery power in operation at each year's end, from EIA-860M
(storage_buildout_monthly, iso:ercot, battery_operating_mw, December; for the current year the latest month held). Each
full year is a row; the current year is a row marked partial. Nothing is fitted: the two series are set side by side,
and no cause is written.
"""

import os

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "premium_batteries_texas"
TITLE = "THE TEXAS EVENING PREMIUM AND THE BATTERY FLEET"
ASKS = "How far has the evening price premium in Texas moved as batteries were added, year by year?"
MATCH = [("premium", "spread", "evening", "peak"), ("texas", "ercot"), ("batter", "storage")]
# chain 825 (the laptop's row FV7): the places and the measures this answer covers; a question naming another is refused (engine.pick)
PLACES = {"texas", "ercot"}
COVERS = {"price", "premium", "spread"}
SPANS = True      # chain 840: it reads every year held, so a span to now is its own question
TABLES = ["ercot_peak_premium_annual", "storage_buildout_monthly"]
HUB = "HB_BUSAVG"
CSV_NAME = "erw_2026_research_premium_batteries_texas.csv"


def compute(in_dir=None):
    p = read_table("ercot_peak_premium_annual", in_dir, keep=lambda c: (c["entity"] == f"ercot:{HUB}") & c["variable"].isin(["peak_minus_midday_median", "n_intervals"]))
    b = read_table("storage_buildout_monthly", in_dir, keep=lambda c: (c["entity"] == "iso:ercot") & (c["variable"] == "battery_operating_mw"))
    if p.empty or b.empty:
        raise NoData("the premium or the battery fleet is not held")
    prem = {r["ts_utc"][:4]: (float(r["value"]), r["retrieved_at"]) for _, r in p[p["variable"] == "peak_minus_midday_median"].iterrows()}
    n = {r["ts_utc"][:4]: int(float(r["value"])) for _, r in p[p["variable"] == "n_intervals"].iterrows()}
    fleet = {}
    for _, r in b.sort_values("ts_utc").iterrows():
        fleet[r["ts_utc"][:4]] = (r["ts_utc"][:7], float(r["value"]), r["retrieved_at"])      # the year's latest month held
    rows = []
    for y in sorted(prem):
        if y not in fleet:
            continue
        month, mw, b_read = fleet[y]
        days = 366 if int(y) % 4 == 0 else 365
        rows.append({"year": int(y), "partial": int(n.get(y, 0) < days * 96), "premium_usd_mwh": prem[y][0], "intervals": n.get(y),
                     "battery_mw": mw, "battery_month": month,
                     "premium_table": "ercot_peak_premium_annual", "premium_variable": f"ercot:{HUB} peak_minus_midday_median", "premium_read": prem[y][1],
                     "battery_table": "storage_buildout_monthly", "battery_variable": "iso:ercot battery_operating_mw", "battery_read": b_read})
    meta = {"tables": [table_line(t, in_dir) for t in TABLES]}
    return rows, meta


def numbers(rows):
    full = [r for r in rows if not r["partial"]]
    last = full[-1]
    peak = max(full, key=lambda r: r["premium_usd_mwh"])
    first_fleet = next(r for r in full if r["battery_mw"] >= 100)      # the first year the fleet held 100 MW
    out = {"last_full_year": last["year"], "premium_last": last["premium_usd_mwh"], "battery_last": last["battery_mw"],
           "premium_peak_year": peak["year"], "premium_peak": peak["premium_usd_mwh"],
           "change_from_peak": round(last["premium_usd_mwh"] - peak["premium_usd_mwh"], 4),
           "first_fleet_year": first_fleet["year"], "premium_first_fleet": first_fleet["premium_usd_mwh"], "battery_first_fleet": first_fleet["battery_mw"],
           "change_from_first_fleet": round(last["premium_usd_mwh"] - first_fleet["premium_usd_mwh"], 4)}
    part = [r for r in rows if r["partial"]]
    if part:
        out.update({"partial_year": part[-1]["year"], "premium_partial": part[-1]["premium_usd_mwh"], "battery_partial": part[-1]["battery_mw"],
                    "battery_partial_month": part[-1]["battery_month"]})
    return out


def card(rows, meta, n):
    y1, p1, b1 = n["last_full_year"], n["premium_last"], n["battery_last"]
    yf, pf, bf = n["first_fleet_year"], n["premium_first_fleet"], n["battery_first_fleet"]
    moved = "rose" if p1 > pf else "fell" if p1 < pf else "held level"
    sub = (f"The Texas evening premium {moved} from USD {fmt(pf, 2)} per MWh in {yf} to USD {fmt(p1, 2)} in {y1}, "
           f"while ERCOT's battery power in operation grew from {fmt(bf, 0)} MW to {fmt(b1, 0)} MW")
    if n["premium_peak_year"] != y1:
        sub += f"; its highest year was {n['premium_peak_year']}, at USD {fmt(n['premium_peak'], 2)}"
    why = (f"The premium is the median real-time price at ERCOT's bus average (HB_BUSAVG) from 16:00 to 21:00, less the median from 12:00 to 16:00, "
           f"for each year. It did not fall as batteries were added: it was USD {fmt(pf, 2)} in {yf}, the first year the fleet held 100 MW or more, "
           f"and USD {fmt(p1, 2)} in {y1}, a change of USD {fmt(n['change_from_first_fleet'], 2)}. The two series are set side by side; nothing here "
           "says one moved the other.") if moved != "fell" else (
           f"The premium is the median real-time price at ERCOT's bus average (HB_BUSAVG) from 16:00 to 21:00, less the median from 12:00 to 16:00, for each year. "
           f"It fell by USD {fmt(-n['change_from_first_fleet'], 2)} from {yf} to {y1}. The two series are set side by side; nothing here says one moved the other.")
    if "partial_year" in n:
        why += (f" So far in {n['partial_year']} it is USD {fmt(n['premium_partial'], 2)}, with {fmt(n['battery_partial'], 0)} MW in operation at the end of "
                f"{n['battery_partial_month']} (a partial year).")
    years = [str(r["year"]) + ("*" if r["partial"] else "") for r in rows]
    chart = {"kind": "lines", "x": years, "x_label": "ERCOT operating year (* partial)",
             "series": [{"name": "Evening premium, USD/MWh (peak median less midday median)", "type": "line", "unit": "USD/MWh", "values": [r["premium_usd_mwh"] for r in rows]},
                        {"name": "Battery power in operation at the year's end, GW", "type": "line", "unit": "GW", "values": [round(r["battery_mw"] / 1000, 3) for r in rows]}],
             "y_left_label": "USD/MWh and GW", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Evening premium", str(yf), f"USD {fmt(pf, 2)}", str(y1), f"USD {fmt(p1, 2)}", "per MWh"),
                         callout("Battery power in operation", str(yf), f"{fmt(bf, 0)} MW", str(y1), f"{fmt(b1, 0)} MW"),
                         callout("Highest premium", str(n["premium_peak_year"]), f"USD {fmt(n['premium_peak'], 2)}", str(y1), f"USD {fmt(p1, 2)}", "per MWh")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, premium_batteries_texas). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
full = d[d["partial"] == 0].sort_values("year")
last = full.iloc[-1]
peak = full.loc[full["premium_usd_mwh"].idxmax()]
first = full[full["battery_mw"] >= 100].iloc[0]
print("last_full_year=%%d" %% last["year"])
print("premium_last=%%.4f" %% last["premium_usd_mwh"])
print("battery_last=%%.1f" %% last["battery_mw"])
print("premium_peak_year=%%d" %% peak["year"])
print("first_fleet_year=%%d" %% first["year"])
print("premium_first_fleet=%%.4f" %% first["premium_usd_mwh"])
print("change_from_first_fleet=%%.4f" %% (last["premium_usd_mwh"] - first["premium_usd_mwh"]))
''' % CSV_NAME

def stata(nhead):
    """The do-file: the CSV's column names are on line nhead + 1, after its comment lines."""
    return do_file([
        "* ERW Research, premium_batteries_texas: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring year partial premium_usd_mwh battery_mw, replace force",
        "keep if partial == 0",
        "sort year",
        'display "last_full_year=" year[_N]',
        'display "premium_last=" %9.4f premium_usd_mwh[_N]',
        'display "battery_last=" %9.1f battery_mw[_N]',
        "gen long order = _n",
        "quietly summarize order if battery_mw >= 100",
        "local f = r(min)",
        "display \"first_fleet_year=\" year[`f']",
        "display \"premium_first_fleet=\" %9.4f premium_usd_mwh[`f']",
        "display \"change_from_first_fleet=\" %9.4f premium_usd_mwh[_N] - premium_usd_mwh[`f']",
        "egen double top = max(premium_usd_mwh)",
        "quietly summarize year if premium_usd_mwh == top",
        'display "premium_peak_year=" r(min)',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's rows BW37 and BW39): one word turned; BW37 (1): the evening premium is not the morning's
AVOID = tuple(globals().get("AVOID", ())) + ("morning", "midday", "overnight")
