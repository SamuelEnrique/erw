"""Chain 805 (s14506): what the ready branch's claim_decimals would change on the weekly hunt's run of 5 December 2026
(the run file of the main checkout, read only): for each row with a claim, the pattern's own decimals against the
decimals the branch would print its two values and its change with. No figure of a row is printed; counts only."""
import io
import json
import os
import sys

os.environ.setdefault("ERW_LOCK_EXEMPT", "1")
sys.path.insert(0, "C:/Users/Shared/Documents/erw-w2h/warehouse/analysis/findings")
import hunt  # noqa: E402

run = json.load(io.open("C:/Users/Shared/Documents/erw/runs/hunt/2026-12-05/hunt.json", encoding="utf-8"))
rows = run["results"] if isinstance(run, dict) and "results" in run else run.get("rows", run)
by = {p["name"]: p for p in hunt.PATTERNS}
print("rows:", len(rows), "| keys of the first:", sorted(rows[0].keys())[:30])
tested = [r for r in rows if r.get("first") is not None and r.get("last") is not None and r.get("change") is not None]
out = {"all": [0, 0, 0], "passing": [0, 0, 0]}
more = {}
for r in tested:
    P = by.get(r.get("pattern"))
    if P is None:
        continue
    nd, ndc = hunt.claim_decimals(P, r)
    for key in ("all",) + (("passing",) if r.get("passed") else ()):
        out[key][0] += 1
        out[key][1] += 1 if nd != P["decimals"] else 0
        out[key][2] += 1 if ndc != nd else 0
    if nd != P["decimals"]:
        more[nd - P["decimals"]] = more.get(nd - P["decimals"], 0) + 1
print("rows with a claim's three numbers:", len(tested))
for key, (n, changed, split) in out.items():
    print(f"{key}: {n} claims; values printed with more decimals than the pattern's: {changed}; change printed with one more decimal than the values: {split}")
print("how many more decimals, over all claims:", dict(sorted(more.items())))
