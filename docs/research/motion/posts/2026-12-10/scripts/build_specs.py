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


if __name__ == "__main__":
    pjm()
    coal()
    christmas()
    dominion()
