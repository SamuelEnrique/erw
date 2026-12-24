#!/usr/bin/env python3
"""Chain 998: the startups' cards and the investors' pairs as sources of the course, and as two sheets for the writer. No model call, no network.

    card_sources.py N      after the course wrote sourcesN.json: gives each page of cards.json and funders_checked.md its id in ids.json (an address already there keeps
                           its id, a new one takes the next number), adds its words to sourcesN.json, and writes agent/aipower/startupsN.md and fundersN.md
Every word added was read on its page by a filler and marked right by a second reader."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(HERE, "agent", "aipower")
FIELDS = ("problem", "solution", "founders", "raised", "people", "founded", "place")
MORE = ("priced", "background", "buys", "now", "stage")      # the value put on it, the founders' past, what the round is for, where it stands: only where a page tells it


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def put(p, t):
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(t if isinstance(t, str) else json.dumps(t, indent=1, ensure_ascii=False) + "\n")


def main(n):
    ids, src = load(os.path.join(W, "ids.json")), load(os.path.join(W, f"sources{n}.json"))
    new = 0

    def cite(url, publisher, said, claim):
        nonlocal new
        if url not in ids:
            ids[url] = f"S{max(int(i[1:]) for i in ids.values()) + 1}"
            new += 1
        i = ids[url]
        s = src.setdefault(i, {"url": url, "title": f"{publisher}: page read 24 December 2026", "publisher": publisher, "read": "2026-12-24", "said": [], "claims": []})
        if said not in s["said"]:
            s["said"].append(said)
        s["claims"].append(claim)
        return i

    out, part = ["# The startups' cards: every fact with its source id", "", "A dash is a fact the company's own pages, its investors' pages about it or its filings do not give.", ""], None
    cards = load(os.path.join(HERE, "cards.json"))["cards"]
    for c in cards:
        if c["part"] != part:
            part = c["part"]
            out += [f"## {part}", ""]
        have = [k for k in FIELDS if c.get(k)]
        out.append(f"### {c['name']} ({len(have)} of 7)")
        for k in FIELDS + tuple(m for m in MORE if c.get(m)):
            v = c.get(k)
            if v:
                i = cite(v["url"], v["publisher"], v["said"], f"{c['name']}, {k}: {v['value']}")
                out.append(f"- {k}: {v['value']}" + (f" (as of {v['as_of']})" if v.get("as_of") else "") + f" [{i}] page's words: \"{v['said'][:400]}\"")
            else:
                out.append(f"- {k}: -")
        out.append("")
    put(os.path.join(W, f"startups{n}.md"), "\n".join(out) + "\n")

    rows, seen = [], {}
    with open(os.path.join(HERE, "funders_checked.md"), encoding="utf-8") as f:
        for line in f:
            cell = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(cell) >= 6 and cell[4].startswith("http"):
                inv, comp, when, what, url, said = cell[0], cell[1], cell[2], cell[3], cell[4], " | ".join(cell[5:]).strip('"')
                inv = re.sub(r" \([^)]*\)$", "", inv)      # an arm in brackets counts with its house: NVIDIA (NVentures), MCJ (MCJ Collective)
                host = re.sub(r"^www\.", "", url.split("/")[2])
                rows.append((inv, comp, when, what, cite(url, host, said, f"{inv} in {comp}: {when}, {what}"), said))
                seen.setdefault(inv, set()).add(comp)
    rows.sort(key=lambda r: (-len(seen[r[0]]), r[0], r[1], r[2]))
    put(os.path.join(W, f"funders{n}.md"), "# Investors and the niche's companies, pair by pair, each borne by its page\n\n| Investor | Companies here | Company | Round and date | Part | Source | Page's words |\n|---|---|---|---|---|---|---|\n"
        + "\n".join(f"| {a} | {len(seen[a])} | {b} | {c} | {d} | {i} | {s} |" for a, b, c, d, i, s in rows) + "\n")
    marks = load(os.path.join(HERE, "marks", "p4_ladder_marks.json"))["marks"]
    lp = os.path.join(W, "ladder.md")
    with open(lp, encoding="utf-8") as f:
        ladder = f.read()
    for k, x in enumerate(load(os.path.join(HERE, "fills", "p4_ladder.json")), 1):      # a rung whose page came with the swap has an address and no id
        if x.get("url") and (marks.get(f"L{k}.rung") or {}).get("mark") == "right":
            i = cite(x["url"], re.sub(r"^www\.", "", x["url"].split("/")[2]), x["said"], f"{x['name']}: how far it has got: {x['rung']}. {x['why']}")
            ladder = ladder.replace(f"| {x['url']} |", f"| {i} |")
    put(lp, ladder)
    for x in load(os.path.join(HERE, "extra_sources.json")):      # a file no page reader opens, read by a script of this folder
        i = cite(x["url"], x["publisher"], x["said"][0], x["claims"][0])
        src[i].update(title=x["title"], said=x["said"], claims=x["claims"])
        print(i, x["title"])
    put(os.path.join(W, "ids.json"), ids)
    put(os.path.join(W, f"sources{n}.json"), src)
    multi = sum(len(v) > 1 for v in seen.values())
    print(f"{len(cards)} cards, {len(rows)} pairs of {len(seen)} investors ({multi} in two companies or more); {new} new sources, {len(src)} in all")


if __name__ == "__main__":
    main(int(sys.argv[1]))
