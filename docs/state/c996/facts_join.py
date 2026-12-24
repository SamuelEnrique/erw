"""Keep the rows of a facts file that a second reader marked right (chain 996).

Usage:
    python docs/state/c996/facts_join.py OUT.md TITLE FACTS.md MARKS.md [FACTS2.md MARKS2.md ...]

A facts file holds a markdown table: Id | the fact | page | the page's own words.
A marks file holds a markdown table: id | mark | what the page says | reason.
A row is kept when its mark is "right". The others are listed at the end with the
second reader's reason, so that a writer never states them.
"""
import re
import sys
from pathlib import Path

DASH = chr(0x2014)


def rows(path):
    out = []
    for line in Path(path).read_text(encoding="utf-8").replace("\r\n", "\n").split("\n"):
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not cells or not cells[0]:
            continue
        if set(cells[0]) <= set("-: "):
            continue
        if not re.match(r"^\**[A-Z]{1,2}\d+[a-z]?\**$", cells[0]):
            continue
        cells[0] = cells[0].strip("*")
        out.append(cells)
    return out


def main():
    out_path, title = sys.argv[1], sys.argv[2]
    pairs = sys.argv[3:]
    if len(pairs) % 2:
        sys.exit("give FACTS and MARKS in pairs")
    kept, refused, unmarked = [], [], []
    for i in range(0, len(pairs), 2):
        facts, marks = rows(pairs[i]), rows(pairs[i + 1])
        mark = {}
        for m in marks:
            if len(m) >= 2:
                mark[m[0]] = (m[1].strip("* ").lower(), m[-1] if len(m) >= 4 else "", m[2] if len(m) >= 3 else "")
        for f in facts:
            if len(f) < 4:
                sys.exit("a facts row with fewer than four cells: " + " | ".join(f)[:120])
            fid = f[0]
            if fid not in mark:
                unmarked.append(fid)
                continue
            how, reason, says = mark[fid]
            if how == "right":
                kept.append((fid, f[1], f[2], " / ".join(f[3:]), reason))
            else:
                refused.append((fid, how, f[1], says, reason))
    L = ["# " + title, "",
         "%d rows, each read on its page by the gatherer and marked right by a second reader. "
         "A row listed at the end was not marked right and may not be stated." % len(kept), "",
         "| Id | The fact | Page | The page's own words | The second reader's note |", "|---|---|---|---|---|"]
    for k in kept:
        L.append("| " + " | ".join(k) + " |")
    L += ["", "## Not marked right (not to be stated as written)", ""]
    if not refused:
        L.append("None.")
    for fid, how, fact, says, reason in refused:
        L.append("- %s (%s): %s The page: %s Reason: %s" % (fid, how, fact, says, reason))
    if unmarked:
        L += ["", "## Rows with no mark (not kept)", "", ", ".join(unmarked)]
    text = "\n".join(L) + "\n"
    if DASH in text:
        text = text.replace(DASH, ", ")
        print("em dashes in the sources' words were replaced by commas")
    Path(out_path).write_bytes(text.encode("utf-8"))
    print("kept %d, not right %d, unmarked %d -> %s" % (len(kept), len(refused), len(unmarked), out_path))


main()
