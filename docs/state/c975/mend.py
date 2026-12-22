#!/usr/bin/env python3
"""Chain 975: what a niche's store still lacks after its second reader, as the work list of a mending filler. INTERNAL.
  python docs/state/c975/mend.py KEY      writes docs/state/c975/todo/KEY_mend.md: each cell not kept with the reader's
                                          reason and the claim it was, then each cell the store has empty"""
import glob
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
D = os.path.join(ROOT, "docs", "state", "c975")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import fill as fl  # noqa: E402


def main():
    key = sys.argv[1]
    comp, year = fl.store_companies(key), fl.store_events(key)
    out = [f"# What the `{key}` store still lacks", "", "## Cells the second reader did not mark right", ""]
    for path in sorted(glob.glob(os.path.join(D, "fill", key + "_*.json"))):
        name = os.path.basename(path)[:-5]
        marks = os.path.join(D, "marks", name + ".joined.json")
        if not os.path.exists(marks):
            continue
        fill, marks = json.load(open(path, encoding="utf-8")), json.load(open(marks, encoding="utf-8"))["marks"]
        for cid, claim, x in fl.cells(fill):
            m = marks.get(cid) or {}
            if m.get("mark") != "right":
                out.append(f"- {claim}\n  - page: {x.get('url')}\n  - the reader: {m.get('mark')}: {m.get('why')}")
    out += ["", "## Cells the store has empty", ""]
    for c in comp["companies"]:
        lack = [k for k in ("role", "status", "owner", "round") if not (isinstance(c.get(k), dict) and (c[k].get("applies") is False or c[k].get("checked")))]
        if lack:
            out.append(f"- **{c['name']}**: {', '.join(lack)}")
    out += [f"- plant **{p['plant']}**: owner" for p in comp.get("plants") or [] if not (isinstance(p.get("owner"), dict) and p["owner"].get("checked"))]
    out += [f"- event {e['date']}: {e['what'][:160]}: " + ("not read first-hand" if not e.get("checked") else "no present state")
            for e in year["events"] if not e.get("checked") or not (e.get("state") or {}).get("checked")]
    with open(os.path.join(D, "todo", key + "_mend.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out).replace(chr(0x2014), "-") + "\n")
    print(key, len(out) - 7, "lines")


if __name__ == "__main__":
    main()
