#!/usr/bin/env python3
"""Chain 1007, part E: the review page for Samuel, built from the page files so that no word in it is typed twice.

    <venv python> docs/state/c1007/review.py

Writes docs/reviews/review-2026-12-25-words.md (for each page: title, line, first step, menu name, and one row for all its labels) and
docs/reviews/words-2026-12-25/<page>.md (every label, button and message of a page beside today's, its definitions, what to know). One file
would pass 512 KB, over which GitHub shows a text file without its tables.

The top is docs/state/c1007/review_top.md; the settled clashes are clashes_settled.csv; the five pages that gain most, and why, are five.csv;
what the readers said is readers/round<n>.json. Everything else is the page files.
"""

import csv
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = os.environ.get("C1007_PAGES") or os.path.join(HERE, "pages")
REVIEWS = os.path.abspath(os.path.join(HERE, "..", "..", "reviews"))
OUT = os.path.join(REVIEWS, "review-2026-12-25-words.md")
LISTS = "words-2026-12-25"
ORDER = """home shared | tour tour_stop demos demo_battery demo_network demo_datacenter |
board prices prices_ercot prices_hub prices_compare explore_peak_premium supply severance severance_lease impact |
battery battery_awards battery_customer seller cost_of_power cost_of_power_allgrids cost_of_power_grids |
grid_us48 grid_one grid_network grid_mix grid_clean grid_exchange conditions congestion caiso_alerts demand demand_weather demand_consumption demand_country explore_demand_growth forecast industry curtailment curtailment_where_when |
map map_resources map_queues datacenters storage storage_buildout storage_owners storage_places companies company states queues queues_places explore_interconnection |
research research_card research_week ask ask_ercot events event_uri event_elliott event_caiso_2020 event_caiso_2022 event_ercot_2023 event_covid event_cold_2025 event_heat_2025 event_cold_2026 policy ai_energy |
learn_bill learn_problems learn_set play_battery play_ev |
data data_faults about terms privacy in_review not_found"""
GROUPS = ["Home, and what every page carries", "The tour and the films", "Economics", "Batteries, power plants and datacenters", "The grid", "Infrastructure", "Analysis",
          "Games and lessons", "About, and the pages for a wrong turn"]
WHO = {"partner": "The venture partner", "student": "The graduate student", "engineer": "The grid engineer"}
HEAD = ["| No. | Where | Words today | New words | Yes or no |", "|---|---|---|---|---|"]


def rows(name):
    with open(os.path.join(HERE, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def cell(s, most=0):
    s = re.sub(r"\s+", " ", str(s or "")).strip().replace("|", "/").replace("<", "&lt;").replace(">", "&gt;")
    if most and len(s) > most:
        s = f"{s[:most].rsplit(' ', 1)[0]} ... ({len(s.split())} words in all)"
    return s


def same(a, b):
    return cell(a).lower().strip(" .") == cell(b).lower().strip(" .")


FIRST = re.compile(r"first sentence|opening sentence|opening line|under the title|first line|in that sentence", re.I)  # a change a reader asks for in the sentence under the title
CHANGED = {r["page"]: r for r in rows("changed_since.csv")}  # changed.py: what is different since the last reading
NEEDS = {r["file"]: r["needs"] for r in rows("needs.csv")}  # what code must do before the new words are true


def parts(p):
    """What a visitor meets first; then the labels and messages that change; then what is kept as it is."""
    first, rest, kept, seen = [], [], [], set()
    for k, w in (("title", "**Title**"), ("line", "**Under the title**"), ("first", "**Try first**")):
        if p[k].get("new"):
            first.append((w, p[k].get("today"), "(no change)" if same(p[k].get("today"), p[k]["new"]) else p[k]["new"]))
    if p["menu"].get("new") and not same(p["menu"].get("today"), p["menu"]["new"]):
        first.append(("**In the menu**", p["menu"].get("today"), p["menu"]["new"]))
    for e in p.get("each") or []:
        for k, w in (("title", "title"), ("line", "line"), ("look", "what to look at")):
            if isinstance(e.get(k), dict) and e[k].get("new") and not same(e[k].get("today"), e[k]["new"]):
                rest.append((f"`{e['address']}`, {w}", e[k].get("today"), e[k]["new"]))
    for c in p["controls"]:
        key = (cell(c.get("where")), cell(c.get("today")), cell(c["new"]))
        if same(c.get("today"), c["new"]):
            if cell(c["new"]) not in kept:
                kept.append(cell(c["new"]))
        elif key not in seen:
            rest.append((c.get("where"), c.get("today"), c["new"]))
        seen.add(key)
    for m in p["messages"]:
        when = str(m.get("when", ""))
        if same(m.get("today"), m["new"]):
            kept.append(f"\"{cell(m['new'])}\"")
        else:
            rest.append((f"Message: {when}", m.get("today"), m["new"]))
    return first, rest, kept


def lines(got, no, start=1, most=330):
    return [f"| {no}.{i} | {cell(w)} | {cell(t, most) or '(nothing)'} | {cell(n)} | |" for i, (w, t, n) in enumerate(got, start)]


def figures(p):
    out = []
    for g in p["line"].get("figures", []):
        out.append(f"{cell(g['text'])}, {cell(g.get('date'))}, `{g['file']}`")
    if out:
        return "Figure, date and file: " + "; ".join(out) + "."
    return f"No figure: {cell(p['line']['no_file'])}" if p["line"].get("no_file") else ""


def listing(name, meta, no, p, got, readers):
    """The page's own file: every label and message, side by side."""
    first, rest, kept = got
    out = [f"# {no}. {meta['name']} (`{p['page']}`): labels, buttons and messages", "", "Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.", "",
           f"A visitor asks: {cell(p['question'])}", ""] + HEAD + lines(first, no) + lines(rest, no, len(first) + 1) + [""]
    if kept:
        out += ["**Kept as they are:** " + "; ".join(kept) + ".", ""]
    if p["terms"]:
        out += ["**Defined on this page, on pointing at the word:**", ""] + [f"- {cell(t['term'])}: {cell(t['means'])}" for t in p["terms"]] + [""]
    figs = [f"- {cell(g['text'])}, {cell(g.get('date'))}, from `{g['file']}`. {cell(g.get('how'))}" for g in p["line"].get("figures", [])]
    if figs:
        out += ["**Where the figure comes from:**", ""] + figs + [""]
    if p["doubts"]:
        out += ["**To know:**", ""] + [f"- {cell(d)}" for d in p["doubts"]] + [""]
    if readers:
        last = readers[max(readers)]
        out += ["**What its last readers took it for:**", ""] + [f"- {WHO[a['who']]}, who would {'' if a['click'] else 'not '}click: {cell(a['purpose'])}" for a in last] + [""]
    path = os.path.join(REVIEWS, LISTS, name + ".md")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out).rstrip() + "\n")


def page(name, meta, five, no, readers):
    """The page's part of the review; how many rows to mark; how many labels and messages it has."""
    path = os.path.join(PAGES, name + ".json")
    out = [f"{'###' if name in five else '####'} {no}. {meta['name']} (`{meta['address']}`)", ""]
    if not os.path.exists(path):
        return out + ["Not written yet.", ""], 0, 0
    with open(path, encoding="utf-8") as f:
        p = json.load(f)
    out[0] = f"{'###' if name in five else '####'} {no}. {meta['name']} (`{p['page']}`)"
    got = first, rest, _ = parts(p)
    listing(name, meta, no, p, got, readers)
    if name in five:
        out += [f"**Why it gains:** {five[name]}", ""]
    out += [f"A visitor asks: {cell(p['question'])}", ""] + HEAD + lines(first, no)
    link = f"[{len(rest)} labels and messages]({LISTS}/{name}.md)"
    if rest and name in five:
        k = len(first) + 1
        out += ["", f"<details><summary>Its {len(rest)} labels and messages, {no}.{k} to {no}.{k + len(rest) - 1}</summary>", ""] + HEAD + lines(rest, no, k) + ["", "</details>"]
    elif rest:
        out.append(f"| {no}.{len(first) + 1} on | The rest | {link} | side by side | |")
    if figures(p):
        out += ["", figures(p)]
    if name in NEEDS:
        out += ["", f"**Code first:** {NEEDS[name]}"]
    return out + [""], len(first) + bool(rest), len(rest)


def kept_answers():
    """Every kept answer, by page and round: readers/round<n>.json."""
    got = {}
    folder = os.path.join(HERE, "readers")
    for name in os.listdir(folder):
        with open(os.path.join(folder, name), encoding="utf-8") as f:
            for a in json.load(f):
                got.setdefault(a["page"], {}).setdefault(int(re.sub(r"\D", "", name)), []).append(a)
    return got


def read_table(got, listed, number, meta):
    """One line a page: how many read it, how often, and how many of its last readers would click."""
    out = ["| Page | Readings | Would click, last reading | Who would not, and why | Changed since at the top |", "|---|---|---|---|---|"]
    for n in sorted(listed, key=lambda x: number[x]):
        rounds = got.get(n)
        if not rounds:
            out.append(f"| {number[n]}. {meta[n]['name']} | none | | | |")
            continue
        last = rounds[max(rounds)]
        no = [f"The {a['who']}: {cell(a['why'], 240)}" for a in last if not a["click"]]
        total = sum(len(v) for v in rounds.values())
        out.append(f"| {number[n]}. {meta[n]['name']} | {total}, in {len(rounds)} reading{'s' if len(rounds) > 1 else ''} | {sum(a['click'] for a in last)} of {len(last)} | {' '.join(no)} | {CHANGED.get(n, {}).get('top', '')} |")
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    meta = {r["file"]: r for r in rows("pages.csv")}
    five = {r["file"]: r["why"] for r in rows("five.csv")}
    groups = [g.split() for g in ORDER.split("|")]
    listed = [n for g in groups for n in g]
    odd = set(meta) ^ set(listed)
    if odd:
        sys.exit(f"review: in one list and not the other: {sorted(odd)}")
    number = {n: i for i, n in enumerate(list(five) + [n for n in listed if n not in five], 1)}
    got = kept_answers()
    marks = labels = 0
    with open(os.path.join(HERE, "review_top.md"), encoding="utf-8") as f:
        out = [f.read().rstrip(), "", "## The five pages that gain most", ""]
    for n in five:
        t, a, b = page(n, meta[n], five, number[n], got.get(n))
        out += t
        marks, labels = marks + a, labels + b
    out += ["## Every other page, in the order of the menu", ""]
    for title, names in zip(GROUPS, groups):
        out += [f"### {title}", ""]
        above = [f"{meta[n]['name']} is number {number[n]}" for n in names if n in five]
        if above:
            out += ["Above: " + "; ".join(above) + ".", ""]
        for n in names:
            if n not in five:
                t, a, b = page(n, meta[n], five, number[n], got.get(n))
                out += t
                marks, labels = marks + a, labels + b
    settled = rows("clashes_settled.csv")
    out += ["## One word, one meaning", "", "Each row is a word that means more than one thing on today's pages, with the lines of code where it does, and the one meaning it keeps.", "",
            "| No. | The word | What it means today, and where | Settled | Yes or no |", "|---|---|---|---|---|"]
    out += [f"| W{i} | {cell(r['word'])} | {cell(r['today'])} | {cell(r['settled'])} | |" for i, r in enumerate(settled, 1)]
    terms = sorted(rows("terms.csv"), key=lambda r: r["term"].lower())
    out += ["", "## The definitions, one for the whole site", "", "A visitor sees one by pointing at the word.", "", "| No. | Word | What it means | Yes or no |", "|---|---|---|---|"]
    out += [f"| D{i} | {cell(r['term'])} | {cell(r['means'])} | |" for i, r in enumerate(terms, 1)]
    out += ["", "## Who read each page", "", "<details><summary>One line a page</summary>", ""] + read_table(got, listed, number, meta) + ["", "</details>"]
    text = "\n".join(out) + "\n"
    every = [a for r in got.values() for v in r.values() for a in v]
    last = [a for r in got.values() for a in r[max(r)]]
    for k, v in {"PAGES": len(listed), "ROWS": marks + len(settled) + len(terms), "LABELS": labels, "READERS": len(every), "CLICKS": sum(a["click"] for a in every), "LASTREADERS": len(last),
                 "LASTCLICKS": sum(a["click"] for a in last), "NOFIGURE": sum(not json.load(open(os.path.join(PAGES, n + ".json"), encoding="utf-8"))["line"].get("figures") for n in listed),
                 "CHANGEDTOP": sum(bool(r["top"]) for r in CHANGED.values()), "NOS": sum(not a["click"] for a in every), "NOPARTNER": sum(not a["click"] for a in every if a["who"] == "partner"),
                 "FIRSTLINE": sum(bool(FIRST.search(str(a["one_change"]))) for a in every), "READPAGES": len(got), "CLASHES": len(settled), "TERMS": len(terms)}.items():
        text = text.replace("{{" + k + "}}", f"{v:,}")
    unfilled = re.findall(r"\{\{[A-Z]+\}\}", text)
    if unfilled:
        print("review: marks not filled:", unfilled[:5])
    size = len(text.encode("utf-8"))
    if size > 500_000:
        print("review: over 500 KB: GitHub shows a text file over 512 KB without its tables")
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"review: {len(listed)} pages, {size // 1000} KB, {marks} rows to mark on pages, {labels} labels and messages in the lists, {len(settled)} clashes, {len(terms)} definitions, "
          f"{len(every)} readers on {len(got)} pages")


if __name__ == "__main__":
    main()
