"""Chain 940 (session 26023): each row's MW against its value and unit as written (a GW value times 1,000; words such
as "one" by name; a range's top). Lists every row where they differ, with its settled verdict. Reads the table and
docs/state/c940/settled_verdicts.csv; writes nothing.
    python -I runs/c940/mw_from_words.py TABLE_DIR > runs/c940/probe_ns/mw_from_words.out
"""
import csv, os, re, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
here = os.path.dirname(os.path.abspath(__file__))
S = {r["event_id"]: r["verdict"] for r in csv.DictReader(open(os.path.join(here, "..", "..", "docs", "state", "c940", "settled_verdicts.csv"), encoding="utf-8"))}
WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "a": 1}
n = tot = 0
units = Counter()
for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")):
    v, u = r["x_value_as_written"].strip(), r["x_unit_as_written"].strip()
    if not v or not r["mw"]:
        continue
    tot += 1
    units[u] += 1
    top = re.split(r"\s*(?:-|to|–)\s*", v)[-1].replace(",", "").lstrip("~")
    try:
        x = float(top)
    except ValueError:
        x = WORDS.get(top.lower())
    if x is None:
        n += 1
        print(f"M{n} {r['event_id'][5:]} {r['x_slug']} value={v!r} unit={u!r} mw={r['mw']} (value not read) | {S.get(r['event_id'], '-')}")
        continue
    k = 1000 if u.lower().startswith(("gw", "gigawatt")) else 1
    if abs(x * k - float(r["mw"])) > 0.5:
        n += 1
        print(f"M{n} {r['event_id'][5:]} {r['x_slug']} {r['event_date']} value={v!r} unit={u!r} mw={r['mw']} expected={x * k:g} | {S.get(r['event_id'], '-')}")
print(f"rows with a value and MW: {tot}; units {dict(units)}; differ or not read: {n}")
