"""D7, item 1: the weekly hunt's run file of 5 December 2026, read as it stands.

Reads C:/Users/Shared/Documents/erw/runs/hunt/2026-12-05/hunt.json (read only). Prints: the 20 patterns with claims
(rows), tested (rows with a claim), passing, drafted; the multiple_comparisons block; each passing claim's p_trend,
q_bh and shape; counts of q under 0.05 and 0.10, steps, full years under 8. The Benjamini-Hochberg q-values are
recomputed here with this file's own function (written from the textbook rule, no import of the engine) and set
against the file's. No figure of a held grid is printed: a held grid's rows carry no figure in the file.
"""
import collections
import io
import json

HUNT = "C:/Users/Shared/Documents/erw/runs/hunt/2026-12-05/hunt.json"
HELD = {"isone", "miso", "nyiso", "spp"}
d = json.load(io.open(HUNT, encoding="utf-8"))
rows = d["results"]
print("file:", HUNT)
print("hunt_version", d["hunt_version"], "| day", d["day"], "| computed_at", d["computed_at"], "| dry_run", d["dry_run"])
print("claims (rows)", d["claims"], "| passed", d["passed"], "| drafts", d["drafts"], "| loaded", d["loaded"], "| failed", d["failed"])
print("blocked_grids", d["blocked_grids"])
print("multiple_comparisons:")
for k, v in d["multiple_comparisons"].items():
    print("   ", k, "=", v)

print("\n1a. The 20 patterns (order of the file's 'patterns')")
print("pattern | module | rows | no figure: held or licensed grid | no claim | tested | passing | failing | drafted | passing by reason")
tot = collections.Counter()
for name in d["patterns"]:
    rs = [r for r in rows if r["pattern"] == name]
    held = [r for r in rs if "passed" not in r and "never drafted" in (r.get("reason") or "")]
    noclaim = [r for r in rs if "passed" not in r and r not in held]
    tested = [r for r in rs if "passed" in r]
    ok = [r for r in tested if r["passed"]]
    drafted = [r for r in rs if r["drafted"]]
    why = collections.Counter()
    for r in ok:
        t = r["reason"]
        if r["drafted"]:
            why["drafted"] += 1
        elif "not new and not changed" in t:
            why["not new, not changed"] += 1
        elif "one interval" in t:
            why["one interval a year"] += 1
        elif "ended" in t:
            why["measure ended"] += 1
        elif "folded" in t:
            why["folded"] += 1
        elif "same numbers" in t:
            why["same numbers"] += 1
        elif "beyond" in t:
            why["beyond a cap"] += 1
        else:
            why["other: " + t[:60]] += 1
    print(f"{name} | {rs[0]['module']} | {len(rs)} | {len(held)} | {len(noclaim)} | {len(tested)} | {len(ok)} | {len(tested) - len(ok)} | {len(drafted)} | {dict(why)}")
    tot.update(rows=len(rs), held=len(held), noclaim=len(noclaim), tested=len(tested), ok=len(ok), drafted=len(drafted))
print("total |", dict(tot))
print("patterns in the file:", len(d["patterns"]), "| patterns with a row:", len({r["pattern"] for r in rows}))
print("reasons of rows with no claim:", dict(collections.Counter((r.get("reason") or "")[:70] for r in rows if "passed" not in r)))
grids_held = collections.Counter()
for r in rows:
    if "passed" not in r and "never drafted" in (r.get("reason") or ""):
        grids_held[r["reason"].split(" needs")[0]] += 1
print("held or licensed rows by grid named in the reason (counts only):", dict(grids_held))
print("tested rows:", sum(1 for r in rows if "passed" in r), "| with p_trend:", sum(1 for r in rows if r.get("p_trend") is not None),
      "| with q_bh:", sum(1 for r in rows if r.get("q_bh") is not None), "| with shape:", sum(1 for r in rows if r.get("shape")))
print("tested rows by full years (years_after + 1):", dict(sorted(collections.Counter(r["years_after"] + 1 for r in rows if "passed" in r).items())))
print("failing rows by the tests they fail:")
fc = collections.Counter()
for r in rows:
    if "passed" in r and not r["passed"]:
        for t in r["tests"]:
            if not t["passed"]:
                fc[t["name"]] += 1
for k, v in fc.items():
    print("   ", v, k)


# ---- Benjamini-Hochberg, my own: q_(i) = min over j >= i of p_(j) * m / j, capped at 1
def bh(ps):
    m = len(ps)
    order = sorted(range(m), key=lambda i: ps[i])
    q = [None] * m
    running = 1.0
    for rank in range(m, 0, -1):
        i = order[rank - 1]
        running = min(running, ps[i] * m / rank)
        q[i] = running
    return q


withp = [r for r in rows if r.get("p_trend") is not None]
mine = bh([r["p_trend"] for r in withp])
worst = max(abs(a - r["q_bh"]) for a, r in zip(mine, withp))
print(f"\n1b. Benjamini-Hochberg over the {len(withp)} trend p-values, recomputed here: largest absolute difference from the file's q_bh = {worst:.3g}")
print("    of the", len(withp), "claims with a p: p under 0.05:", sum(1 for r in withp if r["p_trend"] < 0.05), "| q under 0.05:", sum(1 for r in withp if r["q_bh"] < 0.05),
      "| q under 0.10:", sum(1 for r in withp if r["q_bh"] < 0.10))
print("    if the round were all", sum(1 for r in rows if 'passed' in r), "tested claims (the", sum(1 for r in rows if 'passed' in r) - len(withp),
      "without a p have under three full years and can have no trend p): the q-values rest on", len(withp), "claims, as the file's block says")

print("\n1c. The passing claims (the file's own fields)")
print("key | full years | first_year to last_year | direction | strength | p_trend | q_bh | shape | break_year | drafted | reason")
ok = sorted((r for r in rows if r.get("passed")), key=lambda r: r["key"])
for r in ok:
    sh = r.get("shape")
    shape = "none (under 4 years)" if not sh else ("step" if sh["step_better"] else "trend")
    held = r["region"].split("_")[0].lower() in HELD
    assert not held, r["key"]
    print(f"{r['key']} | {r['years_after'] + 1} | {r['first_year']} to {r['last_year']} | {r['direction']} | {r['strength']} | "
          f"{'none' if r.get('p_trend') is None else format(r['p_trend'], '.4g')} | {'none' if r.get('q_bh') is None else format(r['q_bh'], '.4g')} | "
          f"{shape} | {sh['break_year'] if sh and sh['step_better'] else ''} | {r['drafted']} | {r['reason'][:90]}")
print("\n1d. Counts over the", len(ok), "passing claims")
print("   with a p_trend:", sum(1 for r in ok if r.get("p_trend") is not None))
print("   p_trend under 0.05:", sum(1 for r in ok if r.get("p_trend") is not None and r["p_trend"] < 0.05))
print("   q_bh under 0.05:", sum(1 for r in ok if r.get("q_bh") is not None and r["q_bh"] < 0.05))
print("   q_bh under 0.10:", sum(1 for r in ok if r.get("q_bh") is not None and r["q_bh"] < 0.10))
print("   q_bh 0.10 or more:", sum(1 for r in ok if r.get("q_bh") is not None and r["q_bh"] >= 0.10))
print("   a step by the engine's rule (shape.step_better true):", sum(1 for r in ok if r.get("shape") and r["shape"]["step_better"]))
print("   a trend by the engine's rule:", sum(1 for r in ok if r.get("shape") and not r["shape"]["step_better"]))
print("   by full years:", dict(sorted(collections.Counter(r["years_after"] + 1 for r in ok).items())))
print("   on fewer than 8 full years:", sum(1 for r in ok if r["years_after"] + 1 < 8))
print("   a step and q under 0.05:", sum(1 for r in ok if r["shape"]["step_better"] and r["q_bh"] < 0.05),
      "| a trend and q under 0.05:", sum(1 for r in ok if not r["shape"]["step_better"] and r["q_bh"] < 0.05))
print("   a trend, q under 0.05 and 8 or more full years:", sum(1 for r in ok if not r["shape"]["step_better"] and r["q_bh"] < 0.05 and r["years_after"] + 1 >= 8))
print("   by pattern:", dict(collections.Counter(r["pattern"] for r in ok)))
can = [r for r in rows if "passed" in r and r["years_after"] + 1 >= 4]
print(f"   claims with four or more full years (the fewest that can pass all five tests): {len(can)}; passing among them: {sum(1 for r in can if r['passed'])} "
      f"= {sum(1 for r in can if r['passed']) / len(can) * 100:.1f} percent; claims on two full years (tests 2 and 4 fail by rule): "
      f"{sum(1 for r in rows if 'passed' in r and r['years_after'] + 1 == 2)}, passing among them: {sum(1 for r in rows if r.get('passed') and r['years_after'] + 1 == 2)}")
for n in (4, 6, 7, 11):
    g = [r for r in rows if "passed" in r and r["years_after"] + 1 == n]
    print(f"   {n} full years: {len(g)} claims, {sum(1 for r in g if r['passed'])} passing, {sum(1 for r in g if r['passed'] and r['shape']['step_better'])} of the passing a step")
print("   passing, a trend by the rule, q under 0.05, 8 or more full years:", [r["key"] for r in ok if not r["shape"]["step_better"] and r["q_bh"] < 0.05 and r["years_after"] + 1 >= 8])
print("   passing with p_trend 0.05 or more:", [(r["key"], round(r["p_trend"], 3)) for r in ok if r["p_trend"] >= 0.05])
print("   the two drafted:", [(r["key"], r["draft_id"], round(r["p_trend"], 4), round(r["q_bh"], 4), r["shape"]["step_better"], r["shape"]["break_year"], r["years_after"] + 1) for r in ok if r["drafted"]])
