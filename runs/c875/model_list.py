"""Chain 875: the model's own list of the last twelve months in a saved state, and the stage's events of a month.
Usage: model_list.py STATE.json [YYYY-MM]"""
import json
import sys

st = json.load(open(sys.argv[1], encoding="utf-8"))
month = sys.argv[2] if len(sys.argv) > 2 else ""


def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "changed" and isinstance(v, list):
                yield path + "/" + k, v
            else:
                yield from walk(v, path + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from walk(v, f"{path}[{i}]")


for p, v in walk(st):
    print(p, len(v))
    for e in v:
        d = e.get("date", "")
        if not month or d.startswith(month):
            t = e.get("what") or (e.get("text") or {}).get("text") if isinstance(e.get("text"), dict) else e.get("what") or e.get("text")
            print("   ", d, e.get("sources") or (e.get("text") or {}).get("sources") if isinstance(e.get("text"), dict) else e.get("sources"), "|", str(t)[:110])
if month:
    for y in st.get("year_events") or []:
        if y["date"].startswith(month):
            print("stage", y["date"], y["rank"], y["ids"], "|", y["what"][:110])
