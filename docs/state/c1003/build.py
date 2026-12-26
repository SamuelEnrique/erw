#!/usr/bin/env python3
"""Chain 1003: one source, `results.json`, written into three places: the results in `pages.md`, the landing rows for window 1, and the review for Samuel.
Rank 1: a main figure or sentence is wrong. 2: a statement is untrue. 3: a date, a label or a small sum is wrong. 4: true, and unclear."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
R = json.load(open(os.path.join(HERE, "results.json"), encoding="utf8"))
F = sorted(R["faults"], key=lambda f: (f["rank"], f.get("order", 50), f["id"])); P = {p["slug"]: p for p in R["pages"]}
cell = lambda t: str(t).replace("|", "/").replace("\n", " ")
def put(path, mark, text, before=None):
    a, z = f"<!-- {mark} start -->", f"<!-- {mark} end -->"; full = f"{a}\n{text.rstrip()}\n{z}"
    s = open(path, encoding="utf8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    s = re.sub(re.escape(a) + ".*?" + re.escape(z), lambda m: full, s, flags=re.S) if a in s else s.rstrip() + "\n\n" + full + "\n"
    open(path, "w", encoding="utf8", newline="").write(s.replace("\n", nl))
def ids(slug, ranks=(1, 2, 3, 4)): return [f for f in F if f["slug"] == slug and f["rank"] in ranks]
# 1. the page results
t = ["| Page | Verdict | Faults | What was worked again | Checked against the publisher |", "|---|---|---|---|---|"]
for p in R["pages"]: t.append(f"| `{p['page']}` | {p['verdict']} | {', '.join('C1003-%d' % f['id'] for f in ids(p['slug'])) or 'none'} | {cell(p['counts'])} | {cell(p['publisher'])} |")
put(os.path.join(HERE, "pages.md"), "results", "\n".join(t))
# 2. the landing rows
t = ["## Chain 1003: numbers a visitor will read, worst first (25 December 2026 on)", "",
     "Each fault was found by one helper and worked out again by a second, who had not seen the first one's work. Nothing here is built or landed: window 1 mends and marks the row.", "",
     "| id | Rank | Page | What it says | What is right | Cause | Mend | Test |", "|---|---|---|---|---|---|---|---|"]
for f in F: t.append(f"| C1003-{f['id']} | {f['rank']} | `{P[f['slug']]['page']}` | {cell(f['says'])} | {cell(f['right'])} | {cell(f['cause'])} | {cell(f['mend'])} | {cell(f['test'])} |")
t += ["", "Rank 1: a main figure or sentence is wrong. 2: a statement is untrue. 3: a date, a label or a small sum is wrong. 4: true, and unclear."]
put(os.path.join(ROOT, "docs", "state", "landing_request_window1.md"), "chain 1003", "\n".join(t))
# 3. the review
n = {k: sum(p["verdict"].startswith(k) for p in R["pages"]) for k in ("right with", "do not")}; right = len(R["pages"]) - sum(n.values())
S = [l.strip() for l in open(os.path.join(HERE, "summary.md"), encoding="utf8")] if os.path.exists(os.path.join(HERE, "summary.md")) else []
t = ["# The numbers a visitor will read on 4 January", "", "For Samuel. Chain 1003, from 25 December 2026. Internal. Nothing was landed; each mend is a row for window 1.", "",
     f"**{len(R['pages'])} pages, findings and cards read. Right: {right}. Right with a named mend: {n['right with']}. Do not open: {n['do not']}.**", ""] + S + ["",
     "## One line a page", "", "| Page | Verdict | Why |", "|---|---|---|"]
order = {"do not": 0, "right with": 1}
for p in sorted(R["pages"], key=lambda p: next((v for k, v in order.items() if p["verdict"].startswith(k)), 2)):
    why = p.get("why") or "; ".join(f"{f['title']} (C1003-{f['id']})" for f in ids(p["slug"], (1, 2, 3))[:3]) or "Every figure worked again agrees"
    t.append(f"| `{p['page']}` | **{p['verdict'][0].upper() + p['verdict'][1:]}** | {cell(why)} |")
q = os.path.join(HERE, "for_samuel.md")
if os.path.exists(q): t += ["", open(q, encoding="utf8").read().rstrip()]
t += ["", "## The faults, worst first", ""]
for r, name in ((1, "A main figure or sentence is wrong"), (2, "A statement is untrue"), (3, "A date, a label or a small sum is wrong"), (4, "True, and unclear")):
    g = [f for f in F if f["rank"] == r]
    if not g: continue
    t += [f"### {name} ({len(g)})", ""]
    for f in g: t += [f"**C1003-{f['id']}. {f['title']}** (`{P[f['slug']]['page']}`)", "", f"- It says: {f['says']}", f"- Right: {f['right']}.", f"- Cause: {f['cause']}.", f"- Mend: {f['mend']}.", ""]
out = os.path.join(ROOT, "docs", "reviews", "review-2026-12-25-numbers.md")
text = re.sub(r"\.\.$", ".", "\n".join(t), flags=re.M).rstrip() + "\n"
open(out, "w", encoding="utf8", newline="\n").write(text)
assert chr(0x2014) not in text; print(len(R["pages"]), "pages,", len(F), "faults")
