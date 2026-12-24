#!/usr/bin/env python3
"""Chain 998: the marks on cells whose words changed after a first mark take the old marks' place, each signed by the reader who gave it. Run after combine.py partsheet."""
import json
import os

M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "marks")


def load(*p):
    with open(os.path.join(M, *p), encoding="utf-8") as f:
        return json.load(f)


for part, late in (("p2b_plants", ("p2b_plants",)), ("p2b_permits", ("p2b_permits", "kilby"))):
    m = load(part + "_marks.json")
    for x in late:
        n = load("last", x + "_marks.json")
        now = {c["id"]: c["claim"] for c in load(part + "_sheet.json")["cells"]}
        said = {c["id"]: c["claim"] for c in load("last", x + "_sheet.json")["cells"]}
        for i, v in n["marks"].items():
            if now.get(i) == said[i]:      # the mark is of the words that stand now
                m["marks"][i] = v
                m["by"] += "" if n["by"] in m["by"] else "; " + n["by"]
            else:
                print(part, i, "the words changed again since", x)
    with open(os.path.join(M, part + "_marks.json"), "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(m, indent=1, ensure_ascii=False) + "\n")
    print(part, sum(v["mark"] != "right" for v in m["marks"].values()), "not right of", len(m["marks"]))
