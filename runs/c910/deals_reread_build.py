"""Chain 910 (session 23001): the reader's grades of the 106 deals (runs/c910/deals_reread_grades.csv, written by hand
against runs/c910/deals_reread.txt) joined to their event_id and presence today, with changed_since computed against
the 6 November grades. Writes docs/reviews/extraction-read-2026-12-14/deals_106.csv. Checks the grades' vocabulary,
the notes' length, that no note holds an em dash, and lists every quoted phrase not found in the row's stories.
Run from the repository root: .venv\\Scripts\\python.exe runs/c910/deals_reread_build.py
"""
import json, os, re, sys
import pandas as pd

SP = "docs/reviews/deals-audit-2026-11-06/"
OUT_DIR = "docs/reviews/extraction-read-2026-12-14/"
g = pd.read_csv("runs/c910/deals_reread_grades.csv", dtype=str, keep_default_na=False)
old = pd.read_csv(SP + "sample_deals.csv", dtype=str).fillna("")
draw = {r["n"]: r for r in json.load(open("runs/c910/deals_reread.json", encoding="utf-8"))["deals"]}

GR = ["not_a_deal", "party", "kind", "kind_ok", "mw", "mwh", "usd", "price", "term", "status", "ai_power", "place",
      "confidence_fit"]
ALLOWED = {"not_a_deal": {"0", "1"}, "party": {"ok", "wrong", "incomplete", "unnamed", "na"}, "kind_ok": {"0", "1"},
           "mw": {"ok", "missed", "wrong", "invented"}, "mwh": {"ok", "missed", "wrong", "invented"},
           "usd": {"ok", "missed", "wrong", "invented"}, "price": {"ok", "missed", "wrong", "invented"},
           "term": {"ok", "missed", "wrong", "invented"}, "status": {"ok", "wrong", "missed", "unsupported"},
           "ai_power": {"ok", "wrong"}, "place": {"ok", "missed", "wrong"},
           "confidence_fit": {"ok", "too_high", "too_low"}}
bad = []
if list(g.n) != list(old.n) or len(g) != 106:
    bad.append("the grades' rows are not D001 to D106 in order")
for c, vals in ALLOWED.items():
    for r in g[~g[c].isin(vals)].itertuples():
        bad.append(f"{r.n}: {c}={getattr(r, c)!r} is not a grade of the rubric")
for r in g[(g.not_a_deal == "1") != (g.party == "na")].itertuples():
    bad.append(f"{r.n}: party na and not_a_deal 1 go together")

DASH = chr(0x2014)
def norm(s):
    return " ".join(str(s).replace(chr(0x2019), "'").replace(chr(0x2018), "'").split()).lower()

rows, misses = [], []
for r, o in zip(g.itertuples(), old.itertuples()):
    d = draw[r.n]
    assert d["event_id"] == o.event_id
    # changed_since: the graded fields whose grade differs (the reader's kind word is not compared, kind_ok is)
    ch = [c for c in GR if c != "kind" and getattr(r, c) != getattr(o, c)]
    note = r.note
    calls = [c for c in r.calls.split(";") if c]
    for c in calls:
        if c not in ch:
            bad.append(f"{r.n}: call on {c} but its grade is the 6 November grade")
    if calls:
        note += f" [reader's call on the same stored value: {'; '.join(calls)}]"
    if len(note) >= 300:
        bad.append(f"{r.n}: note is {len(note)} characters")
    if DASH in note:
        bad.append(f"{r.n}: em dash in the note")
    blob = norm(" ".join([s.get("title", "") + " " + s.get("summary", "") for s in d["stories"]]
                         + [e["evidence"] for e in d["evidence"]]
                         + [str(v) for v in d.get("today", {}).values()]))
    for q in re.findall(r"'([^']{12,})'", note):
        if len(q.split()) >= 25:
            bad.append(f"{r.n}: a quoted phrase of {len(q.split())} words")
        for part in q.split(" ... "):
            if norm(part) not in blob:
                misses.append(f"{r.n}: {part!r}")
    present = {"yes": "yes", "folded": "folded", "removed": "removed"}[d["present_today"]]
    rows.append({"n": r.n, "event_id": o.event_id, "present_today": present, **{c: getattr(r, c) for c in GR},
                 "changed_since": ";".join(ch), "note": note})
print("quoted phrases not found in the row's stories, evidence or stored fields:", len(misses))
for m in misses:
    print("  ", m)
if bad:
    print("NOT WRITTEN:")
    for b in bad:
        print("  ", b)
    sys.exit(1)
os.makedirs(OUT_DIR, exist_ok=True)
out = pd.DataFrame(rows)
out.to_csv(OUT_DIR + "deals_106.csv", index=False, lineterminator="\n", encoding="utf-8")
print(len(out), "rows written to", OUT_DIR + "deals_106.csv;", (out.changed_since != "").sum(), "with a grade that differs")
