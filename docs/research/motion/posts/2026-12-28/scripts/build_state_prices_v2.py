"""Chain 880 (11 December 2026), version 2 of chain 850's map, beside it (the first is kept): the tiles fill from the largest rise
to the falls, so the film opens on Washington DC's rise, as the title says, not on Connecticut's fall; the legend says "price", as
the title does since chain 865; the closing words name the two states that fell. Writes state_household_prices_v2.csv and
state_prices_v2.json. Chain 850 (10 December 2026): a first cut of the map, what a household pays for electricity, state by state.

Reads the ERW table eia_retail_electricity_prices (EIA, average retail price of electricity by state and sector,
monthly, API v2 electricity/retail-sales; the residential sector, entity eia:retail_price:<state>:RES) and compares,
for the 50 states, DC and the United States, the mean of the twelve monthly prices from October 2025 to September
2026 with the mean of the twelve before. Writes the table beside this script (../data/state_household_prices.csv)
and the film's spec (motion/specs/posts/2026-12-28/state_prices.json) for the "tiles" kind of motion/src/PostFilm.tsx.

Nothing is fetched and nothing is filled in. The script stops if a state lacks a month, or if any change differs by
more than 0.01 points from the list the answering subagent reached by its own route on 10 December 2026
(runs/c850/answers/g2/q24_simple.txt, copied below): two computations of every figure on the map.
The measure is the plain mean of monthly prices, held for all 51; the sales-weighted mean the answer to Q24 led with
cannot be made for Colorado and New Mexico (no 2026 sales rows) and differs a little (Connecticut -9.2%, Nevada -0.2%).
usage: build_state_prices.py <path to eia_retail_electricity_prices.csv>   (run from the repository root)
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data", "state_household_prices_v2.csv")
OUT = os.path.join(HERE, "..", "..", "..", "..", "..", "..", "motion", "specs", "posts", "2026-12-28", "state_prices_v2.json")
NEW = ["2025-%02d" % m for m in (10, 11, 12)] + ["2026-%02d" % m for m in range(1, 10)]
OLD = ["2024-%02d" % m for m in (10, 11, 12)] + ["2025-%02d" % m for m in range(1, 10)]
FIRST_ROUTE = {"CT": -9.02, "NV": -0.62, "MA": 0.62, "WV": 0.90, "RI": 1.18, "OR": 1.61, "AZ": 1.75, "FL": 3.23, "TN": 3.27, "UT": 3.44,
               "AL": 3.58, "GA": 3.77, "MN": 3.97, "CA": 4.31, "IA": 4.42, "NM": 4.51, "TX": 4.60, "AK": 4.97, "OK": 5.11, "NC": 5.13,
               "SC": 5.43, "DE": 5.47, "ND": 5.50, "MO": 5.66, "VT": 5.73, "KS": 5.90, "US": 6.00, "KY": 6.06, "WY": 6.07, "WI": 6.10,
               "LA": 6.27, "NE": 6.40, "AR": 6.47, "IN": 7.64, "MS": 7.77, "CO": 8.07, "MI": 8.11, "SD": 8.16, "MT": 8.61, "IL": 9.77,
               "ME": 10.14, "ID": 10.40, "NY": 10.77, "HI": 11.03, "WA": 11.12, "NJ": 11.15, "VA": 11.37, "OH": 11.64, "PA": 11.82,
               "MD": 12.03, "NH": 12.98, "DC": 18.45}
NAMES = {"AK": "Alaska", "AL": "Alabama", "AR": "Arkansas", "AZ": "Arizona", "CA": "California", "CO": "Colorado", "CT": "Connecticut",
         "DC": "Washington DC", "DE": "Delaware", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "IA": "Iowa", "ID": "Idaho",
         "IL": "Illinois", "IN": "Indiana", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana", "MA": "Massachusetts", "MD": "Maryland",
         "ME": "Maine", "MI": "Michigan", "MN": "Minnesota", "MO": "Missouri", "MS": "Mississippi", "MT": "Montana", "NC": "North Carolina",
         "ND": "North Dakota", "NE": "Nebraska", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NV": "Nevada",
         "NY": "New York", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island",
         "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VA": "Virginia", "VT": "Vermont",
         "WA": "Washington", "WI": "Wisconsin", "WV": "West Virginia", "WY": "Wyoming"}
# a tile for each state, roughly where it lies: (column, row) on a grid of 11 by 8
GRID = {"AK": (0, 0), "ME": (10, 0), "VT": (9, 1), "NH": (10, 1),
        "WA": (0, 2), "ID": (1, 2), "MT": (2, 2), "ND": (3, 2), "MN": (4, 2), "IL": (5, 2), "WI": (6, 2), "MI": (7, 2), "NY": (8, 2), "RI": (9, 2), "MA": (10, 2),
        "OR": (0, 3), "NV": (1, 3), "WY": (2, 3), "SD": (3, 3), "IA": (4, 3), "IN": (5, 3), "OH": (6, 3), "PA": (7, 3), "NJ": (8, 3), "CT": (9, 3),
        "CA": (0, 4), "UT": (1, 4), "CO": (2, 4), "NE": (3, 4), "MO": (4, 4), "KY": (5, 4), "WV": (6, 4), "VA": (7, 4), "MD": (8, 4), "DE": (9, 4),
        "AZ": (1, 5), "NM": (2, 5), "KS": (3, 5), "AR": (4, 5), "TN": (5, 5), "NC": (6, 5), "SC": (7, 5), "DC": (8, 5),
        "OK": (3, 6), "LA": (4, 6), "MS": (5, 6), "AL": (6, 6), "GA": (7, 6),
        "HI": (0, 7), "TX": (3, 7), "FL": (8, 7)}


def signed(x):
    return ("+%.1f%%" % x) if x >= 0 else ("-%.1f%%" % -x)


def main():
    assert sorted(GRID) == sorted(NAMES) and len(GRID) == 51 and len(set(GRID.values())) == 51
    table = sys.argv[1]
    price = {}
    retrieved = ""
    with io.open(table, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#"):
                if line.startswith("# Retrieved:") and not retrieved:
                    retrieved = line[2:].strip()
                continue
            if not line.startswith("eia:retail_price:"):
                continue
            f = line.split(",", 5)
            ent = f[0].split(":")
            if ent[3] != "RES" or f[1] != "retail_price":
                continue
            assert f[4] == "USD/MWh", f[4]
            key = (ent[2], f[2][:7])
            assert key not in price, key
            price[key] = float(f[3]) / 10.0          # cents per kWh
    rows = {}
    for st in sorted(list(NAMES) + ["US"]):
        new = [price[(st, m)] for m in NEW]          # a missing month stops the script here
        old = [price[(st, m)] for m in OLD]
        a, b = sum(old) / 12.0, sum(new) / 12.0
        pct = (b / a - 1.0) * 100.0
        assert abs(pct - FIRST_ROUTE[st]) <= 0.011, (st, pct, FIRST_ROUTE[st])
        rows[st] = (a, b, pct)
    states = [s for s in rows if s not in ("US", "DC")]
    fell = sorted(s for s in states if rows[s][2] < 0)
    assert fell == ["CT", "NV"] and len(states) == 50 and rows["DC"][2] > 0
    top = max(NAMES, key=lambda s: rows[s][2])
    assert top == "DC"

    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    with io.open(DATA, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# Energy Research Warehouse (ERW), chain 850: the average price of electricity to households (residential sector) by state, the mean of the twelve monthly prices from October 2025 to September 2026 against the mean of the twelve before\n")
        fh.write("# Source: EIA, retail sales of electricity, average retail price by state and sector, monthly (API v2 electricity/retail-sales), by the ERW table eia_retail_electricity_prices (entities eia:retail_price:<state>:RES)\n")
        fh.write("# The table's own retrieval line: %s\n" % retrieved)
        fh.write("# Cents per kWh as EIA printed them (2026 months are preliminary), not adjusted for inflation. A plain mean of months, not weighted by sales. Nothing is filled in.\n")
        fh.write("state,name,mean_oct2024_sep2025_cents_kwh,mean_oct2025_sep2026_cents_kwh,change_pct\n")
        for st in sorted(rows, key=lambda s: rows[s][2]):
            fh.write("%s,%s,%.3f,%.3f,%.2f\n" % (st, NAMES.get(st, "United States"), rows[st][0], rows[st][1], rows[st][2]))

    order = sorted(NAMES, key=lambda s: -rows[s][2])
    tiles = [{"code": s, "name": NAMES[s], "col": GRID[s][0], "row": GRID[s][1], "value": round(rows[s][2], 2), "display": signed(rows[s][2])} for s in order]
    spec = {
        "id": "state_prices_v2", "kind": "tiles", "frames": 300,
        # chain 865: the title says "the price ... rose" (readers took "costs more" for the bill) and names DC, which is no state
        "title": "The price households pay for electricity rose in %d of the 50 states%s" % (50 - len(fell), ", and in Washington DC" if rows["DC"][2] > 0 else ""), "titleLines": 3,
        "source": "Source: EIA retail sales of electricity, via ERW (eia_retail_electricity_prices). Average residential price by state: the twelve monthly prices to September 2026 against the twelve before. Not adjusted for inflation.",
        "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0,
                   "words": "what households pay for electricity: the 12 months\nto September 2026 against the 12 months before"},
        "cols": 11, "rowsN": 8, "tileMax": 12.0, "tiles": tiles,
        "summary": {"display": signed(rows["US"][2]), "name": "United States"},
        "endWords": ["Only %s" % NAMES[fell[0]], "and %s fell" % NAMES[fell[1]]] if len(fell) == 2 else None,
        "legend": {"fall": "the price fell from a year before", "rise": "the price rose: lightest +1%, darkest +12% and over"},
        "shapes": {"ig": {"safeTop": 0, "safeBottom": 190, "scale": 1.1, "titleLines": 3}},
        "facts": {"states_that_fell": fell, "states_that_rose": 50 - len(fell), "largest_rise": top, "largest_rise_pct": round(rows[top][2], 2),
                  "united_states_pct": round(rows["US"][2], 2), "ohio_pct": round(rows["OH"][2], 2), "window_new": [NEW[0], NEW[-1]], "window_old": [OLD[0], OLD[-1]]},
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with io.open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(spec, fh, indent=1)
        fh.write("\n")
    print("written", os.path.normpath(DATA))
    print("written", os.path.normpath(OUT))
    print(" ", " ".join("%s %s" % (s, signed(rows[s][2])) for s in order[:4]), "...", " ".join("%s %s" % (s, signed(rows[s][2])) for s in order[-3:]), "| US", signed(rows["US"][2]))


if __name__ == "__main__":
    main()
