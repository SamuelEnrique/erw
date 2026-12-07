#!/usr/bin/env python3
"""Part D, item D2 (chain 805): cut the ERCOT and CAISO rows out of the large EIA-930 hourly tables.

Reads (read only) from C:/Users/Shared/Documents/erw/warehouse/output:
    eia930_ba_demand_hourly.csv       entities eia930:ERCO, eia930:CISO
    eia930_ba_supply_hourly.csv       entities eia930:ERCO, eia930:CISO
    eia930_ba_wind_solar_hourly.csv   entities eia930:ERCO, eia930:CISO
    eia930_region_fuel_hourly.csv     entity eia930:TEX (EIA's Texas region; x_bas says how many authorities were summed)
Writes, under runs/c805/partd/ only: d2_x_<table>.csv (the column row, then the matching lines as they stand).

A line scan in binary, one line at a time: memory stays a few MB. The '#' header lines are counted, never read with a
comment character. Every distinct entity of each file is counted so the filter is checked against what the file holds.
"""
import datetime as dt
import os
import sys
import time

OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
HERE = os.path.dirname(os.path.abspath(__file__))
JOBS = [
    ("eia930_ba_demand_hourly", (b"eia930:ERCO,", b"eia930:CISO,")),
    ("eia930_ba_supply_hourly", (b"eia930:ERCO,", b"eia930:CISO,")),
    ("eia930_ba_wind_solar_hourly", (b"eia930:ERCO,", b"eia930:CISO,")),
    ("eia930_region_fuel_hourly", (b"eia930:TEX,",)),
]


def main():
    print("run at", dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    for name, wanted in JOBS:
        t0 = time.time()
        src = f"{OUT}/{name}.csv"
        st = os.stat(src)
        dst = os.path.join(HERE, f"d2_x_{name}.csv")
        header, n, kept, ents = 0, 0, 0, {}
        cols = None
        with open(src, "rb") as f, open(dst, "wb") as g:
            for line in f:
                if cols is None:
                    if line.startswith(b"#"):
                        header += 1
                        continue
                    cols = line
                    g.write(line)
                    continue
                n += 1
                e = line[:line.find(b",")]
                ents[e] = ents.get(e, 0) + 1
                if line.startswith(wanted):
                    g.write(line)
                    kept += 1
        mtime = dt.datetime.fromtimestamp(st.st_mtime, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        print(f"\n{name}.csv: {st.st_size:,} bytes, modified {mtime}; {header} header lines; {n:,} data rows; {len(ents)} entities")
        print("  columns:", cols.decode("utf-8").strip())
        like = sorted(k.decode() for k in ents if any(s in k for s in (b"ERC", b"CISO", b"TEX", b"CAL")))
        print("  entities like ERC, CISO, TEX, CAL:", ", ".join(f"{k} ({ents[k.encode()]:,})" for k in like))
        print(f"  kept {kept:,} rows of {', '.join(w.decode().rstrip(',') for w in wanted)} -> {os.path.basename(dst)}; {time.time() - t0:.0f} s")
        sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
