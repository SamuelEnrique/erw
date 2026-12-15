"""Chain 910 (session 23158): replace questions of the fifteenth thirty's draft by id, after an overlap check. Writes the draft in place.
    <python> thirty_o_replace.py <draft.json> <replacements.json>   (replacements: {id: {"subject": ..., "question": ...}})"""
import json
import sys

path, rep = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
d = json.load(open(path, encoding="utf-8"))
for q in d["questions"]:
    if q["id"] in rep:
        q.update(rep.pop(q["id"]))
assert not rep, rep
assert chr(0x2014) not in json.dumps(d, ensure_ascii=False)
with open(path, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print("replaced; questions", len(d["questions"]))
