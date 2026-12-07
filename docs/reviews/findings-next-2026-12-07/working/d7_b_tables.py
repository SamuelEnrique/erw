"""D7, step 0b: the headers, columns and a few rows of the tables the hunt's measures read, and of the hourly extracts
another reader left (d2_x_eia930_*.csv). Reads only; prints. Memory: line scans and small heads."""
import collections
import datetime as dt
import io
import os
import sys

OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
HERE = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd/"
print("run at", dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))


def head(path, n=4, show_header=True):
    st = os.stat(path)
    print("\n" + "=" * 110)
    print(os.path.basename(path), f"{st.st_size:,} bytes, modified", dt.datetime.fromtimestamp(st.st_mtime, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    k = 0
    with io.open(path, encoding="utf-8", errors="replace") as f:
        hdr = 0
        for line in f:
            if line.startswith("#") and k == 0:
                hdr += 1
                if show_header:
                    print("  ", line.rstrip()[:400])
                continue
            if k == 0:
                print("  header lines:", hdr)
            print("  ", line.rstrip()[:300])
            k += 1
            if k > n:
                break


names = sys.argv[1:] or ["eia930_daily_demand", "eia930_daily_total_interchange"]
for name in names:
    head(OUT + name + ".csv")

if not sys.argv[1:]:
    for name in ("eia930_ba_demand_hourly", "eia930_ba_supply_hourly"):
        p = HERE + f"d2_x_{name}.csv"
        head(p, 3)
        c = collections.Counter()
        first, last = {}, {}
        with io.open(p, encoding="utf-8") as f:
            cols = f.readline().rstrip("\n").split(",")
            for line in f:
                a = line.split(",", 4)
                key = (a[0], a[1])
                c[key] += 1
                first.setdefault(key, a[2])
                last[key] = a[2]
        for key in sorted(c):
            print("  ", key, c[key], first[key], "to", last[key])
