#!/usr/bin/env python3
"""Chain 1007, part D: the same button says the same thing on every page. The last hand, after the helpers are done and after sync.py.

    <venv python> docs/state/c1007/unify.py [--write]

labels.csv holds one row a rule: `today` (a pattern for the whole of today's label; empty: any), `was` (a pattern for the whole of the new
label; empty: any), `settled` (the one label; \\1 works), `where` (controls, messages, words or all), `not` (pages it leaves alone) and
`why`. Prints every line it changes. Changes page files only, and only their `new` words.
"""

import csv
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = os.environ.get("C1007_PAGES") or os.path.join(HERE, "pages")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    write = "--write" in sys.argv[1:]
    with open(os.path.join(HERE, "labels.csv"), encoding="utf-8", newline="") as f:
        rules = list(csv.DictReader(f))
    used = [0] * len(rules)
    for name in sorted(os.listdir(PAGES)):
        path = os.path.join(PAGES, name)
        with open(path, encoding="utf-8") as f:
            p = json.load(f)
        page, changed = name[:-5], False
        places = [("controls", c) for c in p["controls"]] + [("messages", m) for m in p["messages"]] + [("words", p[k]) for k in ("title", "line", "first", "menu") if isinstance(p.get(k), dict)]
        for e in p.get("each") or []:
            places += [("words", e[k]) for k in ("title", "line", "look") if isinstance(e.get(k), dict)]
        places += [("terms", t) for t in p.get("terms") or []]
        for kind, box in places:
            key = "means" if kind == "terms" else "new"
            for i, r in enumerate(rules):
                if page in r["not"].split() or r["where"] not in ("all", kind) or not box.get(key):
                    continue
                today = str(box.get("today") or "").strip()
                if r["today"] and not re.fullmatch(r["today"], today, re.I):
                    continue
                was = box[key]
                if r["where"] == "controls" or r["today"]:
                    now = re.sub("^(?:" + r["was"] + ")$", r["settled"], was) if r["was"] else r["settled"]
                else:
                    now = re.sub(r["was"], r["settled"], was)
                if now != was:
                    print(f"   {page}: {was!r} -> {now!r}")
                    box[key], changed, used[i] = now, True, used[i] + 1
        if changed and write:
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(json.dumps(p, indent=1, ensure_ascii=False) + "\n")
    print(f"unify{'' if write else ' (nothing written)'}: {sum(used)} labels and lines; rules that found nothing: {[rules[i]['settled'] for i, n in enumerate(used) if not n]}")


if __name__ == "__main__":
    main()
