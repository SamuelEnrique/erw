"""Chain 910 (session 23001): per fault class, the count on 6 November 2026 (sample_deals.csv, session 2231) and the
count today (deals_106.csv, the same 106 event_ids read again in today's table), with the rows that stay, went and
are new, and the rows clean on every field then and now. The classes are those of the audit's tally.py.
Run from the repository root: .venv\\Scripts\\python.exe runs/c910/deals_reread_tally.py [out.txt]
"""
import json, sys
import pandas as pd

SP = "docs/reviews/deals-audit-2026-11-06/"
RD = "docs/reviews/extraction-read-2026-12-14/"
b = pd.read_csv(SP + "sample_deals.csv", dtype=str).fillna("")
a = pd.read_csv(RD + "deals_106.csv", dtype=str, keep_default_na=False)
assert list(a.event_id) == list(b.event_id) and len(a) == 106
out = []
def p(s=""):
    out.append(s)

def classes(d):
    nd = d.not_a_deal == "1"
    return [("Not a deal", nd),
            ("A party wrong", d.party == "wrong"), ("A party missed (incomplete)", d.party == "incomplete"),
            ("A party a description (unnamed)", d.party == "unnamed"),
            ("Kind wrong or no word for it", (d.kind_ok == "0") & ~nd),
            ("MW missed", d.mw == "missed"), ("MW wrong", d.mw.isin(["wrong", "invented"])),
            ("MWh missed or wrong", d.mwh.isin(["missed", "wrong", "invented"])),
            ("USD missed", d.usd == "missed"), ("USD wrong (another sum)", d.usd.isin(["wrong", "invented"])),
            ("Price missed", d.price == "missed"), ("Price wrong (not an energy price)", d.price.isin(["wrong", "invented"])),
            ("Term missed or wrong", d.term.isin(["missed", "wrong", "invented"])),
            ("Status missed", d.status == "missed"), ("Status wrong or unsupported", d.status.isin(["wrong", "unsupported"])),
            ("AI-power tag wrong", d.ai_power == "wrong"),
            ("Place missed", d.place == "missed"), ("Place wrong", d.place == "wrong"),
            ("Confidence too high", d.confidence_fit == "too_high"), ("Confidence too low", d.confidence_fit == "too_low")]

def clean(d):
    return ((d.not_a_deal == "0") & (d.party == "ok") & (d.kind_ok == "1")
            & d[["mw", "mwh", "usd", "price", "term", "status", "ai_power", "place", "confidence_fit"]].eq("ok").all(axis=1))

p("The 106 deals of the audit of 6 November 2026, read again in today's table (14 December 2026)")
p(f"rows: {len(a)}; present today: " + ", ".join(f"{k} {v}" for k, v in a.present_today.value_counts().items()))
try:
    draw = json.load(open("runs/c910/deals_reread.json", encoding="utf-8"))
    t = pd.DataFrame([x["today"] for x in draw["deals"] if x["present_today"] == "yes"])
    p(f"today's table: {draw['table_rows']} rows, {draw['evidence_rows']} evidence rows")
    p("fields_version of the sampled rows: " + ", ".join(f"{k} {v}" for k, v in t.fields_version.value_counts().items()))
    p(f"sampled rows extracted before 2026-11-06: {(t.extracted_at < '2026-11-06').sum()} of {len(t)}"
      f" (latest extracted_at {t.extracted_at.max()})")
    p(f"sampled rows with a stage: {(t.stage != '').sum()}; with a flag: {(t['flags'] != '').sum()};"
      f" with a status_history: {(t.status_history != '').sum()}")
except FileNotFoundError:
    p("(runs/c910/deals_reread.json is not on this machine: the stored fields' lines are left out)")
p()
# the same reader: today's grades with every reader's call on the same stored value put back to the 6 November grade
# (the note's bracket names the fields; a call on not_a_deal carries the party grade with it)
h = a.copy()
MARK = "[reader's call on the same stored value: "
for i, r in a.iterrows():
    if MARK in r.note:
        for f in r.note.split(MARK)[1].rstrip("]").split("; "):
            h.loc[i, f] = b.loc[i, f]
            if f == "not_a_deal":
                h.loc[i, "party"] = b.loc[i, "party"]
p("class | 6 Nov | today | today, the 6 Nov reader's calls kept | stays | went | new | went: rows | new: rows")
for (name, mb), (_, ma), (_, mh) in zip(classes(b), classes(a), classes(h)):
    mb, ma = mb.values, ma.values
    stays, went, new = (mb & ma), (mb & ~ma), (~mb & ma)
    p(f"{name} | {mb.sum()} | {ma.sum()} | {mh.sum()} | {stays.sum()} | {went.sum()} | {new.sum()} | "
      f"{' '.join(a.n[went]) or '-'} | {' '.join(a.n[new]) or '-'}")
p()
p(f"fault marks in all, the 6 Nov reader's calls kept: {sum(int(m.sum()) for _, m in classes(h))};"
  f" rows clean on every field so: {clean(h).sum()} of 106")
anyb = pd.concat([m for _, m in classes(b)], axis=1).any(axis=1)
anya = pd.concat([m for _, m in classes(a)], axis=1).any(axis=1)
p(f"fault marks in all: 6 Nov {sum(int(m.sum()) for _, m in classes(b))}, today {sum(int(m.sum()) for _, m in classes(a))}")
p(f"rows with a fault of any class: 6 Nov {anyb.sum()}, today {anya.sum()}")
cb, ca = clean(b).values, clean(a).values
p(f"rows clean on every field: 6 Nov {cb.sum()} of 106, today {ca.sum()} of 106; clean both times {(cb & ca).sum()}")
p(f"clean then, not today ({(cb & ~ca).sum()}): {' '.join(a.n[cb & ~ca]) or '-'}")
p(f"not clean then, clean today ({(~cb & ca).sum()}): {' '.join(a.n[~cb & ca]) or '-'}")
p()
marks = pd.concat([m.rename(name) for name, m in classes(a)], axis=1)
per_row = marks.sum(axis=1)
p("rows by fault marks today: " + ", ".join(f"{k} marks {v} rows" for k, v in per_row.value_counts().sort_index().items()))
p("the rows with two or more marks today:")
for i in per_row[per_row >= 2].sort_values(ascending=False, kind="stable").index:
    p(f"  {a.n[i]}: {per_row[i]} ({'; '.join(c for c in marks.columns if marks.loc[i, c])})")
p()
try:
    full = pd.read_csv("warehouse/output/energy_deals.csv", comment="#", dtype=str, low_memory=False).fillna("")
    p(f"the whole table today: {len(full)} rows; fields_version: "
      + ", ".join(f"{k or 'empty'} {v}" for k, v in full.fields_version.value_counts().items())
      + f"; extracted on or after 2026-11-06: {(full.extracted_at >= '2026-11-06').sum()}"
      + f"; latest extracted_at {full.extracted_at.max()}")
except FileNotFoundError:
    p("(warehouse/output/energy_deals.csv is not on this machine: the whole table's line is left out)")
p()
ch = a[a.changed_since != ""]
p(f"rows whose grade differs on a field: {len(ch)}")
call = a.note.str.contains("reader's call on the same stored value", regex=False)
p(f"of them, rows with a reader's call on the same stored value: {call.sum()} ({' '.join(a.n[call])})")
for r in ch.itertuples():
    p(f"  {r.n}: {r.changed_since}")
text = "\n".join(out) + "\n"
print(text, end="")
if len(sys.argv) > 1:
    open(sys.argv[1], "w", encoding="utf-8", newline="\n").write(text)
