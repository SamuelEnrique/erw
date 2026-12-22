"""Chain 950 (session 28002), mend 1 of docs/reviews/thesis-diagnosis-2026-12-17.md: the company list of a niche, kept in
the store before the writer starts. Its schema, its validator, and what a run or a reader can ask of it.

Energy Research Warehouse (ERW). No model call, no network. In chain 930's 64 verdicts a company was missing in 62 (it
held the score down in 32), an owner or status was blank or wrong in 58 (44), and a latest round was missing or wrong in
54 (33); at least one of the three held the score down in 50. The writer met each company for the first time in its own
search. The list is what the store knows of the niche's companies before that search: one file a niche,
warehouse/thesis/lists/companies/<key>.json, in git so that every machine and the runner reads the same one.

THE SCHEMA (version 1). One JSON object:

  version      1
  key          the niche's short name (lng, queue, ev, rng, geo, tc, curt, pellets, uranium)
  niche        the niche's name as the reports carry it
  geography    "United States"
  built        the day the list was built (YYYY-MM-DD)
  built_from   the held documents it was filled from, as paths in the repository
  companies    a list, one object a company:
      name     the company's name as its row gave it
      status   a CELL whose value is one of STATUSES; a Public company's cell has a "ticker"
      owner    a CELL whose value is the owner or owners in the held document's own words, or
               {"applies": false, "why": ...} for a listed company, a nonprofit or a government body
      round    the latest round: a CELL with "date" (YYYY, YYYY-MM or YYYY-MM-DD), "kind", "amount" (the document's words,
               or "not disclosed"), "class" (money.class_of's word for the kind), or
               {"applies": false, "why": ...}: "no round applies" for a subsidiary, a listed company, a nonprofit, a
               state-owned company or a government body
      gaps     the cells no held document fills, each a line "<cell>: <why>"
      leads    what a reader of chain 930 wrote of the company's cells: {"cell", "reader", "says"}. A lead is a thing to
               look for, never a fact: nothing in a cell comes from one
  plants       the plants the niche's reports count, one object a plant:
      plant    the plant's name as the report gave it
      counted  where a report counts it (a trend, a chart, the list of the twelve months)
      owner    a CELL whose value is the name of a company of this list and whose "role" says what the document's
               words make that company: "owner" (owns, holds, its), "developer" (develops, plans, is building) or
               "operator" (runs, operates). With a role other than owner the plant's owner is still a gap, and is listed.
               null, with the plant in "gaps", when no held words say whose the plant is
  gaps         every gap of the list, one line each: the companies' and the plants', and the companies a reader named as
               missing (a lead)

  A CELL that is filled: {"value", "pages", "from", "said"}. "pages" are the addresses the held document cites for it;
  "from" is the held document (a path in the repository); "said" is the document's own words, which hold the value. A
  cell no held document fills is null and is listed in "gaps": it is never guessed.

  A FIRST-HAND cell (chain 975, warehouse/thesis/fill.py): read on a primary page and not in a held report. It has no
  "from"; it carries "read" (the day the page was read), "publisher" (whose page it is), "said" (the page's own words)
  and "checked" {"by", "day"}: a second reader opened the page and marked the cell right. No other first-hand cell is
  sound. A company may also carry a "role" cell (one line on what it does in the niche, with "as_of"), an owner cell
  "as": "investors" (a private company with no single owner: its named backers), and "no round applies" for a private
  company that is a joint venture, is owned by funds or is closely held, when its owner cell is filled.

validate(list) returns the list of what is wrong, empty when the list is sound. validate(list, held=read) also opens
each cell's document and checks that its words stand there and that each page is one the document cites.
"""

import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
LISTS = os.path.join(HERE, "lists", "companies")
VERSION = 1
STATUSES = ("Public", "Private", "Subsidiary", "Nonprofit", "State-owned", "Government")
ROLES = ("owner", "developer", "operator")
NO_ROUND = {"Public": "listed", "Subsidiary": "subsidiary", "Nonprofit": "nonprofit", "State-owned": "state-owned", "Government": "government"}
PRIVATE_NO_ROUND = ("joint venture", "owned by funds", "closely held")      # chain 975: said by the owner's own cell
NO_OWNER = {"Public": "listed", "Nonprofit": "nonprofit", "Government": "government"}
BLOCKED = ("pitchbook.com",)      # no PitchBook figure is asked for, read or stored (build.SEARCH_BLOCKED)
_DATE = re.compile(r"\d{4}(?:-(?:0[1-9]|1[0-2])(?:-(?:0[1-9]|[12]\d|3[01]))?)?")
_URL = re.compile(r"https?://[^\s/]+\.[^\s/]+(?:/\S*)?")


def path_of(key, folder=LISTS):
    return os.path.join(folder, f"{key}.json")


def load(key_or_path, folder=LISTS):
    """A niche's list by its key or its file's path, or None when the store holds none."""
    path = key_or_path if os.path.isabs(key_or_path) or key_or_path.endswith(".json") else path_of(key_or_path, folder)
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(lst, folder=LISTS):
    os.makedirs(folder, exist_ok=True)
    path = path_of(lst["key"], folder)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(lst, f, indent=1, ensure_ascii=False)
        f.write("\n")
    return path


def filled(cell):
    return isinstance(cell, dict) and "value" in cell


def not_applying(cell):
    return isinstance(cell, dict) and cell.get("applies") is False


def first_hand(cell):
    """A cell read on a primary page and marked right by a second reader (chain 975)."""
    return filled(cell) and bool(cell.get("checked"))


def norm(name):
    """A company's name as a key: lower case, its brackets and its form of company (Inc., LLC, L.P., Corp.) left out."""
    n = re.sub(r"\s*\([^)]*\)", "", name or "").lower()
    n = re.sub(r"[,.]", " ", n)
    n = re.sub(r"\b(?:inc|llc|l l c|lp|l p|ltd|plc|corp|corporation|company|co|incorporated|limited|the|se|ag)\b", " ", n)
    return re.sub(r"\s+", " ", n).strip()


def _cell(c, where, errors, need_value_in_said=True):
    """The checks every filled cell passes: a value, its pages, its document, the document's words holding the value."""
    own = "checked" in c or "read" in c      # chain 975: a first-hand cell
    for k in ("value", "pages", "read", "publisher", "said") if own else ("value", "pages", "from", "said"):
        if not c.get(k):
            errors.append(f"{where}: a filled cell has no {k}")
    if own:
        ck = c.get("checked")
        if not isinstance(ck, dict) or not ck.get("by") or not re.fullmatch(r"\d{4}-\d\d-\d\d", str(ck.get("day") or "")):
            errors.append(f"{where}: a first-hand cell names the second reader who marked it right, and the day")
        need_value_in_said = False      # the second reader judged it, on the page
    for u in c.get("pages") or []:
        if not isinstance(u, str) or not _URL.fullmatch(u):
            errors.append(f"{where}: {u!r} is not a page's address")
        elif any(re.search(rf"(?:^|[./]){re.escape(b)}(?:/|$)", re.sub(r"^https?://", "", u)) for b in BLOCKED):
            errors.append(f"{where}: {u} is a source the tool does not read")
    if need_value_in_said and c.get("value") and c.get("said") and str(c["value"]).lower() not in str(c["said"]).lower():
        errors.append(f"{where}: the value {c['value']!r} is not in the document's words")


def validate(lst, held=None):
    """What is wrong with a company list, as a list of lines; empty when it is sound. `held(path)` gives a held
    document's text and the addresses it cites, (text, urls): with it every cell's words and pages are checked against
    the document itself."""
    errors = []
    if not isinstance(lst, dict):
        return ["the list is not an object"]
    if lst.get("version") != VERSION:
        errors.append(f"version is {lst.get('version')!r}, not {VERSION}")
    for k in ("key", "niche", "geography", "built", "built_from"):
        if not lst.get(k):
            errors.append(f"the list has no {k}")
    if lst.get("built") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(lst["built"])):
        errors.append(f"built is {lst['built']!r}, not a day")
    companies = lst.get("companies")
    if not isinstance(companies, list) or not companies:
        return errors + ["the list has no companies"]
    seen, names, all_gaps = {}, set(), []
    for i, c in enumerate(companies):
        name = c.get("name") if isinstance(c, dict) else None
        w = name or f"company {i + 1}"
        if not name:
            errors.append(f"{w}: no name")
            continue
        k = norm(name)
        if k in seen:
            errors.append(f"{w}: listed twice (also as {seen[k]!r})")
        seen[k] = name
        names.add(name)
        gaps = c.get("gaps")
        if not isinstance(gaps, list) or not isinstance(c.get("leads"), list):
            errors.append(f"{w}: gaps and leads must be lists")
            gaps = gaps if isinstance(gaps, list) else []
        gap_cells = {str(g).split(":")[0].strip() for g in gaps}
        for g in gaps:
            if str(g).split(":")[0].strip() not in ("status", "owner", "round") or ":" not in str(g) or not str(g).split(":", 1)[1].strip():
                errors.append(f"{w}: the gap {g!r} names no cell and its reason")
        all_gaps += [f"{name}: {g}" for g in gaps]
        for cell in ("status", "owner", "round"):
            if cell not in c:
                errors.append(f"{w}: no {cell} cell (an empty one is null)")
        st, ow, rd = c.get("status"), c.get("owner"), c.get("round")
        status = st.get("value") if filled(st) else None
        # status
        if st is None:
            if "status" not in gap_cells:
                errors.append(f"{w}: the status is empty and not listed as a gap")
        elif not filled(st):
            errors.append(f"{w}: the status is neither a filled cell nor null")
        else:
            _cell(st, f"{w}, status", errors)
            if status not in STATUSES:
                errors.append(f"{w}: status {status!r} is not one of {', '.join(STATUSES)}")
            if status == "Public" and not st.get("ticker"):
                errors.append(f"{w}: a Public company has no ticker")
            if "status" in gap_cells:
                errors.append(f"{w}: the status is filled and listed as a gap")
        # owner
        if ow is None:
            if "owner" not in gap_cells and (status in ("Subsidiary", "State-owned") or (status in ("Private", None) and not filled(rd))):
                errors.append(f"{w}: the owner is empty and not listed as a gap")
        elif not_applying(ow):
            if ow.get("why") not in NO_OWNER.values() or NO_OWNER.get(status) != ow.get("why"):
                errors.append(f"{w}: 'no owner applies' ({ow.get('why')!r}) does not fit the status {status!r}")
        elif filled(ow):
            _cell(ow, f"{w}, owner", errors)
            if "owner" in gap_cells:
                errors.append(f"{w}: the owner is filled and listed as a gap")
        else:
            errors.append(f"{w}: the owner is neither a filled cell, 'does not apply' nor null")
        # round
        if rd is None:
            if "round" not in gap_cells:
                errors.append(f"{w}: the round is empty and not listed as a gap")
        elif not_applying(rd):
            private = rd.get("why") in PRIVATE_NO_ROUND and status == "Private" and filled(ow)
            if not private and (rd.get("why") not in NO_ROUND.values() or NO_ROUND.get(status) != rd.get("why")):
                errors.append(f"{w}: 'no round applies' ({rd.get('why')!r}) does not fit the status {status!r}")
        elif filled(rd):
            _cell(rd, f"{w}, round", errors, need_value_in_said=False)
            if status in NO_ROUND and status != "Subsidiary":      # chain 975: a project company that took money from outside keeps it (Texas LNG)
                errors.append(f"{w}: a {status} company carries a round; no round applies")
            if not rd.get("date") or not _DATE.fullmatch(str(rd.get("date"))):
                errors.append(f"{w}: the round has no date (YYYY, YYYY-MM or YYYY-MM-DD)")
            for k in ("kind", "amount", "class"):
                if not rd.get(k):
                    errors.append(f"{w}: the round has no {k}")
            if "round" in gap_cells:
                errors.append(f"{w}: the round is filled and listed as a gap")
        else:
            errors.append(f"{w}: the round is neither a filled cell, 'does not apply' nor null")
        if c.get("role") is not None:
            if not filled(c["role"]):
                errors.append(f"{w}: the role is neither a filled cell nor left out")
            else:
                _cell(c["role"], f"{w}, role", errors, need_value_in_said=False)
        for lead in c.get("leads") or []:
            if not isinstance(lead, dict) or not all(lead.get(k) for k in ("cell", "reader", "says")):
                errors.append(f"{w}: a lead needs its cell, its reader and what the reader says")
        if held:
            for cell in ("status", "owner", "round"):
                if filled(c.get(cell)) and not first_hand(c[cell]):
                    errors += _held(c[cell], f"{w}, {cell}", held)
    # plants
    for p in lst.get("plants") or []:
        w = f"plant {p.get('plant')!r}"
        if not p.get("plant") or not p.get("counted"):
            errors.append(f"{w}: a plant needs its name and where a report counts it")
        ow = p.get("owner")
        if ow is None:
            if not any(str(g).startswith(f"plant {p.get('plant')}: ") for g in lst.get("gaps") or []):
                errors.append(f"{w}: its owner is empty and not listed as a gap")
        elif filled(ow):
            _cell(ow, f"{w}, owner", errors, need_value_in_said=False)
            if ow.get("role") not in ROLES:
                errors.append(f"{w}: its owner cell's role is {ow.get('role')!r}, not one of {', '.join(ROLES)}")
            elif ow["role"] != "owner" and not any(str(g).startswith(f"plant {p.get('plant')}: ") for g in lst.get("gaps") or []):
                errors.append(f"{w}: the held words name its {ow['role']}, and the plant's owner is not listed as a gap")
            if ow.get("value") not in names and not first_hand(ow):
                errors.append(f"{w}: its owner {ow.get('value')!r} is not a company of the list")
            if p.get("plant") and ow.get("said") and not first_hand(ow) and not _names(p["plant"], ow["said"]):
                errors.append(f"{w}: the document's words do not name the plant")
            if held and not first_hand(ow):
                errors += _held(ow, f"{w}, owner", held)
        else:
            errors.append(f"{w}: its owner is neither a filled cell nor null")
    # the list's gaps are the companies' gaps, the plants' and the readers' missing companies, no more and no fewer
    top = [str(g) for g in lst.get("gaps") or []]
    for g in all_gaps:
        if g not in top:
            errors.append(f"the gap {g!r} is not in the list's gaps")
    for g in top:
        if g not in all_gaps and not g.startswith(("plant ", "missing company (a reader's lead): ")):
            errors.append(f"the list's gap {g!r} belongs to no company and no plant")
    return errors


def _names(plant, said):
    """Whether a document's words name a plant: every word of the plant's name that is a name stands in them."""
    words = [w for w in re.findall(r"[A-Za-z0-9]+", plant) if w[:1].isupper() or w.isdigit()]
    return bool(words) and all(re.search(rf"\b{re.escape(w)}\b", said) for w in words)


def _held(cell, where, held):
    try:
        text, urls = held(cell.get("from") or "")
    except (OSError, ValueError) as exc:
        return [f"{where}: its document {cell.get('from')!r} is not held ({type(exc).__name__})"]
    out = []
    if cell.get("said") and _flat(cell["said"]) not in _flat(text):
        out.append(f"{where}: its words do not stand in {cell.get('from')}")
    out += [f"{where}: {u} is not a page {cell.get('from')} cites" for u in cell.get("pages") or [] if u not in urls]
    return out


def _flat(t):
    return re.sub(r"\s+", " ", t or "").strip()


def held_in_repo(path, root=ROOT):
    """A held document of the repository: its text and every address in it."""
    if os.path.isabs(path) or ".." in path.replace("\\", "/").split("/"):
        raise ValueError("a held document is a path inside the repository")
    with open(os.path.join(root, path), encoding="utf-8") as f:
        text = f.read()
    return text, set(re.findall(r"https?://[^\s)>\]|]+", text))


def gaps(lst):
    """The list's gaps as (kind, line): kind is "status", "owner", "round", "plant" or "missing"."""
    out = []
    for g in lst.get("gaps") or []:
        if g.startswith("plant "):
            out.append(("plant", g))
        elif g.startswith("missing company"):
            out.append(("missing", g))
        else:
            out.append((g.split(": ", 1)[1].split(":")[0].strip() if ": " in g else "", g))
    return out


def counts(lst):
    """What the list holds and what it lacks, as numbers for a table."""
    cs = lst.get("companies") or []
    gs = gaps(lst)
    return {"companies": len(cs), "status": sum(1 for c in cs if filled(c.get("status"))),
            "owner": sum(1 for c in cs if filled(c.get("owner"))), "owner_na": sum(1 for c in cs if not_applying(c.get("owner"))),
            "round": sum(1 for c in cs if filled(c.get("round"))), "round_na": sum(1 for c in cs if not_applying(c.get("round"))),
            "plants": len(lst.get("plants") or []), "plants_owned": sum(1 for p in lst.get("plants") or [] if filled(p.get("owner")) and p["owner"].get("role") == "owner"),
            "plants_named": sum(1 for p in lst.get("plants") or [] if filled(p.get("owner")) and p["owner"].get("role") != "owner"),
            "gap_status": sum(1 for k, _ in gs if k == "status"), "gap_owner": sum(1 for k, _ in gs if k == "owner"),
            "gap_round": sum(1 for k, _ in gs if k == "round"), "gap_plant": sum(1 for k, _ in gs if k == "plant"),
            "missing": sum(1 for k, _ in gs if k == "missing"), "leads": sum(len(c.get("leads") or []) for c in cs)}


def lines_for_writer(lst):
    """The list as the block of notes a writer's call would read before its own search: one line a company, with what
    the store holds and, in words, what it does not. Pages are given by address; a run gives each its own source id."""
    out = [f"The niche's companies ({len(lst['companies'])}, from the store's list of {lst['built']}). Each cell was read in a document the store holds and cites the page "
           "that document cites. Where a line and a later passage differ on an owner, a status or a round, the line stands; a cell marked not held is to be found, not assumed:"]
    for c in lst["companies"]:
        st, ow, rd = c.get("status"), c.get("owner"), c.get("round")
        parts = [c["name"], (f"{st['value']}" + (f" ({st['ticker']})" if st.get("ticker") else "")) if filled(st) else "status not held"]
        if filled(c.get("role")):
            parts.append(f"in the niche: {c['role']['value']}" + (f" (as of {c['role']['as_of']})" if c["role"].get("as_of") else ""))
        parts.append((f"no single owner; named investors: {ow['value']}" if ow.get("as") == "investors" else f"owner: {ow['value']}") if filled(ow) else "no owner applies" if not_applying(ow) else "owner not held")
        parts.append(f"latest round: {rd['kind']}, {rd['amount']}, {rd['date']}" if filled(rd) else f"no round applies ({rd['why']})" if not_applying(rd) else "latest round not held")
        pages = list(dict.fromkeys(u for cell in (st, ow, rd, c.get("role")) if filled(cell) for u in cell["pages"]))
        out.append("- " + " | ".join(parts) + (" | " + " ".join(pages) if pages else ""))
    for p in lst.get("plants") or []:
        ow = p.get("owner")
        out.append(f"- plant {p['plant']} | " + (f"{ow['role']}: {ow['value']}" + ("" if ow["role"] == "owner" else ", owner not held") + f" | {' '.join(ow['pages'])}" if filled(ow) else "owner not held"))
    return "\n".join(out)


def check_report(report, lst):
    """A finished report against the list: the companies of the list its table lacks, the cells its table leaves blank
    that the list fills, and the plants whose owner its table lacks. Nothing is changed; the lines are for a run's log."""
    rows = {norm(p.get("name", "")): p for p in (report.get("incumbents") or {}).get("players") or []}
    out = {"absent": [], "blank": [], "plants": []}
    for c in lst.get("companies") or []:
        row = rows.get(norm(c["name"]))
        if row is None:
            out["absent"].append(c["name"])
            continue
        if filled(c.get("status")) and str(row.get("status") or "").strip().lower() in ("", "not stated"):
            out["blank"].append((c["name"], "status", c["status"]["value"]))
        if filled(c.get("round")) and (not isinstance(row.get("round"), str) or not row.get("round").strip()):
            out["blank"].append((c["name"], "round", f"{c['round']['kind']}, {c['round']['amount']}, {c['round']['date']}"))
    for p in lst.get("plants") or []:
        if filled(p.get("owner")) and norm(p["owner"]["value"]) not in rows:
            out["plants"].append((p["plant"], p["owner"]["value"]))
    return out
