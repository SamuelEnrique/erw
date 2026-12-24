#!/usr/bin/env python3
"""Thesis Builder: a niche's store filled from primary pages, each cell checked by code and by a second reader
(chain 975, session 31000, 21 December 2026). INTERNAL.

Energy Research Warehouse (ERW). Chain 950 built the company list and the year list of nine niches from held reports
only, and listed what they lack. This module is how a cell gets in from a page:

  1. a filler (a session standing in for the model, or a person) writes a FILL file: each cell with its value, the
     page's address, the page's own words and the day it was read;
  2. `check` opens the kept text of every page (read_page.py) and refuses a cell whose words do not stand there, whose
     page is not a primary one, or whose value its words do not bear;
  3. `sheet` writes the second reader's work list: one line a cell, with nothing of the filler's reasoning;
  4. the second reader, who has not seen the filler's work, opens every page again and marks each cell right, wrong or
     not found, with a reason;
  5. `merge` writes the cells marked right into the lists, each with the day read and the day checked. A cell marked
     wrong or not found is never kept: it stays empty and is listed.

    python warehouse/thesis/fill.py check   FILL.json
    python warehouse/thesis/fill.py sheet   FILL.json --out SHEET.json
    python warehouse/thesis/fill.py merge   FILL.json --marks MARKS.json
    python warehouse/thesis/fill.py audit                       every cell of every list with its marks, as counts

A FILL file, one object:

  key, niche, geography, by, day
  companies  [{"name", "role": CELL, "status": CELL, "owner": CELL, "round": CELL, "not_found": {"owner": "where looked"}}]
      a CELL     {"value", "url", "said", "publisher"}; "said" is the page's own words, copied, parts joined by " ... "
      role       value: one line on what the company does in the niche, in plain words; "as_of" the day of the fact
      status     value: Public, Private, Subsidiary, Nonprofit, State-owned, Government; a Public one has "ticker"
                 ("NYSE: LNG")
      owner      value: who owns it. "as": "owner" (one owner, or the partners of a joint venture), or "investors" for a
                 private company with no single owner (its named backers). A listed company, a nonprofit and a
                 government body need none: {"applies": false}
      round      "date" (YYYY-MM-DD, YYYY-MM or YYYY), "kind", "amount" ("not disclosed" when the page gives none),
                 "investors". Or {"applies": false, "why": one of NO_ROUND_WHY}: for a private company this needs the
                 owner cell filled, since the owner's page is what says no round applies
  plants     [{"plant", "owner", "url", "said", "publisher", "counted"}]
  events     [{"gap": the first words of the list's event, or "" for an event the list lacks, "date", "what", "kind", "parties", "law", "rank",
               "url", "title", "said", "publisher",
               "state": {"is": "final" | "still open" | "followed", "date", "what", "url", "said", "publisher"}}]
      final      the act is done and nothing later changes it: "what" and the page may be the event's own
      followed   a later act changed or finished it: that act, with its page
      still open its latest dated page says it is pending or runs on: that page and its day
  permission [{"url", "why"}]     sources whose terms or robots file need permission: listed, not fetched

No model call. Exit 0 clean, 1 something is wrong, 2 bad input.
"""

import argparse
import ast
import datetime as dt
import importlib.util
import json
import operator
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)


def _load(name, path):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


cl = _load("erw_thesis_company_list", os.path.join(HERE, "company_list.py"))
yl = _load("erw_thesis_year_list", os.path.join(HERE, "year_list.py"))
mn = _load("erw_thesis_money", os.path.join(HERE, "money.py"))
rp = _load("erw_thesis_read_page", os.path.join(HERE, "read_page.py"))

# The filled store (chain 975) stands beside chain 950's lists, which stay what held reports gave: a niche's store is
# read from here when it is here, else from chain 950's list.
STORE = os.path.join(HERE, "lists", "store")
STORE_C, STORE_E = os.path.join(STORE, "companies"), os.path.join(STORE, "events")
NO_ROUND_WHY = ("listed", "subsidiary", "nonprofit", "state-owned", "government", "joint venture", "owned by funds", "closely held")
PRIVATE_NO_ROUND = ("joint venture", "owned by funds", "closely held")
STATES = ("final", "still open", "followed")
MARKS = ("right", "wrong", "not found")
# The press is not a primary page for a cell of the store (Samuel's word of 21 December 2026: "a company's own releases
# and filings, a regulator, an operator"). A newswire that carries a company's own release is that release.
PRESS = None
_URL = re.compile(r"https?://[^\s/]+\.[^\s/]+(?:/\S*)?")
_DATE = re.compile(r"\d{4}(?:-(?:0[1-9]|1[0-2])(?:-(?:0[1-9]|[12]\d|3[01]))?)?")


def press_hosts():
    """The trade and business press the tool knows (build.ESTABLISHED, events.PRESS_ADDED), read from their text."""
    global PRESS
    if PRESS is None:
        import ast
        PRESS = set()
        for name, want in (("build.py", "ESTABLISHED"), ("events.py", "PRESS_ADDED")):
            with open(os.path.join(HERE, name), encoding="utf-8") as f:
                tree = ast.parse(f.read())
            for node in tree.body:
                if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == want:
                    try:
                        PRESS |= set(ast.literal_eval(node.value))
                    except ValueError:
                        PRESS |= {x.value for x in ast.walk(node.value) if isinstance(x, ast.Constant) and isinstance(x.value, str)}
        PRESS = {h for h in PRESS if "." in h and not h.endswith((".gov", ".mil"))}
        wires = {"businesswire.com", "globenewswire.com", "prnewswire.com", "newsfilecorp.com", "accessnewswire.com", "accesswire.com", "newswire.ca"}
        PRESS -= wires
    return PRESS


def older_sources(old, url):
    """The pages an event keeps when it is written again on url: those with a passage, less any whose site is closed to the reader since."""
    return [s for s in old["sources"] if s.get("passages") and s["url"] != url and not rp.pg.never(s["url"])]


def not_primary(url):
    """Why a page is not a primary one, or ""."""
    host = rp.pg.host_of(url)
    if rp.pg.never(url):
        return rp.pg.never(url)
    if rp.pg.vendor_of(url):
        return f"a data vendor's page ({rp.pg.vendor_of(url)})"
    if any(host == h or host.endswith("." + h) for h in press_hosts()):
        return "the press, not a primary page"
    if re.search(r"(?:^|\.)(?:wikipedia\.org|linkedin\.com|yahoo\.com|marketwatch\.com|stocktitan\.net|finviz\.com|webull\.com|greenstocknews\.com|tracxn\.com|cbinsights\.com|medium\.com)$", host):
        return "not a primary page"
    return ""


def store_companies(key):
    return cl.load(key, STORE_C) or cl.load(key)


def store_events(key):
    return yl.load(key, STORE_E) or yl.load(key)


def norm_name(n):
    return re.sub(r"\s+", " ", (n or "").strip())


def cells(fill):
    """Every cell of a fill as (id, what it claims, the cell)."""
    out = []
    for i, c in enumerate(fill.get("companies") or [], 1):
        n = c.get("name", "")
        for k in ("role", "status", "owner", "round"):
            x = c.get(k)
            if not isinstance(x, dict) or "value" not in x and k != "round" or x.get("applies") is False:
                if not (k == "round" and isinstance(x, dict) and x.get("date")):
                    continue
            if k == "role":
                claim = f"{n}: what it does in the niche: {x['value']}" + (f" (as of {x['as_of']})" if x.get("as_of") else "")
            elif k == "status":
                claim = f"{n}: is {x['value']}" + (f", listed as {x['ticker']}" if x.get("ticker") else "") + ", today"
            elif k == "owner":
                claim = f"{n}: " + ("its named investors include " if x.get("as") == "investors" else "is owned by ") + str(x["value"])
            else:
                claim = (f"{n}: its latest funding round is {x.get('kind')}, {x.get('amount')}, {x.get('date')}"
                         + (f", from {x['investors']}" if x.get("investors") else ""))
            out.append((f"c{i}.{k}", claim, x))
    for i, p in enumerate(fill.get("plants") or [], 1):
        if p.get("owner"):
            out.append((f"p{i}", f"plant {p.get('plant')}: is owned by {p['owner']}", p))
    for i, e in enumerate(fill.get("events") or [], 1):
        if e.get("url"):
            out.append((f"e{i}", f"on {e.get('date')}: {e.get('what')}", e))
        st = e.get("state") or {}
        if st.get("url"):
            word = {"final": "is done, and nothing later changed it", "still open": f"is still open as of {st.get('date')}", "followed": f"was followed on {st.get('date')}"}.get(st.get("is"), "?")
            out.append((f"e{i}.state", f"the event \"{e.get('what')}\" {word}: {st.get('what')}", st))
    return out


def _numbers(t):
    """The numbers of a text. A comma before one or two last digits is a decimal one ("79,2" on a Norwegian page), read both ways."""
    t = t or ""
    comma = re.sub(r"(?<![\d.,])(\d{1,3}),(\d{1,2})(?![\d,])", r"\1.\2", t)
    return set(re.findall(r"\d[\d,]*(?:\.\d+)?", t.replace(",", ""))) | set(re.findall(r"\d+\.\d+", comma.replace(",", "")))


def check(fill, read=None):
    """What is wrong with a fill, as lines: its form, its pages, and whether each cell's words stand in its page."""
    read = read or rp.read
    errors = []
    for k in ("key", "niche", "geography", "by", "day"):
        if not fill.get(k):
            errors.append(f"the fill has no {k}")
    seen = set()
    for c in fill.get("companies") or []:
        n = c.get("name") or "a company with no name"
        if cl.norm(n) in seen:
            errors.append(f"{n}: listed twice")
        seen.add(cl.norm(n))
        st, ow, rd = c.get("status") or {}, c.get("owner"), c.get("round")
        nf = c.get("not_found") or {}
        for k in ("role", "status", "owner", "round"):
            if not c.get(k) and not nf.get(k):
                errors.append(f"{n}: {k} is neither filled nor in not_found with where it was looked for")
        if st and st.get("value") not in cl.STATUSES:
            errors.append(f"{n}: status {st.get('value')!r} is not one of {', '.join(cl.STATUSES)}")
        if st.get("value") == "Public" and not st.get("ticker"):
            errors.append(f"{n}: a Public company needs its ticker")
        if isinstance(ow, dict) and ow.get("applies") is False and st.get("value") not in cl.NO_OWNER:
            errors.append(f"{n}: 'no owner applies' does not fit the status {st.get('value')!r}")
        if isinstance(ow, dict) and ow.get("value") and ow.get("as") not in ("owner", "investors"):
            errors.append(f"{n}: the owner cell says neither owner nor investors in \"as\"")
        if isinstance(rd, dict):
            if rd.get("applies") is False:
                why = rd.get("why")
                if why not in NO_ROUND_WHY:
                    errors.append(f"{n}: no round applies, but why is {why!r}, not one of {', '.join(NO_ROUND_WHY)}")
                elif why in PRIVATE_NO_ROUND and not (st.get("value") == "Private" and isinstance(ow, dict) and ow.get("value")):
                    errors.append(f"{n}: no round applies ({why}) needs the status Private and the owner's page")
                elif why not in PRIVATE_NO_ROUND and cl.NO_ROUND.get(st.get("value")) != why:
                    errors.append(f"{n}: no round applies ({why}) does not fit the status {st.get('value')!r}")
            else:
                if not _DATE.fullmatch(str(rd.get("date") or "")):
                    errors.append(f"{n}: the round's date {rd.get('date')!r} is not YYYY, YYYY-MM or YYYY-MM-DD")
                for k in ("kind", "amount"):
                    if not rd.get(k):
                        errors.append(f"{n}: the round has no {k}")
                if st.get("value") in cl.NO_ROUND and st.get("value") != "Subsidiary":
                    errors.append(f"{n}: a {st.get('value')} company carries a round")
    for e in fill.get("events") or []:
        w = f"event {e.get('date')} {' '.join(str(e.get('what') or '').split()[:7])}"
        if not yl._DATE.fullmatch(str(e.get("date") or "")):
            errors.append(f"{w}: its date is neither YYYY-MM-DD nor YYYY-MM")
        if e.get("kind") not in yl.KINDS:
            errors.append(f"{w}: kind {e.get('kind')!r} is not one of the stage's: {'; '.join(yl.KINDS)}")
        if len(str(e.get("what") or "").split()) < 5 or not str(e.get("what") or "").rstrip().endswith("."):
            errors.append(f"{w}: what it tells is not a sentence that ends with a full stop")
        st = e.get("state") or {}
        if st.get("is") not in STATES:
            errors.append(f"{w}: its state is not one of {', '.join(STATES)}")
        else:
            for k in ("what", "url", "said"):
                if not st.get(k):
                    errors.append(f"{w}: its state has no {k}")
            if st.get("is") != "final" and not yl._DATE.fullmatch(str(st.get("date") or "")):
                errors.append(f"{w}: its state has no day")
            if st.get("is") == "followed" and str(st.get("date") or "9")[:7] < str(e.get("date") or "")[:7]:
                errors.append(f"{w}: what followed it is earlier than it")
    for cid, claim, x in cells(fill):
        w = f"{cid} {claim[:90]}"
        url, said = x.get("url") or "", x.get("said") or ""
        if not _URL.fullmatch(url):
            errors.append(f"{w}: no page's address")
            continue
        if not said.strip():
            errors.append(f"{w}: the page's words are missing")
            continue
        why = not_primary(url)
        if why:
            errors.append(f"{w}: {url}: {why}")
            continue
        if not x.get("publisher"):
            errors.append(f"{w}: no publisher (whose page it is)")
        rec = read(url)
        if not rec["ok"]:
            errors.append(f"{w}: the page was not read ({rec['why']})")
            continue
        if not rp.stands(said, rec["text"]):
            errors.append(f"{w}: its words do not stand in {url}")
        if len(said) > 900:
            errors.append(f"{w}: its passage is {len(said)} characters: at most 900, the sentences that bear the claim")
        claimed = _numbers(re.sub(r"\b\d{4}-\d\d(?:-\d\d)?\b", " ", " ".join(str(x.get(k) or "") for k in ("value", "amount", "what"))))
        shown = worked(x.get("computed"), said, w, errors)
        if shown and "computed" not in str(x.get("what") or x.get("value") or ""):
            errors.append(f"{w}: a figure is worked out from the page's and the claim does not say (computed)")
        lost = sorted(v for v in claimed if v not in _numbers(said) and v not in shown and not re.fullmatch(r"(?:19|20)\d\d|[1-9]|[12]\d|3[01]", v))
        if lost:
            errors.append(f"{w}: its passage does not hold {', '.join(lost)}")
    return errors


def worked(computed, said, w, errors):
    """The figures a cell works out from its own passage, {"figure": "37", "how": "5872 / 158.2"}: each number of the sum stands in
    the passage (or is a plain power of ten, or the 8,760 hours of a year), and the sum, done again here, gives the figure to its own last digit."""
    out = set()
    for c in computed or []:
        how, figure = str(c.get("how") or ""), str(c.get("figure") or "")
        parts = re.findall(r"\d[\d,]*(?:\.\d+)?", how)
        strange = [p for p in parts if not (_numbers(p) & _numbers(said)) and not re.fullmatch(r"10+|8,?760", p)]
        if not parts or strange or not re.fullmatch(r"[\d.,()+\-*/ ]+", how):
            errors.append(f"{w}: the sum {how!r} uses {', '.join(strange) or 'more than plain arithmetic'}, which its passage does not hold")
            continue
        try:
            value = _sum(ast.parse(how.replace(",", "").strip(), mode="eval").body)
            want = float(figure.replace(",", ""))
        except (SyntaxError, ValueError, ZeroDivisionError):
            errors.append(f"{w}: the sum {how!r} or its figure {figure!r} cannot be read")
            continue
        places = len(figure.partition(".")[2])
        if abs(value - want) > 0.5 * 10 ** -places + 1e-9:
            errors.append(f"{w}: {how} is {value:,.4g}, not {figure}")
            continue
        out |= _numbers(figure)
    return out


def _sum(n):
    """Plain arithmetic of a parsed expression, and nothing else."""
    if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
        return float(n.value)
    if isinstance(n, ast.BinOp) and type(n.op) in _DO:
        return _DO[type(n.op)](_sum(n.left), _sum(n.right))
    raise ValueError("not plain arithmetic")


_DO = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}


def sheet(fill):
    """The second reader's work list: the claim, the page and the page's words, and nothing of how the filler found it."""
    return {"key": fill["key"], "niche": fill["niche"], "geography": fill["geography"],
            "cells": [dict({"id": cid, "claim": claim, "url": x["url"], "said": x["said"]}, **({"computed": x["computed"]} if x.get("computed") else {}))
                      for cid, claim, x in cells(fill)]}


def hyphens(t):
    """A passage with a plain hyphen for each long dash, one for one: no file of the repository holds a long dash, and
    read_page.flat reads every dash as one, so the passage still stands in its page."""
    return re.sub("[\u2012-\u2015]", "-", str(t or ""))


def _first_hand(x, day, marked, **more):
    return dict({"value": x.get("value"), "pages": [x["url"]], "said": hyphens(x["said"]), "publisher": x.get("publisher", ""), "read": day,
                 "checked": marked}, **more)


def pointed_at(e, year):
    """The store's event a fill's event writes again, or None: the one its `gap` names by its first words, with or without the date
    before them (geothermal, 22 December: "2026-08-19 Sage Geosystems announced" met no line, and the event stood twice), or the one of
    the same day that begins alike."""
    events, gap = year.get("events") or [], str(e.get("gap") or "").strip()
    day = re.match(r"(20\d\d-\d\d(?:-\d\d)?)[:,]?\s+", gap)
    words_ = gap[day.end():] if day else gap
    if words_:
        named = [o for o in events if str(o["what"]).startswith(words_[:60]) and (not day or str(o["date"]) == day.group(1))]
        if named:      # two events may open alike (crude, 22 December: the bank's loan of April and its raise of October): the most words, then the day
            alike = lambda o: len(os.path.commonprefix([str(o["what"]), words_]))      # noqa: E731
            return max(named, key=lambda o: (alike(o), str(o["date"]) == str(e.get("date"))))
    return next((o for o in events if o["date"] == e.get("date") and o["what"].lower()[:60] == str(e.get("what") or "").lower()[:60]), None)


def told_twice(fill, year):
    """What would stand twice in the store: an event whose `gap` names no line of it, and a new one that a line of the same day tells in
    nearly the same words."""
    out, bag = [], lambda t: set(re.findall(r"[a-z0-9.]{3,}", str(t).lower()))
    for e in fill.get("events") or []:
        if pointed_at(e, year):
            continue
        w = f"event {e.get('date')} {' '.join(str(e.get('what') or '').split()[:7])}"
        if e.get("gap"):
            out.append(f"{w}: its gap names no event of the store: {str(e['gap'])[:80]!r}")
            continue
        mine = bag(e.get("what"))
        for o in year.get("events") or []:
            his = bag(o["what"])
            if o["date"] == e.get("date") and mine and his and len(mine & his) / min(len(mine), len(his)) >= 0.85:
                out.append(f"{w}: the store tells it already; point at it with gap: {o['what'][:80]!r}")
                break
    return out


def merge(fill, marks, comp=None, year=None, today=None):
    """The lists with every cell the second reader marked right, and what was not kept. A cell a list already holds
    from a held report is replaced by a first-hand one; a cell marked wrong or not found never enters, and where the
    reader marked wrong the very value the list held second-hand, the held cell goes too."""
    today = today or rp.today()
    said_of = marks.get("marks") or {}
    kept, dropped = 0, []
    day = fill["day"]

    def right(cid, claim):
        nonlocal kept
        m = said_of.get(cid) or {}
        if m.get("mark") == "right":
            kept += 1
            return {"by": marks.get("by", "a second reader"), "day": marks.get("day", today)}
        dropped.append({"id": cid, "claim": claim, "mark": m.get("mark") or "not marked", "why": m.get("why") or ""})
        return None

    claims = {cid: claim for cid, claim, _ in cells(fill)}
    comp = comp or {"version": cl.VERSION, "key": fill["key"], "niche": fill["niche"], "geography": fill["geography"], "built": today,
                    "built_from": ["primary pages, each named in its cell"], "companies": [], "plants": [], "gaps": []}
    comp["built"] = today
    rows = {cl.norm(c["name"]): c for c in comp["companies"]}
    for i, c in enumerate(fill.get("companies") or [], 1):
        row = rows.get(cl.norm(c["name"]))
        if row is None and c.get("was") and cl.norm(c["was"]) in rows:
            row = rows[cl.norm(c["was"])]
            row["name"] = c["name"]
        new = {}
        for k in ("role", "status", "owner", "round"):
            x, cid = c.get(k), f"c{i}.{k}"
            if not isinstance(x, dict):
                continue
            if x.get("applies") is False:
                new[k] = {"applies": False, "why": x.get("why")}
                continue
            ok = right(cid, claims.get(cid, cid))
            if not ok:
                continue
            if k == "role":
                new[k] = _first_hand(x, day, ok, as_of=x.get("as_of") or "")
            elif k == "status":
                new[k] = _first_hand(x, day, ok, **({"ticker": x["ticker"]} if x.get("ticker") else {}))
            elif k == "owner":
                new[k] = _first_hand(x, day, ok, **{"as": x.get("as", "owner")})
            else:
                new[k] = dict(_first_hand(x, day, ok), value=f"{x['kind']}, {x['amount']}", date=str(x["date"]), kind=x["kind"], amount=x["amount"],
                              investors=x.get("investors", ""), **{"class": mn.class_of(x, [x["said"]])})
        if row is None:
            if "status" not in new and "role" not in new:
                continue
            row = {"name": norm_name(c["name"]), "status": None, "owner": None, "round": None, "gaps": [], "leads": []}
            comp["companies"].append(row)
            rows[cl.norm(row["name"])] = row
        for k, v in new.items():
            row[k] = v
        for k in ("status", "owner", "round"):      # a held value the reader found wrong does not stand
            m = said_of.get(f"c{i}.{k}") or {}
            if m.get("mark") == "wrong" and k not in new and cl.filled(row.get(k)) and not row[k].get("checked"):
                row[k] = None
        if (said_of.get(f"c{i}.status") or {}).get("mark") != "right" and not cl.filled(row.get("status")):
            for k in ("owner", "round"):      # chain 975 (session 31027, rng): "no round applies" rests on the status, and goes with one that was refused
                if cl.not_applying(row.get(k)):
                    row[k] = None
        settle(row, c.get("not_found") or {}, said_of, i)
    plants = {p["plant"]: p for p in comp.get("plants") or []}
    for i, p in enumerate(fill.get("plants") or [], 1):
        ok = right(f"p{i}", claims.get(f"p{i}", "")) if p.get("owner") else None
        row = plants.get(p["plant"])
        if row is None:
            row = {"plant": p["plant"], "counted": p.get("counted") or "chain 975", "owner": None}
            comp.setdefault("plants", []).append(row)
            plants[p["plant"]] = row
        if ok:
            row["owner"] = _first_hand(dict(p, value=p["owner"]), day, ok, role="owner")
            row.pop("not_found", None)
        elif p.get("not_found"):
            row["not_found"] = p["not_found"]
    comp["gaps"] = comp_gaps(comp)
    year = year or {"version": yl.VERSION, "key": fill["key"], "niche": fill["niche"], "geography": fill["geography"], "built": today,
                    "built_from": ["primary pages, each named in its line"], "events": [], "leads": [], "left_out": [], "passes": [], "gaps": []}
    year["built"] = today
    for i, e in enumerate(fill.get("events") or [], 1):
        old = pointed_at(e, year)
        ok = right(f"e{i}", claims.get(f"e{i}", "")) if e.get("url") else None
        if ok is None and old is None:
            continue
        if ok:
            src = {"url": e["url"], "title": e.get("title") or e.get("publisher", ""), "page_age": "", "passages": [hyphens(e["said"])], "read": "read_page.py",
                   "retrieved": day, "primary": e.get("primary") or "primary page", "checked": ok}
            new = {"date": e["date"], "what": e["what"], "kind": e["kind"], "rank": e.get("rank") or 2, "parties": e.get("parties") or "",
                   "sources": [src], "found_by": "chain 975", "lead": "", "day": day, "law": bool(e.get("law")), "read": day, "said": hyphens(e["said"]), "checked": ok}
            if old is not None:
                new["sources"] += older_sources(old, e["url"])
                year["events"][year["events"].index(old)] = new
            else:
                year["events"].append(new)
            old = new
        st = e.get("state") or {}
        if st.get("url"):
            ok2 = right(f"e{i}.state", claims.get(f"e{i}.state", ""))
            if ok2:
                old["state"] = {"is": st["is"], "date": str(st.get("date") or ""), "what": st["what"], "pages": [st["url"]], "said": hyphens(st["said"]),
                                "publisher": st.get("publisher", ""), "read": day, "checked": ok2}
        if not isinstance(old.get("state"), dict):
            old["state"] = {"is": "not known"}
    year["events"].sort(key=lambda e: str(e["date"]), reverse=True)
    leads = [g for g in year.get("gaps") or [] if g.startswith(yl.LEAD)]      # a reader's lead stays until a person clears it
    year["gaps"] = [g for g in (yl.gap_of(e) for e in year["events"]) if g] + leads
    return comp, year, kept, dropped


def settle(row, not_found, said_of, i):
    """A row's gaps written again from its cells: what is empty, and why."""
    st = row["status"].get("value") if cl.filled(row.get("status")) else None
    for k in ("owner", "round"):
        x = row.get(k)
        rule = cl.NO_OWNER if k == "owner" else cl.NO_ROUND
        if st in rule and not cl.filled(x):
            row[k] = {"applies": False, "why": rule[st]}
        elif st in rule and k == "round" and not (st == "Subsidiary" and cl.filled(x)):
            # a subsidiary that did take money from outside keeps it (chain 975, both LNG readers: Texas LNG, "no round
            # applies", beside USD 500 million led by HPS on the page the row cites)
            row[k] = {"applies": False, "why": rule[st]}
        elif cl.not_applying(x) and st not in rule and not (k == "round" and x.get("why") in PRIVATE_NO_ROUND and cl.filled(row.get("owner"))):
            row[k] = None
    gaps = []
    for k in ("status", "owner", "round"):
        if row.get(k) is None:
            m = said_of.get(f"c{i}.{k}") or {}
            gaps.append(f"{k}: " + (f"the second reader marked what was found {m['mark']}: {m.get('why') or 'no reason given'}" if m.get("mark") in ("wrong", "not found")
                                    else not_found.get(k) or "not found on a primary page"))
    row["gaps"] = gaps


def comp_gaps(comp):
    out = []
    for c in comp["companies"]:
        out += [f"{c['name']}: {g}" for g in c.get("gaps") or []]
    for p in comp.get("plants") or []:
        ow = p.get("owner")
        if not cl.filled(ow) or ow.get("role") != "owner":
            out.append(f"plant {p['plant']}: " + (p.get("not_found") or "who owns it was not found on a primary page"))
    return out


def days_since(when, today):
    """Whole days from a date of the store (a day, a month or a year, taken at its end) to today; None for none."""
    m = re.fullmatch(r"(\d{4})(?:-(\d\d))?(?:-(\d\d))?", str(when or ""))
    if not m:
        return None
    y, mo, d = int(m.group(1)), int(m.group(2) or 12), m.group(3)
    day = dt.date(y, mo, int(d)) if d else dt.date(y + mo // 12, mo % 12 + 1, 1) - dt.timedelta(days=1)
    return (today - day).days


def look_again(comp, year, today, round_days=300, event_days=30):
    """Chain 975 (both readers of geothermal try 5: XGS's round of March 2025 told as its latest, with a Series B of February 2026 on an
    investor's own page; 300 MW of transmission told as it stood on 10 November, overtaken eight days later): the checked cells that time
    may have overtaken, each with where to look. A filled cell is not a current one. The latest word first in rank, then the oldest."""
    out = []
    for c in comp.get("companies") or []:
        x = c.get("round")
        if (c.get("status") or {}).get("value") != "Private":
            continue
        owner = (c.get("owner") or {}).get("value") or ""
        where = "the company's own news page" + (f", and the news page of each investor it names ({owner[:140]})" if (c.get("owner") or {}).get("as") == "investors" else "")
        age = days_since(x.get("date"), today) if cl.filled(x) else None
        if cl.filled(x) and age is not None and age > round_days:
            out.append((2, -age, f"{c['name']}: its latest round is of {x['date']}, {round(age / 30.44)} months ago; look for a later one on {where}"))
        elif not cl.filled(x) and not cl.not_applying(x):
            out.append((3, 0, f"{c['name']}: no round is held; look on {where}"))
    for e in (year or {}).get("events") or []:
        s = e.get("state") or {}
        age = days_since(s.get("date"), today)
        if e.get("rank") == 1 and s.get("is") == "still open" and age is not None and age > event_days:
            out.append((1, -age, f"event {e['date']} {e['what'][:90]!r}: left open on {s['date']}, {age} days ago; look for news of {e.get('parties') or 'its parties'} since that day"))
    return [t for _, _, t in sorted(out)]


def audit():
    """Every list's cells: first-hand and checked, second-hand (from a held report), empty."""
    rows = []
    held = {f[:-5] for d in (cl.LISTS, STORE_C) if os.path.isdir(d) for f in os.listdir(d) if f.endswith(".json") and f != "plants.json"}
    for f in sorted(k + ".json" for k in held):
        c, y = store_companies(f[:-5]), store_events(f[:-5])
        n = {"key": f[:-5], "companies": len(c["companies"])}
        for k in ("role", "status", "owner", "round"):
            xs = [r.get(k) for r in c["companies"]]
            n[k] = (sum(1 for x in xs if cl.filled(x) and x.get("checked")), sum(1 for x in xs if cl.filled(x) and not x.get("checked")),
                    sum(1 for x in xs if cl.not_applying(x)), sum(1 for x in xs if x is None))
        ps = c.get("plants") or []
        n["plants"] = (sum(1 for p in ps if cl.filled(p.get("owner")) and p["owner"].get("role") == "owner"), len(ps))
        ev = (y or {}).get("events") or []
        n["events"] = (sum(1 for e in ev if e.get("checked")), len(ev))
        n["stateless"] = sum(1 for e in ev if (e.get("state") or {}).get("is") in yl.GAP_STATES)
        rows.append(n)
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("check", "sheet", "merge", "audit", "again"), help="again KEY: the checked cells time may have overtaken")
    ap.add_argument("fill", nargs="?")
    ap.add_argument("--marks")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if a.command == "audit":
        print("| Niche | Companies | Role | Status | Owner | Round | Plants owned | Events first-hand | No present state |")
        print("|---|---|---|---|---|---|---|---|---|")
        for n in audit():
            f = lambda t: f"{t[0]} checked, {t[1]} held, {t[2]} none applies, {t[3]} empty"
            print(f"| {n['key']} | {n['companies']} | {f(n['role'])} | {f(n['status'])} | {f(n['owner'])} | {f(n['round'])} | {n['plants'][0]} of {n['plants'][1]} | {n['events'][0]} of {n['events'][1]} | {n['stateless']} |")
        return 0
    if a.command == "again":
        lines = look_again(store_companies(a.fill), store_events(a.fill), dt.date.today()) if a.fill else []
        print("\n".join("- " + x for x in lines) or "nothing to look at again" if a.fill else "a niche's key is needed")
        return 0 if a.fill else 2
    if not a.fill or not os.path.exists(a.fill):
        print("a fill file is needed")
        return 2
    try:
        with open(a.fill, encoding="utf-8") as f:
            fill = json.load(f)
    except ValueError as exc:
        print(f"the fill is not JSON: {exc}")
        return 2
    if a.command == "check":
        held_ = os.path.join(STORE_E, f"{fill.get('key')}.json")
        errors = check(fill) + (told_twice(fill, json.load(open(held_, encoding="utf-8"))) if os.path.exists(held_) else [])
        print("\n".join(errors) or f"clean: {len(cells(fill))} cells, every passage stands in its page")
        return 1 if errors else 0
    if a.command == "sheet":
        out = a.out or a.fill.replace(".json", "_sheet.json")
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(hyphens(json.dumps(sheet(fill), indent=1, ensure_ascii=False)))
            f.write("\n")
        print(f"{len(sheet(fill)['cells'])} cells: {out}")
        return 0
    if not a.marks:
        print("merge needs --marks")
        return 2
    errors = check(fill)
    with open(a.marks, encoding="utf-8") as f:
        marks = json.load(f)
    unmarked = [cid for cid, _, _ in cells(fill) if (marks.get("marks") or {}).get(cid, {}).get("mark") not in MARKS]
    if errors or unmarked:
        print("\n".join(errors + [f"{u}: not marked by the second reader" for u in unmarked]))
        return 1
    comp, year, kept, dropped = merge(fill, marks, store_companies(fill["key"]), store_events(fill["key"]))
    wrong = (cl.validate(comp) if comp["companies"] else []) + yl.validate(year)
    if wrong:
        print("the merged store would not be sound; nothing written:\n" + "\n".join(wrong))
        return 1
    if comp["companies"]:
        cl.save(comp, STORE_C)
    yl.save(year, STORE_E)
    print(f"{fill['key']}: {kept} cells kept, {len(dropped)} not kept")
    for d in dropped:
        print(f"- {d['id']} {d['mark']}: {d['claim'][:140]} | {d['why'][:200]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
