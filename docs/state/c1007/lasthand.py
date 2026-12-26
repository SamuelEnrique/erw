"""Chain 1007: the last corrections of grammar, after sync, unify and onelines. Exact words in, exact words out."""
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
B = os.environ.get("C1007_PAGES") or "C:/Users/lossa/Documents/erw-c1007/docs/state/c1007/pages"
M = [("cost_of_power_allgrids", "First place: pick a place", "Place: pick a place"),
     ("cost_of_power_allgrids", "{n} local grids", "{n} grid areas"),
     ("battery", "What it made that year, minus yearly costs, covers its debt payments", "What it made that year, after yearly costs, covers its debt payments"),
     ("states", "Sent to other states, minus taken in; lost on the way, an estimate", "Sent to other states minus taken from them; lost on the way, an estimate"),
     ("policy", "{n} more are not shown without their publisher's permission.", "{n} more are not shown without their publishers' permission."),
     ("tour_stop", "Press \"How clean\", beside the title,", "Press \"How clean (CO2)\", above the title,")]
for name, a, b in M:
    path = os.path.join(B, name + ".json")
    text = open(path, encoding="utf-8").read()
    n = text.count(json.dumps(a, ensure_ascii=False)[1:-1])
    done = text.count(json.dumps(b, ensure_ascii=False)[1:-1])
    if n and "--write" in sys.argv:
        text = text.replace(json.dumps(a, ensure_ascii=False)[1:-1], json.dumps(b, ensure_ascii=False)[1:-1])
        json.loads(text)
        open(path, "w", encoding="utf-8", newline="\n").write(text)
    print(("ok " if n or done else "NOT FOUND ") + f"{name}: {n} found, {done} already so: {b[:80]}")
# one sentence under the title: what follows the first goes where it stood as a small note of its own
import re
ONE = {"companies": "One owner's companies are not added up.", "company": None}
for name, note in ONE.items():
    path = os.path.join(B, name + ".json")
    p = json.load(open(path, encoding="utf-8"))
    cut = lambda s: re.split(r"(?<=[a-z0-9'%])\. (?=[A-Z])", s, maxsplit=1)[0].rstrip(".") + "."
    old = p["line"]["new"]
    new = cut(old)
    if new == old: print(f"ok {name}: one sentence already"); continue
    if any(g["text"] not in new for g in p["line"].get("figures", [])): print(f"NOT FOUND {name}: a figure stands in the second sentence: {old}"); continue
    p["line"]["new"] = new
    if p["line"].get("template"): p["line"]["template"] = cut(p["line"]["template"])
    if note and note not in [m["new"] for m in p["messages"]]:
        p["messages"].insert(0, {"when": "a small line under the sentence", "today": "", "new": note, "why": "Readers looked for a whole group under one name."})
    if "--write" in sys.argv: json.dump(p, open(path, "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False)
    print(f"ok {name}: {new}")
