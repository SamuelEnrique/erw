"""Chain 998: how far each of the 34 startups has got, one rung each, and its named customer.
    ladder.py sheet    fills/p4_ladder.json -> marks/p4_ladder_sheet.json (the claim and its page, for a reader who did not write it)
    ladder.py again    after a mend: only the cells whose claim or page changed -> marks/last/p4_ladder_sheet.json
    ladder.py join     the marks of those (marks/last/p4_ladder_marks.json) take the old ones' place
    ladder.py keep     the rows marked right -> agent/aipower/ladder.md, for the writer; the others are printed
No model call, no network."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RUNGS = ("runs at a datacenter", "runs elsewhere", "sold, not yet running", "reserved or intended", "prototype or test", "plan")
SHEET, MARKS = (os.path.join(HERE, "marks", f"p4_ladder_{x}.json") for x in ("sheet", "marks"))


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def put(p, t):
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(t)


def sheet():
    cells = []
    for i, x, url in rows():
        cells.append({"id": f"{i}.rung", "claim": f"{x['name']}: how far it has got: {x['rung']}. {x['why']}", "url": url, "said": x.get("said"), "as_of": x.get("as_of")})
        if (x.get("customer") or "none named") != "none named":
            cells.append({"id": f"{i}.customer", "claim": f"{x['name']}: customers its pages name: {x['customer']}", "url": x.get("url_customer") or url, "said": x.get("said_customer") or x.get("said")})
    return sorted(cells, key=lambda c: c["url"])


def dump(p, x):
    put(p, json.dumps(x, indent=1, ensure_ascii=False) + "\n")


def rows():
    urls = {}
    for name in ("store3.md", "startups3.md"):
        with open(os.path.join(HERE, "agent", "aipower", name), encoding="utf-8") as f:
            urls.update(re.findall(r"^(S\d+) \|.*?\| (https?://\S+) \|", f.read(), re.M))
    out = []
    for i, x in enumerate(load(os.path.join(HERE, "fills", "p4_ladder.json")), 1):
        assert x["rung"] in RUNGS, x
        url = x.get("url") or urls.get(x.get("source"))
        assert url, f"{x['name']}: no page for {x.get('source')}"
        out.append((f"L{i}", x, url))
    return out


if __name__ == "__main__":
    LAST = [os.path.join(HERE, "marks", "last", f"p4_ladder_{x}.json") for x in ("sheet", "marks")]
    if sys.argv[1] == "sheet":
        cells = sheet()
        dump(SHEET, {"part": "p4_ladder", "rungs": RUNGS, "cells": cells})
        print(len(cells), "cells,", len({c["url"] for c in cells}), "pages")
    elif sys.argv[1] == "again":
        old = {c["id"]: (c["claim"], c["url"]) for c in load(SHEET)["cells"]}
        new = [c for c in sheet() if old.get(c["id"]) != (c["claim"], c["url"])]
        dump(LAST[0], {"part": "p4_ladder", "rungs": RUNGS, "cells": new})
        print(len(new), "changed:", ", ".join(c["id"] for c in new))
    elif sys.argv[1] == "join":
        m, late, seen, now = load(MARKS), load(LAST[1]), {c["id"]: c["claim"] for c in load(LAST[0])["cells"]}, {c["id"]: c["claim"] for c in sheet()}
        for k, v in late["marks"].items():
            if seen[k] == now.get(k):
                m["marks"][k] = v
            else:
                print(k, "changed again: its mark is not taken")
        m["marks"] = {k: v for k, v in m["marks"].items() if k in now}
        dump(MARKS, m)
        dump(SHEET, {"part": "p4_ladder", "rungs": RUNGS, "cells": sheet()})
        print(len(m["marks"]), "marks,", sum(v["mark"] != "right" for v in m["marks"].values()), "not right,", len(set(now) - set(m["marks"])), "without a mark")
    else:
        marks = load(MARKS)["marks"]
        right = lambda k: (marks.get(k) or {}).get("mark") == "right"  # noqa: E731
        kept, out = [], []
        for i, x, url in rows():
            if right(f"{i}.rung"):
                kept.append((RUNGS.index(x["rung"]), x["name"], x["rung"], x.get("customer") if right(f"{i}.customer") else "none named", x.get("source") or url, x["why"]))
            for k in (f"{i}.rung", f"{i}.customer"):
                if k in marks and not right(k):
                    out.append((k, x["name"], marks[k]))
        lines = ["# How far each startup has got, by its own pages (second reader on every row)", "", "| Rung | Startup | Customers named | Page | Why |", "|---|---|---|---|---|"]
        lines += [f"| {r} | {n} | {c} | {s} | {w} |" for _, n, r, c, s, w in sorted(kept)]
        put(os.path.join(HERE, "agent", "aipower", "ladder.md"), "\n".join(lines) + "\n")
        print(len(kept), "rows kept;", {g: sum(k[2] == g for k in kept) for g in RUNGS})
        for o in out:
            print("  not kept:", *o)
