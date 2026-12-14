"""Chain 910 (session 23001): the ready patch of deals_106.md (a function reread() for warehouse/deals/fields.py,
not applied) run here, outside the warehouse, on the 106 sampled rows: the body below is the patch's body with the
module's names qualified. Counts what it changes against the reader's grades. Nothing is written.
Run from the repository root: .venv\\Scripts\\python.exe runs/c910/deals_reread_patchcheck.py
"""
import importlib.util, json
import pandas as pd

spec = importlib.util.spec_from_file_location("c910_deal_fields", "warehouse/deals/fields.py")
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)


def reread(row, evidence, text):
    out, notes = dict(row), []
    if (out.get("fields_version") or "") != "upgraded":
        return out, notes
    parties = [p for p in str(out.get("other_parties") or "").split(";") if p.strip()]
    k, kb = F.kind_of({**out, "kind": "", "other_parties": parties, "evidence": " ".join(evidence)}, text)
    if k != (out.get("kind") or ""):
        notes.append(f"kind {out.get('kind')!r} to {k!r}: {kb}")
        out.update(kind=k, kind_basis=kb)
    if not (out.get("status") or "").strip() and not (out.get("stage") or "").strip():
        for ev in evidence:
            s, span = F.stage_from_words(ev)
            if s:
                notes.append(f"stage {s!r} from the words {span!r}")
                out["stage"] = s
                break
    return out, notes


g = pd.read_csv("docs/reviews/extraction-read-2026-12-14/deals_106.csv", dtype=str, keep_default_na=False).set_index("n")
draw = json.load(open("runs/c910/deals_reread.json", encoding="utf-8"))["deals"]
kind_fixed = kind_ok_changed = stage_fixed = stage_ok_changed = rows_changed = 0
for d in draw:
    t, r = d["today"], g.loc[d["n"]]
    evs = [e["evidence"] for e in d["evidence"] if e["evidence"]]
    raw = " ".join((s.get("title", "") + " " + s.get("summary", "")) for s in d["stories"])
    new, notes = reread(t, evs, raw)
    rows_changed += bool(notes)
    if new["kind"] != t["kind"]:
        if r.kind_ok == "0" and new["kind"] == r.kind:
            kind_fixed += 1
        else:
            kind_ok_changed += 1
            print("  kind changed off the reader's grade:", d["n"], notes)
    if new["stage"] != t["stage"]:
        if r.status == "missed":
            stage_fixed += 1
        else:
            stage_ok_changed += 1
            print("  stage set where the reader graded status", r.status, ":", d["n"], notes)
    # a second pass changes nothing more
    again, notes2 = reread(new, evs, raw)
    assert again == new and not [x for x in notes2 if x.startswith("stage")], d["n"]
print(f"rows changed: {rows_changed} of {len(draw)}")
print(f"kind: {kind_fixed} faults removed, {kind_ok_changed} other changes")
print(f"stage: {stage_fixed} status-missed faults removed, {stage_ok_changed} other changes")
