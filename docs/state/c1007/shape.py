#!/usr/bin/env python3
"""Chain 1007: the shape of a data file of the site, never the file itself (many are one line of a megabyte).

    <venv python> docs/state/c1007/shape.py site/data/industry.json 2
    <venv python> docs/state/c1007/shape.py site/public/battery/erw_2026_battery_carbon.csv 2
"""

import json
import sys

from check import data_of


def show(x, depth, pad=""):
    if isinstance(x, dict):
        print(f"{pad}{{{len(x)} keys}}")
        for k in list(x)[:40]:
            v = x[k]
            if isinstance(v, (dict, list)) and v and depth > 1:
                print(f"{pad}  {k}:")
                show(v, depth - 1, pad + "    ")
            else:
                print(f"{pad}  {k}: {brief(v)}")
        if len(x) > 40:
            print(f"{pad}  ... {len(x) - 40} more keys")
    elif isinstance(x, list):
        print(f"{pad}[{len(x)} items]")
        for i in ([0] if len(x) < 2 else [0, -1]):
            if isinstance(x[i], (dict, list)) and depth > 1:
                print(f"{pad}  item {i}:")
                show(x[i], depth - 1, pad + "    ")
            else:
                print(f"{pad}  item {i}: {brief(x[i])}")
    else:
        print(pad + brief(x))


def brief(v):
    if isinstance(v, dict):
        return f"{{{len(v)} keys: {', '.join(list(v)[:8])}}}"
    if isinstance(v, list):
        return f"[{len(v)} items] first {json.dumps(v[0])[:90] if v else '-'} ... last {json.dumps(v[-1])[:90] if v else '-'}"
    return json.dumps(v, ensure_ascii=False)[:240]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    path = sys.argv[1]
    d = data_of(path)
    if d is None:
        sys.exit(f"shape: no such file in the worktree or on origin/main: {path}")
    for k in (sys.argv[3].split(".") if len(sys.argv) > 3 else []):
        d = d[int(k)] if isinstance(d, list) else d[k]
    if isinstance(d, str):
        print(d[:1500])
    else:
        show(d, int(sys.argv[2]) if len(sys.argv) > 2 else 2)
