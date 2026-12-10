"""Chain 835: the render specs of the posts of 10 December 2026, written from the data files (never typed by hand).

Reads docs/research/motion/posts/2026-12-10/data/*.csv (written by build_data.py) and writes
motion/specs/posts/2026-12-10/<post>_<a|b>.json. Every printed figure is rounded half up from the data file's digits.
Usage: python build_specs.py
"""
import csv
import json
import os
from decimal import ROUND_HALF_UP, Decimal

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "..", ".."))
SPECS = os.path.join(REPO, "motion", "specs", "posts", "2026-12-10")


def rows(name):
    with open(os.path.join(DATA, name + ".csv"), encoding="utf-8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


def r1(x, nd=1):
    q = Decimal(1).scaleb(-nd)
    return str(Decimal(str(x)).quantize(q, rounding=ROUND_HALF_UP))


def signed(x, nd=1):
    s = r1(x, nd)
    return s if s.startswith("-") else "+" + s


BASE = {"width": 1080, "height": 1350, "frames": 300}


def save(spec):
    os.makedirs(SPECS, exist_ok=True)
    path = os.path.join(SPECS, f"{spec['post']}_{spec['option']}.json")
    spec["id"] = f"{spec['post']}_{spec['option']}"
    with open(path, "w", encoding="utf-8") as fh:
        json.dump({**BASE, **spec}, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    print("written", path)


def pjm():
    d = {r["state"]: r for r in rows("pjm_prices")}
    pj, re_ = d["PJM8"], d["REST"]
    assert pj["members"] == "DC DE MD NJ OH PA VA WV", pj["members"]
    n_rest = len(re_["members"].split())
    title = "Household electricity prices, PJM states vs the rest of the US"
    source = (f"Source: EIA Form 861M via ERW (eia_retail_electricity_prices, eia_retail_sales_monthly). Residential price, "
              f"January to September, weighted by sales. PJM states: DC, DE, MD, NJ, OH, PA, VA, WV. Others: {n_rest} states (CO and NM lack months).")
    c = lambda r, y: float(r[f"usd_mwh_{y}"]) / 10              # USD/MWh to cents/kWh
    save({
        "post": "pjm_household_prices", "option": "a", "type": "slope", "title": title, "titleLines": 2, "source": source,
        "unit": "¢/kWh",
        "legend": [{"label": "PJM states and DC", "kind": "line", "tone": "cardinal"}, {"label": f"Other {n_rest} states", "kind": "line", "tone": "mark"}],
        "periods": ["Jan to Sep 2025", "Jan to Sep 2026"], "yMax": 21,
        "yTicks": [{"v": v, "label": str(v)} for v in (0, 5, 10, 15, 20)],
        "series": [
            {"name": "PJM", "tone": "cardinal", "values": [c(pj, 2025), c(pj, 2026)], "first": r1(c(pj, 2025)) + "¢", "last": r1(c(pj, 2026)) + "¢", "change": signed(pj["pct_2026_vs_2025"]) + "%"},
            {"name": "Other", "tone": "mark", "values": [c(re_, 2025), c(re_, 2026)], "first": r1(c(re_, 2025)) + "¢", "last": r1(c(re_, 2026)) + "¢", "change": signed(re_["pct_2026_vs_2025"]) + "%"},
        ],
    })
    pjm8 = pj["members"].split()
    others = re_["members"].split()
    dots_p = [{"id": s, "value": float(d[s]["pct_2026_vs_2025"])} for s in pjm8]
    hi = max(dots_p, key=lambda x: x["value"]); lo = min(dots_p, key=lambda x: x["value"])
    hi["label"], lo["label"] = hi["id"], lo["id"]
    save({
        "post": "pjm_household_prices", "option": "b", "type": "strip", "title": title, "titleLines": 2, "source": source,
        "unit": "% change, 2026 vs 2025",
        "legend": [{"label": "PJM state", "kind": "dot", "tone": "cardinal"}, {"label": "Other state", "kind": "dot", "tone": "mark"}, {"label": "All combined", "kind": "line", "tone": "ink"}],
        "xMin": -12, "xMax": 20,
        "xTicks": [{"v": -10, "label": "-10%"}, {"v": 0, "label": "0"}, {"v": 10, "label": "+10%"}, {"v": 20, "label": "+20%"}],
        "rows": [
            {"name": "PJM states", "tone": "cardinal", "combined": float(pj["pct_2026_vs_2025"]), "combinedText": signed(pj["pct_2026_vs_2025"]) + "%", "dots": dots_p},
            {"name": "Other states", "tone": "mark", "combined": float(re_["pct_2026_vs_2025"]), "combinedText": signed(re_["pct_2026_vs_2025"]) + "%",
             "dots": [{"id": s, "value": float(d[s]["pct_2026_vs_2025"])} for s in others]},
        ],
    })


def coal():
    rs = rows("coal")
    assert rs[-1]["year"] == "2026" and rs[-1]["through"] == "2026-10"
    gw = [(int(r["year"]), float(r["coal_retired_mw"]) / 1000) for r in rs]
    label_years = {2015, 2022, 2025, 2026}
    title = "Coal power capacity retired in the US, by year"
    source = ("Source: EIA-860M, retired generators, via ERW (eia860m_retired_generators_all, vintage August 2026, for 2012 to 2024; "
              "eia860m_retired_generators, vintage October 2026, for 2025 and 2026). Nameplate capacity. 2026 is January to October.")
    legend = [{"label": "Retired that year", "kind": "box", "tone": "mark"}, {"label": "2026, January to October", "kind": "box", "tone": "cardinal"}]
    save({
        "post": "coal_retirements", "option": "a", "type": "columns10", "title": title, "titleLines": 2, "source": source,
        "unit": "GW", "legend": legend, "yMax": 17, "highlight": len(gw) - 1,
        "rows": [{"label": str(y), "value": v, "display": ("0" if v == 0 else r1(v)), "showLabel": y in label_years} for y, v in gw],
    })
    save({
        "post": "coal_retirements", "option": "b", "type": "area10", "title": title, "titleLines": 2, "source": source,
        "unit": "GW", "legend": [{"label": "Retired that year", "kind": "box", "tone": "fill"}, {"label": "2026, January to October", "kind": "dot", "tone": "cardinal"}],
        "yMax": 17, "yTicks": [{"v": v, "label": str(v)} for v in (0, 5, 10, 15)], "xTicks": [2012, 2016, 2020, 2024, 2026],
        "points": [{"year": y, "value": v, "display": ("0" if v == 0 else r1(v)), "showLabel": y in label_years} for y, v in gw],
    })


def christmas():
    days = rows("christmas_dec2025_days")
    assert len(days) == 31 and days[24]["day"].startswith("2025-12-25")
    yr = {int(r["year"]): r for r in rows("christmas")}
    x = yr[2025]
    vals = [float(r["demand_mwh"]) / 1e6 for r in days]
    xmas = vals[24]
    ref = float(x["weekday_1_20_mean_mwh"]) / 1e6
    pct = float(x["pct_vs_weekdays"])
    lowest_years = [str(y) for y, r in sorted(yr.items()) if r["rank_in_december_low_to_high"] == "1"]
    assert x["rank_in_december_low_to_high"] == "1"
    title = "US electricity demand by day, December 2025"
    source = ("Source: EIA Form 930 (Hourly Electric Grid Monitor), daily demand of the Lower 48, via ERW (eia930_daily_demand); days in Eastern time. "
              f"Christmas was December's lowest day in {', '.join(lowest_years[:-1])} and {lowest_years[-1]}.")
    save({
        "post": "christmas_demand", "option": "a", "type": "dayline", "title": title, "titleLines": 2, "source": source,
        "unit": "TWh/day",
        "legend": [{"label": "Lower 48", "kind": "line", "tone": "mark"}, {"label": "Weekdays, Dec 1 to 20", "kind": "dash", "tone": "ink"}],
        "days": vals, "yMax": 15, "yTicks": [{"v": v, "label": str(v)} for v in (0, 5, 10, 15)],
        "xTicks": [{"i": 0, "label": "Dec 1"}, {"i": 7, "label": "8"}, {"i": 14, "label": "15"}, {"i": 24, "label": "25"}, {"i": 30, "label": "31"}],
        "ref": {"value": ref, "text": r1(ref), "at": 20},
        "mark": {"i": 24, "text": r1(xmas), "sub": f"Christmas, {r1(abs(pct), 0)}% lower"},
    })
    save({
        "post": "christmas_demand", "option": "b", "type": "calendar", "title": title, "titleLines": 2, "source": source,
        "unit": "TWh/day",
        "legend": [{"label": f"{r1(min(vals))}|{r1(max(vals))}", "kind": "scale", "tone": "ink"}, {"label": "Christmas Day", "kind": "box", "tone": "cardinal"}],
        "firstWeekday": 1, "weekdays": ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"],
        "days": vals, "lo": min(vals), "hi": max(vals), "mark": {"i": 24, "text": r1(xmas)}, "scaleLo": r1(min(vals)), "scaleHi": r1(max(vals)),
    })


def dominion():
    rs = rows("dominion")
    assert [r["year"] for r in rs] == [str(y) for y in range(2019, 2027)]
    lv = [(r["year"], float(r["mean_mw"])) for r in rs]
    first, last = lv[0][1], lv[-1][1]
    pct = float(rs[-1]["pct_vs_2019"])
    dropped = sum(int(r["hours_dropped"]) for r in rs)
    commas = lambda v: f"{int(Decimal(str(v)).quantize(Decimal(1), rounding=ROUND_HALF_UP)):,}"
    title = "Average power demand in Dominion Energy’s grid zone"
    source = ("Source: EIA Form 930, demand by subregion, via ERW (eia930_subba_demand_hourly, PJM zone DOM: most of Virginia and northeastern North Carolina). Average hourly demand, "
              f"January 1 to November 26 of each year; {dropped} impossible hours in 2021 (over a billion MW) left out.")
    save({
        "post": "dominion_demand", "option": "a", "type": "steps10", "title": title, "titleLines": 2, "source": source,
        "unit": "MW", "legend": [{"label": "Change from the year before", "kind": "box", "tone": "mark"}, {"label": "Added since 2019", "kind": "box", "tone": "cardinal"}],
        "levels": [{"label": y, "value": v} for y, v in lv], "yMax": 18000,
        "yTicks": [{"v": v, "label": f"{v:,}"} for v in (0, 5000, 10000, 15000)],
        "firstText": commas(first), "lastText": commas(last), "addText": signed(pct, 0) + "%",
    })
    save({
        "post": "dominion_demand", "option": "b", "type": "squares10", "title": title, "titleLines": 2,
        "source": source.replace("left out.", "left out. Areas in proportion."),
        "unit": "MW, average hour", "legend": [{"label": lv[0][0], "kind": "box", "tone": "mark"}, {"label": lv[-1][0], "kind": "box", "tone": "cardinal"}],
        "a": {"label": lv[0][0], "value": first, "text": commas(first)},
        "b": {"label": lv[-1][0], "value": last, "text": commas(last)},
        "changeText": signed(pct, 0) + "%",
    })


def gasoline():
    rs = rows("gasoline")
    wk = [(r["week"], Decimal(r["usd_gal"])) for r in rs]
    ch = [(wk[i][0], (wk[i][1] - wk[i - 1][1]) * 100) for i in range(1, len(wk))]      # cents a gallon, on the week
    run = 0
    for _, c in reversed(ch):
        if c < 0:
            run += 1
        else:
            break
    show = [(w, c) for w, c in ch if w >= "2026-06-01"]
    n = len(show)
    start = wk[-1 - run][1]                       # the level before the run's first decline
    fall = start - wk[-1][1]
    assert run == 11 and str(start) == "4.478" and str(wk[-1][1]) == "3.464", (run, start, wk[-1])
    month = {"06": "Jun", "07": "Jul", "08": "Aug", "09": "Sep", "10": "Oct", "11": "Nov", "12": "Dec"}
    xl, seen = [], set()
    for i, (w, _) in enumerate(show):
        if w[5:7] not in seen:
            seen.add(w[5:7])
            xl.append({"i": i, "text": month[w[5:7]]})
    src = ("Source: EIA, Gasoline and Diesel Fuel Update, via ERW (eia_retail_fuel_prices). US average retail price, "
           "regular gasoline, all formulations; weekly, the Monday EIA reports.")
    save({
        "post": "gasoline_streak", "option": "a", "type": "changes10", "title": "Weekly change in the US gasoline price",
        "titleLines": 2, "source": src + " Weeks of 1 June to 7 December 2026.",
        "unit": "¢/gal, on the week", "legend": [{"label": f"The {run} weeks in a row", "kind": "box", "tone": "cardinal"}, {"label": "Earlier weeks", "kind": "box", "tone": "mark"}],
        "weeks": [{"week": w, "value": float(c), "hi": i >= n - run} for i, (w, c) in enumerate(show)],
        "yMin": -25, "yMax": 30, "yTicks": [{"v": v, "label": (f"+{v}" if v > 0 else str(v))} for v in (-20, -10, 0, 10, 20)],
        "xLabels": xl, "runText": f"{run} weekly declines in a row", "runSub": f"-${r1(fall, 2)} a gallon",
    })
    p = {r["fuel"]: r for r in rows("pump")}
    cols = []
    for fuel, label in (("regular_gasoline", "Regular gasoline"), ("diesel", "Diesel")):
        r = p[fuel]
        a, s, nw = Decimal(r["2025-12-08"]), Decimal(r["2026-09-21"]), Decimal(r["2026-12-07"])
        cols.append({"label": label, "ago": float(a), "sep": float(s), "now": float(nw),
                     "agoText": "$" + r1(a, 2), "sepText": "$" + r1(s, 2), "nowText": "$" + r1(nw, 2), "dropText": "-$" + r1(s - nw, 2)})
    save({
        "post": "gasoline_streak", "option": "b", "type": "drop10", "title": "US pump prices: a year ago, September and now",
        "titleLines": 2, "source": src.replace("regular gasoline, all formulations", "regular gasoline (all formulations) and on-highway diesel")
        + " 21 September 2026 was gasoline's last weekly rise before the declines.",
        "unit": "$/gal", "legend": [{"label": "8 Dec 2025", "kind": "ring", "tone": "mark"}, {"label": "21 Sep", "kind": "dot", "tone": "mark"}, {"label": "7 Dec", "kind": "dot", "tone": "cardinal"}],
        "cols": cols, "yMax": 7, "yTicks": [{"v": v, "label": f"${v}"} for v in range(0, 8)],
    })


def batteries():
    pr = rows("battery_profile")
    assert [int(r["hour_cst"]) for r in pr] == list(range(24)) and all(r["days"] == "30" for r in pr)
    vals = [float(r["mean_mw"]) for r in pr]
    lo, hi = vals.index(min(vals)), vals.index(max(vals))
    commas = lambda v: f"{int(Decimal(str(v)).quantize(Decimal(1), rounding=ROUND_HALF_UP)):,}"
    clock = lambda h: f"{(h % 12) or 12} {'am' if h < 12 else 'pm'}"
    span = lambda h: f"{(h % 12) or 12} to {((h + 1) % 12) or 12} {'am' if h + 1 < 12 or h + 1 == 24 else 'pm'}"
    src = ("Source: EIA Form 930 via ERW (eia930_all_storage, ERCOT, battery net generation). Central standard time. "
           "EIA counts ERCOT's charging, as negative, from December 2025; the hours shown are net.")
    save({
        "post": "texas_batteries", "option": "a", "type": "tide24", "title": "Texas grid batteries on an average November day",
        "titleLines": 2, "source": src + " Average of the 30 days of November 2026, by hour.",
        "unit": "MW", "legend": [{"label": "Discharging", "kind": "box", "tone": "cardinal"}, {"label": "Charging", "kind": "box", "tone": "mark"}],
        "values": vals, "yMin": -7000, "yMax": 7000,
        "yTicks": [{"v": v, "label": (f"+{v:,}" if v > 0 else f"{v:,}")} for v in (-6000, -4000, -2000, 0, 2000, 4000, 6000)],
        "xLabels": [{"h": h, "text": clock(h) if h != 12 else "noon"} for h in (0, 6, 12, 18)],
        "hiAt": hi, "hiText": "+" + commas(vals[hi]), "hiSub": span(hi),
        "loAt": lo, "loText": commas(vals[lo]), "loSub": span(lo),
    })
    mx = rows("battery_max")
    assert [r["year"] for r in mx] == ["2024", "2025", "2026"]
    save({
        "post": "texas_batteries", "option": "b", "type": "hbars10", "title": "Texas grid batteries’ highest hour, November 6 to 30",
        "titleLines": 2, "source": src + " Highest hour of November 6 to 30 in each year (the table's 2024 begins on November 6).",
        "unit": "MW", "legend": [{"label": "2026", "kind": "box", "tone": "cardinal"}, {"label": "Earlier years", "kind": "box", "tone": "mark"}],
        "bars": [{"label": r["year"], "value": float(r["max_mw"]), "text": commas(r["max_mw"]), "hi": r["year"] == "2026"} for r in mx],
        "xMax": 10000, "xTicks": [{"v": v, "label": f"{v:,}"} for v in (0, 5000, 10000)],
    })


def campbell():
    ms = rows("campbell_monthly")
    assert [r["month"] for r in ms] == [f"2025-{m:02d}" for m in range(1, 13)]
    gwh = [Decimal(r["net_mwh"]) / 1000 for r in ms]
    before, after = sum(gwh[:5]), sum(gwh[5:])
    share = after / (before + after) * 100
    commas = lambda v: f"{int(Decimal(str(v)).quantize(Decimal(1), rounding=ROUND_HALF_UP)):,}"
    assert commas(after) == "3,645" and commas(before) == "4,024", (after, before)
    mon = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    src = ("Source: EIA Form 923 via ERW (eia923_plant_fuel_monthly, plant 1710, 2025 final). Net generation, all fuels. "
           "DOE Order No. 202-25-3 (May 23, 2025) kept the plant open past its planned May 31, 2025 retirement.")
    save({
        "post": "campbell_coal", "option": "a", "type": "lollipop10", "title": "Michigan’s J.H. Campbell coal plant, power by month",
        "titleLines": 2, "source": src,
        "unit": "GWh", "legend": [{"label": "Before the planned closing", "kind": "dot", "tone": "mark"}, {"label": "After", "kind": "dot", "tone": "cardinal"}],
        "months": [{"label": mon[i], "value": float(v), "hi": i >= 5} for i, v in enumerate(gwh)],
        "yMax": 1100, "yTicks": [{"v": v, "label": f"{v:,}"} for v in (0, 250, 500, 750, 1000)],
        "cutAfter": 4, "cutText": "Due to retire May 31", "cutSub": "DOE order to stay open, May 23",
        "groupText": f"{commas(after)} GWh", "groupSub": "June to December",
    })
    per = 50
    nb, na = int((before / per).quantize(Decimal(1), rounding=ROUND_HALF_UP)), int((after / per).quantize(Decimal(1), rounding=ROUND_HALF_UP))
    save({
        "post": "campbell_coal", "option": "b", "type": "waffle10", "title": "J.H. Campbell coal plant’s 2025 power, split at May 31",
        "titleLines": 2, "source": src + f" One square is {per} GWh, rounded to the nearest square.",
        "unit": f"1 square = {per} GWh", "legend": [{"label": f"Jan to May: {commas(before)} GWh", "kind": "box", "tone": "mark"}, {"label": f"Jun to Dec: {commas(after)} GWh", "kind": "box", "tone": "cardinal"}],
        "nBefore": nb, "nAfter": na, "bigText": f"{r1(share, 0)}%", "bigSub": "of its 2025 power came after the date it was due to retire",
    })


if __name__ == "__main__":
    pjm()
    coal()
    christmas()
    dominion()
    gasoline()
    batteries()
    campbell()
