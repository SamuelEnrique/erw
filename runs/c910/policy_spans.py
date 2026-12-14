"""Chain 910 (session 23002): is each evidence span of the sample's rows a real span of the row's own text?
For every span of dates_evidence (split on " | "), next_step_evidence, figure_evidence and place_words of the 60 rows of
runs/c910/policy_sample.json: found word for word (whitespace folded) in the row's title, abstract or first paragraph;
else in the printed text this machine holds for the row (tags and page marks taken out); else "not checkable" (the row
keeps no text that could hold it) or "not found" (a text is held and the span is not in it). Read only."""
import html
import json
import re


def fold(s):
    s = html.unescape(re.sub(r"<[^>]+>", "", s or ""))
    s = re.sub(r"\s*\[\[Page \d+\]\]\s*", " ", s)
    return re.sub(r"\s+", " ", s).strip()


rows = json.load(open("runs/c910/policy_sample.json", encoding="utf-8"))
tot = {}
for r in rows:
    own = fold(" ".join([r["title"], r["abstract"], r["first_paragraph"]]))
    full = ""
    if r["printed_text_local"]:
        with open(f"warehouse/raw/policy_sources/fr_text/{r['fr_document_number']}.txt", encoding="utf-8", errors="replace") as f:
            full = fold(f.read())
    spans = [("dates_evidence", s) for s in r["dates_evidence"].split(" | ") if s] + \
            [(c, r[c]) for c in ("next_step_evidence", "figure_evidence", "place_words") if r[c]]
    for field, s in spans:
        s = fold(s)
        if s.startswith("the Federal Register's record:"):
            res = "the record's field"
        elif s in own:
            res = "in the row's text"
        elif full and s in full:
            res = "in the printed text held"
        elif full:
            res = "not found"
        else:
            res = "not checkable"
        tot[res] = tot.get(res, 0) + 1
        if res == "not found":
            print(f"{r['n']} {field}: NOT FOUND: {s[:160]}")
print("spans:", sum(tot.values()))
for k in sorted(tot):
    print(f"  {k}: {tot[k]}")
