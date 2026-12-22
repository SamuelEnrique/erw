"""Energy Research Warehouse (ERW), chain 985 (sessions 33012 and 33014): the figures of the Policy and Companies directions, from the site's own page files.

    python docs/state/c985/tools/design_who_data.py

Reads site/data/policy/monitor.json and site/data/companies/index.json (both public page files) and writes site/data/design985/who.json. A policy record is
kept only when its source is a government address; a date ahead is kept only when its own sentence names that day. Nothing is typed.
"""
import collections
import datetime as dt
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "site", "data"))
MONTHS = "January February March April May June July August September October November December".split()
KIND = {"application": "ask", "complaint": "ask", "rule": "rule", "proposed_rule": "rule", "guidance": "rule", "order": "rule", "decision": "rule", "approval": "rule", "environmental_review": "review"}
LANES = ["FERC", "NRC", "DOE", "EPA", "BLM", "CPUC"]


def read(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def cut(s, n):
    s = re.sub(r"\s+", " ", s).replace(chr(0x2014), ", ").strip()
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0].rstrip(",;:") + " ..."


def quote(s, day, n=170):
    """the sentence, cut to n letters around the day it names, so that the date itself is always in the quote"""
    s = re.sub(r"\s+", " ", s).replace(chr(0x2014), ", ").strip()
    end = s.index(day) + len(day) + 6
    if end <= n:
        return cut(s, n)
    head = s[max(0, end - n):end].split(" ", 1)[1]
    return "... " + head.strip() + ("" if end >= len(s) else " ...")


def policy():
    p = read("policy/monitor.json")
    rows = [r for r in p["rows"] if r["sources"] and re.match(r"https?://([^/]+\.)?[a-z]+\.gov/", r["sources"][0])]
    print("policy", p["built"], len(p["rows"]), "records,", len(rows), "with a government source")
    ahead, seen = [], set()
    for r in rows:
        for s in r.get("steps", []):
            d = dt.date.fromisoformat(s["date"])
            if s["date"] >= p["built"] and f"{MONTHS[d.month - 1]} {d.day}" in s["words"] and (r["id"], s["date"]) not in seen:
                seen.add((r["id"], s["date"]))
                ahead.append([s["date"], s["kind"], r["body"], cut(r["title"], 120), quote(s["words"], f"{MONTHS[d.month - 1]} {d.day}"), r["sources"][0]])
    ahead.sort()
    print("  dates ahead, one a record a day:", len(ahead), ahead[0][0], collections.Counter(a[1] for a in ahead))
    cells, last = collections.defaultdict(lambda: collections.Counter()), collections.defaultdict(list)
    for r in sorted(rows, key=lambda r: r["date"], reverse=True):
        k, lane, m = KIND.get(r["instrument"], "notice"), r["body"] if r["body"] in LANES else "other", r["date"][:7]
        for kind in ("all", k):
            cells[kind][f"{m}|{lane}"] += 1
            if len(last[f"{kind}|{m}"]) < 3:
                last[f"{kind}|{m}"].append([r["date"], r["body"], cut(r["title"], 120), r["sources"][0]])
    months = sorted({r["date"][:7] for r in rows})
    print("  kinds", {k: sum(v.values()) for k, v in cells.items()}, months[0], months[-1])
    return {"built": p["built"], "records": len(rows), "all_records": len(p["rows"]), "first": min(r["date"] for r in rows), "ahead": ahead, "months": months, "lanes": LANES + ["other"], "cells": cells, "last": last}


def companies():
    c = read("companies/index.json")
    ix = {k: i for i, k in enumerate(c["columns"])}
    rows = [{k: r[i] for k, i in ix.items()} for r in c["rows"]]
    run = sorted((r for r in rows if (r["plants_mw"] or 0) > 0), key=lambda r: -r["plants_mw"])
    total, a, half = sum(r["plants_mw"] for r in run), 0, 0
    for i, r in enumerate(run):
        a += r["plants_mw"]
        if a >= total / 2:
            half = i + 1
            break
    print("companies", len(rows), "listed,", len(run), "run a plant,", round(total, 1), "MW, half at", half, round(a, 1))
    big = {r["id"]: r for r in run[:200]}
    for key in ("planned_mw", "queue_mw"):
        big.update({r["id"]: r for r in sorted(rows, key=lambda r: -(r[key] or 0))[:60]})
    # what it owns in plants that others run: the page file's footprint less the parts it is the sum of
    cards = [[r["name"], r["kind"], r["segment"], r["states"].split(";")[:6], r["n_plants"], round(r["plants_mw"] or 0, 1), round(max(0, r["footprint_mw"] - (r["plants_mw"] or 0) - (r["planned_mw"] or 0) - (r["queue_mw"] or 0)), 1), round(r["planned_mw"] or 0, 1), round(r["queue_mw"] or 0, 1)] for r in big.values()]
    cards.sort(key=lambda r: -(r[5] + r[6] + r[7] + r[8]))
    print("  cards", len(cards), cards[0], [r for r in cards if r[0].startswith("Constellation Nuc")])
    return {"built": c["built"][:10], "listed": len(rows), "runs": len(run), "mw": round(total, 1), "half": half, "top": [[r["name"], round(r["plants_mw"], 1)] for r in run[:half]], "cards": cards}


out = {"_about": "Written by docs/state/c985/tools/design_who_data.py for the design directions of chain 985.", "policy": policy(), "companies": companies()}
with open(os.path.join(DATA, "design985", "who.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(out, f, ensure_ascii=False)
    f.write("\n")
print(os.path.getsize(os.path.join(DATA, "design985", "who.json")))
