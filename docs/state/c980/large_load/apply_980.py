"""Chain 980: large_load_utility_filings with the mends of mends_980.csv. No request, no sum.
  python -I apply_980.py <the built table> <out> <mends_980.csv, kept beside the internal table>        exit 0 written, 1 a held value is not the one the list names"""
import collections, csv, datetime as dt, os, sys
src, out, mends = sys.argv[1:4]
L = open(src, encoding="utf-8").readlines(); n = next(i for i, l in enumerate(L) if l[0] != "#")
rd = csv.DictReader(L[n:]); cols = rd.fieldnames; rows = list(rd); by = {r["event_id"]: r for r in rows}
bad, done, stage = [], 0, set()
for m in csv.DictReader(l for l in open(mends, encoding="utf-8") if l[0] != "#"):
    r = by.get(m["event_id"])
    if r is None or (m["held"] != "*" and r[m["field"]] != m["held"]): bad.append((m["event_id"], m["field"], r and r[m["field"]])); continue
    r[m["field"]] = m["now"]; done += 1
    if m["field"] == "status": r["x_stage_basis"] = "read by eye (chain 980)"
    if m["field"] == "x_grid": r["x_grid_basis"] = "read by eye (chain 980)"
    if m["field"] == "x_state": r["x_state_basis"] = "read by eye (chain 980)"
extra = os.path.join(os.path.dirname(os.path.abspath(mends)), "rows_980.csv")  # rows the readers missed, each read by eye
new = list(csv.DictReader(open(extra, encoding="utf-8"))) if os.path.exists(extra) else []
bad += [(r["event_id"], "already in the table", "") for r in new if r["event_id"] in by]
rows = sorted(rows + new, key=lambda r: (r["x_slug"], r["event_date"], r["source_url"], r["event_id"]))
if bad: print("not applied:", bad); sys.exit(1)
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
with open(out, "w", newline="", encoding="utf-8") as f:
    f.writelines(L[:n]); f.write(f"# Mended: {dt.datetime.now(dt.timezone.utc):%Y-%m-%dT%H:%M:%SZ} (UTC) by docs/state/c980/large_load/apply_980.py: {done} cells and {len(new)} row added, each with its reason in the list kept beside this table\n")
    w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n"); w.writeheader(); w.writerows(rows)
print(len(rows), "rows;", done, "cells mended;", dict(collections.Counter(r["status"] for r in rows)))
