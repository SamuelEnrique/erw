"""Chain 910: a new set of questions checked against every earlier set by word overlap, so that none repeats one.
Prints, for each new question, the earlier question with the most words in common (Jaccard of the word sets) when it is at
least the threshold. Usage: overlap_check.py <new set.json> <threshold> <earlier set.json> [<earlier set.json> ...]"""
import json
import re
import sys

STOP = {"the", "a", "an", "of", "in", "to", "and", "or", "for", "at", "on", "by", "did", "was", "what", "how", "many", "much", "which",
        "is", "are", "were", "do", "does", "it", "its", "s", "per", "with", "from", "than", "that", "this", "be", "have", "has", "would"}


def words(q):
    return {w for w in re.findall(r"[a-z0-9]+", q.lower()) if w not in STOP}


new = json.load(open(sys.argv[1], encoding="utf-8"))["questions"]
limit = float(sys.argv[2])
old = []
for path in sys.argv[3:]:
    d = json.load(open(path, encoding="utf-8"))
    rows = d["questions"] if isinstance(d, dict) and "questions" in d else d.get("rows", []) if isinstance(d, dict) else d
    for r in rows:
        if isinstance(r, dict) and r.get("question"):
            old.append((path.replace("\\", "/").split("/")[-1], r.get("id", ""), r["question"]))
print(f"{len(new)} new questions against {len(old)} earlier")
flagged = 0
for r in new:
    a = words(r["question"])
    best = max(old, key=lambda o: len(a & words(o[2])) / len(a | words(o[2])))
    j = len(a & words(best[2])) / len(a | words(best[2]))
    if j >= limit:
        flagged += 1
        print(f"{r['id']} {j:.2f} {best[0]}:{best[1]}\n   new: {r['question']}\n   old: {best[2]}")
print(f"flagged at {limit}: {flagged}")
