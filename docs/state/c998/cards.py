#!/usr/bin/env python3
"""Chain 998: the startups' cards (problem, solution, founders, raised, people, founded, place), which the course's store has no cell for.
The rules are fill.py's, by its own functions: a primary page, the page's own words, every figure in those words, a second reader on every cell.

    cards.py check FILE [FILE ...]          the form, the pages, the words
    cards.py sheet FILE --out SHEET         the second reader's list (nothing of the filler's reasoning)
    cards.py merge FILE --marks MARKS       the cells marked right go into docs/state/c998/cards.json; the others are listed in cards_dropped.json

A card with "mend": true carries only the cells that change. Beside the seven fields a card may carry priced, background, buys, now and stage.

FILE: {"by", "day", "cards": [{"name", "part", FIELD: {"value", "url", "said", "publisher"}, ..., "not_found": {FIELD: "where looked"}}]}
Exit 0 clean, 1 something is wrong, 2 bad input. No model call."""
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import fill as fl  # noqa: E402

FIELDS = ("problem", "solution", "founders", "raised", "people", "founded", "place")
MORE = ("priced", "background", "buys", "now", "stage")      # pass 2 and 3, what the readers asked for: never required
PARTS = ("On-site gas generation", "Fuel cells", "Batteries at the site", "Small reactors", "Site finders and grid connection", "Buyers and builders")
STORE = os.path.join(ROOT, "docs", "state", "c998", "cards.json")
CLAIM = {"problem": "the problem it says it solves", "solution": "what it sells or builds", "founders": "its founders", "raised": "the money it says it has raised",
         "people": "how many people work there", "founded": "the year it was founded", "place": "where its head office is",
         "priced": "what a round or a sale valued it at", "background": "what its founders did before", "buys": "what the last round is for", "now": "where it stands", "stage": "the stage of its last round"}


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def put(p, x):
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(x, indent=1, ensure_ascii=False) + "\n")


def cells(x):
    for i, c in enumerate(x["cards"], 1):
        for k in FIELDS + MORE:
            if isinstance(c.get(k), dict) and c[k].get("value"):
                yield f"k{i}.{k}", f"{c['name']}: {CLAIM[k]}: {c[k]['value']}" + (f" (as of {c[k]['as_of']})" if c[k].get("as_of") else ""), c[k], c["name"], k


def check(x):
    out, seen = [], set()
    if not x.get("by") or not x.get("day"):
        out.append("no by or no day")
    for c in x["cards"]:
        n = fl.cl.norm(c["name"])
        if n in seen:
            out.append(f"{c['name']}: twice")
        seen.add(n)
        if c.get("part") not in PARTS:
            out.append(f"{c['name']}: part {c.get('part')!r}")
        out += [f"{c['name']}: {k} is neither filled nor in not_found" for k in FIELDS if not c.get("mend") and not c.get(k) and not (c.get("not_found") or {}).get(k)]
    for i, claim, x_, n, k in cells(x):
        why = fl.not_primary(x_.get("url") or "")
        said = x_.get("said") or ""
        if why or not said or len(said) > 900 or not x_.get("publisher"):
            out.append(f"{i} {claim[:80]}: {why or 'no words, over 900 characters, or no publisher'}")
            continue
        rec = fl.rp.read(x_["url"])
        if not rec["ok"]:
            out.append(f"{i} {claim[:80]}: page not read ({rec['why']})")
        elif not fl.rp.stands(said, rec["text"]):
            out.append(f"{i} {claim[:80]}: its words do not stand in {x_['url']}")
        lost = sorted(v for v in fl._numbers(x_["value"]) if v not in fl._numbers(said) and not re.fullmatch(r"[1-9]|[12]\d|3[01]", v))
        if lost:
            out.append(f"{i} {claim[:80]}: its passage does not hold {', '.join(lost)}")
        if chr(0x2014) in x_["value"]:
            out.append(f"{i}: a long dash in the value")
    return out


def main(a):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    cmd, files = a[0], [f for f in a[1:] if not f.startswith("--")]
    if cmd == "check":
        bad = 0
        for f in files:
            e = check(load(f))
            bad += len(e)
            print(f"{f}: " + ("clean" if not e else f"{len(e)} wrong\n" + "\n".join("- " + s for s in e)))
        return 1 if bad else 0
    x = load(files[0])
    if cmd == "sheet":
        put(a[a.index("--out") + 1], {"cells": [{"id": i, "claim": c, "url": v["url"], "said": fl.hyphens(v["said"])} for i, c, v, _, _ in cells(x)]})
        return 0
    if cmd == "merge":
        m = load(a[a.index("--marks") + 1])
        if not m.get("by") or m["by"] == x["by"]:
            print("the marks are not signed by a second reader")
            return 1
        store = load(STORE) if os.path.exists(STORE) else {"cards": []}
        by = {fl.cl.norm(c["name"]): c for c in store["cards"]}
        dropped = []
        part = {c["name"]: c["part"] for c in x["cards"]}
        nf = {c["name"]: c.get("not_found") or {} for c in x["cards"]}
        for i, claim, v, n, k in cells(x):
            mark = (m["marks"].get(i) or {})
            if mark.get("mark") not in fl.MARKS:
                print(f"no mark for {i}")
                return 1
            c = by.setdefault(fl.cl.norm(n), {"name": n, "part": part[n], "not_given": nf[n]})
            if mark["mark"] == "right":
                c[k] = dict(value=v["value"], url=v["url"], said=fl.hyphens(v["said"]), publisher=v["publisher"], read=x["day"], checked={"by": m["by"], "day": m["day"]},
                            **({"as_of": v["as_of"]} if v.get("as_of") else {}))
                c.setdefault("not_given", {}).pop(k, None)
            else:
                dropped.append({"claim": claim, "url": v["url"], "mark": mark["mark"], "why": mark.get("why")})
        put(STORE, {"cards": sorted(by.values(), key=lambda c: (PARTS.index(c["part"]), c["name"].lower()))})
        d = os.path.join(os.path.dirname(STORE), "cards_dropped.json")
        put(d, (load(d) if os.path.exists(d) else []) + dropped)
        print(f"{len(list(cells(x))) - len(dropped)} kept, {len(dropped)} dropped, {len(by)} cards")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
