#!/usr/bin/env python3
"""Chain 1007: what a fresh reader is handed: a page's new words alone, in the order a visitor meets them, and nothing else.

    <venv python> docs/state/c1007/sheet.py <folder> [page ...]        one text file a page into <folder>; every page when none is named

No word of today, no question, no reason, no place in the code: a reader who saw those would not be a stranger.
"""

import csv
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sync import NAMES, WORDS  # noqa: E402  the settled wordings, put in here as sync.py puts them into the files
PAGES = os.environ.get("C1007_PAGES") or os.path.join(HERE, "pages")
KINDS = {"menu": "a list to choose from", "button": "a button", "box": "a box to type in", "input": "a box to type in", "tab": "a tab", "fold": "a part that opens",
         "hint": "words to point at", "hover": "words to point at", "link": "a link", "checkbox": "a box to tick", "slider": "a slider", "select": "a list to choose from"}


def settled():
    """The settled definitions (terms.csv) stand over a page's own copy, which may be older."""
    with open(os.path.join(HERE, "terms.csv"), encoding="utf-8", newline="") as f:
        return {r["term"].strip().lower(): r["means"] for r in csv.DictReader(f)}


def sheet(p):
    out = ["The words of one page of a website called Energy Research Warehouse (ERW). Its charts and tables are not shown here.", ""]
    if p["menu"].get("new"):
        out += [f"The page's name in the site's menu: {p['menu']['new']}", ""]
    out += ["TITLE", p["title"]["new"], "", "UNDER THE TITLE", p["line"]["new"], ""]
    if p["first"].get("new"):
        out += ["WHAT TO TRY FIRST", p["first"]["new"], ""]
    if p.get("each"):
        out += ["THE PARTS IT LEADS TO"]
        for e in p["each"]:
            out.append(f"- {e['title']['new']}: {e['line']['new']}" + (f" ({e['look']['new']})" if e.get("look") else ""))
        out.append("")
    if p["controls"]:
        out.append("BUTTONS, BOXES AND LISTS")
        seen = set()
        for c in p["controls"]:
            row = f"- {c['new']}   [{KINDS.get(str(c.get('kind', '')).lower(), c.get('kind', ''))}, {c.get('where', '')}]"
            if row not in seen:
                out.append(row)
            seen.add(row)
        out.append("")
    if p["terms"]:
        out.append("WORDS YOU CAN POINT AT FOR A DEFINITION")
        out += [f"- {t['term']}: {settled().get(NAMES.get(t['term'].strip().lower(), t['term'].strip().lower()), t['means'])}" for t in p["terms"]]
        out.append("")
    if p["messages"]:
        out.append("WHAT IT SAYS WHEN SOMETHING IS MISSING OR GOES WRONG")
        out += [f"- when {m.get('when', '')}: \"{m['new']}\"" for m in p["messages"]]
        out.append("")
    text = "\n".join(out)
    for old, new in WORDS:
        text = re.sub(old, new, text)
    return text


def main():
    folder = sys.argv[1]
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(HERE, "pages.csv"), encoding="utf-8", newline="") as f:
        known = [r["file"] for r in csv.DictReader(f)]
    asked = sys.argv[2:] or [k for k in known if os.path.exists(os.path.join(PAGES, k + ".json"))]
    n = 0
    for name in asked:
        with open(os.path.join(PAGES, name + ".json"), encoding="utf-8") as f:
            p = json.load(f)
        with open(os.path.join(folder, name + ".txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(sheet(p))
        n += 1
    print(f"sheet: {n} pages into {folder}")


if __name__ == "__main__":
    main()
