#!/usr/bin/env python3
"""Chain 996 (24 December 2026): the cells of a startup's profile, checked against the page each one names.

Energy Research Warehouse (ERW). The store of chain 975 holds a company's status, owner and latest round. An
investor's thesis also needs each young company's profile: place, year founded, founders, the problem and the
solution in the company's own words, people, money raised and every round with its investors. This script holds such
cells to the rules of the store (warehouse/thesis/fill.py, which it reads and does not change): a primary page, the
page's own words copied, every figure of the value in those words, and a second reader on every cell.

    python docs/state/c996/cells_check.py check FILL.json                    exit 0 and "clean", or one line a fault
    python docs/state/c996/cells_check.py sheet FILL.json --out SHEET.json   the second reader's list, without the words
    python docs/state/c996/cells_check.py join  FILL.json --marks MARKS.json --out CHECKED.json

A FILL file, one object:

  key, by, day
  startups [{"name", "in_niche": one plain line on why it belongs,
             "cells": {"place", "founded", "founders", "problem", "solution", "people", "raised_total", "status",
                       "us_work"},         each a CELL; a cell no primary page gives is left out and named in not_found
             "rounds": [{"date" (YYYY, YYYY-MM or YYYY-MM-DD), "kind", "amount" ("USD 30 million" or "not disclosed"),
                         "investors": [names], "lead": name or "", "url", "said", "publisher",
                         "more": {"url", "said", "publisher"}}],     "more" is optional: a second primary page that
                                                                    bears what the first lacks (the investors, the date)
             "not_found": {"people": "where looked"}}]
  a CELL   {"value", "url", "said", "publisher", "as_of"}; "said" is the page's own words, copied, at most 900
           characters, parts joined by " ... "
  permission [{"url", "why"}]     pages refused by a robots file or by terms: listed, never fetched another way
  dropped    [{"name", "why"}]    candidates that are not in the niche, or that no primary page shows to exist

A MARKS file: {"by", "day", "marks": [{"id", "mark": "right" | "wrong" | "not found", "reason", "found"}]}

No model call. Pages are read only through warehouse/thesis/read_page.py (robots files, paused publishers, terms).
"""

import argparse
import datetime as dt
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
TH = os.path.join(ROOT, "warehouse", "thesis")
CELLS = ("place", "founded", "founders", "problem", "solution", "people", "raised_total", "status", "us_work")
MARKS = ("right", "wrong", "not found")
DASH = chr(0x2014)
_NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


fl = _load("erw_thesis_fill_c996", os.path.join(TH, "fill.py"))
rp = fl.rp


def numbers(t):
    return {n.replace(",", "").rstrip(".") for n in _NUM.findall(t or "")}


def each(fill):
    """Every cell of a fill: (id, name, cell name, the cell)."""
    for s in fill.get("startups", []):
        for k in CELLS:
            c = (s.get("cells") or {}).get(k)
            if c:
                yield f"{s['name']}|{k}", s["name"], k, c
        for i, r in enumerate(s.get("rounds") or []):
            yield f"{s['name']}|round{i + 1}", s["name"], f"round{i + 1}", r


def value_of(k, c):
    if k.startswith("round"):
        return f"{c.get('date', '')} | {c.get('kind', '')} | {c.get('amount', '')} | lead: {c.get('lead', '')} | investors: {', '.join(c.get('investors') or [])}"
    return str(c.get("value", ""))


def check(fill):
    errors = []
    if DASH in json.dumps(fill, ensure_ascii=False):
        errors.append("an em dash stands somewhere in the file")
    names = [s.get("name", "") for s in fill.get("startups", [])]
    if len(set(names)) != len(names):
        errors.append("a company is listed twice")
    for s in fill.get("startups", []):
        have = set((s.get("cells") or {}).keys())
        for k in CELLS:
            if k not in have and k not in (s.get("not_found") or {}):
                errors.append(f"{s.get('name')}|{k}: neither filled nor named in not_found")
        if not (s.get("in_niche") or "").strip():
            errors.append(f"{s.get('name')}: no in_niche line")
    for cid, name, k, c in each(fill):
        url, said = (c.get("url") or "").strip(), (c.get("said") or "").strip()
        if not url.startswith("http"):
            errors.append(f"{cid}: no page")
            continue
        why = fl.not_primary(url)
        if why:
            errors.append(f"{cid}: not a primary page ({why})")
            continue
        if not said or len(said) > 900:
            errors.append(f"{cid}: the page's words are missing or longer than 900 characters")
            continue
        rec = rp.read(url)
        if not rec.get("ok"):
            errors.append(f"{cid}: the page is not read ({rec.get('why')})")
            continue
        if not rp.stands(said, rec["text"]):
            errors.append(f"{cid}: the words do not stand in the page")
            continue
        if k.startswith("round"):
            # A round may rest on two pages: "more" is a second primary page ({"url", "said", "publisher"}) that bears
            # what the first lacks (the investors of a round whose dated page names none, or the date of a round whose
            # page carries no year). Both passages must stand in their pages.
            more, text2 = c.get("more") or {}, ""
            if more:
                why2 = fl.not_primary(more.get("url", ""))
                rec2 = rp.read(more["url"]) if more.get("url", "").startswith("http") and not why2 else {"ok": False, "why": why2 or "no page"}
                if not rec2.get("ok") or not more.get("said") or len(more["said"]) > 900 or not rp.stands(more["said"], rec2["text"]):
                    errors.append(f"{cid}: the second page's words do not stand ({rec2.get('why', '')})")
                    continue
                said, text2 = said + " ... " + more["said"], rec2["text"]
            amount = c.get("amount", "")
            lost = numbers(amount) - numbers(said)
            if lost:
                errors.append(f"{cid}: the amount's figure {sorted(lost)} is not in the page's words")
            year = (c.get("date") or "")[:4]
            if not re.fullmatch(r"\d{4}", year) or year not in rec["text"] + " " + text2:
                errors.append(f"{cid}: the round's year is not on the page")
            low = rp.flat(said).lower()
            for inv in (c.get("investors") or []) + ([c["lead"]] if c.get("lead") else []):
                if rp.flat(inv).lower() not in low:
                    errors.append(f"{cid}: investor '{inv}' is not in the page's words")
        else:
            lost = numbers(str(c.get("value", ""))) - numbers(said)
            if lost:
                errors.append(f"{cid}: the value's figure {sorted(lost)} is not in the page's words")
            if not str(c.get("value", "")).strip():
                errors.append(f"{cid}: no value")
    return errors


def sheet(fill):
    return {"key": fill.get("key"), "cells": [dict({"id": cid, "company": name, "cell": k, "value": value_of(k, c), "url": c.get("url")}, **({"second_page": c["more"]["url"]} if c.get("more") else {})) for cid, name, k, c in each(fill)]}


def join(fill, marks):
    by_id = {m["id"]: m for m in marks.get("marks", [])}
    day = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    out = {"key": fill.get("key"), "filled_by": fill.get("by"), "checked_by": marks.get("by"), "checked": day, "startups": [], "refused": [], "dropped": fill.get("dropped", []), "permission": fill.get("permission", [])}
    for s in fill.get("startups", []):
        row = {"name": s["name"], "in_niche": s.get("in_niche", ""), "cells": {}, "rounds": [], "not_found": dict(s.get("not_found") or {})}
        for k in CELLS:
            c = (s.get("cells") or {}).get(k)
            if not c:
                continue
            m = by_id.get(f"{s['name']}|{k}")
            if m and m.get("mark") == "right":
                row["cells"][k] = c
            else:
                out["refused"].append({"id": f"{s['name']}|{k}", "value": c.get("value"), "mark": (m or {}).get("mark", "not marked"), "reason": (m or {}).get("reason", "")})
                row["not_found"][k] = "a cell was filled and the second reader did not mark it right"
        for i, r in enumerate(s.get("rounds") or []):
            m = by_id.get(f"{s['name']}|round{i + 1}")
            if m and m.get("mark") == "right":
                row["rounds"].append(r)
            else:
                out["refused"].append({"id": f"{s['name']}|round{i + 1}", "value": value_of("round", r), "mark": (m or {}).get("mark", "not marked"), "reason": (m or {}).get("reason", "")})
        out["startups"].append(row)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=("check", "sheet", "join"))
    ap.add_argument("fill")
    ap.add_argument("--out")
    ap.add_argument("--marks")
    a = ap.parse_args(argv)
    with open(a.fill, encoding="utf-8") as f:
        fill = json.load(f)
    if a.what == "check":
        errors = check(fill)
        for e in errors:
            print(e)
        n = sum(1 for _ in each(fill))
        print("clean" if not errors else f"{len(errors)} faults", f"({len(fill.get('startups', []))} companies, {n} cells)")
        return 1 if errors else 0
    if a.what == "sheet":
        out = sheet(fill)
    else:
        with open(a.marks, encoding="utf-8") as f:
            marks = json.load(f)
        bad = [m for m in marks.get("marks", []) if m.get("mark") not in MARKS]
        if bad:
            print(f"{len(bad)} marks are not one of {MARKS}")
            return 2
        out = join(fill, marks)
        kept = sum(len(s["cells"]) + len(s["rounds"]) for s in out["startups"])
        print(f"kept {kept} cells, refused {len(out['refused'])}")
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
