"""Chain 880 (11 December 2026): what one string of 100 LED Christmas lights, left on all month, costs in electricity, state by state.

Reads the ERW table eia_retail_electricity_prices (EIA, average retail price of electricity by state and sector, monthly;
the residential sector, entities eia:retail_price:<state>:RES and eia:retail_price:US:RES, USD/MWh), September 2026, the
newest month held. A string uses 7 watts (US Department of Energy, Office of Nuclear Energy, "INFOGRAPHIC: How Many
Holiday Lights Can a Nuclear Reactor Power?", 23 December 2025: "A set of LED mini lights can use up to 7 watts", a
100-count set); on 24 hours a day for 31 days that is 5.208 kWh. Cost = 5.208 kWh times the state's household price.

Two routes: the script reads the rows with the CSV reader and with a plain text scan and stops unless both agree; and
the US, the dearest and the cheapest state must be the answering subagent's (runs/c880/answers/g3, answer to Q1, by
pandas and by awk: US 181.7, Hawaii 483.1, Nevada 132.5 USD/MWh; 0.946, 2.516, 0.690 dollars). The whole monthly bill
in the closing words, about $160 (159.80), is the same subagent's answer to Q14 (October 2025 to September 2026).
The map's grid and the states' names are chain 850's (../../2026-12-28/scripts/build_state_prices.py).
Writes ../data/lights_by_state.csv and motion/specs/posts/2026-12-15/lights.json (kind "tiles" of motion/src/PostFilm.tsx).
usage: build_lights.py <path to eia_retail_electricity_prices.csv>   (run from the repository root)
"""
import csv
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "2026-12-28", "scripts"))
from build_state_prices import GRID, NAMES  # noqa: E402  (constants only; its main() is not run)

DATA = os.path.join(HERE, "..", "data", "lights_by_state.csv")
OUT = os.path.join(HERE, "..", "..", "..", "..", "..", "..", "motion", "specs", "posts", "2026-12-15", "lights.json")
MONTH = "2026-09-01"
KWH = 7 * 24 * 31 / 1000.0          # 5.208 kWh
SECOND_ROUTE = {"US": (181.7, 0.946), "HI": (483.1, 2.516), "NV": (132.5, 0.690)}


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
    want = set(NAMES) | {"US"}
    p1 = {}
    for r in csv.DictReader(lines):
        e = r["entity"].split(":")
        if len(e) == 4 and e[1] == "retail_price" and e[3] == "RES" and e[2] in want and r["variable"] == "retail_price" and r["ts_utc"][:10] == MONTH:
            assert r["unit"] == "USD/MWh", r["unit"]
            assert e[2] not in p1, e[2]
            p1[e[2]] = float(r["value"])
    p2 = {}
    for line in lines:
        f = line.split(",")
        e = f[0].split(":")
        if len(e) == 4 and e[1] == "retail_price" and e[3] == "RES" and e[2] in want and f[1] == "retail_price" and f[2][:10] == MONTH:
            p2[e[2]] = float(f[3])
    assert sorted(p1) == sorted(want) and p1 == p2, (len(p1), len(p2))
    cost = {s: KWH * p1[s] / 1000.0 for s in p1}       # USD/MWh / 1000 = USD/kWh
    states = sorted(NAMES, key=lambda s: cost[s])
    for s, (price, usd) in SECOND_ROUTE.items():
        assert round(p1[s], 1) == price and round(cost[s], 3) == usd, (s, p1[s], cost[s])
    assert states[0] == "NV" and states[-1] == "HI", (states[0], states[-1])

    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    with io.open(DATA, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# Energy Research Warehouse (ERW), chain 880: one string of 100 LED lights (7 W) on day and night for 31 days, 5.208 kWh, at each state's household price of September 2026\n")
        fh.write("# Source: EIA retail sales of electricity, residential price by state (entities eia:retail_price:<state>:RES), by the ERW table eia_retail_electricity_prices; the table's own line: %s\n" % retrieved)
        fh.write("# 7 W: US Department of Energy, Office of Nuclear Energy, 23 December 2025 (a set of 100 LED mini lights). Not adjusted for inflation.\n")
        fh.write("state,name,price_usd_mwh,cost_usd_month\n")
        for s in states + ["US"]:
            fh.write("%s,%s,%.2f,%.3f\n" % (s, NAMES.get(s, "United States"), p1[s], cost[s]))

    usd = lambda v: "$%.2f" % v
    tiles = [{"code": s, "name": NAMES[s], "col": GRID[s][0], "row": GRID[s][1], "value": round(cost[s], 3), "display": usd(cost[s])} for s in states]
    spec = {
        "id": "lights", "kind": "tiles", "frames": 300,
        "title": "One string of 100 LED Christmas lights, left on all month, uses about %d cents of electricity" % round(100 * cost["US"]),
        "titleLines": 3,
        "source": "Source: EIA retail sales of electricity, via ERW (eia_retail_electricity_prices): the household price in each state, September 2026. 7 watts for a 100-bulb LED string: US Department of Energy. On day and night for 31 days. Not adjusted for inflation.",
        "ticker": {"prefix": "", "decimals": 2, "suffix": "", "series": 0,
                   "words": "of electricity for one string of 100 LED\nlights, left on day and night for a month"},
        "cols": 11, "rowsN": 8, "tileMax": 2.6, "tiles": tiles,
        "summary": {"display": usd(cost["US"]), "name": "United States"},
        "endWords": ["The average home's", "whole bill: about", "$160 a month"],
        "shapes": {"ig": {"safeTop": 0, "safeBottom": 190, "scale": 1.1, "titleLines": 3}},
        "facts": {"kwh": KWH, "us_cost": round(cost["US"], 3), "cheapest": states[0], "cheapest_cost": round(cost[states[0]], 3),
                  "dearest": states[-1], "dearest_cost": round(cost[states[-1]], 3), "ohio_cost": round(cost["OH"], 3), "month": MONTH[:7], "bill_month_usd": 159.80},
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with io.open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(spec, fh, indent=1)
        fh.write("\n")
    print(" ".join("%s %.2f" % (s, cost[s]) for s in states[:3]), "...", " ".join("%s %.2f" % (s, cost[s]) for s in states[-3:]), "| US %.3f | OH %.2f" % (cost["US"], cost["OH"]))


if __name__ == "__main__":
    main()
