"""Chain 940 probe: the listed kinds of Known limit, by company, as rules a first pass can read.

An eye read's first pass marks each kept row before it looks up any settled verdict. Eye read 377
(C940-639) showed the pass marking listed Known limits right from a wrong memory of the review's lists.
This script gathers the rules themselves: every distinct reason a hand-settled Known limit gives after
"listed" in docs/state/c940/settled_verdicts.csv, grouped by the company whose rows it settled, with
the number of rows each settles. It prints no event id and lists no row; a rule names its examples
only as its basis words them. Reading it before a first pass is reading the rules, not looking up the
verdict of a drawn row. The Known limits settled by eye reads alone carry no worded reason and are
only counted.

Since C940-643 it adds the dropped side: each distinct reason after "listed" among the dropped
sentences settled as Known limits in docs/state/c940/settled_dropped.csv, by company, after a blind
read of eye read 379 marked one right from its head (PG&E's deck of 24 April 2025).

Usage: python -I runs/c940/probe_ids/listed_kinds_digest.py [settled_verdicts.csv [settled_dropped.csv]] > out.md
"""
import collections
import csv
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
path = sys.argv[1] if len(sys.argv) > 1 else "docs/state/c940/settled_verdicts.csv"
dropped_path = sys.argv[2] if len(sys.argv) > 2 else "docs/state/c940/settled_dropped.csv"
rows = list(csv.DictReader(open(path, encoding="utf-8")))


def first_clause(rule):
    """The rule's first clause: up to the first semicolon outside parentheses."""
    depth, cut = 0, len(rule)
    for i, ch in enumerate(rule):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif ch == ";" and depth == 0:
            cut = i
            break
    return rule[:cut].rstrip(" ,.")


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
    by_slug[r["slug"]][first_clause(m.group(1))] += 1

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

dropped = list(csv.DictReader(open(dropped_path, encoding="utf-8")))
d_by_slug = collections.defaultdict(collections.Counter)
d_other = 0
for r in dropped:
    if r["verdict"] != "known limits":
        continue
    m = re.match(r"settled by hand: listed(?: \([^)]*\))?(?:, and [^:]*)?: (.*)", re.sub(r"\s+", " ", r["basis"]).strip())
    if not m:
        d_other += 1
        continue
    d_by_slug[r["slug"]][first_clause(m.group(1))] += 1

print("# The dropped side: sentences settled as Known limits")
print()
print(f"From `{dropped_path}`: {sum(sum(c.values()) for c in d_by_slug.values())} dropped sentences settled "
      f"by hand as a listed kind, {d_other} others. A sentence here was rightly a row, or its figure is "
      "one the reading should have kept; a blind read marks it a Known limit.")
print()
for slug in sorted(d_by_slug, key=lambda s: -sum(d_by_slug[s].values())):
    c = d_by_slug[slug]
    print(f"## {slug} ({sum(c.values())})")
    print()
    for rule, k in c.most_common():
        print(f"- {k}: {rule}")
    print()
