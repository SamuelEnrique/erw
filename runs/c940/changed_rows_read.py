"""Chain 940 (session 26023): rows whose reading changed between two tables, and whether an eye read drew each after
the change. A row is keyed by document, figure as written and position in the sentence (x_sentence_sha1, mw,
x_value_as_written); its reading is the fields a mend can move. Reads CSV only.
    python -I runs/c940/changed_rows_read.py runs/c940/table117 runs/c940/table124 "64:117,65:119,66:120,..."
"""
import csv, glob, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
A, B, MAP = sys.argv[1], sys.argv[2], sys.argv[3]
F = ["status", "x_stage_words", "x_state", "x_grid", "x_load_kind", "parties", "x_qualifier", "x_service_date_words", "x_service_year", "x_whose", "mw", "x_measure_words"]


def rows(t):
    out = {}
    for r in csv.DictReader(l for l in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")):
        k = (r["source_url"], r.get("x_sentence_sha1", ""), r.get("x_value_as_written", ""), r["mw"])
        out.setdefault(k, []).append(r)
    return out


def tnum(t):
    return int(re.search(r"table(\d+)", t).group(1))


ra, rb = rows(A), rows(B)
eye = {int(a): int(b) for a, b in (x.split(":") for x in MAP.split(","))}
drawn = {}  # event_id -> list of (eye, table)
here = os.path.dirname(os.path.abspath(__file__))
for e, t in eye.items():
    f = os.path.join(here, f"eye{e}", "kept_60_sample.csv")
    if not os.path.exists(f):
        continue
    for r in csv.DictReader(open(f, encoding="utf-8")):
        drawn.setdefault(r["event_id"], []).append((e, t))
new = gone = changed = 0
unread = []
for k, lb in rb.items():
    la = ra.get(k)
    sig_b = sorted(tuple(r.get(x, "") for x in F) for r in lb)
    if la is None:
        new += 1
        kind = "new"
    elif sorted(tuple(r.get(x, "") for x in F) for r in la) != sig_b:
        changed += 1
        kind = "changed"
    else:
        continue
    ids = [r["event_id"] for r in lb]
    seen = [d for i in ids for d in drawn.get(i, [])]
    print(f"{kind}: {lb[0]['x_slug']} {lb[0]['event_date']} {lb[0]['mw']} [{lb[0]['status']}] {lb[0].get('x_value_as_written','')!r} drawn={seen}")
    if not seen:
        unread.append(lb[0]["event_id"])
for k in ra:
    if k not in rb:
        gone += 1
        r = ra[k][0]
        print(f"gone: {r['x_slug']} {r['event_date']} {r['mw']} [{r['status']}] {r.get('x_value_as_written','')!r}")
print(f"new {new}, changed {changed}, gone {gone}; not drawn by any eye read listed: {len(unread)}")
for i in unread:
    print("  not drawn:", i)
