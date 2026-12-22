#!/usr/bin/env python3
"""Writes docs/reviews/review-2026-12-22-findings.md from candidates.json, details.py, marks.py and rank.py.   python page.py <stills folder>  copies the thirty stills beside it."""
import json, os, shutil, sys, csv
import details as t, marks as m, rank as r
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(H, "..", "..", "..", "..")); OUT = os.path.join(ROOT, "docs", "reviews", "review-2026-12-22-findings")
C = {c["id"]: c for c in json.load(open(os.path.join(H, "candidates.json"), encoding="utf-8"))["candidates"]}; FROM = json.load(open(os.path.join(H, "figures.json"), encoding="utf-8"))["written_from"]
rd = lambda f: list(csv.DictReader(open(os.path.join(ROOT, "warehouse", "metadata", f), encoding="utf-8")))
PUB = {x["table"]: x["publishers"] for x in rd("license_tables.csv")}; assert set(r.ORDER) == set(C) and len(r.ORDER) == 30
WORD = {"P": "passed", "C": "a clause asked for", "S": "to be restated", "X": "refused"}; SIX = ["question", "comparison", "belief", "person", "one breath", "reason today"]
one = lambda s: s.replace("<br>", " "); three = lambda s: sum(c == "y" for c in s)
def six(i): n = [w for w, c in zip(SIX, t.D[i][3]) if c == "n"]; return "all six" if not n else f"{6 - len(n)} of 6, not " + ", ".join(n)
os.makedirs(OUT, exist_ok=True); L = [r.HEAD, "", "| # | Finding | Stake | Six tests | Readers who stop | Five gates | My advice |", "|---|---|---|---|---|---|---|"]
for n, i in enumerate(r.ORDER, 1): L.append(f"| {n} | {one(C[i]['title'])} | {t.S[t.D[i][0]]} | {6 - t.D[i][3].count('n')} of 6 | {three(m.second[i])} of 3 | {WORD[m.fifth[i]]} | {'**Approve**' if n <= r.APPROVE else 'Reserve' if n <= r.RESERVE else 'Leave out'} |")
L += ["", r.AFTER_TABLE, "", "## The thirty", ""]
for n, i in enumerate(r.ORDER, 1):
    s, guess, use, _, care, tabs = t.D[i]; png = f"{n:02d}_{i}.png"; shutil.copyfile(os.path.join(sys.argv[1], i + "_sq.png"), os.path.join(OUT, png))
    y = [w for w, c in zip(("the investor", "the engineer", "the outsider"), m.second[i]) if c == "y"]
    L += [f"### {n}. {one(C[i]['title'])}", "", f"![{one(C[i]['title'])}](review-2026-12-22-findings/{png})", "", f"**The finding:** {C[i]['sentence']}", "",
          f"- **What a stranger would guess:** {guess}", f"- **What it is for:** {use}", f"- **Careful:** {care}",
          f"- **Present standard:** {six(i)}. " + ("All three readers would stop." if len(y) == 3 else "No reader would stop." if not y else f"Only {' and '.join(y)} would stop."),
          f"- **Chain 995's gates:** {WORD[m.fifth[i]]} on the final words" + (f": {r.WHY[i]}" if i in r.WHY else "."),
          "- **Tables:** " + "; ".join(f"`{x}` ({PUB[x]}, retrieved {FROM[x]['retrieved']})" for x in tabs.split()) + ".", f"- **Approve:** ____", ""]
L += [r.TAIL]; p = os.path.join(ROOT, "docs", "reviews", "review-2026-12-22-findings.md"); s = "\n".join(L).rstrip() + "\n"
assert chr(0x2014) not in s; open(p, "w", encoding="utf-8", newline="\n").write(s); print(len(s.split()), "words", len(os.listdir(OUT)), "stills", sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT)) // 1024, "KB")
