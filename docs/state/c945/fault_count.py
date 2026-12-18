"""Chain 945, Part C: counts the faults that chain 930's readers named, from the coded verdicts (fault_codes.json).

Usage: python fault_count.py <folder of chain 930's reports>
It checks that every quote stands word for word in its verdict, then counts, for each code, the verdicts and the tries
that name it, and how often it was one of the faults that held the score down. It writes only its own lines."""
import json
import os
import re
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
REP = sys.argv[1]
F = json.load(open(os.path.join(HERE, "fault_codes.json"), encoding="utf-8"))
verdicts = sorted(f[:-3] for f in os.listdir(REP) if re.search(r"_verdict_[ab]\.md$", f))
text = {v: open(os.path.join(REP, v + ".md"), encoding="utf-8").read() for v in verdicts}
bad = [o for o in F if o["verdict"] not in text or o["quote"] not in text[o["verdict"]]]
print("verdicts in the folder", len(verdicts), "| coded", len({o["verdict"] for o in F}), "| faults", len(F), "| quotes not found", len(bad))
print("verdicts with no fault coded:", sorted(set(verdicts) - {o["verdict"] for o in F}))
tries = {v: v.rsplit("_verdict_", 1)[0] for v in verdicts}
print("tries with verdicts", len(set(tries.values())))
score = {}
for o in F:
    score.setdefault(o["verdict"], set()).add(str(o["score"]))
print("verdicts with two scores coded:", {k: v for k, v in score.items() if len(v) > 1})
V, B, T, N = defaultdict(set), defaultdict(set), defaultdict(set), Counter()
for o in F:
    c = o["code"]
    N[c] += 1
    V[c].add(o["verdict"])
    T[c].add(tries[o["verdict"]])
    if o["blocking"]:
        B[c].add(o["verdict"])
print("code | verdicts of", len(verdicts), "| verdicts where it held the score down | tries | faults in all")
for c in sorted(V, key=lambda c: (-len(V[c]), -len(B[c]))):
    print(f"{c:9} {len(V[c]):3} {len(B[c]):3} {len(T[c]):3} {N[c]:4}")
print("share of verdicts naming each code: uranium try 3 | all other verdicts")
u = [v for v in verdicts if v.startswith("uranium_try3")]
for c in sorted(V, key=lambda c: -len(V[c])):
    print(f"{c:9} {sum(v in V[c] for v in u)} of {len(u)} | {100*sum(v in V[c] for v in verdicts if v not in u)/(len(verdicts)-len(u)):.0f}%")
print("scores by try")
by = defaultdict(list)
for v in verdicts:
    by[tries[v]].append("/".join(sorted(score.get(v, {"?"}))))
for t in sorted(by):
    k = [c for c in V if t in {tries[x] for x in B[c]}]
    print(f"{t:16} {' and '.join(by[t]):10} faults {sum(tries[o['verdict']] == t for o in F):3} held down by {', '.join(sorted(k))}")
