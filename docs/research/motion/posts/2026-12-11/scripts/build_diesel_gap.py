"""Chain 850 (10 December 2026): the data file and the film spec of "diesel against gasoline".

Reads the ERW table eia_retail_fuel_prices (EIA, Gasoline and Diesel Fuel Update, weekly, US average, dollars a gallon)
and writes, beside this script's parent folder:

  data/diesel_gap_weekly.csv      every week both prices exist: date, regular gasoline, diesel, diesel minus gasoline
  ../../../../../motion/specs/posts/2026-12-11/diesel_gap.json   the spec motion/render_film.mjs renders

Every figure printed on the film is computed here from the table's rows and asserted against the hand check
(docs/reviews/research-standard-2026-12-10.md). Nothing is typed in by hand except the words.

usage: python build_diesel_gap.py <path to eia_retail_fuel_prices.csv>
"""
import csv
import json
import os
import statistics
import sys
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

HERE = os.path.dirname(os.path.abspath(__file__))
POST = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(POST, "..", "..", "..", "..", ".."))
REG, DSL = "eia:EMM_EPMR_PTE_NUS_DPG", "eia:EMD_EPD2D_PTE_NUS_DPG"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
FIRST_SHOWN = date(2019, 1, 1)          # the film shows whole years from January 2019


def read(path):
    """{series: {date: price}} from the table; header lines are skipped by count, not by pandas' comment=."""
    out = {REG: {}, DSL: {}}
    with open(path, encoding="utf-8", newline="") as fh:
        lines = fh.readlines()
    k = 0
    while lines[k].startswith("#"):
        k += 1
    for row in csv.DictReader(lines[k:]):
        if row["entity"] in out and row["variable"] == "retail_price":
            assert row["unit"] == "USD/gal", row
            y, m, d = (int(x) for x in row["ts_utc"][:10].split("-"))
            out[row["entity"]][date(y, m, d)] = float(row["value"])
    return out, lines[:k]


def cents(dollars):
    """Dollars to whole cents, halves rounded up (0.725 is 73 cents), from the table's three decimals."""
    return int((Decimal("%.3f" % dollars) * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def main():
    table = sys.argv[1]
    data, header = read(table)
    weeks = sorted(set(data[REG]) & set(data[DSL]))
    rows = [(w, data[REG][w], data[DSL][w], round(data[DSL][w] - data[REG][w], 3)) for w in weeks]
    newest = rows[-1]
    by_date = {r[0]: r for r in rows}

    # the hand check's figures, asserted (a changed table stops the build)
    assert newest[0] == date(2026, 12, 7) and newest[1] == 3.464 and newest[2] == 5.286 and newest[3] == 1.822, newest
    year_ago = by_date[date(2025, 12, 8)]
    assert year_ago[3] == 0.725, year_ago
    before = [r for r in rows if r[0] < date(2026, 1, 1)]
    old_high = max(before, key=lambda r: r[3])
    assert old_high[0] == date(2022, 11, 28) and old_high[3] == 1.607, old_high
    peak = max(rows, key=lambda r: r[3])
    assert peak[0] == date(2026, 11, 2) and peak[3] == 2.139, peak
    median_before = statistics.median(r[3] for r in before)
    median_all = statistics.median(r[3] for r in rows)
    above_old = [r for r in rows if r[3] > old_high[3]]
    assert all(r[0].year == 2026 for r in above_old)

    os.makedirs(os.path.join(POST, "data"), exist_ok=True)
    out_csv = os.path.join(POST, "data", "diesel_gap_weekly.csv")
    with open(out_csv, "w", encoding="utf-8", newline="") as fh:
        fh.write("# Energy Research Warehouse (ERW), chain 850: US average retail prices of regular gasoline and No 2 diesel, weekly, and their difference\n")
        fh.write("# Source: EIA, Gasoline and Diesel Fuel Update, https://www.eia.gov/dnav/pet/pet_pri_gnd_dcus_nus_w.htm, by the ERW table eia_retail_fuel_prices (series %s and %s)\n" % (REG, DSL))
        fh.write("# The table's own retrieval line: %s\n" % next(h for h in header if "Retrieved" in h).lstrip("# ").strip())
        fh.write("# Every week both series hold, %s to %s: %d weeks. Dollars a gallon, as EIA printed them (not adjusted for inflation).\n" % (rows[0][0], newest[0], len(rows)))
        fh.write("week,regular_gasoline_usd_gal,diesel_usd_gal,diesel_minus_gasoline_usd_gal\n")
        for r in rows:
            fh.write("%s,%.3f,%.3f,%.3f\n" % r)

    shown = [r for r in rows if r[0] >= FIRST_SHOWN]
    idx = {r[0]: i for i, r in enumerate(shown)}
    say = lambda d: "%d %s %d" % (d.day, MONTHS[d.month - 1], d.year)
    x_ticks = []
    for yr in range(FIRST_SHOWN.year, newest[0].year + 1):
        first = next(i for i, r in enumerate(shown) if r[0].year == yr)
        x_ticks.append({"i": first, "label": str(yr)})
    spec = {
        "id": "diesel_gap", "kind": "run", "width": 1080, "height": 1080, "frames": 300,
        "title": "Diesel now costs $%.2f a gallon more than gasoline" % newest[3], "titleLines": 2,
        "source": "Source: EIA, Gasoline and Diesel Fuel Update, via ERW (eia_retail_fuel_prices). US average pump prices, weekly, "
                  "regular gasoline and diesel, January 2019 to %s. Not adjusted for inflation." % say(newest[0]),
        "x": [say(r[0]) for r in shown],
        "xTicks": x_ticks,
        "yMax": 7, "yTicks": [{"v": 0, "label": "$0"}, {"v": 2, "label": "$2"}, {"v": 4, "label": "$4"}, {"v": 6, "label": "$6"}],
        "series": [
            {"name": "Diesel", "tone": "cardinal", "values": [r[2] for r in shown]},
            {"name": "Regular gasoline", "tone": "mark", "values": [r[1] for r in shown]},
        ],
        "ticker": {"prefix": "+$", "decimals": 2, "suffix": "", "series": 0, "diff": True,
                   "words": "what a gallon of diesel costs\nover a gallon of gasoline"},
        "notes": [
            {"i": idx[date(2019, 6, 3)], "series": 0, "at": "plot", "px": 0.09, "py": 0.2, "anchor": "left",
             "text": ["Usual gap before 2026:", "%d cents" % cents(median_before)]},
            {"i": idx[old_high[0]], "series": 0, "at": "plot", "px": 0.56, "py": 0.085, "anchor": "center",
             "text": ["%s %d: +$%.2f," % (MONTHS[old_high[0].month - 1], old_high[0].year, old_high[3]), "the widest before 2026"]},
            {"i": idx[year_ago[0]], "series": 0, "at": "plot", "px": 0.80, "py": 0.33, "anchor": "center",
             "text": ["A year ago:", "+%d cents" % cents(year_ago[3])]},
        ],
        "endWords": ["%s:" % say(newest[0]), "diesel $%.2f, gasoline $%.2f" % (newest[2], newest[1])],
        "endAt": {"px": 0.985, "py": 0.80},
        # Instagram Reels: the tall frame holds a second panel, the gap alone, under the two prices
        "shapes": {"ig": {
            "safeTop": 0, "safeBottom": 190, "scale": 1.1, "tickerScale": 1.08, "titleLines": 2,
            "ticker": {"prefix": "+$", "decimals": 2, "suffix": "", "series": 0, "diff": True,
                       "words": "more for a gallon of diesel\nthan for a gallon of gasoline"},
            "gapPanel": {"split": 0.54, "yMax": 2.4, "words": "The gap alone: diesel minus gasoline",
                         "yTicks": [{"v": 0, "label": "$0"}, {"v": 1, "label": "$1"}, {"v": 2, "label": "$2"}]},
            "notes": [
                {"i": idx[date(2019, 6, 3)], "series": 0, "panel": "gap", "at": "plot", "px": 0.09, "py": 0.52, "anchor": "left",
                 "text": ["Usual gap before 2026:", "%d cents" % cents(median_before)]},
                {"i": idx[date(2019, 6, 3)], "series": 0, "at": "plot", "px": 0.09, "py": 0.2, "anchor": "left",
                 "text": ["US average pump prices,", "dollars a gallon"]},
                {"i": idx[year_ago[0]], "series": 0, "at": "plot", "px": 0.80, "py": 0.33, "anchor": "center",
                 "text": ["A year ago:", "+%d cents" % cents(year_ago[3])]},
                {"i": idx[old_high[0]], "series": 0, "panel": "gap", "at": "plot", "px": 0.50, "py": 0.21, "anchor": "center",
                 "text": ["%s %d: +$%.2f," % (MONTHS[old_high[0].month - 1], old_high[0].year, old_high[3]), "the widest before 2026"]},
            ],
        }},
        "facts": {
            "newest_week": str(newest[0]), "regular": newest[1], "diesel": newest[2], "gap": newest[3],
            "gap_a_year_ago": year_ago[3], "year_ago_week": str(year_ago[0]),
            "largest_gap_before_2026": old_high[3], "largest_gap_before_2026_week": str(old_high[0]),
            "largest_gap": peak[3], "largest_gap_week": str(peak[0]),
            "weeks_above_the_old_high": len(above_old), "first_week_above": str(above_old[0][0]),
            "median_gap_before_2026": round(median_before, 3), "median_gap_all_weeks": round(median_all, 3),
            "weeks": len(rows), "first_week": str(rows[0][0]),
        },
    }
    spec_dir = os.path.join(ROOT, "motion", "specs", "posts", "2026-12-11")
    os.makedirs(spec_dir, exist_ok=True)
    with open(os.path.join(spec_dir, "diesel_gap.json"), "w", encoding="utf-8") as fh:
        json.dump(spec, fh, indent=1)
    print(json.dumps(spec["facts"], indent=1))
    print("wrote", out_csv, "and", os.path.join(spec_dir, "diesel_gap.json"), "with", len(shown), "weeks shown")


if __name__ == "__main__":
    main()
