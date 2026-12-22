"""Energy Research Warehouse (ERW), chain 990: one-hour spikes in the hourly lists of the site's page files.

    python docs/state/c990/tools/spikes.py [site/data]

A value of a list of 48 or more numbers is printed when it is over 1.8 times both its neighbours, the neighbours are within 25
percent of each other, and it is over 1,000 (demand and supply in MW, never prices). Read only. A print is a place to look,
not a fault: a real load or a pumped store can do this.
"""
import json
import pathlib
import sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "site/data")
n = 0


def walk(o, where, f):
    global n
    if isinstance(o, dict):
        for k, v in o.items():
            walk(v, f"{where}.{k}", f)
    elif isinstance(o, list):
        nums = [x if isinstance(x, (int, float)) and not isinstance(x, bool) else None for x in o]
        if len(o) >= 48 and sum(x is not None for x in nums) > len(o) * 0.8:
            for i in range(1, len(nums) - 1):
                a, b, c = nums[i - 1], nums[i], nums[i + 1]
                if None in (a, b, c) or min(a, c) <= 0 or b < 1000:
                    continue
                if b > 1.8 * max(a, c) and max(a, c) < 1.25 * min(a, c):
                    n += 1
                    print(f"{f.relative_to(root)}{where}[{i}]: {a} {b} {c}")
        else:
            for i, v in enumerate(o):
                walk(v, f"{where}[{i}]", f)


for f in sorted(root.rglob("*.json")):
    if f.stat().st_size < 60_000_000:
        walk(json.loads(f.read_text(encoding="utf-8")), "", f)
print(f"{n} spikes")
