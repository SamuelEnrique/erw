"""Chain 850 (10 December 2026): the West Texas film's figures and spec.

Reads the ERW table ercot_all_hub_prices_history (ERCOT NP6-785-ER, Historical RTM Load Zone and Hub Prices:
real-time settlement point prices, 15 minutes) and counts, for each year from 2015, the quarter-hours of
1 January to 30 November (Central standard time) in which the West hub's price was at or below zero while the
Houston hub's was above zero. Writes the yearly table beside this script (../data/west_texas_split_hours.csv)
and the film's spec (motion/specs/posts/2026-12-15/west_texas.json) for the "bars" kind of motion/src/PostFilm.tsx.

Nothing is fetched and nothing is filled in. The script stops if a figure checked by hand does not hold: the
counts below were reached first by awk on the raw rows (runs/c850/west_houston_years.awk, 10 December 2026) and,
for 2022, 2025 and 2026, by two more routes of the answering subagent.
usage: build_west_texas.py <path to ercot_all_hub_prices_history.csv>   (run from the repository root)
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data", "west_texas_split_hours.csv")
OUT = os.path.join(HERE, "..", "..", "..", "..", "..", "..", "motion", "specs", "posts", "2026-12-15", "west_texas.json")
# quarter-hours, 1 January to 30 November: (West at or below zero and Houston above, West at or below zero, all West rows)
BY_HAND = {2015: (267, 506, 32064), 2016: (601, 1201, 32160), 2017: (1320, 1494, 32064), 2018: (1694, 1827, 32064),
           2019: (1169, 1313, 32064), 2020: (2175, 2483, 32160), 2021: (2082, 2655, 32064), 2022: (3632, 3909, 32064),
           2023: (2349, 2789, 32064), 2024: (2970, 3527, 32160), 2025: (1894, 2481, 32064), 2026: (3687, 4125, 32064)}


def main():
    table = sys.argv[1]
    west, houston = {}, {}
    retrieved = ""
    with io.open(table, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#"):
                if line.startswith("# Retrieved:") and not retrieved:
                    retrieved = line[2:].strip()
                continue
            if not line.startswith("ercot:HB_WEST,spp_rtm,") and not line.startswith("ercot:HB_HOUSTON,spp_rtm,"):
                continue
            f = line.split(",", 4)
            (west if f[0] == "ercot:HB_WEST" else houston)[f[2]] = float(f[3])
    assert west and houston, "no rows read"
    count = {}
    for t, w in west.items():
        y = int(t[:4])
        if not ("01-01T06:00:00Z" <= t[5:] < "12-01T06:00:00Z"):   # 1 January to 30 November, UTC minus 6
            continue
        c = count.setdefault(y, [0, 0, 0])
        c[2] += 1
        assert t in houston, t
        if w <= 0:
            c[1] += 1
            if houston[t] > 0:
                c[0] += 1
    years = sorted(y for y in count if y >= 2015)
    assert years == list(range(2015, 2027)), years
    for y in years:
        assert tuple(count[y]) == BY_HAND[y], (y, count[y], BY_HAND[y])
    days = {y: count[y][0] / 96.0 for y in years}
    hours = {y: count[y][0] / 4.0 for y in years}
    assert round(hours[2026], 2) == 921.75 and round(days[2026], 1) == 38.4
    assert round(hours[2025], 2) == 473.5 and round(hours[2022], 2) == 908.0
    assert max(years, key=lambda y: days[y]) == 2026

    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    with io.open(DATA, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# Energy Research Warehouse (ERW), chain 850: quarter-hours of 1 January to 30 November of each year in which the real-time price at ERCOT's West hub was at or below zero, and those in which the Houston hub's price was above zero at the same time\n")
        fh.write("# Source: ERCOT NP6-785-ER, Historical RTM Load Zone and Hub Prices, https://www.ercot.com/mp/data-products/data-product-details?id=NP6-785-ER, by the ERW table ercot_all_hub_prices_history (entities ercot:HB_WEST and ercot:HB_HOUSTON, variable spp_rtm)\n")
        fh.write("# The table's own retrieval line: %s\n" % retrieved)
        fh.write("# Window: UTC Y-01-01T06:00 to Y-12-01T06:00 (Central standard time, 1 January to 30 November). A day's worth is 96 quarter-hours. Nothing is filled in.\n")
        fh.write("year,quarter_hours_in_window,west_at_or_below_zero_qh,west_at_or_below_zero_and_houston_above_qh,split_hours,split_days_worth\n")
        for y in years:
            fh.write("%d,%d,%d,%d,%.2f,%.2f\n" % (y, count[y][2], count[y][1], count[y][0], hours[y], days[y]))

    rows = [{"label": str(y), "name": "January to November %d" % y, "value": round(days[y], 1), "display": "%.0f" % days[y] if y != 2026 else "%.0f days" % days[y],
             "tone": "cardinal" if y == 2026 else "mark", "tick": True} for y in years]
    spec = {
        "id": "west_texas", "kind": "bars", "frames": 300,
        "title": "For %.0f days' worth of hours this year, West Texas power was free or below zero while Houston still paid" % days[2026],
        "titleLines": 3,
        "source": "Source: ERCOT real-time prices (NP6-785-ER), via ERW (ercot_all_hub_prices_history). Hours of 1 Jan to 30 Nov with the West hub at or below $0 and the Houston hub above $0.",
        "lead": 2,
        "yMax": 45, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20"}, {"v": 30, "label": "30"}, {"v": 40, "label": "40"}],
        "ticker": {"prefix": "", "decimals": 0, "suffix": " days", "series": 0,
                   "words": "of hours when West Texas power cost\nnothing or less, and Houston's did not"},
        "rows": rows,
        "shapes": {"ig": {"safeTop": 0, "safeBottom": 190, "scale": 1.2, "titleLines": 4, "tickerIn": True,
                          "ticker": {"prefix": "", "decimals": 0, "suffix": " days", "series": 0,
                                     "words": "of hours when West Texas\npower cost nothing or less,\nand Houston's did not"}}},
        "facts": {"split_hours_2026": hours[2026], "split_days_2026": round(days[2026], 2), "split_hours_2025": hours[2025], "split_hours_2022": hours[2022],
                  "west_at_or_below_zero_hours_2026": count[2026][1] / 4.0, "window": "1 January to 30 November, each year"},
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with io.open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(spec, fh, indent=1)
        fh.write("\n")
    print("written", os.path.normpath(DATA))
    print("written", os.path.normpath(OUT))
    for y in years:
        print(" ", y, count[y], "%.2f hours" % hours[y], "%.1f days" % days[y])


if __name__ == "__main__":
    main()
