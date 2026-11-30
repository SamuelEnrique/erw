#!/usr/bin/env python3
"""ERW, the contracts page (/contracts): how many rows the live set would hold with each quarter read from its own file (decided
by chain 795 on 29 November 2026; docs/methods/contracts.md, section 3), counted from the two tables on this machine by the
loader's own function (warehouse/supabase/load.py, own_quarters). Counts only: the tables are internal, and no party's name,
figure or row is printed or written. Reads this checkout's warehouse/output (or --tables); no request, nothing written.

    python replication/contracts/measure_quarters.py                      # the load of today
    python replication/contracts/measure_quarters.py --load-day 2026-10-05

Exit 0 when counted, 2 when a table is not there.
"""
import argparse
import datetime as dt
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
EVENT_DAYS = 1000        # warehouse/supabase/live_set.yaml, select, ferc_eqr_contracts: event_days


def main(argv):
    p = argparse.ArgumentParser()
    p.add_argument("--tables", default=os.path.join(ROOT, "warehouse", "output"))
    p.add_argument("--load-day", default=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"))
    a = p.parse_args(argv[1:])
    newest, history = (os.path.join(a.tables, t + ".csv") for t in ("ferc_eqr_contracts", "ferc_eqr_contracts_history"))
    if not os.path.exists(newest):
        print(f"not on this machine: {newest}")
        return 2
    sys.path.insert(0, os.path.join(ROOT, "warehouse", "supabase"))
    import pandas as pd
    import load
    cut = (dt.date.fromisoformat(a.load_day) - dt.timedelta(days=EVENT_DAYS)).isoformat()
    with open(newest, encoding="utf-8") as f:
        skip = sum(1 for line in f if line.startswith("#"))
    before = pd.concat([c[c["event_date"].str[:10] >= cut] for c in
                        pd.read_csv(newest, skiprows=skip, dtype=str, keep_default_na=False, na_values=[], chunksize=20000)], ignore_index=True)
    after = load.own_quarters(before, history, cut)
    print(f"rows executed on or after {cut}: {len(before):,} of the newest file alone, {len(after):,} with each quarter from its own file")
    for r in load.eqr_summary(after)["by_quarter_file"]:
        print(f"  executed in {r['quarter'].replace('_', ' ')}, filed for {r['file'].replace('_', ' ')}: {r['rows']:,}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
