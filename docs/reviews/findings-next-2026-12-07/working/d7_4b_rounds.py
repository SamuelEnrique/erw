"""D7, item 4, a side check: what changed in the round between the hunts of 28 November and 5 December 2026.

The round's line on a draft ('This hunt tested 96 claims and 25 passed') was 88 tested a week before. Reads the two
run files (read only) and prints the keys whose state changed (no claim, tested, passing), by key only; and whether
the two drafts' q-values moved.
"""
import io
import json

HUNT = "C:/Users/Shared/Documents/erw/runs/hunt/"
a = json.load(io.open(HUNT + "2026-11-28/hunt.json", encoding="utf-8"))
b = json.load(io.open(HUNT + "2026-12-05/hunt.json", encoding="utf-8"))
print("28 November:", a["multiple_comparisons"]["claims_tested"], "tested,", a["multiple_comparisons"]["claims_passing"], "passing,", a["multiple_comparisons"]["claims_with_a_trend_p"], "with a trend p; rows", a["claims"])
print("5 December:", b["multiple_comparisons"]["claims_tested"], "tested,", b["multiple_comparisons"]["claims_passing"], "passing,", b["multiple_comparisons"]["claims_with_a_trend_p"], "with a trend p; rows", b["claims"])
ra, rb = {r["key"]: r for r in a["results"]}, {r["key"]: r for r in b["results"]}


def state(r):
    if r is None:
        return "no row"
    if "passed" not in r:
        return "no figure (held or licensed grid)" if "never drafted" in (r.get("reason") or "") else "no claim"
    return ("passing" if r["passed"] else "failing") + f", {r['years_after'] + 1} full years"


moved = [(k, state(ra.get(k)), state(rb.get(k))) for k in sorted(set(ra) | set(rb)) if state(ra.get(k)) != state(rb.get(k))]
print("keys whose state differs:", len(moved))
for k, x, y in moved:
    print("  ", k, "|", x, "->", y)
for k in ("stress_day_imports|caiso", "stress_day_imports|ercot"):
    print(k, "| 28 November: p", ra[k]["p_trend"], "q", ra[k]["q_bh"], "| 5 December: p", rb[k]["p_trend"], "q", rb[k]["q_bh"])
pa = sorted(k for k, r in ra.items() if r.get("passed"))
pb = sorted(k for k, r in rb.items() if r.get("passed"))
print("passing keys the same on both days:", pa == pb, len(pa), len(pb))
