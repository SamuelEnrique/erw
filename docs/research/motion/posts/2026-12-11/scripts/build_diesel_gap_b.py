"""Chain 850 (10 December 2026): the second cut of the diesel film, the point first.

Reads the weekly table the first builder wrote (data/diesel_gap_weekly.csv, itself from the ERW table
eia_retail_fuel_prices: EIA, Gasoline and Diesel Fuel Update) and writes the film's spec,
motion/specs/posts/2026-12-11/diesel_gap_b.json, for the "two" kind of motion/src/PostFilm.tsx:
the last twelve months of the gap first (drawn by 3.5 s), then every week since 1994 under it.

Nothing is fetched and nothing is filled in. The script stops if a figure checked by hand does not hold.
usage: build_diesel_gap_b.py   (run from the repository root)
"""
import csv
import io
import json
import os
import statistics
from datetime import date
from decimal import ROUND_HALF_UP, Decimal

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "data", "diesel_gap_weekly.csv")
OUT = os.path.join(HERE, "..", "..", "..", "..", "..", "..", "motion", "specs", "posts", "2026-12-11", "diesel_gap_b.json")
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def cents(x):
    return int((Decimal(str(x)) * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def day(d):
    return "%d %s %d" % (d.day, MONTHS[d.month - 1], d.year)


def month(d):
    return "%s %d" % (MONTHS[d.month - 1], d.year)


def main():
    rows = []
    with io.open(SRC, encoding="utf-8") as fh:
        body = [line for line in fh if not line.startswith("#")]
    for r in csv.DictReader(body):
        y, m, d = (int(x) for x in r["week"].split("-"))
        rows.append((date(y, m, d), float(r["regular_gasoline_usd_gal"]), float(r["diesel_usd_gal"]), float(r["diesel_minus_gasoline_usd_gal"])))
    rows.sort()
    assert len(rows) == 1708 and len({r[0] for r in rows}) == 1708, len(rows)
    by = {r[0]: r for r in rows}

    # the figures checked by hand against the rows (docs/reviews/research-standard-2026-12-10.md)
    last = rows[-1]
    assert last[0] == date(2026, 12, 7) and (last[1], last[2]) == (3.464, 5.286) and round(last[3], 3) == 1.822
    year_ago = by[date(2025, 12, 8)]
    assert round(year_ago[3], 3) == 0.725
    before = [r for r in rows if r[0].year < 2026]
    assert len(before) == 1659
    old_high = max(before, key=lambda r: r[3])
    assert old_high[0] == date(2022, 11, 28) and round(old_high[3], 3) == 1.607
    peak = max(rows, key=lambda r: r[3])
    assert peak[0] == date(2026, 11, 2) and round(peak[3], 3) == 2.139
    low = min(rows, key=lambda r: r[3])
    assert low[3] > -0.5, low                                  # the second panel's floor
    cheaper = [r for r in rows if r[3] < 0]                    # weeks when diesel was the cheaper fuel
    assert len(cheaper) == 322 and cheaper[-1][0].year == 2015 and sum(1 for r in cheaper if r[0].year <= 2004) == 270, len(cheaper)
    usual = statistics.median(r[3] for r in before)
    assert round(usual, 3) == 0.203, usual
    wider = [r for r in rows if r[3] > old_high[3]]
    assert len(wider) == 14 and wider[0][0] == date(2026, 9, 7) and all(r[0].year == 2026 for r in wider)

    year = [r for r in rows if r[0] >= year_ago[0]]            # 8 Dec 2025 to 7 Dec 2026
    assert len(year) == 53, len(year)
    yi = {r[0]: i for i, r in enumerate(year)}
    ai = {r[0]: i for i, r in enumerate(rows)}

    def first_week(seq, y, m=1):
        return next(i for i, r in enumerate(seq) if (r[0].year, r[0].month) >= (y, m))

    panel1 = {
        "words": "The last 12 months",
        "x": [day(r[0]) for r in year], "values": [round(r[3], 3) for r in year],
        "xTicks": [{"i": 0, "label": "Dec 2025", "anchor": "left"}]
        + [{"i": first_week(year, 2026, m), "label": "%s 2026" % MONTHS[m - 1]} for m in (3, 6, 9)]
        + [{"i": len(year) - 1, "label": "Dec 2026", "anchor": "right"}],
        "from": 0, "to": 105, "start": 0.04,
        "refLabel": "the usual gap, 1994 to 2025: %d cents" % cents(usual), "refAt": 0.30,
        "notes": [
            {"i": 1, "series": 0, "at": "plot", "px": 0.075, "py": 0.50, "anchor": "left", "text": ["A year ago:", "%d cents" % cents(year_ago[3])]},
            {"i": yi[peak[0]], "series": 0, "at": "plot", "px": 0.70, "py": 0.36, "anchor": "right",
             "text": ["%d %s: $%.2f," % (peak[0].day, MONTHS[peak[0].month - 1], peak[3]), "the widest since 1994"]},
        ],
    }
    panel2 = {
        "words": "Every week since 1994",
        "x": [month(r[0]) for r in rows], "values": [round(r[3], 3) for r in rows],
        "xTicks": [{"i": first_week(rows, y), "label": str(y)} for y in (1995, 2000, 2005, 2010, 2015, 2020, 2025)],
        "from": 105, "to": 225, "start": 0.0, "readout": True,
        "yMin": -0.5, "yTicks": [{"v": 0, "label": "$0"}, {"v": 1, "label": "$1"}, {"v": 2, "label": "$2"}],
        "notes": [
            {"i": ai[date(1999, 1, 4)], "series": 0, "at": "plot", "px": 0.09, "py": 0.50, "anchor": "left",
             "text": ["below $0: diesel was the cheaper fuel"]},
            {"i": len(rows) - 64, "series": 0, "at": "plot", "px": 0.09, "py": 0.26, "anchor": "left", "size": 1.12,
             "text": ["Before 2026 the widest week was $%.2f (%s %d)" % (old_high[3], MONTHS[old_high[0].month - 1], old_high[0].year)]},
        ],
    }
    # Reels: the taller first panel has room above the early months; the peak's note goes there
    tall1 = json.loads(json.dumps(panel1))
    tall1["notes"][1].update({"px": 0.66, "py": 0.17})
    spec = {
        "id": "diesel_gap_b", "kind": "two", "frames": 300,
        "title": "Diesel now costs $%.2f a gallon more than gasoline" % last[3], "titleLines": 2,
        "source": "Source: EIA, Gasoline and Diesel Fuel Update, via ERW (eia_retail_fuel_prices). US average pump prices, weekly, 21 March 1994 to %s. Not adjusted for inflation." % day(last[0]),
        "yMax": 2.4, "yTicks": [{"v": 0, "label": "$0"}, {"v": 1, "label": "$1"}, {"v": 2, "label": "$2"}],
        "ref": {"v": round(usual, 3), "label": ""},
        "ticker": {"prefix": "+$", "decimals": 2, "suffix": "", "series": 0,
                   "words": "more for a gallon of diesel\nthan for a gallon of gasoline"},
        "split": 0.56,
        "panels": [panel1, panel2],
        "shapes": {"ig": {"safeTop": 0, "safeBottom": 190, "scale": 1.1, "tickerScale": 1.08, "titleLines": 2, "split": 0.58, "panels": [tall1, panel2]}},
        "facts": {
            "newest_week": last[0].isoformat(), "gap_newest": round(last[3], 3), "gap_a_year_ago": round(year_ago[3], 3),
            "widest_week_before_2026": old_high[0].isoformat(), "widest_gap_before_2026": round(old_high[3], 3),
            "widest_week": peak[0].isoformat(), "widest_gap": round(peak[3], 3),
            "median_gap_before_2026": round(usual, 3), "weeks_diesel_cheaper": len(cheaper), "last_year_diesel_cheaper": cheaper[-1][0].year, "weeks_before_2026": len(before), "weeks_wider_than_any_before_2026": len(wider),
        },
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with io.open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(spec, fh, indent=1)
        fh.write("\n")
    print("written", os.path.normpath(OUT))
    for k, v in spec["facts"].items():
        print(" ", k, v)


if __name__ == "__main__":
    main()
