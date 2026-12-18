"""Print each kept row of an eye read with its key, and the digest's parts that hold the key.

Since C940-666. Eye read 394 marked a row a Known limit by matching the number of a covers entry
and not its figure as written (Oncor's "19 gigawatts" of 5 November 2026 against the entry
"19 GW" of the same filing, C940-665). The key is the one listed_kinds_digest.py prints for
every entry since C940-663: the figure as written, the filing date, the form, the filer and
the state as read. A row whose key stands in no part is on no list; a row whose key stands
in a part is on that part's list. The read of each row stays the reader's: this script says
only where a key is listed, not what the row's verdict is.

Usage: python -I runs/c940/probe_ids/eye_keys.py runs/c940/eyeN
"""
import csv
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
eye = sys.argv[1]
digest = open("runs/c940/probe_ids/listed_kinds_digest.out", encoding="utf-8").read()
parts = re.split(r"^# ", digest, flags=re.M)
table = "runs/c940/table138/large_load_utility_filings.csv"
rows = {
    t["event_id"]: t
    for t in csv.DictReader(l for l in open(table, encoding="utf-8") if not l.startswith("#"))
}
for n, k in enumerate(csv.DictReader(open(f"{eye}/kept_60_sample.csv", encoding="utf-8")), 1):
    t = rows[k["event_id"]]
    written = (t["x_value_as_written"] + " " + t["x_unit_as_written"]).strip()
    key = f"{written} ({t['event_date'][:10]} {t['x_form']}, {t['parties']}, {t['x_state'] or 'no state'})"
    # Since C940-675: the key must start where an entry starts, not inside a longer figure. Eye read
    # 401's Oncor "4 GW (2026-11-05 8-K, ...)" was found inside the covers entry "24 GW (2026-11-05 8-K, ...)".
    # An entry starts a covers list ("covers: "), follows "; " in it, or starts a list line ("- ", "- slug: ").
    pattern = re.compile(r"(?:^- |^- [a-z]+: |covers: |; )" + re.escape(key), re.M)
    where = [p.split("\n", 1)[0] for p in parts if pattern.search(p)]
    print(f"K{n} {key} -> {'; '.join(where) if where else 'on no list'}")
