#!/usr/bin/env python3
"""Chain 1007, part D: where one word means two things, or one thing has two names, read out of the page files.

    <venv python> docs/state/c1007/clashes.py             the words used today in more than one sense, by the helpers' own evidence
    <venv python> docs/state/c1007/clashes.py terms       the new terms defined on more than one page in more than one way, and the terms not yet settled
    <venv python> docs/state/c1007/clashes.py labels      today's labels that two pages would now call by two names, and new labels that stand for two of today's
"""

import csv
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))


def pages():
    with open(os.path.join(HERE, "pages.csv"), encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            path = os.path.join(HERE, "pages", r["file"] + ".json")
            if os.path.exists(path):
                with open(path, encoding="utf-8") as g:
                    yield r["file"], json.load(g)


def uses():
    by = defaultdict(list)
    for name, p in pages():
        for u in p.get("uses", []):
            by[u["word"].strip().lower().strip("\"'")].append((name, u["means_here"], u.get("at", "")))
    for w in sorted(by, key=lambda w: (-len({n for n, _, _ in by[w]}), w)):
        rows = by[w]
        if len({m.lower() for _, m, _ in rows}) > 1:
            print(f"\n{w}  ({len(rows)} uses, {len({n for n, _, _ in rows})} pages)")
            for n, m, at in rows:
                print(f"   {n}: {m}  [{at.replace('site/', '', 1)}]")
    print("\nused in one sense only as told:", ", ".join(sorted(w for w in by if len({m.lower() for _, m, _ in by[w]}) < 2)))


def terms():
    with open(os.path.join(HERE, "terms.csv"), encoding="utf-8", newline="") as f:
        settled = {r["term"].lower(): r["means"] for r in csv.DictReader(f)}
    by = defaultdict(lambda: defaultdict(list))
    for name, p in pages():
        for t in p["terms"]:
            by[t["term"].strip().lower()][t["means"]].append(name)
    print("defined in more than one way:")
    for w in sorted(by):
        if len(by[w]) > 1:
            print(f"  {w}" + ("  (settled)" if w in settled else ""))
            for m, ns in by[w].items():
                print(f"     {m}  <- {', '.join(ns)}")
    print("\nnot yet settled, one way:")
    for w in sorted(by):
        if len(by[w]) == 1 and w not in settled:
            m, ns = next(iter(by[w].items()))
            print(f"  {w}: {m}  <- {', '.join(ns)}")


def labels():
    new_of, old_of = defaultdict(lambda: defaultdict(list)), defaultdict(lambda: defaultdict(list))
    for name, p in pages():
        for part in ("controls", "messages"):
            for c in p[part]:
                a, b = (c.get("today") or "").strip(), (c.get("new") or "").strip()
                if a and b:
                    new_of[a.lower()][b].append(name)
                    old_of[b.lower()][a].append(name)
    print("one label today, two new ones:")
    for a in sorted(new_of):
        if len(new_of[a]) > 1:
            print(f"  {a}: " + " | ".join(f"{b} <- {', '.join(sorted(set(ns)))}" for b, ns in new_of[a].items()))
    print("\none new label, several of today's:")
    for b in sorted(old_of):
        if len(old_of[b]) > 1:
            print(f"  {b}: " + " | ".join(f"{a} <- {', '.join(sorted(set(ns)))}" for a, ns in old_of[b].items()))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    {"terms": terms, "labels": labels}.get(sys.argv[1] if len(sys.argv) > 1 else "", uses)()
