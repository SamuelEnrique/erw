"""Chain 865 (11 December 2026): the drive home. What a 15-gallon fill of regular gasoline costs in the same week of
December each year, 2016 to 2026.

Reads the ERW table eia_retail_fuel_prices (EIA, Gasoline and Diesel Fuel Update; series eia:EMM_EPMR_PTE_NUS_DPG, US
regular gasoline, all formulations, dollars a gallon, weekly, ts_utc the Monday EIA dates the week by). For each year the
week is the Monday from 4 to 10 December (one each year: 7 December 2026, 8 December 2025, ...). A fill is 15 gallons
times that week's price: the 15 is a round tank size, an assumption stated on the film, not a measured figure.
Second route: the script also reads the same rows a second way (a plain text scan for the series and the date, not the
CSV reader) and stops unless both give the same price for every year.
Writes ../data/tank_december.csv and motion/specs/posts/2026-12-18/tank.json (kind "bars" of motion/src/PostFilm.tsx).
usage: build_tank.py <path to eia_retail_fuel_prices.csv>   (run from the repository root)
"""
import csv
import datetime as dt
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data", "tank_december.csv")
OUT = os.path.join(HERE, "..", "..", "..", "..", "..", "..", "motion", "specs", "posts", "2026-12-18", "tank.json")
SERIES = "eia:EMM_EPMR_PTE_NUS_DPG"
YEARS = list(range(2016, 2027))
GALLONS = 15


def week(y):
    for d in range(4, 11):
        day = dt.date(y, 12, d)
        if day.weekday() == 0:
            return day.isoformat()
    raise AssertionError(y)


def main():
    table = sys.argv[1]
    want = {week(y): y for y in YEARS}
    retrieved = ""
    lines = []
    with io.open(table, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#"):
                if line.startswith("# Retrieved:") and not retrieved:
                    retrieved = line[2:].strip()
                continue
            lines.append(line)
    # route 1: the CSV reader
    p1 = {}
    for r in csv.DictReader(lines):
        if r["entity"] == SERIES and r["variable"] == "retail_price" and r["ts_utc"][:10] in want:
            assert r["unit"] == "USD/gal", r["unit"]
            p1[want[r["ts_utc"][:10]]] = float(r["value"])
    # route 2: a text scan of the same lines
    p2 = {}
    for line in lines:
        if line.startswith(SERIES + ",retail_price,"):
            f = line.split(",")
            if f[2][:10] in want:
                p2[want[f[2][:10]]] = float(f[3])
    assert sorted(p1) == YEARS and p1 == p2, (sorted(p1), p1, p2)
    fill = {y: GALLONS * p1[y] for y in YEARS}
    more = fill[2026] - fill[2025]
    assert 7.5 < more < 8.0, more

    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    with io.open(DATA, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# Energy Research Warehouse (ERW), chain 865: what 15 gallons of regular gasoline cost in the same week of December, 2016 to 2026 (the Monday from 4 to 10 December)\n")
        fh.write("# Source: EIA, Gasoline and Diesel Fuel Update, US regular gasoline, all formulations (series %s), by the ERW table eia_retail_fuel_prices; the table's own line: %s\n" % (SERIES, retrieved))
        fh.write("# Dollars as EIA printed them, not adjusted for inflation. 15 gallons is a round tank size, an assumption, not a measured figure.\n")
        fh.write("year,week,usd_per_gallon,usd_15_gallons\n")
        for y in YEARS:
            fh.write("%d,%s,%.3f,%.2f\n" % (y, week(y), p1[y], fill[y]))

    rows = []
    for y in YEARS:
        rows.append({"label": str(y), "name": "the week of %s" % dt.date.fromisoformat(week(y)).strftime("%-d %b %Y") if os.name != "nt" else "the week of %d %s %d" % (int(week(y)[8:]), dt.date.fromisoformat(week(y)).strftime("%b"), y),
                     "value": round(fill[y], 2), "display": "$%.0f" % fill[y], "tone": "cardinal" if y == 2026 else "mark", "tick": True})
    spec = {
        "id": "tank", "kind": "bars", "frames": 300,
        "title": "Filling up for the drive home costs about $%.0f, nearly $%.0f more than a year ago" % (fill[2026], more),
        "titleLines": 3,
        "source": "Source: EIA, Gasoline and Diesel Fuel Update, via ERW (eia_retail_fuel_prices). US average price of regular gasoline, the week of 4 to 10 December each year, times 15 gallons. Not adjusted for inflation.",
        "lead": 2, "yMax": 60,
        "yTicks": [{"v": 0, "label": "$0"}, {"v": 20, "label": "$20"}, {"v": 40, "label": "$40"}, {"v": 60, "label": "$60"}],
        "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "for 15 gallons of regular gasoline\nin the same week of December"},
        "rows": rows,
        "shapes": {"ig": {"yMax": 52.5, "yTicks": [{"v": 0, "label": "$0"}, {"v": 25, "label": "$25"}, {"v": 50, "label": "$50"}], "safeTop": 0, "safeBottom": 140, "scale": 1.15, "titleLines": 3, "tickerScale": 1.1,
                          "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "for 15 gallons of regular\ngasoline, the same week\nof December"}}},
        "facts": {"fill_2026": round(fill[2026], 2), "fill_2025": round(fill[2025], 2), "more": round(more, 2), "price_2026": p1[2026], "price_2025": p1[2025],
                  "highest_year": max(YEARS, key=lambda y: fill[y])},
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with io.open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(spec, fh, indent=1)
        fh.write("\n")
    print(" ".join("%d $%.2f" % (y, fill[y]) for y in YEARS), "| more", round(more, 2))


if __name__ == "__main__":
    main()
