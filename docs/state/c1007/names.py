"""Chain 1007, helper A: the names of the open pages in in_review.json follow each page's own file (menu.new); can be run again at any time.

    <venv python> docs/state/c1007/names.py
"""
import json, os
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages").replace(os.sep, "/") + "/"
files = {}
for f in os.listdir(T):
    if f.endswith(".json"):
        q = json.load(open(T + f, encoding="utf-8")); files[q["page"]] = q
p = json.load(open(T + "in_review.json", encoding="utf-8"))
for e in p["each"]:
    q = files.get(e["address"]); new = (q or {}).get("menu", {}).get("new")
    if new and new != e["title"]["new"]: print(e["address"], e["title"]["new"], "->", new); e["title"]["new"] = new
    print(f"{e['address']:26} {e['title']['new'][:34]:34} | {e['line']['new']}" + (f"   [{q['title']['new']}]" if q else "   [no file yet]"))
open(T + "in_review.json", "w", encoding="utf-8", newline="\n").write(json.dumps(p, indent=1, ensure_ascii=False) + "\n")
