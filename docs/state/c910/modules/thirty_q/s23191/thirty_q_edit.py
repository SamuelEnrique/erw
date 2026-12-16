"""Chain 910 (session 23191): replace questions of the seventeenth thirty's draft by id, after its overlap check. Keeps the first draft as
thirty_q_draft_v1.json (refuses if that exists) and rewrites the draft in place.

    <python> runs/c910/thirty_q_edit.py <draft.json> <replacements.json>   (replacements: {"id": "new question", ...})
"""
import json
import os
import shutil
import sys

draft, repl = sys.argv[1], sys.argv[2]
keep = draft.replace(".json", "_v1.json")
if not os.path.exists(keep):
    shutil.copyfile(draft, keep)
d = json.load(open(draft, encoding="utf-8"))
new = json.load(open(repl, encoding="utf-8"))
ids = {q["id"] for q in d["questions"]}
assert set(new) <= ids, set(new) - ids
for q in d["questions"]:
    if q["id"] in new:
        q["question"] = new[q["id"]]
assert chr(0x2014) not in json.dumps(d, ensure_ascii=False)
with open(draft, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("replaced", len(new), "in", draft)
