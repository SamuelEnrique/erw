"""Chain 880 (11 December 2026): Christmas is not America's quietest day for electricity; Easter Sunday usually is.

Reads the ERW table eia930_daily_demand (EIA-930 daily demand, entity eia930:US48, variable demand_mwh, one row a day,
the day as EIA dates it in Eastern time), 2019 to 2025. For each full year: the day with the least electricity drawn
from the grid, and Christmas Day's rank (1 = the quietest day of the year). The film draws 2025, day by day.

Two routes: the quietest days and Christmas's rank must be the ones the answering subagent found by its own scripts on
11 December 2026 (runs/c880/answers/g1, answer to Q3, copied in SECOND_ROUTE below; its own second route summed every
grid operator's hourly demand). Easter dates are computed (Western Easter, the anonymous Gregorian algorithm) and checked
against python-dateutil when it is installed.
Writes ../data/us48_daily_2025.csv and motion/specs/posts/2026-12-25/easter.json (kind "run" of motion/src/PostFilm.tsx).
usage: build_easter.py <path to eia930_daily_demand.csv>   (run from the repository root)
"""
import csv
import datetime as dt
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data", "us48_daily_2025.csv")
OUT = os.path.join(HERE, "..", "..", "..", "..", "..", "..", "motion", "specs", "posts", "2026-12-25", "easter.json")
YEARS = list(range(2019, 2026))
# the answer to Q3 (g1): each year's quietest day, and Christmas's rank in 2025
SECOND_ROUTE = {2019: "2019-04-21", 2020: "2020-04-05", 2021: "2021-04-04", 2022: "2022-10-30", 2023: "2023-04-09", 2024: "2024-03-31", 2025: "2025-04-20"}
CHRISTMAS_RANK_2025 = 23
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DAY = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def easter(y):
    a, b, c = y % 19, y // 100, y % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31
    day = ((h + l - 7 * m + 114) % 31) + 1
    return dt.date(y, month, day)


def main():
    table = sys.argv[1]
    retrieved, lines = "", []
    with io.open(table, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#"):
                if line.startswith("# Retrieved:") and not retrieved:
                    retrieved = line[2:].strip()
                continue
            lines.append(line)
    use = {}
    for r in csv.DictReader(lines):
        if r["entity"] == "eia930:US48" and r["variable"] == "demand_mwh" and r["ts_utc"][:4] in {str(y) for y in YEARS}:
            assert r["unit"] == "MWh" and r["x_timezone"] == "Eastern", (r["unit"], r["x_timezone"])
            d = dt.date.fromisoformat(r["ts_utc"][:10])
            assert d not in use, d
            use[d] = float(r["value"])
    try:
        from dateutil.easter import easter as du_easter
        assert all(du_easter(y) == easter(y) for y in YEARS)
    except ImportError:
        pass
    quiet, rank_xmas = {}, {}
    for y in YEARS:
        days = [d for d in use if d.year == y]
        assert len(days) == (366 if y % 4 == 0 else 365), (y, len(days))
        order = sorted(days, key=lambda d: use[d])
        quiet[y] = order[0].isoformat()
        rank_xmas[y] = order.index(dt.date(y, 12, 25)) + 1
    assert quiet == SECOND_ROUTE, quiet
    assert rank_xmas[2025] == CHRISTMAS_RANK_2025, rank_xmas
    easter_years = [y for y in YEARS if quiet[y] == easter(y).isoformat()]
    assert easter_years == [2019, 2021, 2023, 2024, 2025], easter_years

    d25 = sorted(d for d in use if d.year == 2025)
    vals = [round(use[d] / 1e6, 3) for d in d25]          # million MWh = billion kWh
    e25, x25 = d25.index(easter(2025)), d25.index(dt.date(2025, 12, 25))
    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    with io.open(DATA, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# Energy Research Warehouse (ERW), chain 880: electricity drawn from the grid each day of 2025, Lower 48 states, with each year's quietest day 2019 to 2025\n")
        fh.write("# Source: EIA-930 daily demand (entity eia930:US48), by the ERW table eia930_daily_demand; the table's own line: %s\n" % retrieved)
        fh.write("# Days as EIA dates them in Eastern time. Quietest day of each year: %s. Christmas's rank (1 = quietest): %s\n"
                 % ("; ".join("%d %s" % (y, quiet[y]) for y in YEARS), "; ".join("%d %d" % (y, rank_xmas[y]) for y in YEARS)))
        fh.write("day,mwh,billion_kwh\n")
        for d in d25:
            fh.write("%s,%.0f,%.3f\n" % (d.isoformat(), use[d], use[d] / 1e6))

    said = lambda d: "%s %d %s %d" % (DAY[d.weekday()], d.day, MON[d.month - 1], d.year)
    ticks = [{"i": d25.index(dt.date(2025, m, 1)), "label": MON[m - 1]} for m in (1, 3, 5, 7, 9, 11)]
    spec = {
        "id": "easter", "kind": "run", "frames": 300,
        "title": "Christmas is not America's quietest day for electricity. In five of the last seven years it was Easter Sunday",
        "titleLines": 3,
        "source": "Source: EIA-930 daily demand, via ERW (eia930_daily_demand). Electricity drawn from the grid each day, Lower 48 states, 2025; the quietest day of 2019 to 2025 from the same table. Days in Eastern time.",
        "x": [said(d) for d in d25], "xTicks": ticks,
        "runYMin": 8.0, "yMax": 16.0, "yTicks": [{"v": 8, "label": "8"}, {"v": 10, "label": "10"}, {"v": 12, "label": "12"}, {"v": 14, "label": "14 billion kWh"}, {"v": 16, "label": ""}],
        "series": [{"name": "2025", "tone": "cardinal", "values": vals}],
        "ticker": {"prefix": "", "decimals": 2, "suffix": "", "series": 0, "words": "billion kWh drawn from the grid,\nLower 48 states, on"},
        # a marker under each of the two days, then its words on one line (a plot note for Christmas, near the end, so it is
        # fully shown before the film stops: its position is the day's own, worked out from the axis)
        "notes": [{"i": e25, "series": 0, "text": ["▲"], "tone": "cardinal", "anchor": "center", "dy": 34},
                  {"i": e25, "series": 0, "text": ["Easter Sunday, 20 Apr: the quietest day of 2025"], "tone": "cardinal", "at": "plot", "px": 0.01, "py": 0.99, "anchor": "left"},
                  {"i": x25 - 14, "series": 0, "at": "plot", "px": round(x25 / (len(d25) - 1), 4), "py": round(1 - (vals[x25] - 8.0) / 8.0 + 0.085, 4), "anchor": "center", "text": ["▲"]},
                  {"i": x25 - 14, "series": 0, "at": "plot", "px": 0.985, "py": 0.99, "anchor": "right", "text": ["Christmas Day: the 23rd quietest"]}],
        "shapes": {"ig": {"safeTop": 0, "safeBottom": 190, "scale": 1.1, "titleLines": 4, "tickerScale": 1.05}},
        "facts": {"quietest": quiet, "christmas_rank": rank_xmas, "easter_years": easter_years, "easter_2025_mwh": use[easter(2025)], "christmas_2025_mwh": use[dt.date(2025, 12, 25)]},
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with io.open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(spec, fh, indent=1)
        fh.write("\n")
    print("quiet", quiet, "| christmas rank", rank_xmas, "| range 2025", min(vals), max(vals))


if __name__ == "__main__":
    main()
