"""Chain 940 probe: the listed kinds of Known limit, by company, as rules a first pass can read.

An eye read's first pass marks each kept row before it looks up any settled verdict. Eye read 377
(C940-639) showed the pass marking listed Known limits right from a wrong memory of the review's lists.
This script gathers the rules themselves: every distinct reason a hand-settled Known limit gives after
"listed" in docs/state/c940/settled_verdicts.csv, grouped by the company whose rows it settled, with
the number of rows each settles. It prints no event id and lists no row; a rule names its examples
only as its basis words them. Reading it before a first pass is reading the rules, not looking up the
verdict of a drawn row. The Known limits settled by eye reads alone carry no worded reason and are
only counted.

Usage: python -I runs/c940/probe_ids/listed_kinds_digest.py [settled_verdicts.csv] > out.md
"""
import collections
import csv
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
path = sys.argv[1] if len(sys.argv) > 1 else "docs/state/c940/settled_verdicts.csv"
rows = list(csv.DictReader(open(path, encoding="utf-8")))

by_slug = collections.defaultdict(collections.Counter)
other = collections.Counter()
for r in rows:
    if r["verdict"] != "known limits":
        continue
    basis = re.sub(r"\s+", " ", r["basis"]).strip()
    m = re.match(r"settled by hand: listed(?: \([^)]*\))?: (.*)", basis)
    if not m:
        other["by eye reads" if not basis.startswith("settled by hand") else "by hand, not a listed kind"] += 1
        continue
    rule = m.group(1)
    # the rule is its first clause: up to the first semicolon outside parentheses
    depth, cut = 0, len(rule)
    for i, ch in enumerate(rule):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif ch == ";" and depth == 0:
            cut = i
            break
    by_slug[r["slug"]][rule[:cut].rstrip(" ,.")] += 1

total_listed = sum(sum(c.values()) for c in by_slug.values())
print("# Listed kinds of Known limit, by company")
print()
print(f"From `{path}`: {total_listed} Known limits settled by hand as a listed kind, "
      f"{sum(other.values())} others ({', '.join(f'{k} {v}' for k, v in sorted(other.items()))}).")
print("Each line is a rule as its basis words it, with the number of rows it settles. No row is listed; a rule names its examples as its basis does.")
print()
for slug in sorted(by_slug, key=lambda s: -sum(by_slug[s].values())):
    c = by_slug[slug]
    print(f"## {slug} ({sum(c.values())})")
    print()
    for rule, k in c.most_common():
        print(f"- {k}: {rule}")
    print()
