#!/usr/bin/env python3
"""D3, step 0: the real keys of the scanner's run files (read only). Prints the structure, assumes no name.

Reads C:/Users/Shared/Documents/erw/runs/scanner/<day>/*.json. Writes nothing but its own stdout.
"""
import json
import os
import sys

BASE = "C:/Users/Shared/Documents/erw/runs/scanner"
NAMES = ("flags.json", "suppressed.json", "drafts.json", "scan_summary.json", "daily_chart.json")


def shape(o, depth=0, max_depth=3, pad=""):
    if isinstance(o, dict):
        print(f"{pad}dict, {len(o)} keys")
        if depth >= max_depth:
            print(f"{pad}  keys: {list(o)[:40]}")
            return
        for k, v in list(o.items())[:60]:
            if isinstance(v, (dict, list)):
                print(f"{pad}  {k}:")
                shape(v, depth + 1, max_depth, pad + "    ")
            else:
                print(f"{pad}  {k}: {type(v).__name__} = {str(v)[:110]!r}")
    elif isinstance(o, list):
        print(f"{pad}list, {len(o)} items")
        if o:
            print(f"{pad}  first item:")
            shape(o[0], depth + 1, max_depth, pad + "    ")
    else:
        print(f"{pad}{type(o).__name__} = {str(o)[:110]!r}")


def main():
    days = sorted(d for d in os.listdir(BASE) if os.path.isdir(os.path.join(BASE, d)))
    print(f"days held: {len(days)}, first {days[0]}, last {days[-1]}")
    for day in (days[0], days[-1]):
        for name in NAMES:
            p = os.path.join(BASE, day, name)
            print("=" * 100)
            print(f"{day}/{name}: " + (f"{os.path.getsize(p)} bytes" if os.path.exists(p) else "NOT HELD"))
            if not os.path.exists(p):
                continue
            with open(p, encoding="utf-8") as f:
                o = json.load(f)
            shape(o, max_depth=3 if name != "scan_summary.json" else 2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
