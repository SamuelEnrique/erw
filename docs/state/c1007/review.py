#!/usr/bin/env python3
"""Chain 1007, part E: the review page for Samuel, built from the page files so that no word in it is typed twice.

    <venv python> docs/state/c1007/review.py            writes docs/reviews/review-2026-12-25-words.md

Its top (what it is, what waits for a word, what the readers said) is docs/state/c1007/review_top.md; the settled clashes are
docs/state/c1007/clashes_settled.csv; the five pages that gain most, and why, are docs/state/c1007/five.csv. Everything else is the page files.
"""

import csv
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "reviews", "review-2026-12-25-words.md"))
ORDER = """home shared | tour tour_stop demos demo_battery demo_network demo_datacenter |
board prices prices_ercot prices_hub prices_compare explore_peak_premium supply severance severance_lease impact |
battery battery_awards battery_customer seller cost_of_power cost_of_power_grids |
grid_us48 grid_one grid_network grid_mix grid_clean grid_exchange conditions congestion caiso_alerts demand demand_weather demand_consumption demand_country explore_demand_growth forecast industry curtailment curtailment_where_when |
map map_resources map_queues datacenters storage storage_buildout storage_owners storage_places companies company states queues queues_places explore_interconnection |
research research_card research_week ask ask_ercot events event_uri event_elliott event_caiso_2020 event_caiso_2022 event_ercot_2023 event_covid event_cold_2025 event_heat_2025 event_cold_2026 policy ai_energy |
learn_bill learn_problems learn_set play_battery play_ev |
data data_faults about terms privacy in_review not_found"""
GROUPS = ["Home and what every page carries", "The tour and the films", "Economics", "Batteries, generators and datacenters", "The grid", "Infrastructure", "Analysis", "Games and lessons", "About, and the pages for a wrong turn"]


def rows(name):
    with open(os.path.join(HERE, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def cell(s, most=0):
    s = re.sub(r"\s+", " ", str(s or "")).strip().replace("|", "/")
    if most and len(s) > most:
        cut = s[:most].rsplit(" ", 1)[0]
        s = f"{cut} ... ({len(s.split())} words in all)"
    return s


def same(a, b):
    return cell(a).lower().strip(" .") == cell(b).lower().strip(" .")


HEAD = ["| No. | Where | Words today | New words | Yes or no |", "|---|---|---|---|---|"]


def table(p, no):
    """The rows of a page: the ones a visitor meets first, then the labels and messages; and what is kept as it is."""
    first, rest, kept, seen = [], [], [], set()

    def add(into, where, today, new):
        into.append((cell(where), cell(today, 330) or "(nothing)", cell(new)))
    for k, w in (("title", "**Title**"), ("line", "**Under the title**"), ("first", "**Try first**")):
        if p[k].get("new"):
            add(first, w, p[k].get("today"), "(no change)" if same(p[k].get("today"), p[k]["new"]) else p[k]["new"])
    if not same(p["menu"].get("today"), p["menu"].get("new")):
        add(first, "**Menu**", p["menu"].get("today"), p["menu"].get("new"))
    for e in p.get("each", []):
        for k, w in (("title", "title"), ("line", "line"), ("look", "what to look at")):
            if e.get(k) and not same(e[k].get("today"), e[k]["new"]):
                add(first, f"`{e['address']}`, {w}", e[k].get("today"), e[k]["new"])
    for c in p["controls"]:
        key = (cell(c.get("where")), cell(c.get("today")), cell(c["new"]))
        if same(c.get("today"), c["new"]):
            if cell(c["new"]) not in kept:
                kept.append(cell(c["new"]))
        elif key not in seen:
            add(rest, c.get("where"), c.get("today"), c["new"])
        seen.add(key)
    for m in p["messages"]:
        when = str(m.get("when", ""))
        if same(m.get("today"), m["new"]):
            kept.append(f"\"{cell(m['new'])}\"")
        else:
            add(rest, "Message, " + (when if when.lower().startswith(("when", "while", "before", "after", "always")) else f"when {when}"), m.get("today"), m["new"])

    def lines(got, start):
        return HEAD + [f"| {no}.{i} | {w} | {t} | {n} | |" for i, (w, t, n) in enumerate(got, start)]
    out = lines(first, 1) + [""]
    if rest:
        k = len(first) + 1
        out += [f"<details><summary>Labels and messages: {len(rest)} rows, {no}.{k} to {no}.{k + len(rest) - 1}</summary>", ""] + lines(rest, k) + ["", "</details>", ""]
    return out, kept, len(first) + len(rest)


def page(name, meta, five, no):
    with open(os.path.join(HERE, "pages", name + ".json"), encoding="utf-8") as f:
        p = json.load(f)
    out = [f"#### {no}. {meta['name']} (`{p['page']}`)", ""]
    if name in five:
        out += [f"**Why it gains:** {five[name]}", ""]
    out += [f"Answers: {cell(p['question'])}", ""]
    t, kept, n = table(p, no)
    out += t
    notes = []
    for g in p["line"].get("figures", []):
        notes.append(f"Figure: {cell(g['text'])}, {cell(g.get('date'))}, from `{g['file']}`" + (f". {cell(g['how'])}" if g.get("how") else "."))
    if p["line"].get("no_file"):
        notes.append(f"No figure: {cell(p['line']['no_file'])}")
    if p["terms"]:
        notes.append("Defined on this page: " + ", ".join(cell(t["term"]) for t in p["terms"]) + ".")
    if kept:
        notes.append("Kept as they are: " + "; ".join(kept) + ".")
    for d in p["doubts"]:
        notes.append(f"To know: {cell(d)}")
    return out + [f"- {x}" for x in notes] + [""], n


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
    marks = 0
    with open(os.path.join(HERE, "review_top.md"), encoding="utf-8") as f:
        out = [f.read().rstrip(), ""]
    out += ["## The five pages that gain most", ""]
    for n in five:
        t, k = page(n, meta[n], five, number[n])
        out += t
        marks += k
    out += ["## Every other page, in the order of the menu", ""]
    for title, names in zip(GROUPS, groups):
        out += [f"### {title}", ""]
        for n in names:
            if n in five:
                out += [f"#### {number[n]}. {meta[n]['name']}: among the five above", ""]
                continue
            t, k = page(n, meta[n], five, number[n])
            out += t
            marks += k
    settled = rows("clashes_settled.csv")
    out += ["## One word, one meaning", "", "Each row is a clash found on today's pages, or between two of the new ones, and how it is settled everywhere.", "",
            "| No. | The word | What it means today, and where | Settled | Yes or no |", "|---|---|---|---|---|"]
    out += [f"| W{i} | {cell(r['word'])} | {cell(r['today'])} | {cell(r['settled'])} | |" for i, r in enumerate(settled, 1)]
    terms = sorted(rows("terms.csv"), key=lambda r: r["term"].lower())
    out += ["", "## The definitions, one for the whole site", "", "| No. | Word | What it means, in under fifteen words | Yes or no |", "|---|---|---|---|"]
    out += [f"| D{i} | {cell(r['term'])} | {cell(r['means'])} | |" for i, r in enumerate(terms, 1)]
    text = "\n".join(out) + "\n"
    text = text.replace("{{PAGES}}", str(len(listed))).replace("{{ROWS}}", f"{marks + len(settled) + len(terms):,}")
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"review: {len(listed)} pages, {text.count(chr(10))} lines, {len(text) // 1000} KB, {marks} rows of pages, {len(settled)} clashes, {len(terms)} definitions")


if __name__ == "__main__":
    main()
