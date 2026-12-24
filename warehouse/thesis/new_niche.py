#!/usr/bin/env python3
"""Thesis Builder: both lists for a niche the tool has never seen (chain 975, session 31002, 21 December 2026). INTERNAL.

Energy Research Warehouse (ERW). The nine niches had their lists from forty reports already written. A niche nobody has
written needs them made first: its companies with their status, owner and latest round, its plants with their owners, the
events of its year with where each stands now, and the warehouse's own series that measure its question. This module is
that stage. Every step is code; what a model would answer, a session answers (USD 0), through files:

    python warehouse/thesis/new_niche.py --niche "NAME" --geo "United States" --key KEY --work DIR --in-dir TABLES

  step 1  frame   the warehouse's tables that could hold the niche, then its question in one sentence, its parts, and the warehouse series that measure the question,
                  chosen from the catalog's nearest. Code refuses a series that is not in the catalog, is not current, is
                  about batteries or storage, or is of a grid held for a license; a niche with fewer than two series a run
                  can draw is refused here, by name, before anything else is done
  step 2  fill    the companies, plants and events, each cell with its primary page and the page's own words
                  (fill.py's form). Code opens each page and refuses words that do not stand there
  step 3  read    a second reader, who is not the filler, opens every page and marks every cell; it marks each series too:
                  does it measure the question?
  step 4  more    what the lists still lack by the bar (a part of the niche with no company, a company with no status,
                  owner or round, too few events, a cell marked wrong) goes back to step 2, twice at most
  step 5  keep    what is right goes in lists/store/ (companies, events, and niches/KEY.json: the question and its series,
                  which the fit check reads beside its own list). The niche then runs like any other

Exit 3: a step waits for its file, which is named. Exit 4: the niche is refused, with the reason. Exit 0: both lists stand.
"""

import argparse
import datetime as dt
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import fill as fl  # noqa: E402
import standin as si  # noqa: E402

NICHES = os.path.join(fl.STORE, "niches")
ROUNDS = 3                    # one fill and two more on what it lacked
LEAST = {"companies": 10, "events": 8, "private with a round": 2}
S = {"type": "string"}
ARR = lambda x: {"type": "array", "items": x}      # noqa: E731


def obj(p):
    return {"type": "object", "properties": p, "required": list(p), "additionalProperties": False}


FRAME = obj({"question": S, "names": ARR(S), "definition": S, "out_of_scope": ARR(S),
             "parts": ARR(obj({"name": S, "who": S})),
             "series": ARR(obj({"id": S, "title": S, "measure": S, "what": S})),
             "near": ARR(obj({"id": S, "what": S})),
             "companies_to_find": ARR(S), "events_to_find": ARR(S), "where_to_look": ARR(S)})

FRAME_SYSTEM = (
    "You frame one niche of the energy system for an investor's market report, before anything is written about it. Write: "
    "question, the one question of supply, demand, price or buildout an investor in this niche asks first, in one plain sentence that a "
    "series can answer; names, two to five other names a person would type for this niche; definition, one sentence; "
    "out_of_scope, the neighbouring subjects a report leaves out; parts, three to six parts of the niche's chain, each with who works in it "
    "(the kinds of companies); series, from the list given and by its exact id, the series that measure the question itself, the best first, each "
    "with its title as a chart shows it (what is measured, where, and the publisher in brackets; no code, no figure), the measure it gives (two series of one measure have the same words there) and what it counts in plain words. A series listed by a code alone is looked up on its publisher's own page before it is named: never guess what a code counts; near, series that only "
    "bear on it. A series that counts something wider than the niche (a whole fleet, all fuels) or another subject is near, never series. When "
    "nothing in the list measures the question, series is empty: say so rather than stretch one. companies_to_find: the companies a principal would "
    "expect to see, private and venture-backed ones among them; events_to_find: what happened in the last twelve months that a principal would "
    "open the report for; where_to_look: the agencies, regulators and newsrooms whose own pages hold them. No series about batteries or storage.")


TABLES = obj({"tables": ARR(S)})
TABLES_SYSTEM = (
    "You choose, for one niche of the energy system, the tables of a warehouse whose series could measure the niche's own question of supply, demand, "
    "price or buildout: up to eight, by their exact names, the likeliest first. A table that holds the niche's own activity comes before one that holds "
    "what it depends on. Read what each table holds, not its name alone.")


def us_tables(cat, sr, ft, today, about):
    """Every table with a current series that can be drawn, a US publisher's, as "name (n series): what it holds"."""
    n = {}
    for e in cat:
        if e.get("source") == "ERW" and sr.is_us(e["table"]) and ft.currency(e, today)[0] == "current" and not HIDDEN.search(f"{e['id']} {e.get('title', '')}".replace("_", " ")):
            n[e["table"]] = n.get(e["table"], 0) + 1
    return {t: f"{t} ({k} series): {about(t) if about else ''}" for t, k in sorted(n.items())}


def frame_message(niche, geography, cat, sr, today, tables, about=None):
    """The series of the tables chosen, whole (a table's series are often listed by its publisher's code, which shares no
    word with the niche: US crude exports are WCREXUS2), then the catalog's nearest by the niche's words."""
    fine = [e for e in cat if not HIDDEN.search(f"{e['id']} {e.get('title', '')}".replace("_", " "))]
    chosen = []
    for t in tables:
        mine = [e for e in fine if e.get("table") == t]
        us = [e for e in mine if re.search(r"(?:^|[:_|])us(?:[:_|]|$)", str(e.get("entity", "")), re.I)]
        chosen += (us + [e for e in mine if e not in us])[:120]
    held = {e["id"] for e in chosen}
    near = [e for e in sr.narrow(fine, f"{niche} {geography}", n=60, primary=niche) if e["id"] not in held]
    line = lambda e: f"{e['id']} | {e.get('title', '')} | {e.get('unit') or ''} | {e.get('span') or e.get('freq') or ''}"      # noqa: E731
    out = (f"Today is {today}. Niche: {niche}. Geography: {geography}.\n\nThe series of the tables chosen (id | title | unit | span):\n" + ("\n".join(map(line, chosen)) or "none")
           + "\n\nOther series of the warehouse near the niche's words:\n" + ("\n".join(map(line, near)) or "none"))
    if about and tables:
        out += "\n\nWhat the tables hold:\n" + "\n".join(f"{t}: {about(t)}" for t in tables)
    return out


HIDDEN = re.compile(r"\b(?:battery|batteries|storage)\b", re.I)


def frame_faults(frame, cat, ft, today):
    """(what is wrong with the frame, the series that can be drawn)."""
    by_id, wrong, good = {e["id"]: e for e in ft.offered(cat)}, [], []
    for x in frame["series"]:
        e = by_id.get(x["id"])
        if e is None:
            wrong.append(f"{x['id']}: not a series the catalog offers")
            continue
        state, why = ft.currency(e, today)
        if state != "current":
            wrong.append(f"{x['id']}: {why}")
        elif re.search(r"\d", re.sub(r"\bD\d\b|\b48\b", "", x["title"])) or len(x["title"].split()) < 4:
            wrong.append(f"{x['id']}: its title {x['title']!r} holds a code or a figure, or says too little")
        elif ft.BATTERY.search(f"{x['measure']} {x['what']} {e.get('title', '')} {e.get('variable', '')}".replace("_", " ")):
            wrong.append(f"{x['id']}: about batteries or storage")
        elif (e.get("n") or ft.MIN_POINTS) < ft.MIN_POINTS:
            wrong.append(f"{x['id']}: {e['n']} values, fewer than {ft.MIN_POINTS}")
        else:
            good.append(dict(x, table=e.get("table")))
    # chain 975 (coal, 22 December: MISO's capacity margin came in as a series that bears on the niche): near ones are drawn too
    wrong += [f"{x['id']}: a series near the niche that the catalog does not offer (a grid held for a license, or no such series)" for x in frame["near"] if x["id"] not in by_id]
    if not frame["question"].strip().endswith("?"):
        wrong.append("the question is not a question")
    if len(frame["parts"]) < 3:
        wrong.append("fewer than three parts")
    return wrong, ft._count(good)


def lacks(comp, year, frame):
    """What the lists still lack by the bar, as lines a filler can act on."""
    out = []
    names = [c["name"] for c in comp["companies"]]
    for c in comp["companies"]:
        for k in ("role", "status", "owner", "round"):
            v = c.get(k)
            if not (isinstance(v, dict) and (v.get("applies") is False or v.get("checked"))):
                out.append(f"{c['name']}: no {k} that a second reader found right")
    if len(names) < LEAST["companies"]:
        out.append(f"{len(names)} companies stand; at least {LEAST['companies']} are wanted")
    raised = [c for c in comp["companies"] if (c.get("status") or {}).get("value") == "Private" and (c.get("round") or {}).get("checked")]
    if len(raised) < LEAST["private with a round"]:
        out.append(f"{len(raised)} private companies with a latest round stand; at least {LEAST['private with a round']} are wanted, when the niche has them")
    told = " ".join(str((c.get("role") or {}).get("part") or "") for c in comp["companies"]).lower()
    for p in frame["parts"]:
        if p["name"].lower() not in told:
            out.append(f"no company stands for the part {p['name']!r} ({p['who']})")
    for p in comp.get("plants") or []:
        if not (p.get("owner") or {}).get("checked"):
            out.append(f"{p['plant']}: no owner that a second reader found right")
    held = [e for e in year["events"] if e.get("checked")]
    if len(held) < LEAST["events"]:
        out.append(f"{len(held)} events stand; at least {LEAST['events']} are wanted")
    for e in held:
        if not (e.get("state") or {}).get("checked"):
            out.append(f"event {e['date']} {e['what'][:70]!r}: no present state that a second reader found right")
    return out


def said_of(x):
    """What a second reader is asked of a series: a mark holds for these words only."""
    return f"This series measures the niche's own question, and is what its title says: {x['title']}. It counts: {x['what']} ({x['measure']})"


def with_series(frame, fill):
    """The frame with the series a later fill mends or adds: one of the same id takes its place, a new one comes after."""
    new = {x["id"]: x for x in fill.get("series") or []}
    kept = [new.pop(x["id"], x) for x in frame["series"]]
    return dict(frame, series=kept + [x for x in fill.get("series") or [] if x["id"] in new])


def fill_prompt(a, frame, n, missing, path, again=()):
    more = ("" if n == 1 else "\n## What the lists still lack\n\nThe first fill's right cells are kept. Write only these, each company or event whole (a "
            "company you mend is written again under its own name with the cells it lacks). A company that does not belong goes in \"drop\", a list "
            "of {\"name\", \"why\"}. A series whose title or words were wrong, or a better one of the list in frame/02_frame-the-niche.md, goes in "
            "\"series\", each whole: {\"id\", \"title\", \"measure\", \"what\"}:\n\n" + "\n".join("- " + x for x in missing) + "\n"
            + ("\n## What time may have overtaken\n\nThese cells are right for their day. Look once for a later page; write the cell again only when one tells more:\n\n"
               + "\n".join("- " + x for x in again[:40]) + "\n" if again else ""))
    parts = "\n".join(f"- **{p['name']}**: {p['who']}" for p in frame["parts"])
    return (f"# Fill {n}: {a.niche} ({a.geo})\n\nWrite `{path}`. Follow `docs/state/c975/fill_instructions.md` and the form at the top of "
            f"`warehouse/thesis/fill.py`. Its head: key `{a.key}`, niche `{a.niche}`, geography `{a.geo}`.\n\n"
            f"**The question:** {frame['question']}\n\n**The niche:** {frame['definition']}\n\n**Left out:** {'; '.join(frame['out_of_scope'])}\n\n"
            f"## The niche's parts\n\nEvery part has at least one company where one exists. Each role cell carries `\"part\"`: the part's name as written here.\n\n{parts}\n\n"
            f"## What a principal expects\n\nCompanies: {'; '.join(frame['companies_to_find'])}\n\nEvents: {'; '.join(frame['events_to_find'])}\n\n"
            f"Where to look: {'; '.join(frame['where_to_look'])}\n\nThese are leads from memory, not facts: a company or an event no primary page shows is left out. "
            f"At least {LEAST['companies']} companies and {LEAST['events']} events of the last twelve months, every plant a figure of yours counts with its owner, "
            f"and the private companies that raised equity.\n{more}")


def reader_sheet(fill, frame, right):
    """The second reader's sheet: the fill's cells, and every series of the frame whose words no reader has found right."""
    sheet = {"key": fill["key"], "niche": fill["niche"], "geography": fill["geography"], "question": frame["question"],
             "cells": [{"id": i, "claim": claim, "url": x.get("url"), "said": x.get("said")} for i, claim, x in fl.cells(fill)]}
    sheet["series"] = [{"id": f"s{i}", "claim": said_of(x), "series": x["id"]} for i, x in enumerate(frame["series"], 1) if (x["id"], said_of(x)) not in right]
    return sheet


def write(path, x):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(x if isinstance(x, str) else json.dumps(x, indent=1, ensure_ascii=False) + "\n")


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


class Refused(Exception):
    """The niche cannot be written from what the warehouse holds."""


def build(a, cat, sr, ft, today, log=print, read=None, about=None):
    """The five steps. Raises standin.Waiting where a file is wanted, Refused where the niche cannot be written."""
    w = lambda n: os.path.join(a.work, n)      # noqa: E731
    desk = si.Desk(w("frame"), keep=True, log=log)
    held = us_tables(cat, sr, ft, today, about)
    tables = desk.answer("choose the tables", TABLES_SYSTEM, f"Niche: {a.niche}. Geography: {a.geo}.\n\nThe tables:\n" + "\n".join(held.values()), TABLES)["tables"]
    unknown = [t for t in tables if t not in held]
    if unknown or len(tables) > 8:
        raise si.Waiting(f"mend {w('frame')}/01_choose-the-tables.json: " + (f"no table named {', '.join(unknown)}" if unknown else "more than eight tables"))
    frame = desk.answer("frame the niche", FRAME_SYSTEM, frame_message(a.niche, a.geo, ft.offered(cat), sr, today.isoformat(), tables, about), FRAME)
    wrong, drawable = frame_faults(frame, cat, ft, today)
    if len(drawable) < ft.MIN_FIT:
        raise Refused(f"Thesis Builder does not write {a.niche!r}: {len(drawable)} current series of the warehouse measure its question ({frame['question']}), "
                      f"and a report needs {ft.MIN_FIT}." + (" Not taken: " + "; ".join(wrong) + "." if wrong else ""))
    if wrong:
        raise si.Waiting(f"mend {w('frame')}/02_frame-the-niche.json: " + "; ".join(wrong))
    comp = year = None
    missing, dropped_all, right, wrong_series = [], [], set(), {}
    for n in range(1, ROUNDS + 1):
        path = w(f"fill{n}.json")
        if not os.path.exists(path):
            write(w(f"fill{n}.md"), fill_prompt(a, frame, n, missing, path, fl.look_again(comp, year, today) if comp else ()))
            raise si.Waiting(f"a filler writes {path} from {w(f'fill{n}.md')}")
        fill = load(path)
        fill.update(key=a.key, niche=a.niche, geography=a.geo)
        faults = fl.check(fill, read) if read else fl.check(fill)
        if faults:
            write(w(f"fill{n}_faults.txt"), "\n".join(faults) + "\n")
            raise si.Waiting(f"mend {path}: {len(faults)} lines in {w(f'fill{n}_faults.txt')}; the first: {faults[0]}")
        if fill.get("series"):
            frame = with_series(frame, fill)
            wrong, _ = frame_faults(frame, cat, ft, today)
            wrong = [x for x in wrong if any(x.startswith(y["id"]) for y in fill["series"])]
            if wrong:
                raise si.Waiting(f"mend the series of {path}: " + "; ".join(wrong))
        sheet, marks_path, sheet_path = reader_sheet(fill, frame, right), w(f"marks{n}.json"), w(f"sheet{n}.json")
        if os.path.exists(marks_path) and os.path.exists(sheet_path):      # the series the reader was asked of, by the words then
            sheet["series"] = load(sheet_path).get("series") or []
        if not os.path.exists(marks_path):
            write(sheet_path, sheet)
            raise si.Waiting(f"a second reader, not {fill['by']!r}, writes {marks_path} from {w(f'sheet{n}.json')} by docs/state/c975/second_reader.md")
        marks = load(marks_path)
        if not marks.get("by") or marks["by"] == fill["by"]:
            raise si.Waiting(f"{marks_path} is signed {marks.get('by')!r}, the filler: the second reader is someone else")
        want = [c["id"] for c in sheet["cells"] + sheet["series"]]
        unread = [i for i in want if (marks.get("marks") or {}).get(i, {}).get("mark") not in fl.MARKS]
        if unread:
            raise si.Waiting(f"{marks_path} has no mark for {', '.join(unread[:8])}")
        for x in sheet["series"]:
            m = marks["marks"][x["id"]]
            if m["mark"] == "right":
                right.add((x["series"], x["claim"]))
            else:
                wrong_series[x["series"]] = m.get("why") or m["mark"]
        parts = {fl.cl.norm(c["name"]): (c.get("role") or {}).get("part") for c in fill.get("companies") or []}
        comp, year, _, dropped = fl.merge(fill, marks, comp, year)
        for c in comp["companies"]:
            if isinstance(c.get("role"), dict) and parts.get(fl.cl.norm(c["name"])):
                c["role"]["part"] = parts[fl.cl.norm(c["name"])]
        dropped_all += [dict(d, fill=n) for d in dropped]
        out_ = {fl.cl.norm(d["name"]): d["why"] for d in fill.get("drop") or []}
        for c in [c for c in comp["companies"] if fl.cl.norm(c["name"]) in out_]:
            comp["companies"].remove(c)
            dropped_all.append({"claim": f"{c['name']} left the list", "mark": "dropped by the filler", "why": out_[fl.cl.norm(c["name"])], "fill": n})
        for q in [q for q in comp.get("plants") or [] if fl.cl.norm(q.get("plant") or q.get("name") or "") in out_]:      # a plant that is not built, or named twice
            comp["plants"].remove(q)
            dropped_all.append({"claim": f"plant {q.get('plant') or q.get('name')} left the list", "mark": "dropped by the filler", "why": out_[fl.cl.norm(q.get("plant") or q.get("name"))], "fill": n})
        missing = lacks(comp, year, frame) + [f"series {x['id']} ({x['title']!r}): " + (wrong_series.get(x["id"]) or "no second reader has read it")
                                              for x in frame["series"] if (x["id"], said_of(x)) not in right]
        log(f"fill {n}: {len(comp['companies'])} companies, {len(year['events'])} events; {len(dropped)} cells not kept; {len(missing)} things lacking")
        if not missing:
            break
    kept = [x for x in frame["series"] if (x["id"], said_of(x)) in right]
    drawable = ft._count([dict(x, table=next((e.get("table") for e in cat if e["id"] == x["id"]), None)) for x in kept])
    if len(drawable) < ft.MIN_FIT:
        raise Refused(f"Thesis Builder does not write {a.niche!r}: a second reader found {len(drawable)} series that measure its question ({frame['question']}), "
                      f"and a report needs {ft.MIN_FIT}.")
    entry = {"key": a.key, "name": a.niche, "names": frame["names"], "question": frame["question"], "built": today.isoformat(),
             "own": [{"id": x["id"], "title": x["title"], "measure": x["measure"], "what": x["what"]} for x in kept],
             "near": [{"id": x["id"], "measure": x["what"], "what": x["what"]} for x in frame["near"]]
             + [{"id": x["id"], "measure": x["measure"], "what": x["what"]} for x in frame["series"] if x not in kept]}
    return comp, year, entry, missing, dropped_all


def keep(comp, year, entry, folder=None):
    """The three files of the niche in the store; a list that does not validate is not written."""
    folder = folder or fl.STORE
    errors = fl.cl.validate(comp) + fl.yl.validate(year)
    if errors:
        raise RuntimeError("the lists do not validate: " + "; ".join(errors[:6]))
    for sub, x in (("companies", comp), ("events", year), ("niches", entry)):
        write(os.path.join(folder, sub, entry["key"] + ".json"), x)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Thesis Builder: both lists for a niche the tool has never seen")
    for x in ("niche", "key", "work", "in-dir"):
        ap.add_argument("--" + x, required=True)
    ap.add_argument("--geo", default="United States")
    a = ap.parse_args(argv)
    os.environ.setdefault("ERW_LOCK_EXEMPT", "1")
    if not re.fullmatch(r"[a-z][a-z0-9_]{1,30}", a.key):
        print("the key is lower-case letters, digits and _")
        return 2
    with si.no_keys():
        import run as rn
        rn.TABLE_DIR = rn.tb.TABLE_DIR = os.path.abspath(a.in_dir)
        cat = rn.sr.catalog(rn.TABLE_DIR, lambda *_: None)
        listed = rn.ft.match(a.niche)
        if listed is not None and listed["key"] != a.key:
            print(f"{a.niche!r} is listed already, as {listed['key']}: it needs no new lists")
            return 2
        try:
            comp, year, entry, missing, dropped = build(a, cat, rn.sr, rn.ft, dt.datetime.now(dt.timezone.utc).date(), about=lambda t: rn.table_about(t, full=True))
        except si.Waiting as exc:
            print(f"WAITING: {exc}")
            return 3
        except Refused as exc:
            print(f"REFUSED: {exc}")
            return 4
    keep(comp, year, entry)
    write(os.path.join(a.work, "lacking.txt"), "\n".join(missing + [f"not kept, fill {d['fill']}: {d['claim'][:160]} ({d['mark']}: {d['why'][:160]})" for d in dropped]) + "\n")
    print(f"DONE: {len(comp['companies'])} companies, {len(comp.get('plants') or [])} plants, {len(year['events'])} events, {len(entry['own'])} series; "
          f"{len(missing)} things still lacking, in {os.path.join(a.work, 'lacking.txt')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
