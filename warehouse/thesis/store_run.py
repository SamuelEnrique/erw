#!/usr/bin/env python3
"""Thesis Builder: a niche's checked store in a run (chain 975, session 31001, 21 December 2026). INTERNAL.

Energy Research Warehouse (ERW). No model call, no network. The store (lists/store/, filled by fill.py) holds cells a
second reader marked right on a primary page. A run takes them three times:

  notes()   before the writer: every cell's page is a source of the run with its own words as the cited passage, and the
            companies head the notes, so the writer writes from them
  join()    after the writer's companies: a store company the writer left out gets its row, and the store's cells take the
            place of the writer's on status, ticker, owner, latest round and (where the store has one) role
  stand()   at the end of the assembly: the assembly's own rules (the SEC's list of tickers, the number check, the rows
            left out for a blank cell) are for cells nobody has checked; what they did to a store cell is put back

A niche with no filled store runs as before. THESIS_STORE=off leaves the store out.
"""

import json
import os
import re

import events as ev
import store_year as sy

HERE = os.path.dirname(os.path.abspath(__file__))
STORE = os.environ.get("THESIS_STORE") or os.path.join(HERE, "lists", "store")      # another folder: a replay of saved answers, which number the pages of the store they were given
_PLACE = re.compile(r"\b(?:in|of|the|for|to|and|on|a|an|us|u\.s|united|states|american?)\b")
MONTHS = ("", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
WHY_WORDS = {"subsidiary": "a subsidiary", "nonprofit": "a nonprofit", "state-owned": "state-owned", "government": "a government body",
             "joint venture": "a joint venture", "owned by funds": "owned by funds", "closely held": "closely held", "listed": "listed"}


def _words(t):
    return frozenset(w for w in re.sub(r"[^a-z0-9]+", " ", _PLACE.sub(" ", (t or "").lower())).split() if w)


def find(niche, folder=None):
    """(companies list, path of the events list) of the filled store whose niche is this one, or (None, None)."""
    folder = folder or STORE
    if os.environ.get("THESIS_STORE", "on") == "off":
        return None, None
    base, want = os.path.join(folder, "companies"), _words(niche)
    for name in sorted(os.listdir(base)) if os.path.isdir(base) else ():
        if not name.endswith(".json"):
            continue
        with open(os.path.join(base, name), encoding="utf-8") as f:
            lst = json.load(f)
        if want and (_words(lst.get("niche")) == want or niche.strip().lower() == lst.get("key")):
            events = os.path.join(folder, "events", name)
            return lst, events if os.path.exists(events) else None
    return None, None


def aside(key, folder=None):
    """What a niche's report leaves aside of its own store, with the reason (lists/store/aside.json): {"companies": [...],
    "ranks": [...]}. Chain 975 (both curtailment readers: PG&E Corporation, Vistra, relief at the evening peak; both readers
    of time to connect: Emerald AI's round led a report whose scope leaves datacenters out)."""
    path = os.path.join(folder or STORE, "aside.json")
    if not key or not os.path.exists(path):
        return {"companies": [], "ranks": [], "neighbors": {}}
    with open(path, encoding="utf-8") as f:
        got = json.load(f).get(key) or {}
    return {"companies": got.get("companies") or [], "ranks": got.get("ranks") or [], "neighbors": dict(got.get("neighbors") or {}, **({"offers": got["offers"]} if got.get("offers") else {}))}


def set_aside(lst, ev_store, log, folder=None):
    """The niche's lists of one run without what is left aside: the companies out, an event's rank as aside.json gives it.
    In this run's copies only; the store's files are not written."""
    a = aside(str((lst or {}).get("key") or ""), folder)
    out = {x["name"] for x in a["companies"]}
    if lst and out:
        lst["companies"] = [c for c in lst["companies"] if c["name"] not in out]
        log(f"  the niche's store: {len(out)} companies left aside, each with its reason in aside.json: {', '.join(sorted(out))}")
    for x in a["ranks"]:
        for e in (ev_store or {}).get("events") or []:
            if e["date"] == x["date"] and e["what"].startswith(x["event"]) and e.get("rank") != x["rank"]:
                log(f"  the year's events: rank {e.get('rank')} -> {x['rank']}: {e['what'][:70]!r}: {x['why']}")
                e["rank"] = x["rank"]
    return lst


def checked(cell):
    """A cell of the store with a value read on its page and marked right."""
    return isinstance(cell, dict) and cell.get("applies", True) is not False and bool(cell.get("value") or cell.get("kind")) \
        and bool(cell.get("pages")) and bool(cell.get("checked"))


def in_words(day):
    m = re.fullmatch(r"(\d{4})(?:-(\d\d))?(?:-(\d\d))?", day or "")
    if not m:
        return day or ""
    return " ".join(x for x in (MONTHS[int(m.group(2))] if m.group(2) else "", m.group(1)) if x)


def round_words(cell):
    """The latest round in the report's own form: "Series B, USD 60 million, March 2026, led by X"."""
    amount = str(cell.get("amount") or "").strip()
    who = sy.plain(cell.get("investors")).rstrip(".")
    if re.search(r"^not (?:named|disclosed|given|stated)|^none named", who, re.I):      # chain 975: "from not named on the form"
        who = ""
    if who and not re.match(r"(?:led|co-led|from|with|arranged by)\b", who, re.I):      # (EV: "from arranged by Founders First Advisory")
        who = "from " + who
    kind, amount, when = sy.plain(cell.get("kind")), "amount not disclosed" if amount.lower() in ("", "not disclosed") else sy.plain(amount), in_words(cell.get("date"))
    # chain 975 (uranium try 5: "as announced on 17 December 2025, December 2025", "was added in December, December 2026"): a
    # date is said once
    month = when.split(" ")[-2:] if when else []
    if len(month) == 2 and re.search(rf"\b{month[0]}$", amount):
        amount, when = f"{amount} {month[1]}", ""
    elif month and " ".join(month) in f"{kind} {amount}":
        when = ""
    # (renewable gas try 6: BerQ's round, "... which it announced as sold on 5 September 2025. The round before it was USD 110 million of
    # ..., for four dairy manure projects, USD 36 million, July 2025, from Comerica Bank"; Neogenyx's sum with its parts before its month):
    # the round in its short form first, what more the cell says of it after
    first = sentences_of(kind)
    head, more = (first[0].rstrip("."), first[1:]) if len(first) > 1 else (kind, [])
    if len(amount.split()) > 12 and re.search(r"[:;]", amount):
        amount, tail = re.split(r"[:;]\s*", amount, maxsplit=1)
        more = [tail[:1].upper() + tail[1:].rstrip(".") + "."] + more
    line = ", ".join(x for x in (head, amount, when, who) if x)
    return line + (". " + " ".join(x.rstrip(".") + "." for x in more) if more else "")


def sentences_of(text):
    return [x for x in re.split(r"(?<=[a-z0-9)]\.) (?=[A-Z])", text or "") if x]


def rounds_of_table(players, rounds, corp_keys, log, texts_of=None):
    """Chain 975 (uranium try 5: Uranium Digital with "no round found on its own pages" under a Capital row of its venture round,
    which its investor's page tells): a private company with a checked row of equity in the report's own Capital table has that
    row as its latest round."""
    equity = re.compile(r"\bseries [a-h]\b|\bseed\b|\bventure\b|\bequity (?:round|investment|financing)\b|\bgrowth (?:round|investment)\b", re.I)
    for p in players:
        # queue and time to connect try 5: "Series A, USD 28 million, 2026" beside a Capital row of March 2026 with its lead
        name_ = re.match(r"(Series [A-H]|[Ss]eed)\b", str(p.get("round") or ""))
        same = [x for x in rounds if name_ and isinstance(x.get("date"), str) and re.match(name_.group(1) + r"\b", str(x.get("kind")), re.I) and corp_keys(str(x.get("company"))) & corp_keys(p["name"])
                and isinstance(x.get("investors"), str) and re.search(r"\(leads?\b", x["investors"]) and not re.search(r"\b(?:co-)?led by\b|\(leads?\b", p["round"])]
        if len(same) == 1 and isinstance(same[0].get("amount"), str):
            x = same[0]
            amount = re.sub(r"^((?:up to|more than|over|about|nearly|almost|at least|approximately) )?([\d.,]+(?: [mb]illion)?) USD$", r"\1USD \2", x["amount"])
            if re.sub(r"[^\d.]", "", amount) and re.sub(r"[^\d.]", "", amount) in p["round"]:
                p["round"] = round_words({"kind": x["kind"], "amount": amount, "date": x["date"], "investors": x["investors"]})
                p["sources"] = list(dict.fromkeys([*(p.get("sources") or []), *(x.get("sources") or [])]))
                log(f"    store: {p['name']}: its latest round takes the day and the lead of its Capital row: {p['round'][:100]!r}")
        if p.get("round") != NO_ROUND_FOUND:
            continue
        mine = [x for x in rounds if isinstance(x.get("date"), str) and equity.search(str(x.get("kind"))) and corp_keys(str(x.get("company"))) & corp_keys(p["name"])]
        if mine:
            x = max(mine, key=lambda y: y["date"])
            amount = re.sub(r"^((?:up to|more than|over|about|nearly|almost|at least|approximately) )?([\d.,]+(?: [mb]illion)?) USD$", r"\1USD \2", x["amount"]) if isinstance(x.get("amount"), str) else ""
            p["round"] = round_words({"kind": x["kind"], "amount": amount, "date": x["date"], "investors": x["investors"] if isinstance(x.get("investors"), str) else ""})
            p["sources"] = list(dict.fromkeys([*(p.get("sources") or []), *(x.get("sources") or [])]))
            log(f"    store: {p['name']}: its latest round is its own Capital row: {p['round'][:100]!r}")
            continue
        # reader b of home solar try 3: Base Power "no round found on its own pages", beside its investor's page on the Series C
        named = re.findall(r"\bSeries ([A-H])\b", " ".join(texts_of(p.get("sources") or [])) if texts_of else "")
        if named:
            p["round"] = f"Series {max(named)}, named on a page cited here that gives no date"
            log(f"    store: {p['name']}: a page its row cites names its Series {max(named)}; not 'no round found'")


def everywhere(name, corp_keys, but="", folder=None):
    """The company of this name in another niche's list, as that list holds it, or None. Chain 975 (queue: PJM and GridUnity
    without a status in one list, checked in the next): a status, an owner and a latest round are the company's, not the
    niche's. The same name only, without its suffixes; two that could be it decide nothing."""
    base, hit = os.path.join(folder or STORE, "companies"), {}
    if os.environ.get("THESIS_STORE", "on") == "off" or not os.path.isdir(base):
        return None
    keys = _keys(name, corp_keys)
    for f_ in sorted(os.listdir(base)):
        if not f_.endswith(".json") or f_ == f"{but}.json":
            continue
        with open(os.path.join(base, f_), encoding="utf-8") as f:
            for c in json.load(f).get("companies") or []:
                if keys & _keys(c["name"], corp_keys) and checked(c.get("status")):
                    hit.setdefault(c["status"]["value"], []).append(c)
    return max(next(iter(hit.values())), key=lambda c: sum(checked(c.get(k)) for k in ("owner", "round"))) if len(hit) == 1 else None


def newest(got, events, corp_keys):
    """On each row, the day of the newest checked event that opens with the company and is later than the store's role
    (LNG: "before a final investment decision" in the role, the decision of November among the events)."""
    for x in got:
        heads = [k for k in _keys(x["name"], corp_keys) if len(k) >= 4]
        days = [max(y["date"], str((y.get("state") or {}).get("date") or "")) for y in events or []
                if any(re.search(rf"\b{re.escape(k)}\b", y["what"][:90].lower()) for k in heads)]
        last = max(days, default="")
        x["newer"] = last if x["as_of"] and last[:7] > x["as_of"][:7] else ""


def _register(r, cell, title, said=""):
    ids = []
    for u in cell.get("pages") or []:
        i = r.source(u, title, "", cell.get("said") or None)
        if i:
            r.sources[u]["retrieved"] = cell.get("read") or r.sources[u]["retrieved"]
            ids.append(i)
            if said:      # the claim as the second reader checked it (events.claim)
                ev.claim(r, u, cell.get("date"), said)
    return ids


def rows(r, lst):
    """The store's companies for this run: each cell's words with the source ids of its pages."""
    out = []
    for c in lst.get("companies") or []:
        row = {"name": c["name"], "status": "", "ticker": "", "owner": "", "owner_as": "", "round": None, "role": "", "as_of": "", "kind": "", "ids": {}}
        for k in ("role", "status", "owner", "round"):
            cell = c.get(k)
            if not checked(cell):
                continue
            said = {"role": f"{c['name']}: {cell['value']}", "status": f"{c['name']} is {cell['value']}",
                    "owner": f"{c['name']} is " + ("backed by " if cell.get("as") == "investors" else "owned by ") + str(cell["value"]),
                    "round": f"{c['name']}: {round_words(cell)}"}[k]
            ids = _register(r, cell, f"{cell.get('publisher') or c['name']}: {c['name']}", said)
            if not ids:
                continue
            row["ids"][k] = ids
            if k == "status":
                row["status"], row["ticker"] = cell["value"], cell.get("ticker") or ""
            elif k == "owner":
                row["owner"], row["owner_as"] = cell["value"], cell.get("as") or "owner"
            elif k == "round":
                row["round"], row["round_date"] = round_words(cell), cell.get("date") or ""
                row["cell"] = {x: sy.plain(cell.get(x)) for x in ("kind", "amount", "investors")}
            else:
                row["role"], row["as_of"], row["kind"] = cell["value"], cell.get("as_of") or "", cell.get("kind") or ""
                row["read"] = str(cell.get("read") or "")[:10]
        for k in ("role", "status", "owner"):      # the house's spelling, and a brand written small opening a line
            row[k] = re.sub(r"\b([Dd])ata (center)", r"\1ata\2", row[k])
            row[k] = sy.plain(row[k])
        row["round"] = sy.plain(row["round"]) if row["round"] else row["round"]
        rd = c.get("round")
        if row["round"] is None and row["status"] in ("Subsidiary", "State-owned", "Government", "Nonprofit"):      # by its status none applies
            row["round"] = f"no round applies ({WHY_WORDS.get(row['status'].lower(), 'a nonprofit')})"
        if row["round"] is None and isinstance(rd, dict) and rd.get("applies") is False and row["status"]:
            row["round"] = f"no round applies ({WHY_WORDS.get(rd.get('why'), rd.get('why') or 'not a company that raises rounds')})"
        if row["ids"]:
            out.append(row)
    return out


# chain 975 (uranium try 0: eight rows of the Companies table under the kind "Company of the niche"): a row the store
# writes takes its kind from the opening words of its checked role
KINDS = [
    (r"^.{0,70}\b(?:grid operator|runs? (?:[A-Z][a-z]+'s|the) .{0,25}grid)\b", "Grid operator"),
    (r"^.{0,60}\butility\b", "Utility"),
    (r"^(?:Its .{0,40} )?(?:Holds|Owns|Keeps) (?:\w+ )?(?:the .{0,30} )?[\d.]+%|^Controls .{0,60}%", "Part owner"),
    (r"^(?:Buys|Buyer)\b|^.{0,25}\bbuyer\b", "Buyer"),
    (r"^.{0,60}\bsoftware\b", "Software maker"),
    (r"^(?:Works on|Plans|Develops|Is developing|Is looking for|Finds|Has assembled|Selected by|Leads)\b|^.{0,40}\bdeveloper\b|^Development-stage", "Developer"),
    (r"^(?:Produces|Mines|Enriches)\b|^.{0,45}\b(?:producer|miner)\b", "Producer"),
    (r"^(?:Makes|Maker|Designs|Manufactures|Sells|Supplies|Supplier)\b|^.{0,45}\b(?:maker|supplier|exporter)\b", "Maker or supplier"),
    (r"^(?:Builds|Has applied)\b", "Developer"),
    (r"^(?:Runs|Operates|Owns|Holds|Its .{0,40} owns)\b|^.{0,45}\b(?:owner|operator)\b", "Owner or operator"),
    (r"^(?:Provides|Pays|Brings|Leases|Offers|Installs|Drills|Handles)\b", "Service provider"),
    (r"^(?:Invests|Finances|Lends)\b|^.{0,45}\b(?:fund|investor)\b", "Investor"),
]


def kind_of(role):
    m = re.match(r"([A-Z][\w' -]{2,40}?(?: company| contractor| chain| trader| club| laboratory| manufacturer))\b", role or "")
    return m.group(1) if m else next((k for pat, k in KINDS if re.search(pat, role or "", re.I)), "Other company")


def owner_words(row):
    """The owner as one sentence for the company's line, "" when the line already names it or none applies."""
    if not row["owner"]:
        return ""
    if re.match(r"an? (?:[\w-]+ )?joint venture (?:of|between)\b", row["owner"].strip(), re.I):      # EV: "Owned by a joint venture of eight automakers", of IONNA, which is that venture
        return row["owner"].strip()[:1].upper() + row["owner"].strip()[1:].rstrip(".") + "."
    head = "Backed by " if row["owner_as"] == "investors" else "Owned by "
    who = re.sub(r"^(?:owned|backed) by ", "", row["owner"].strip(), flags=re.I).rstrip(".")
    # chain 975 (both home solar readers: "Backed by Wellington Management, ... and Amazon's Alexa Fund are backers it names.",
    # "Owned by ARC Energy Fund 9 ..., with their co-investors, hold the majority"): names alone follow the head words; a cell
    # that is a sentence of its own stands as one
    who = re.sub(r",? (?:is|are) (?:(?:its|the) )?(?:latest |named )?(?:backers?|investors?|shareholders)\b(?: (?:it|the company|its own page) (?:names|named|has announced))?$", "", who)
    who = re.sub(r", an? [^,;]*\bthat (?:backs|owns) it$", "", who)      # "Backed by Vision Ridge Partners, an investment firm that backs it"
    main_ = re.sub(r"\b(?:which|that|who|where|when)\b[^,;]*", " ", re.sub(r"\([^)]*\)", " ", who.split(";")[0]))
    named_at = re.match(r"(Investors named at [^:]+): (.+)$", who)      # home solar try 5: "Backed by Investors named at its round of January 2022, ...: Magnetar"
    if named_at:
        return f"{named_at.group(1)}: {named_at.group(2)}."
    if re.match(r"(?:(?:co-)?(?:founded|built|led|managed|run|controlled|chaired)|(?:majority|jointly|wholly)[ -](?:owned|held|controlled)) (?:by|in)\b", who, re.I):      # GridUnity: "Founded by ...", whose holders no page names
        return who[:1].upper() + who[1:] + "."
    if re.search(r"\b(?:holds?|owns?|leads?|is|are) (?:the |a |an |its |\d)", main_) and not re.match(r"(?:its|a|an|the) [a-z]", who, re.I):
        return who[:1].upper() + who[1:] + "."
    who = re.sub(r"^(Local|Regional|Private|Funds|Members|Former|Individual|Farmers?|Employees|Several|Other|Most|All|Unit holders|Shareholders)\b(?= [a-z])", lambda m: m.group(1)[:1].lower() + m.group(1)[1:], who)
    return head + re.sub(r"^(?:(?=An? )(An?)|(The|Its|Their)(?= [a-z]| [A-Z][A-Za-z]* (?:government|state|family|public)\b| (?:State|Government|Republic|Kingdom) of))", lambda m: m.group(0).lower(), who) + "."


def notes(r, lst):
    """(the block that heads the writer's notes, the rows). Registers the pages."""
    got, lines = rows(r, lst), []
    for x in got:
        if not (x["role"] and x["status"]):      # chain 975: a company whose row could not be written is not asked for
            continue
        parts = [x["name"], (x["status"] or "status not held") + (f" ({x['ticker']})" if x["ticker"] else "")]
        if x["role"]:
            parts.append(x["role"].rstrip(".") + (f" (as of {x['as_of']})" if x["as_of"] else ""))
        if x["owner"]:
            parts.append(owner_words(x).rstrip("."))
        if x["round"]:
            parts.append(f"latest round: {x['round']}" if not x["round"].startswith("no round") else x["round"])
        lines.append("- " + " | ".join(parts) + f" [{', '.join(dict.fromkeys(i for v in x['ids'].values() for i in v))}]")
    for p in lst.get("plants") or []:
        cell = p.get("owner")
        if checked(cell):
            ids = _register(r, cell, f"{cell.get('publisher') or p['plant']}: {p['plant']}", f"{p['plant']} " + (cell['value'][:1].lower() + cell['value'][1:] if re.match(r"(?:Founded|Owned|Backed|Held) ", cell['value']) else f"is owned by {cell['value']}"))
            if ids:
                lines.append(f"- plant: {p['plant']} | {cell.get('role', 'owner')}: {cell['value']} [{', '.join(ids)}]")
    if not lines:
        return "", []
    return (f"The niche's companies ({sum(1 for x in got if x['role'] and x['status'])}, from the store; every cell was read on the primary page it cites and checked there by a second reader). "
            "Where a line and a passage differ on a status, an owner or a latest round, the line stands; each company here has a row among the companies:\n"
            + "\n".join(lines)), got


def _keys(name, corp_keys):
    return corp_keys(re.sub(r",?\s*\b(?:L\.L\.C|L\.P|N\.V|S\.A|p\.l\.c)\b\.?", " ", re.sub(r"\(.*?\)", " ", name or "")))


def match(name, got, corp_keys):
    """The store row this company name is, or None: the same name without its suffixes, or the one row whose name holds
    all the words of the other's. Two rows that could be it decide nothing."""
    keys = _keys(name, corp_keys)
    hit = [x for x in got if keys & _keys(x["name"], corp_keys)]
    if not hit:
        hit = [x for x in got if keys & corp_keys(x["name"])]
    if not hit and keys:
        mine = set(" ".join(keys).split())
        hit = [x for x in got if (w := set(" ".join(_keys(x["name"], corp_keys)).split())) and (mine < w or w < mine) and len(mine & w) >= 2]
    return hit[0] if len(hit) == 1 else None


def _value(row, value):
    """The company's line: the store's role where it has one, else the writer's; then the owner, named once."""
    # chain 975: the store's role, unless a checked event of the company is newer and the writer, who had both, wrote after it
    value = value.strip() if isinstance(value, str) else ""
    line = (value if row.get("newer") and len(value) >= 40 else row["role"] or value or "").strip()
    if line and not line.endswith((".", "!", "?")):
        line += "."
    own = owner_words(row)
    if own and line == value and re.match(r"(?:Owned|Backed) by ", own):      # crude try 2: "Owned by more than 1,400 of its employees. Owned by its employees: ..."
        kept = re.sub(r"(?<=[.!?]) (?:Owned|Backed) by [^.]*\.(?= [A-Z]|$)", "", line).strip()
        line = kept if len(kept) >= 40 else line
    lead = re.split(r"[,;(]| and ", re.sub(r"^(?:Owned|Backed) by ", "", own))[0].strip().rstrip(".")
    # (crude try 4: "..., owned by more than 1,400 of its employees. Owned by its employees: more than 1,400 are shareholders.")
    told_ = re.search(r"\bowned by [^.;]*", line)
    want_ = [w for w in re.findall(r"[A-Za-z]{5,}", lead) if w.lower() not in ("company", "corporation", "limited", "holdings", "local", "regional", "group", "incorporated")]
    if own and told_ and want_ and all(w.lower() in told_.group(0).lower() for w in want_):
        return line
    # EV try 5: IONNA's eight carmakers in its role, and again as "A joint venture of eight automakers: BMW, ..."
    names_ = [n.strip(" .") for n in re.split(r",| and ", own.split(":", 1)[1])] if ":" in own else []
    if len([n for n in names_ if n]) >= 3 and all(n in line for n in names_ if n):
        return line
    if own and lead.lower() in line.lower() and re.match(r"Owned by ", own) and re.search(r"%|\bpercent\b|\bsince\b", own):
        # (wood pellets try 6: Archer Forest Products, "Subsidiary", whose line named Albioma as the buyer of its pellets and not as its
        # owner of 80 percent): a line that names the owner and says nothing of owning still takes the owner's sentence
        near = " ".join(s for s in re.split(r"(?<=[.!?;]) ", line) if lead.lower() in s.lower())
        if not re.search(r"\b(?:own(?:s|ed|er|ers|ing)?|bought|buys?|acquir\w+|parent|subsidiary|unit|arm|affiliate\w*|stake|shares?|venture|belongs|part of|holds?|held|division|backed|founded|funds?|invest\w*|partner\w*|controls?|controlled|majority|sold|merg\w+)\b", near, re.I):
            return (line + " " + own).strip()
    return (line + " " + own).strip() if own and lead.lower() not in line.lower() else line


def _ids(row, more=()):
    return list(dict.fromkeys([i for k in ("role", "status", "owner", "round") for i in row["ids"].get(k, [])] + list(more or ())))


def join(m2, got, corp_keys, log, r=None, but=""):
    """The writer's companies with the store's cells on them, and a row for every store company it left out. With r, a
    company whose status this niche's store does not hold takes it from another niche's (everywhere)."""
    if not got:
        return m2
    for p in m2["incumbents"]["players"] if r is not None else []:
        x = match(p["name"], got, corp_keys)
        if x is not None and x["status"]:
            continue
        c = everywhere(p["name"], corp_keys, but)
        if c is None:
            continue
        new = rows(r, {"companies": [{k: c.get(k) for k in ("name", "status", "owner", "round")}]})
        if new and x is None:
            got.append(dict(new[0], newer="9999"))
        elif new:
            x.update({k: new[0][k] for k in ("status", "ticker") + (() if x["owner"] else ("owner", "owner_as")) + (() if x["round"] else ("round",))}, ids={**new[0]["ids"], **x["ids"]})
        if new:
            log(f"    store: {p['name']}: its status ({new[0]['status']}) from another niche's checked list")
    players, seen = [], set()
    for p in m2["incumbents"]["players"]:
        x = match(p["name"], got, corp_keys)
        if x is None:
            players.append(p)
            continue
        if x["name"] in seen:
            log(f"    store: {p['name']} is a second row of {x['name']}; left out")
            continue
        seen.add(x["name"])
        players.append(_with(p, x))
    for x in got:
        if x["name"] in seen or not (x["role"] and x["status"]):
            if x["name"] not in seen:
                log(f"    store: {x['name']} has no row from the writer and no checked role or status; not written")
            continue
        log(f"    store: {x['name']} had no row from the writer; written from the store")
        players.append(_with({"name": x["name"], "kind": x["kind"] or kind_of(x["role"]), "metric": "Role in the niche", "value": "", "as_of": x["as_of"], "sources": []}, x))
    return dict(m2, incumbents=dict(m2["incumbents"], players=players))


def _with(p, x):
    q = dict(p, name=x["name"], value=_value(x, p.get("value")), sources=_ids(x, p.get("sources")))
    q["status"] = x["status"] or p.get("status") or "Not stated"
    q["ticker"] = x["ticker"] if x["status"] else p.get("ticker") or ""
    q["as_of"] = (p.get("as_of") if x.get("newer") and p.get("value") else x["as_of"]) or x["as_of"] or p.get("as_of") or ""
    q.setdefault("latest_round", "")
    q.setdefault("latest_round_sources", [])
    if x["round"]:
        none = x["round"].startswith("no round applies")
        q["latest_round"], q["latest_round_sources"] = ("", []) if none or x["status"] == "Public" else (x["round"], x["ids"].get("round", []))
    return q


def capital(rounds, got, corp_keys, since, missing, log):
    """The Capital rows and, for each checked latest round of the span that no row of its company tells, a row of its own
    (chain 975, time to connect: ThinkLabs AI's Series A of March 2026 stood under Companies and in no row of Capital)."""
    out = list(rounds)
    for x in got or []:
        c, day = x.get("cell") or {}, str(x.get("round_date") or "")
        if not c or len(day) < 7 or day < since[:len(day)] or x["status"] == "Public" or not c["kind"]:
            continue
        m = re.fullmatch(r"((?:up to|more than|over|about|nearly|almost|at least|approximately) )?USD (.+)", re.sub(r", as (?:announced|reported|told) .*$", "", c["amount"]), re.I)
        amount = f"{m.group(1) or ''}{m.group(2)} USD" if m and not re.search(r"\bUSD\b|[,;] ", m.group(2)) else ""
        keys = corp_keys(x["name"])
        if any(corp_keys(y["company"]) & keys and (str(y["date"])[:7] == day[:7] or (amount and y["amount"] == amount)) for y in out):
            continue
        # chain 975 (the writer of renewable gas try 5: "Sagepoint Logistics" and "Sagepoint Energy", "Viridi Energy, Marathon ..." and
        # "Viridi Energy", one deal of one day told twice): a row of the same day whose company begins with the same word and whose
        # buyer or lender does too is this round; it takes the checked cell's name and words
        first_ = lambda t: (re.findall(r"[a-z0-9]+", str(t).lower()) or [""])[0]      # noqa: E731
        twin = next((y for y in out if str(y["date"]) == day and len(day) == 10 and first_(y["company"]) == first_(x["name"]) and len(first_(x["name"])) > 3
                     and isinstance(y["investors"], str) and " ".join(re.findall(r"\w+", y["investors"])[:3]) == " ".join(re.findall(r"\w+", c["investors"])[:3])), None)
        if twin is not None:
            log(f"    capital {x['name']}: its checked round of {day} is the row of {twin['company']}; told once, in the checked words")
            twin.update(company=x["name"], kind=c["kind"], sources=list(dict.fromkeys(list(x["ids"]["round"]) + list(twin.get("sources") or []))))
            if amount:
                twin["amount"] = amount
            continue
        who = "" if re.match(r"not (?:named|disclosed|stated|given)|none named", c["investors"], re.I) else c["investors"].rstrip(".")
        if not amount and not who:      # a row with neither tells a reader nothing; it stands under Companies
            continue
        out.append({"date": day, "company": x["name"], "kind": c["kind"], "amount": amount or dict(missing), "investors": who or dict(missing), "sources": list(x["ids"]["round"])})
        log(f"    capital {x['name']}: its checked round of {day} had no row; written from the store: {c['kind'][:80]!r}")
    return sorted(out, key=lambda y: y["date"] if isinstance(y["date"], str) else "", reverse=True) if len(out) > len(rounds) else rounds


def later_figures(key, folder=None):
    """[{"series", "date", "event", "title"}] of a niche (lists/store/later.json): the checked events that give a drawn series'
    later figure, which its publisher states on a page before its data service holds it (chain 975, the wood pellets report:
    charts to May 2026 beside EIA's own report for September)."""
    path = os.path.join(folder or STORE, "later.json")
    if not key or not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f).get(key) or []


def told_by_trends(figs, facts, floor=4):
    """Chain 975 (both readers of uranium try 6: "Timing restates all four trends"): the key figures without those whose numbers a trend's
    Fact above already gives, half of them or more; at least `floor` stay, in the order they are read."""
    nums = lambda t: {n.rstrip(".,").replace(",", "") for n in re.findall(r"(?<![\w.,-])\d[\d,]*(?:\.\d+)?", t)      # noqa: E731
                      if not re.fullmatch(r"(?:19|20)\d\d|[12]?\d|3[01]", n.rstrip(".,"))}
    said = nums(" ".join(facts))
    again = [f for f in figs for n in [nums(f["text"])] if len(n & said) >= 2 and len(n & said) >= 0.5 * len(n)]
    again = again[:max(0, len(figs) - floor)]
    return [f for f in figs if not any(f is a for a in again)]


def figures(key, events, checked_ids, folder=None):
    """The niche's key figures: the checked events of the store that size its market (a price today, a volume, what is being
    built, a cost, how much is used), named in lists/store/figures.json in the order they are read. The assembly prints them
    under Timing as they were checked (chain 975: twelve of fourteen readers missed a number of this kind that the store held
    or a cited page gave, whatever the writer had been asked)."""
    path = os.path.join(folder or STORE, "figures.json")
    if not key or not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        want = json.load(f).get(key) or []
    out = []
    for x in want:
        e = next((e for e in events or [] if e["date"] == x["date"] and e["what"].startswith(x["event"]) and set(e["ids"]) & set(checked_ids)), None)
        if e is None:
            continue
        what, now = sy.plain(e["what"]), sy.stands(e)
        if not re.search(r"\b20\d\d\b", re.sub(r"\b(?:No\.|Order|Act of|for) 20\d\d\b|\b20\d\d(?:-20\d\d)? (?:edition|plan|transmission)", " ", what)):      # "Order No. 2023" is no date (both queue readers); queue try 3: "Texas's interconnection rule for large loads took effect.", with no day
            what = what.rstrip(". ") + f" ({sy.in_words(e['date'])})."
        add = bool(now) and not sy.told(what, now)
        out.append({"text": what + (" " + now if add else ""), "sources": list(dict.fromkeys(list(e["ids"]) + (list((e.get("state") or {}).get("ids") or []) if add else []))), "ev": e})
    # chain 975 (both readers of RNG try 3: EPA's volumes for 2026 and 2027, a key figure under Timing with no day, stood
    # neither under Policy nor among the year's events): an act of a regulator or a court is told under Policy with its day
    acts = [x for x in out if sy.is_policy(x["ev"], x["text"])]
    return [x for x in out if x not in acts] if len(out) - len(acts) >= 3 else out


def musts(key, events, folder=None):
    """The events the niche's year cannot be told without, named in lists/store/must.json by day and first words; [] when none are."""
    path = os.path.join(folder or STORE, "must.json")
    if not key or not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        want = json.load(f).get(key) or []
    return [e for x in want for e in events or [] if e["date"] == x["date"] and e["what"].startswith(x["event"])]


def tell_later(trends, later, events, checked_ids, log):
    """Each trend whose series a checked event carries further says so in its Fact, and takes the title written for it."""
    for x in later:
        e = next((e for e in events or [] if e["date"] == x["date"] and e["what"].startswith(x["event"]) and set(e["ids"]) & set(checked_ids)), None)
        t = next((t for t in trends if t.get("series") and str(t["series"].get("id", "")).endswith(x["series"])), None)
        if e is None or t is None:
            continue
        said = e["what"].rstrip(".") + "."
        if x.get("dated"):
            said = f"On {sy.in_words(e['date'])}, {said[:1].lower() + said[1:]} {str((e.get('state') or {}).get('what') or '').strip()}".strip()
        if x.get("value") is not None:      # against the same month a year before, from the series itself
            pts = {str(p[0])[:7]: p[1] for p in ((t.get("table") or {}).get("rows") or [])}
            ago = f"{int(x['period'][:4]) - 1}{x['period'][4:]}"
            was = float(str(pts.get(ago) or 0).replace(",", ""))
            if re.search(r"\d[\d.,]*\d", x["words"]).group(0) not in e["what"] or not was or x["period"] in pts:
                continue
            by = float(x["value"]) / was - 1
            said = (f"{x['publisher']}'s report of {sy.in_words(e['date'])} puts {sy.in_words(x['period'])} at {x['words']}, {abs(by) * 100:.1f}% {'above' if by > 0 else 'below'} {sy.in_words(ago)}"
                    + (", its tonnage rounded." if x.get("rounded") else "."))
        given = re.search(r"\d{1,3}(?:,\d{3})+", e["what"])      # EV try 3: the figure the writer had set in the Fact, told again beside another count of the year before
        if said[:60] not in t["fact"]["text"] and not (x.get("dated") and given and given.group(0) in t["fact"]["text"]) and not (x.get("words") and x["words"] in t["fact"]["text"]):
            t["fact"] = {**t["fact"], "text": t["fact"]["text"].rstrip() + " " + said, "sources": list(dict.fromkeys([*t["fact"]["sources"], *e["ids"]]))}
            t["sources"] = t["fact"]["sources"]
        if x.get("title"):
            log(f"  trend {t['n']}: its publisher's later figure is told; titled {x['title']!r} (was {t['title']!r})")
            t["title"] = x["title"]
    return trends


NO_ROUND_FOUND = "none found"      # (six readers of geothermal: "on its own pages" is the tool talking of itself)


# (all four readers of queue and time to connect try 6: "No US listing" reports a lookup, and the reader wants public or private)
NO_US_LISTING = "Private (no US listing)"


def no_listing(row):
    """The status of a company no page calls public or private and the SEC's list of tickers does not hold: private for a US partnership
    or limited company, and for one whose checked cell says who holds it or that no holder is published; for a company of another
    country, or one partly held on a market, only what the list says (LNG try 6: Samsung Heavy Industries, listed in Seoul, printed as
    private)."""
    told = f"{row['name']} {row['role']} {row['owner']}"
    abroad = re.search(r"% of (?:its|the) shares|\b(?:South Korean|Japanese|Chinese|Canadian|Australian|German|French|British|Norwegian|Italian|Spanish|Dutch|Swedish|Indian)\b|"
                       r"\b(?:ASX|TSXV?|AIM|LSE|Euronext|KOSDAQ|KOSPI|listed on)\b", told)
    return NO_US_LISTING if not abroad and (row["owner"] or re.search(r"\b(?:LLC|L\.L\.C\.|LP|L\.P\.)", row["name"])) else "No US listing"


def unlisted(r, name, sec, corp_keys):
    """Chain 975 (the writers of queue, EV, LNG and wood pellets try 5: GridUnity, Red E Charge, Delfin Midstream and the Fram mills
    without a row, since no page of theirs says public or private): what the SEC's own list of tickers says of such a company, that
    it holds none of its name, and the id of that list's page; None when the list is not at hand or holds the name."""
    if not sec or any(k in sec for k in corp_keys(name)):
        return None
    day = re.search(r"tickers (\d{4})(\d\d)(\d\d)$", next(iter(sec.values()), ""))
    day = "-".join(day.groups()) if day else ""
    ids = _register(r, {"pages": ["https://www.sec.gov/files/company_tickers_exchange.json"], "read": day, "said": "the list of companies with shares on a US exchange, read by the tool; what it does not hold is not listed in the US"},
                    "US Securities and Exchange Commission: company tickers and exchanges")
    return ids[0] if ids else None


def stand(players, got, corp_keys, log, asked=(), listed=None, said=None):
    """The assembled rows with the store's checked cells as the store has them; a store row the assembly took out for a
    blank or an unconfirmed cell comes back when its role and its status are checked."""
    if not got:
        return players
    out, seen = [], set()
    for p in players:
        x = match(p["name"], got, corp_keys)
        if x is None or x["name"] in seen:
            out.append(p)
            continue
        seen.add(x["name"])
        q = dict(p, name=x["name"], sources=_ids(x, p.get("sources")))
        if x["role"] or x["owner"]:
            value = _value(x, p["value"] if isinstance(p.get("value"), str) else "")
            q["value"] = value or p.get("value")
        if x["status"]:
            if x["status"] != p.get("status"):
                log(f"    store: {x['name']}: status {p.get('status')!r} -> {x['status']!r}, the checked cell")
            q["status"], q["ticker"] = x["status"], _symbol(x["ticker"])
        if not q.get("as_of"):      # the day a second reader read its role
            q["as_of"] = x.get("read") or ""
        if not x["status"] and q.get("status") == "Public":
            # chain 975 (EV, both readers: "Gravity, GRVY, Public", a Korean maker of games): the second reader found no page
            # that states its status, so a listed company that shares its name is not it
            if (said or {}).get(p["name"]) == "Private":      # the writer of EV try 6: Gravity, private by its notes, a maker of chargers lost for a namesake
                log(f"    store: {x['name']}: private by its notes; the listed company of that name ({q.get('ticker') or 'no ticker'}) is another")
                q["status"], q["ticker"] = "Private", ""
                q["round"] = x["round"] or NO_ROUND_FOUND
                out.append(q)
                continue
            log(f"    store: {x['name']}: no page states its status, and the list of tickers matched its name alone ({q.get('ticker') or 'no ticker'}); the row is left out")
            continue
        none_ = listed(x["name"]) if listed and not x["status"] and x["role"] else None
        if none_:
            q["status"], q["ticker"], q["sources"] = no_listing(x), "", list(dict.fromkeys([*q["sources"], none_]))
        if x["status"] == "Public":
            q.pop("round", None)
        elif not x["round"] and isinstance(p.get("round"), str) and re.search(r"\bSeries [A-H]\b|\bseed\b", p["round"]) and re.search(r"\d", p["round"]):
            pass      # home solar try 3: Base Power's Series C, from a page of the run, written over as "no round found on its own pages"
        elif not x["round"] and (x["status"] == "Private" or none_):      # "not disclosed" was false of rounds the press had told
            q["round"] = NO_ROUND_FOUND
        elif x["round"]:
            if p.get("round") != x["round"]:
                log(f"    store: {x['name']}: latest round {str(p.get('round'))[:70]!r} -> {x['round'][:90]!r}, the checked cell")
            q["round"] = x["round"]
        out.append(q)
    kinds = {}      # chain 975: the kind the writer gave a row the rules then took out (curtailment rehearsal: MCE "Other company")
    for n, p in enumerate(asked or []):
        y = match(p["name"], got, corp_keys)
        if y is not None:
            kinds.setdefault(y["name"], (n, str(p.get("kind") or "")))
    for x in got:
        none_ = listed(x["name"]) if listed and x["name"] not in seen and x["role"] and not x["status"] else None
        if x["name"] in seen or not (x["role"] and (x["status"] or none_)):
            continue
        log(f"    store: {x['name']}: its row, left out by the assembly's rules for unchecked cells, stands from the store")
        q = {"name": x["name"], "kind": x["kind"] or kinds.get(x["name"], (0, ""))[1] or kind_of(x["role"]), "ticker": _symbol(x["ticker"]), "metric": "Role in the niche", "value": _value(x, ""),
             "as_of": x["as_of"], "sources": _ids(x) + ([none_] if none_ else []), "status": x["status"] or no_listing(x)}
        if x["status"] != "Public" and (x["round"] or x["status"] == "Private" or none_):
            q["round"] = x["round"] or NO_ROUND_FOUND
        out.append(q)
    out = named_as_owner([kind_said_once(p) for p in out], got, corp_keys, log)
    if kinds:      # the writer's order, a company it did not name after the last
        out.sort(key=lambda p: next((kinds[y["name"]][0] for y in [match(p["name"], got, corp_keys)] if y and y["name"] in kinds), 999))
    return out


def kind_said_once(p):
    """Chain 975 (the writer of geothermal try 3: "Buyer | Buyer: its datacenters", "Oilfield services company | Oilfield services
    company that works with Ormat"): a role that opens with the words of the kind beside it goes on from there."""
    kind, value = str(p.get("kind") or "").strip(), p.get("value") if isinstance(p.get("value"), str) else ""
    m = re.match(rf"(?:an? )?{re.escape(kind)}(?:: | (?:that|which) (?!its |this )(?=[a-z]+s ))", value, re.I) if kind else None
    if not m and kind:      # geothermal try 4: "Datacenter operator, buyer of geothermal power | Buyer: it has partnerships with"
        m = re.match(r"([A-Z][a-z]+): it (?=[a-z]+s )", value)
        m = m if m and m.group(1).lower() in kind.lower() else None
    if not m or len(value[m.end():].split(".")[0].split()) < 5:
        return p
    rest = value[m.end():]
    return dict(p, value=rest[:1].upper() + rest[1:])


def named_as_owner(players, got, corp_keys, log):
    """Chain 975 (both LNG readers of try 3: "KKR: the row omits the 42% of Port Arthur Phase 1 that the report's Port Arthur
    LNG, LLC row states"; Global Infrastructure Partners the same): a holder's row points to the rows that name it as an
    owner, so that a reader can follow the money both ways. It claims no share: the other row gives it."""
    out = []
    for p in players:
        core = re.sub(r"\s*\([^)]*\)", "", p["name"]).strip()
        core = re.sub(r",? (?:Inc\.?|LLC|L\.?P\.?|LP|Corp\.?|Corporation|plc|PLC|Ltd\.?|Limited|Partners|Infrastructure|SE|S\.?A\.?|Company|Co\.?|Energy|Group|Holdings)$", "", core).strip() if len(core.split()) > 1 else core
        value = p.get("value") if isinstance(p.get("value"), str) else ""
        rows_, sole, backs = [], [], []
        for x in got:
            if len(core) < 3 or x["name"] == p["name"] or not x["owner"] or not (x["role"] and x["status"]) or core.lower() in x["name"].lower():
                continue
            if re.search(rf"(?<![\w-]){re.escape(core)}(?![\w-])", x["owner"]) and re.sub(r",? (?:LLC|Inc\.?|L\.P\.|LP)$", "", x["name"]) not in value:
                # crude try 6: "holds half of the planned Bluewater Texas port. Also an owner or a backer of Bluewater Texas Terminal LLC"; and
                # "part of the Seaway and Cactus II pipelines. Also a part owner of Cactus II Pipeline and Seaway Crude Pipeline Company"
                own_ = re.split(r" (?:Crude|Pipeline|Pipe|Terminals?|Company|Energy|Holdings|Partners|Power|LNG|LLC|Inc|Texas|Corpus)\b", x["name"])[0].strip()
                if len(own_) >= 5 and re.search(rf"(?<![\w-]){re.escape(own_)}(?![\w-])", value):
                    continue
                rows_.append(x["name"])
                if x["owner_as"] == "investors":
                    backs.append(x["name"])
                if x["status"] == "Subsidiary" and x["owner"].lower().startswith((p["name"].split(" (")[0].lower(), core.lower())) and not re.search(r"%|percent|;| and |jointly|stake|part of", x["owner"]):
                    sole.append(x["name"])
        if rows_ and rows_ == sole and value:      # (curtailment try 6: "Also an owner or a backer of" the utility it owns whole)
            p = dict(p, value=value.rstrip() + f" Also the owner of {', '.join(sole[:-1]) + ' and ' + sole[-1] if len(sole) > 1 else sole[0]}.")
            log(f"    store: {p['name']}: the owner of {len(sole)} other row(s), and its own row says so")
        elif rows_ and value:
            said = ", ".join(rows_[:-1]) + (" and " if len(rows_) > 1 else "") + rows_[-1] if len(rows_) <= 5 else ", ".join(rows_[:4]) + f" and {len(rows_) - 4} more"
            p = dict(p, value=value.rstrip() + f" Also {'a backer of' if backs == rows_ else 'an owner or a backer of' if backs else 'a part owner of'} {said.rstrip(chr(46))}.")      # ("as that row says", nine times in LNG try 5: a machine's words)
            log(f"    store: {p['name']}: named as an owner in {len(rows_)} other row(s), and its own row says so")
        out.append(p)
    return out


def _symbol(ticker):
    """A US ticker as the page writes it (LNG); another exchange's keeps its exchange (LSE: DRX)."""
    return re.sub(r"^(?:NYSE(?: American| Arca)?|NYSEAMERICAN|NASDAQ|Nasdaq|AMEX|TXSE)\s*:\s*", "", (ticker or "").strip())


def state_words(e):
    """The present state of a year's event as a clause for its line, "" for one that is done or whose state is not checked."""
    s = e.get("state")
    if not isinstance(s, dict) or s.get("is") not in ("followed", "still open") or not s.get("checked") or not s.get("what"):
        return ""
    return s["what"].strip().rstrip(".") + "."
