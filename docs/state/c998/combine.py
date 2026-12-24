#!/usr/bin/env python3
"""Chain 998: the fillers' parts as the course's one fill, the second readers' sheets by part, and their marks as the course's one marks file.

    combine.py fill OUT PART [PART ...]           docs/state/c998/fills/PART.json -> OUT; says which company stands in two parts (the first part's cells are kept, a cell it lacks is taken from the next)
    combine.py split SHEET DIR N                  the sheet in N shares, cells of one page kept together, a share about equal
    combine.py marks OUT SHARE_MARKS [...]        the shares' marks as one, signed by all; every cell of every share has a mark, or exit 1
No model call."""
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def put(p, x):
    os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(x, indent=1, ensure_ascii=False) + "\n")


def main(a):
    if a[0] == "fill":
        import fill as fl
        out = {"key": "aipower", "niche": "On-site power for AI datacenters", "geography": "United States", "by": "fillers, aipower", "day": "2026-12-24", "companies": [], "plants": [], "events": [], "permission": []}
        by, said = {}, []
        for p in a[2:]:
            f = load(os.path.join(ROOT, "docs", "state", "c998", "fills", p + ".json"))
            for c in f.get("companies") or []:
                n = fl.cl.norm(c["name"])
                if n in by:
                    old = by[n]
                    took = [k for k in ("role", "status", "owner", "round") if not old.get(k) and c.get(k)]
                    for k in took:
                        old[k] = c[k]
                        (old.get("not_found") or {}).pop(k, None)
                    said.append(f"{c['name']}: again in {p}" + (f", took {', '.join(took)}" if took else ""))
                else:
                    by[n] = c
                    out["companies"].append(c)
            for k in ("plants", "events", "permission"):
                out[k] += f.get(k) or []
        days = {}
        for e in out["events"]:
            days.setdefault(e["date"], []).append(e["what"])
        put(a[1], out)
        print(f"{len(out['companies'])} companies, {len(out['events'])} events, {len(out['plants'])} plants\n" + "\n".join(said))
        print("days with more than one event:")
        for d, w in sorted(days.items()):
            if len(w) > 1:
                print(d, "\n   " + "\n   ".join(x[:150] for x in w))
        return 0
    if a[0] == "split":
        cells = load(a[1])
        extra = [dict(x, url="series:" + x["series"], kind="series") for x in cells.get("series") or []]
        groups = {}
        for c in cells["cells"] + extra:
            groups.setdefault(c["url"], []).append(c)
        n = int(a[3])
        shares = [[] for _ in range(n)]
        for g in sorted(groups.values(), key=len, reverse=True):
            min(shares, key=len).extend(g)
        for i, s in enumerate(shares, 1):
            put(os.path.join(a[2], f"share{i}.json"), {"share": i, "question": cells.get("question"), "cells": s})
            print(f"share {i}: {len(s)} cells, {len({c['url'] for c in s})} pages")
        return 0
    if a[0] == "marks":
        marks, who, lost = {}, [], []
        for p in a[2:]:
            m = load(p)
            who.append(m["by"])
            marks.update(m["marks"])
            share = p.replace("_marks", "")
            lost += [c["id"] for c in load(share)["cells"] if (m["marks"].get(c["id"]) or {}).get("mark") not in ("right", "wrong", "not found")]
        if lost:
            print("no mark for " + ", ".join(lost))
            return 1
        put(a[1], {"by": "; ".join(who), "day": "2026-12-24", "marks": marks})
        n = [x["mark"] for x in marks.values()]
        print({k: n.count(k) for k in sorted(set(n))})
        return 0
    return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(sys.argv[1:]))
