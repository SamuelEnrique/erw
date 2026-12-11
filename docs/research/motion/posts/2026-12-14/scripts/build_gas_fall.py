"""Chain 880 (11 December 2026): gasoline's fall this autumn, against every week since 1990.

Reads the ERW table eia_retail_fuel_prices (EIA, Gasoline and Diesel Fuel Update; series eia:EMM_EPMR_PTE_NUS_DPG, US
regular gasoline, all formulations, dollars a gallon, weekly, ts_utc the Monday EIA dates the week by), every week from
20 August 1990. For each week the four-week change is the price against the price exactly 28 days before. Weeks at
-15.6% or deeper are grouped into spells of consecutive weeks; each spell is marked at its deepest week.

Two routes: the CSV reader and a plain text scan of the same lines must give the same prices; and the spells must be the
ones the answering subagent found by its own script on 11 December 2026 (runs/c880/answers/g2, answer to Q29, copied in
SECOND_ROUTE below: the deepest week of each spell and its change).
Writes ../data/gas_weekly.csv and motion/specs/posts/2026-12-14/gas_fall.json (kind "run" of motion/src/PostFilm.tsx).
usage: build_gas_fall.py <path to eia_retail_fuel_prices.csv>   (run from the repository root)
"""
import csv
import datetime as dt
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data", "gas_weekly.csv")
OUT = os.path.join(HERE, "..", "..", "..", "..", "..", "..", "motion", "specs", "posts", "2026-12-14", "gas_fall.json")
SERIES = "eia:EMM_EPMR_PTE_NUS_DPG"
LINE = -15.6
# the answer to Q29 (g2): deepest week of each spell at -15.6% or deeper, and its change in percent
SECOND_ROUTE = {"2005-11-07": -16.6, "2006-09-25": -16.4, "2008-11-03": -31.1, "2015-01-05": -17.4, "2020-04-06": -19.0, "2026-11-30": -15.6}
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def said(d):
    return "%d %s %d" % (d.day, MON[d.month - 1], d.year)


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
    p1 = {}
    for r in csv.DictReader(lines):
        if r["entity"] == SERIES and r["variable"] == "retail_price":
            assert r["unit"] == "USD/gal", r["unit"]
            p1[r["ts_utc"][:10]] = float(r["value"])
    p2 = {}
    for line in lines:
        if line.startswith(SERIES + ",retail_price,"):
            f = line.split(",")
            p2[f[2][:10]] = float(f[3])
    assert p1 == p2 and len(p1) > 1800, (len(p1), len(p2))
    days = sorted(dt.date.fromisoformat(d) for d in p1)
    assert days[0] == dt.date(1990, 8, 20), days[0]
    gaps = [(a, b) for a, b in zip(days, days[1:]) if (b - a).days != 7]
    assert gaps == [(dt.date(1990, 12, 3), dt.date(1991, 1, 21))], gaps   # EIA published no week between these two
    price = [p1[d.isoformat()] for d in days]
    # the change against the reading exactly 28 days before, where EIA printed one (as the answer to Q29 did)
    chg = [100 * (price[i] / p1[(d - dt.timedelta(days=28)).isoformat()] - 1) if (d - dt.timedelta(days=28)).isoformat() in p1 else None
           for i, d in enumerate(days)]
    # spells of consecutive weeks at or below the line (rounded to 0.1 point, as printed)
    spells, cur = [], None
    for i, c in enumerate(chg):
        hit = c is not None and round(c, 1) <= LINE
        if hit and cur is None:
            cur = [i]
        elif hit:
            cur.append(i)
        elif cur is not None:
            spells.append(cur)
            cur = None
    if cur is not None:
        spells.append(cur)
    deepest = {}
    for s in spells:
        k = min(s, key=lambda i: chg[i])
        deepest[days[k].isoformat()] = round(chg[k], 1)
    assert deepest == SECOND_ROUTE, deepest
    last = days.index(dt.date(2026, 11, 30))
    assert price[last - 4] == 4.153 and price[last] == 3.505, (price[last - 4], price[last])
    # the post's "a climb to $4.48 in late September": the high of August to October (the year's own high was $4.500 on 11 May)
    peak = max(range(len(days)), key=lambda i: price[i] if dt.date(2026, 8, 1) <= days[i] <= dt.date(2026, 10, 31) else -1)
    assert days[peak] == dt.date(2026, 9, 21) and price[peak] == 4.478, (days[peak], price[peak])

    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    with io.open(DATA, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# Energy Research Warehouse (ERW), chain 880: US regular gasoline, weekly, 20 August 1990 to %s, and its change against four weeks before\n" % days[-1].isoformat())
        fh.write("# Source: EIA, Gasoline and Diesel Fuel Update (series %s), by the ERW table eia_retail_fuel_prices; the table's own line: %s\n" % (SERIES, retrieved))
        fh.write("# Dollars as EIA printed them, not adjusted for inflation. spell_deepest marks the deepest week of each spell of consecutive weeks at %.1f%% or deeper.\n" % LINE)
        fh.write("week,usd_per_gallon,change_4wk_pct,spell_deepest\n")
        for i, d in enumerate(days):
            fh.write("%s,%.3f,%s,%s\n" % (d.isoformat(), price[i], "" if chg[i] is None else "%.2f" % chg[i], "yes" if d.isoformat() in deepest else ""))

    # The point first (docs/methods/research_editor.md, "When the finding is about now, the point goes first"): kind "two".
    # Panel 1, this autumn alone, drawn by 3.5 s; panel 2, every week since 1990, drawn after it with each spell named.
    idx = {d.isoformat(): i for i, d in enumerate(days)}
    a0 = idx["2026-08-03"]
    au = list(range(a0, len(days)))
    ai = {days[i].isoformat(): k for k, i in enumerate(au)}
    na, n = len(au), len(days)
    px = lambda i, m: i / (m - 1)
    panel1 = {
        "words": "This autumn, week by week", "x": [said(days[i]) for i in au], "values": [price[i] for i in au],
        "xTicks": [{"i": 0, "label": "Aug", "anchor": "left"}, {"i": ai["2026-09-07"], "label": "Sep"}, {"i": ai["2026-10-05"], "label": "Oct"},
                   {"i": ai["2026-11-02"], "label": "Nov"}, {"i": na - 1, "label": "Dec", "anchor": "right"}],
        "from": 0, "to": 105, "start": 0.05,
        # chain 880: the panel's own floor ($3), so the fall is seen (PostFilm.tsx fills a panel down to max(0, its yMin))
        "yMin": 3.0, "yMax": 5.0, "yTicks": [{"v": 3, "label": "$3"}, {"v": 4, "label": "$4"}],
        "notes": [{"i": ai["2026-09-21"], "series": 0, "at": "plot", "px": round(px(ai["2026-09-21"], na) - 0.07, 3), "py": 0.36, "anchor": "right", "text": ["21 Sep: $4.478"]},
                  {"i": ai["2026-11-16"], "series": 0, "at": "plot", "px": 0.985, "py": 0.30, "anchor": "right", "tone": "cardinal", "size": 1.04,
                   "text": ["-15.6% in four weeks to 30 Nov"]}],
    }
    spells = [d for d in sorted(deepest) if not d.startswith("2026")]
    panel2 = {
        "words": "Every week since 1990", "x": [said(d) for d in days], "values": price,
        "xTicks": [{"i": idx[d], "label": d[:4]} for d in ("1991-01-21", "2000-01-03", "2010-01-04", "2020-01-06")],
        "from": 105, "to": 225, "start": 0.0, "readout": True,
        # each earlier spell named by its year, under the line (their falls are in ../data/gas_weekly.csv and the source line)
        "notes": [{"i": idx["2005-11-07"], "series": 0, "at": "plot", "px": 0.47, "py": 0.97, "anchor": "center", "text": ["2005, 2006, 2008"]},
                  {"i": idx["2015-01-05"], "series": 0, "at": "plot", "px": round(px(idx["2015-01-05"], n), 3), "py": 0.97, "anchor": "center", "text": ["2014-15"]},
                  {"i": idx["2020-04-06"], "series": 0, "at": "plot", "px": round(px(idx["2020-04-06"], n), 3), "py": 0.97, "anchor": "center", "text": ["2020"]}],
    }
    assert [d[:4] for d in spells] == ["2005", "2006", "2008", "2015", "2020"], spells
    ticks5 = [{"v": 0, "label": "$0"}, {"v": 2, "label": "$2"}, {"v": 4, "label": "$4"}]
    spec = {
        "id": "gas_fall", "kind": "two", "frames": 300,
        "title": "Gasoline fell 15.6% in four weeks this autumn. Since 1990 it has fallen that fast only five other times",
        "titleLines": 3,
        "source": "Source: EIA, Gasoline and Diesel Fuel Update, via ERW (eia_retail_fuel_prices). US average price of regular gasoline, weekly, 20 August 1990 to %s. Each earlier fall named at its deepest week: the price against four weeks before. Not adjusted for inflation." % said(days[-1]),
        "yMax": 5.5, "yTicks": ticks5,
        "ticker": {"prefix": "$", "decimals": 3, "suffix": "", "series": 0, "words": "a gallon of regular gasoline,\nUS average, the week of"},
        "split": 0.47, "panels": [panel1, panel2],
        "shapes": {"ig": {"titleLines": 4, "tickerScale": 1.05, "split": 0.5}},
        "facts": {"from": 4.153, "to": 3.505, "change_pct": round(chg[last], 2), "peak_sep_2026": 4.478, "peak_week": "2026-09-21", "high_2026": 4.5, "high_2026_week": "2026-05-11",
                  "spells_before": spells, "last_week": days[-1].isoformat(), "last_price": price[-1]},
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with io.open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(spec, fh, indent=1)
        fh.write("\n")
    print("weeks", len(days), "last", days[-1], price[-1], "| spells", deepest, "| 2026", round(chg[last], 2))


if __name__ == "__main__":
    main()
