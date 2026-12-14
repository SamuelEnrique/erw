"""Chain 910, builder 4 (session 23014): the thirty before and after side by side.

    python runs/c910/b4_thirty_compare.py

Compares warehouse/analysis/research/thirty_c910_results.json (asked before side by side existed) with
docs/state/c910/thirty_after_sides.json (asked after). Every question answered before must be answered after by the
same answer with the same numbers; the questions whose outcome changed are listed. Exit 1 when an earlier answer moved.
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))


def rows(path):
    with open(os.path.join(WT, path), encoding="utf-8") as f:
        j = json.load(f)
    return j["summary"], {r["id"]: r for r in j["rows"]}


def same(a, b):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool):
        return abs(float(a) - float(b)) <= 1e-9 * max(1.0, abs(float(a)))
    return a == b


s0, before = rows("warehouse/analysis/research/thirty_c910_results.json")
s1, after = rows("docs/state/c910/thirty_after_sides.json")
print("before:", json.dumps(s0))
print("after: ", json.dumps(s1))
bad = 0
kept = 0
for k, b in before.items():
    a = after[k]
    if b["outcome"] == "answered":
        diff = sorted(x for x in set(b["numbers"]) | set(a["numbers"]) if not same(b["numbers"].get(x), a["numbers"].get(x)))
        if a["outcome"] != "answered" or a["answer"] != b["answer"] or diff or a.get("reproduced") is not True:
            bad += 1
            print(f"MOVED {k}: {b['answer']} -> {a['outcome']} {a.get('answer')}; numbers that differ: {diff}")
        else:
            kept += 1
            if a["sentence"] != b["sentence"]:
                print(f"same numbers, sentence reworded {k}:\n    before: {b['sentence']}\n    after:  {a['sentence']}")
print(f"answered before: {kept + bad}; answered after by the same answer with the same numbers and reproduced: {kept}; moved: {bad}")
print()
for k, b in before.items():
    a = after[k]
    if b["outcome"] != "answered" and (a["outcome"] != b["outcome"] or a["sentence"] != b["sentence"]):
        print(f"{k} [{a['expect']}] {b['outcome']} -> {a['outcome']}" + (f" by {a['answer']} | reproduced {a.get('reproduced')} | {a['seconds']} s" if a["outcome"] == "answered" else ""))
        print(f"    Q: {a['question']}")
        print(f"    before: {b['sentence']}")
        print(f"    after:  {a['sentence']}")
still = [k for k, b in before.items() if b["outcome"] != "answered" and after[k]["outcome"] == b["outcome"] and after[k]["sentence"] == b["sentence"]]
print()
print("refused before and after, the same sentence:", ", ".join(still))
sys.exit(1 if bad else 0)
