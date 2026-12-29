#!/usr/bin/env python3
"""The storm days of February 2021 solved again by the battery model with every price held to today's offer cap
(chain 1010, item BAT-04, its second commit; chain 1003's row C1003-24).

Energy Research Warehouse (ERW). The battery tab (/cost-of-power/battery, ERCOT) lets a reader repeat Winter Storm Uri
in the life of a battery. A repeat is paid at the prices of February 2021 as they cleared, and in that week ERCOT's
reserve prices cleared far above the offer cap of the time (warehouse/derived/battery_storm_reserve.py counts the
hours). The cap has been USD 5,000 per MWh since 1 January 2022. This script says what the model gives the battery for
the same days when no price of any hour, for energy or for a reserve, is above that cap:

    as_cleared    the model's day solver (battery_stack.solve_day, the builder's own) on each local day of the stress
                  window uri_2021 (7 to 24 February 2021) at the prices as they cleared, summed
    capped        the same days, the same solver, each hour's energy price and each reserve's price the lesser of
                  the price as it cleared and the cap

It is one reading of "held to the cap": a flat cap in every hour. It is not ERCOT's settlement of a repeat. Any rule
that lowers the cap further inside an emergency is not applied here (no document for one was read), so the figure is
the most such days would pay under the cap of 2022, not a forecast.

The cap is the storm file's own (CAP_SINCE in battery_storm_reserve.py, a publisher's figure with its document). The
prices are read with the builder's own readers from the folder --in-dir names; nothing is requested and no table is
written. A day with a missing price stops the run: nothing is written.

Written (no data lock: nothing under warehouse/output):

    site/data/battery_storm_capped.json      for each strategy and duration, the window's two sums in USD per MW

    python warehouse/derived/battery_storm_capped.py --in-dir C:/.../warehouse/output [--site-dir site]

Method: docs/methods/battery_stack.md, section "The storm week's reserve prices and the offer cap".
"""

import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
EVENT = "uri_2021"
ISO = "ercot"


def held(prices, cap):
    """Each price, or the cap where the price is above it."""
    return [min(float(p), float(cap)) for p in prices]


def window_sums(in_dir, cap, log=lambda s: None):
    """{case: {"as_cleared", "capped", "days"}} in USD per MW, and the window's first and last day and the tables read."""
    sys.path.insert(0, HERE)
    sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
    import numpy as np
    import pandas as pd
    import iso_prices as ip
    ip.OUT_DIR = in_dir
    import battery_stack as bs
    import price_board as pb

    m = bs.MARKETS[ISO]
    tz = pb.TZ[ISO]
    reserve = bs.as_prices(m["as_table"], m["products"])
    a, b = bs.ercot_stress_windows()[EVENT]
    days = [d.strftime("%Y-%m-%d") for d in pd.date_range(a, b, freq="D")]
    cases, tables = {}, [m["as_table"]]
    for strat, mk in bs.STRATEGIES.items():
        e, said = bs.energy_prices(ISO, mk, log)
        tables.append(said)
        for dur in bs.DURATIONS:
            sums = {"as_cleared": 0.0, "capped": 0.0}
            for day in days:
                hrs = bs.day_hours(day, tz)
                prods = [p for p in m["products"] if p["first"] is None or p["first"] <= day]
                ep = e.reindex(hrs).values
                pr = [reserve[p["key"]].reindex(hrs).values for p in prods]
                if np.isnan(ep).any() or any(np.isnan(x).any() for x in pr):
                    raise RuntimeError(f"{day}: a price of the day is missing ({strat}); nothing written")
                spec = tuple((p["up"], bs.required_hours(p, day)[0]) for p in prods)
                sums["as_cleared"] += bs.solve_day(ep, pr, spec, dur)["total"]
                sums["capped"] += bs.solve_day(np.array(held(ep, cap)), [np.array(held(x, cap)) for x in pr], spec, dur)["total"]
            cases[f"{strat}_{dur}h"] = {"as_cleared": round(sums["as_cleared"], 2), "capped": round(sums["capped"], 2), "days": len(days)}
            log(f"{strat} {dur}h: as cleared {sums['as_cleared'] / 1000:,.2f}, capped {sums['capped'] / 1000:,.2f} USD per kW over {len(days)} days")
    return cases, str(a)[:10], str(b)[:10], tables


def build(in_dir, log=lambda s: None):
    sys.path.insert(0, HERE)
    import battery_storm_reserve as sr
    cases, first, last, tables = window_sums(in_dir, sr.CAP_SINCE, log)
    return {
        "what": "ERW: the battery model's income for the local days of the stress window uri_2021 (Winter Storm Uri), "
                "solved by the model's own day solver twice: at ERCOT's prices as they cleared, and with every hour's "
                "energy price and every reserve's price held to the offer cap in force since "
                f"{sr.CAP_SINCE_DAY}. A flat cap in every hour: no rule that lowers the cap further is applied. "
                "Written by warehouse/derived/battery_storm_capped.py; the cap is a publisher's figure "
                "(site/data/battery_storm_reserve.json holds its document).",
        "event": EVENT, "from": first, "to": last, "unit": "USD/MW",
        "cap_usd_per_mwh": sr.CAP_SINCE, "cap_since_day": sr.CAP_SINCE_DAY,
        "tables": tables,
        "cases": cases,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--in-dir", required=True, help="the folder that holds the price tables (read only)")
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"))
    args = ap.parse_args(argv)
    try:
        out = build(args.in_dir, print)
    except (RuntimeError, OSError, KeyError) as e:
        print(f"battery_storm_capped: {e}", file=sys.stderr)
        return 1
    target = os.path.join(args.site_dir, "data", "battery_storm_capped.json")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    print(f"written {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
