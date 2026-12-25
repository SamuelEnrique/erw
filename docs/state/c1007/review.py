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


def table(p):
    out = ["| Where | Words today | New words | Yes or no |", "|---|---|---|---|"]

    def add(where, today, new):
        out.append(f"| {cell(where)} | {cell(today, 330) or '(nothing)'} | {cell(new)} | |")
    if not same(p["menu"].get("today"), p["menu"].get("new")):
        add("Menu", p["menu"].get("today"), p["menu"].get("new"))
    for k, w in (("title", "**Title**"), ("line", "**Under the title**"), ("first", "**Try first**")):
        if p[k].get("new"):
            add(w, p[k].get("today"), "(no change)" if same(p[k].get("today"), p[k]["new"]) else p[k]["new"])
    for e in p.get("each", []):
        for k in ("title", "line", "look"):
            if e.get(k) and not same(e[k].get("today"), e[k]["new"]):
                add(f"{e['address']}, {k}", e[k].get("today"), e[k]["new"])
    kept, seen = [], set()
    for c in p["controls"]:
        if same(c.get("today"), c["new"]):
            if c["new"] not in kept:
                kept.append(cell(c["new"]))
            continue
        key = (cell(c.get("where")), cell(c.get("today")), cell(c["new"]))
        if key not in seen:
            add(c.get("where"), c.get("today"), c["new"])
        seen.add(key)
    for m in p["messages"]:
        if same(m.get("today"), m["new"]):
            kept.append(f"\"{cell(m['new'])}\"")
        else:
            add(f"When {m.get('when')}" if not str(m.get("when", "")).lower().startswith(("when", "while", "before", "after")) else m["when"], m.get("today"), m["new"])
    return out, kept


def page(name, meta, five):
    with open(os.path.join(HERE, "pages", name + ".json"), encoding="utf-8") as f:
        p = json.load(f)
    out = [f"#### {meta['name']} (`{p['page']}`)", ""]
    if name in five:
        out += [f"**Why it gains:** {five[name]}", ""]
    out += [f"Answers: {cell(p['question'])}", ""]
    t, kept = table(p)
    out += t + [""]
    notes = []
    for g in p["line"].get("figures", []):
        notes.append(f"Figure: {cell(g['text'])}, {cell(g.get('date'))}, from `{g['file']}`" + (f". {cell(g['how'])}" if g.get("how") else "."))
    if p["line"].get("no_file"):
        notes.append(f"No figure: {cell(p['line']['no_file'])}")
    if p["terms"]:
        notes.append("Defined here: " + ", ".join(cell(t["term"]) for t in p["terms"]) + ".")
    if kept:
        notes.append("Kept as they are: " + "; ".join(kept) + ".")
    for d in p["doubts"]:
        notes.append(f"To know: {cell(d)}")
    return out + [f"- {n}" for n in notes] + [""]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    meta = {r["file"]: r for r in rows("pages.csv")}
    five = {r["file"]: r["why"] for r in rows("five.csv")}
    groups = [g.split() for g in ORDER.split("|")]
    listed = [n for g in groups for n in g]
    odd = set(meta) ^ set(listed)
    if odd:
        sys.exit(f"review: in one list and not the other: {sorted(odd)}")
    with open(os.path.join(HERE, "review_top.md"), encoding="utf-8") as f:
        out = [f.read().rstrip(), ""]
    out += ["## The five pages that gain most", ""]
    for n in five:
        out += page(n, meta[n], five)
    out += ["## Every other page, in the order of the menu", ""]
    for title, names in zip(GROUPS, groups):
        out += [f"### {title}", ""]
        for n in names:
            if n in five:
                out += [f"#### {meta[n]['name']}: among the five above", ""]
            else:
                out += page(n, meta[n], five)
    out += ["## One word, one meaning", "", "Each row is a clash found on today's pages, or between two of the new ones, and how it is settled everywhere.", "",
            "| The word | What it means today, and where | Settled | Yes or no |", "|---|---|---|---|"]
    out += [f"| {cell(r['word'])} | {cell(r['today'])} | {cell(r['settled'])} | |" for r in rows("clashes_settled.csv")]
    out += ["", "## The definitions, one for the whole site", "", "| Word | What it means, in under fifteen words | Yes or no |", "|---|---|---|"]
    out += [f"| {cell(r['term'])} | {cell(r['means'])} | |" for r in sorted(rows("terms.csv"), key=lambda r: r["term"].lower())]
    text = "\n".join(out) + "\n"
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"review: {len(listed)} pages, {text.count(chr(10))} lines, {len(text) // 1000} KB, {text.count(' | |')} rows to mark")


if __name__ == "__main__":
    main()
