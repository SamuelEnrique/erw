"""Chain 865 (11 December 2026): Christmas keeps its evening peak. The film's data and spec.

Lower 48 electricity use hour by hour, Eastern time, on Thanksgiving (27 November 2025) and Christmas Day (25 December
2025), from the ERW table eia930_ba_demand_hourly (EIA-930, demand_mw; ts_utc is the hour's start, Retrieved
20261210T200640Z). Two routes, both kept beside this script:
  route 1  days.py (pandas, chain 850's cleaning rule, authorities complete for the day) -> ../data/holiday_days_route1.csv
  route 2  route2.awk (awk on the raw rows, 0 < value <= 250,000 MW, authorities with 24 hours) -> ../data/*_route2.txt
The script stops unless the routes agree within 0.01% at every hour and on the busiest hour of each day.
Each day is shown as a share of its own busiest hour, so the line says when the day peaked, not how much power it used.
Writes ../data/holiday_peak_hour.csv and motion/specs/posts/2026-12-22/christmas_peak.json (kind "run" of
motion/src/PostFilm.tsx, with runYMin, noBand and a clock ticker).
usage: build_christmas_peak.py   (run from the repository root)
"""
import csv
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
OUT = os.path.join(HERE, "..", "..", "..", "..", "..", "..", "motion", "specs", "posts", "2026-12-22", "christmas_peak.json")
LABEL = ["midnight"] + ["%d am" % h for h in range(1, 12)] + ["noon"] + ["%d pm" % h for h in range(1, 12)]


def route1(day):
    with io.open(os.path.join(DATA, "holiday_days_route1.csv"), encoding="utf-8") as fh:
        rows = [r for r in csv.DictReader(fh) if r["day"] == day]
    assert len(rows) == 24, (day, len(rows))
    return [int(r["mw"]) for r in sorted(rows, key=lambda r: int(r["hour_eastern"]))]


def route2(name):
    v = {}
    with io.open(os.path.join(DATA, name), encoding="utf-8") as fh:
        for line in fh:
            a, b = line.split()
            if a != "authorities":
                v[int(a)] = int(b)
    assert sorted(v) == list(range(24))
    return [v[h] for h in range(24)]


def main():
    days = {}
    for key, r2 in (("thanksgiving_2025", "thanksgiving_2025_route2.txt"), ("christmas_2025", "christmas_2025_route2.txt")):
        a, b = route1(key), route2(r2)
        for h in range(24):
            assert abs(a[h] - b[h]) <= 0.0001 * a[h], (key, h, a[h], b[h])
        assert a.index(max(a)) == b.index(max(b)), key
        days[key] = a
    thx, xms = days["thanksgiving_2025"], days["christmas_2025"]
    pk_t, pk_x = thx.index(max(thx)), xms.index(max(xms))
    assert (pk_t, pk_x) == (11, 19), (pk_t, pk_x)
    share = {k: [round(100.0 * v / max(vals), 1) for v in vals] for k, vals in days.items()}

    with io.open(os.path.join(DATA, "holiday_peak_hour.csv"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# Energy Research Warehouse (ERW), chain 865: Lower 48 electricity use by hour, Eastern time, Thanksgiving 2025 and Christmas Day 2025\n")
        fh.write("# Source: EIA-930 Hourly Electric Grid Monitor, by the ERW table eia930_ba_demand_hourly (demand_mw, every balancing authority complete for the day, summed); Retrieved: 20261210T200640Z (UTC)\n")
        fh.write("# Hour = the hour beginning, Eastern Standard Time. mw = the sum (route 1, pandas); share = the hour against the day's busiest hour, percent. Route 2 (awk on the raw rows) agrees within 0.01% at every hour.\n")
        fh.write("hour_eastern,label,thanksgiving_2025_mw,christmas_2025_mw,thanksgiving_share_pct,christmas_share_pct\n")
        for h in range(24):
            fh.write("%d,%s,%d,%d,%.1f,%.1f\n" % (h, LABEL[h], thx[h], xms[h], share["thanksgiving_2025"][h], share["christmas_2025"][h]))

    spec = {
        "id": "christmas_peak", "kind": "run", "frames": 300,
        "title": "Thanksgiving's busiest hour for electricity is before lunch. Christmas's is still at dinner time",
        "titleLines": 3,
        "source": "Source: EIA-930 hourly demand, via ERW (eia930_ba_demand_hourly). Lower 48, all grid operators summed, Thanksgiving (27 Nov) and Christmas Day 2025, Eastern time. Each day against its own busiest hour.",
        "x": LABEL,
        "xTicks": [{"i": 0, "label": "midnight"}, {"i": 6, "label": "6 am"}, {"i": 12, "label": "noon"}, {"i": 18, "label": "6 pm"}, {"i": 23, "label": "11 pm"}],
        "runYMin": 84, "yMax": 101.5,
        "yTicks": [{"v": 85, "label": "85%"}, {"v": 100, "label": "100%: the day's busiest hour"}],
        "noBand": True,
        "series": [
            {"name": "Thanksgiving", "tone": "ink", "values": share["thanksgiving_2025"]},
            {"name": "Christmas Day", "tone": "cardinal", "values": share["christmas_2025"]},
        ],
        "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 1, "clock": True,
                   "words": "the time of day, Eastern\nThanksgiving and Christmas 2025"},
        "notes": [
            {"i": pk_t, "series": 0, "text": ["Thanksgiving peaked", "at 11 am"], "tone": "ink", "at": "plot", "px": 0.02, "py": 0.30, "anchor": "left"},
            {"i": pk_x, "series": 1, "text": ["Christmas peaked", "at 7 pm"], "tone": "cardinal", "at": "plot", "px": 0.98, "py": 0.80, "anchor": "right"},
        ],
        "shapes": {"ig": {"safeTop": 0, "safeBottom": 190, "scale": 1.1, "titleLines": 4}},
        "facts": {"thanksgiving_peak_hour": LABEL[pk_t], "thanksgiving_peak_mw": max(thx), "christmas_peak_hour": LABEL[pk_x], "christmas_peak_mw": max(xms),
                  "christmas_noon_share": share["christmas_2025"][12], "thanksgiving_7pm_share": share["thanksgiving_2025"][19]},
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with io.open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(spec, fh, indent=1)
        fh.write("\n")
    print("peaks", LABEL[pk_t], max(thx), LABEL[pk_x], max(xms), "| christmas noon", share["christmas_2025"][12], "| thanksgiving 7 pm", share["thanksgiving_2025"][19])


if __name__ == "__main__":
    main()
