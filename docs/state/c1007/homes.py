#!/usr/bin/env python3
"""Chain 1007: how many homes a megawatt and a trillion Btu are, from the site's own file for the nation (site/data/states/us.json).

    <venv python> docs/state/c1007/homes.py

Household sales of the last twelve months over household customers, both EIA's (Form EIA-861M), for the United States; and the same from
the state files added up, as a second route. The definitions of "megawatt" and "trillion Btu" in terms.csv take their homes from here.
"""

import glob
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
STATES = os.path.join(HERE, "..", "..", "..", "site", "data", "states")
BTU_PER_KWH = 3412.0  # the figure the site itself uses (site/app/industry/page.tsx, EIA's 3,412 Btu a kWh)


def household(path):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    r = d.get("retail") or {}
    try:
        return r["last12"]["by_sector"]["residential"]["sales_mwh"], r["customers"]["by_sector"]["residential"], (r["last12"]["from"], r["last12"]["to"], r["customers"]["month"])
    except (KeyError, TypeError):
        return None


def say(name, mwh, homes):
    kwh = mwh * 1000 / homes
    print(f"{name}: {homes:,.0f} homes; a home's year {kwh:,.0f} kWh, a mean of {kwh / 8760:.3f} kW; one megawatt all year long is {1000 / (kwh / 8760):,.0f} homes; "
          f"one trillion Btu is {1e12 / BTU_PER_KWH / 1e6:,.1f} GWh, a year of {1e12 / BTU_PER_KWH / kwh:,.0f} homes")


def main():
    us = household(os.path.join(STATES, "us.json"))
    if us and us[0] and us[1]:
        say(f"the nation, {us[2]}", us[0], us[1])
    else:
        print("the nation: us.json has no household sales or customers")
    got, short = [], []
    for path in sorted(glob.glob(os.path.join(STATES, "*.json"))):
        name = os.path.basename(path)[:-5]
        if name in ("us", "index"):
            continue
        h = household(path)
        (got if h and h[0] and h[1] else short).append(h if h and h[0] and h[1] else name)
    say(f"{len(got)} state files added up (without {', '.join(short) or 'none'})", sum(h[0] for h in got), sum(h[1] for h in got))


if __name__ == "__main__":
    main()
