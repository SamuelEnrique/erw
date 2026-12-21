"""Thesis Builder: the year's events and laws of a niche, kept as a list in the store (chain 950, session 28003,
18 December 2026).

Energy Research Warehouse (ERW). Mend 3 of docs/reviews/thesis-diagnosis-2026-12-17.md: six of the nine niches had no
list of their year's events and laws, so every run found the year again from nothing, and a reader's commonest fault
after the companies was an event missing or told only to its start. This module is the list's form and its validator.
It is pure: no model, no network, no file but the list's own, and it does not load the events stage.

THE FORM is the events store's own (warehouse/thesis/events.py, VERSION 1), so that `events.load_store` reads a list as
it reads a store and `run.py --events-from` can be given one. Every key the stage reads is here under the stage's name;
the keys this list adds are marked +.

  version, niche, geography, events, leads, left_out, passes     as in an events store
  + key          the niche's short key (lng, queue, ev, rng, geo, tc, curt, pellets, uranium)
  + built        the day the list was built (YYYY-MM-DD); + built_from: the held documents it was built from
  + gaps         every gap of the list, one line each (see below)

  an EVENT (a law, a rule or an order is an event whose "law" is true):
      date       YYYY-MM-DD or YYYY-MM
      what       the event in one sentence
      kind       one of the stage's kinds (KINDS)
      rank       1, 2 or 3 as the stage ranks; 3 where no stage has ranked it
      parties    the names the sentence turns on, "; " between them
      sources    the pages it rests on: each {url, title, page_age, passages, read, retrieved, primary}. "passages" holds
                 the page's own words only where a held document holds them; "read" says where the address was read
      found_by, lead, day     as the stage writes them
      + law      true for a law, a rule, an order or a tax notice
      + from     the held document the event was read in (a path inside the repository)
      + said     that document's own words for the event, as they stand in it
      + told_in  every held document that tells the event
      + state    the event's PRESENT STATE, one of four:
                   {"is": "final", "by": WORD}        its own words say the act is done (completed, issued, signed)
                   {"is": "followed", "date", "what", "from", "said", "told_in", "pages"}
                                                      a later held line on the same matter: the latest one
                   {"is": "open", "by": WORD}         its own words leave it open (proposed, will acquire, a final
                                                      investment decision) and no later held line follows it
                   {"is": "not known"}                neither: one line, and nothing held after it
                 An event whose state is open or not known is a GAP and is listed in "gaps" as
                 "<date> <first words>: <why>". Nothing is guessed: the state is read off held words or it is a gap.

  A FIRST-HAND event or state (chain 975, warehouse/thesis/fill.py) was read on a primary page and not in a held
  report: it has no "from" and no "told_in"; it carries "read" (the day), "said" (the page's own words) and "checked"
  {"by", "day"}, the second reader who opened the page and marked it right. A first-hand state is {"is", "date", "what",
  "pages", "said", "read", "checked"}, and may be "still open": its latest dated page says the matter is pending or runs
  on, which is a present state and not a gap.

  gaps also holds the events and laws a reader of the niche's last try named as missing or as told only to their
  start, each as "missing or stale (a reader's lead): ...". A lead is a thing to look for, never a fact.

  A page's "retrieved" is the day a held document says the page was read (a stored report's "read 15 December 2026",
  the day a packet says the stage found its events), or "" where no held document gives one. It is never the day the
  list was built: nothing was fetched to build it.

  by_hand (optional) names what a reader's pass changed in the list, each entry with its reason: two held lines
  that are one event, or a pair the rule of one matter made that does not hold (lists/events/by_hand.json).

validate(lst) returns what is wrong, as lines; with `held` it opens each held document and checks that the words
stand there and that the document cites each page. No PitchBook page is accepted.
"""

import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
LISTS = os.path.join(HERE, "lists", "events")
VERSION = 1      # the events store's version (events.VERSION): a test holds the two equal
KINDS = ("agreement with a buyer or a supplier", "loan, guarantee, award or programme", "private round or project finance",
         "listing or filing to list", "acquisition or merger", "order or decision of a regulator, a commission, a governor or a court",
         "law, tax guidance or tariff", "market design or grid operator's rule", "licence or permit",
         "construction, first operation or restart step", "failure, fire or closure", "record or published count", "other")      # events.KINDS, held equal by a test
STATES = ("final", "followed", "open", "not known")
STATES_NOW = STATES + ("still open",)      # chain 975: a first-hand state may also be this
GAP_STATES = ("open", "not known")
LEAD = "missing or stale (a reader's lead): "
BLOCKED = ("pitchbook.com",)
_DATE = re.compile(r"\d{4}-(?:0[1-9]|1[0-2])(?:-(?:0[1-9]|[12]\d|3[01]))?")
_URL = re.compile(r"https?://[^\s/]+\.[^\s/]+(?:/\S*)?")


def path_of(key, folder=LISTS):
    return os.path.join(folder, f"{key}.json")


def load(key_or_path, folder=LISTS):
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


def head_of(e, words=9):
    """An event's name in a gap's line: its date and its first words."""
    return f"{e.get('date')} {' '.join(str(e.get('what') or '').split()[:words]).rstrip('.,;:')}"


def gap_of(e):
    """The gap line of an event whose present state is not held, or None."""
    st = e.get("state") or {}
    if st.get("is") == "open":
        return f"{head_of(e)}: left open by its own words ({st.get('by')}), and no later held line says what became of it"
    if st.get("is") == "not known":
        return f"{head_of(e)}: told once, and no later held line says where it stands"
    return None


def first_hand(x):
    """An event or a state read on a primary page and marked right by a second reader (chain 975)."""
    ck = (x or {}).get("checked")
    return isinstance(ck, dict) and bool(ck.get("by")) and bool(re.fullmatch(r"\d{4}-\d\d-\d\d", str(ck.get("day") or "")))


def _flat(t):
    return re.sub(r"\s+", " ", t or "").strip()


def _page(u, where, errors):
    if not isinstance(u, str) or not _URL.fullmatch(u):
        errors.append(f"{where}: {u!r} is not a page's address")
    elif any(re.search(rf"(?:^|[./]){re.escape(b)}(?:/|$)", re.sub(r"^https?://", "", u)) for b in BLOCKED):
        errors.append(f"{where}: {u} is a source the tool does not read")


def validate(lst, held=None):
    """What is wrong with a year list, as lines; empty when it is sound. `held(path)` gives a held document's text and
    the addresses it cites."""
    if not isinstance(lst, dict):
        return ["the list is not an object"]
    errors = []
    if lst.get("version") != VERSION:
        errors.append(f"version is {lst.get('version')!r}, not {VERSION}")
    for k in ("key", "niche", "geography", "built", "built_from"):
        if not lst.get(k):
            errors.append(f"the list has no {k}")
    for k in ("events", "leads", "left_out", "passes", "gaps"):
        if not isinstance(lst.get(k), list):
            errors.append(f"the list's {k} is not a list")
    if errors:
        return errors
    docs = {}

    def doc(path):
        if path not in docs:
            try:
                docs[path] = held(path)
            except (OSError, ValueError) as exc:
                docs[path] = type(exc).__name__
        return docs[path]

    def stands(said, path, where):
        d = doc(path)
        if isinstance(d, str):
            errors.append(f"{where}: its document {path!r} is not held ({d})")
            return None
        if _flat(said) not in _flat(d[0]):
            errors.append(f"{where}: its words do not stand in {path}")
        return d

    seen, want = set(), []
    for i, e in enumerate(lst["events"]):
        if not isinstance(e, dict):
            errors.append(f"event {i + 1} is not an object")
            continue
        w = head_of(e, 7)
        date = str(e.get("date") or "")
        if not _DATE.fullmatch(date):
            errors.append(f"{w}: its date {e.get('date')!r} is neither YYYY-MM-DD nor YYYY-MM")
        what = str(e.get("what") or "")
        if len(what.split()) < 5 or not what.rstrip().endswith("."):
            errors.append(f"{w}: what it tells is not a sentence")
        if (date, _flat(what).lower()) in seen:
            errors.append(f"{w}: listed twice")
        seen.add((date, _flat(what).lower()))
        if e.get("kind") not in KINDS:
            errors.append(f"{w}: its kind {e.get('kind')!r} is not one of the stage's")
        if e.get("rank") not in (1, 2, 3):
            errors.append(f"{w}: its rank is not 1, 2 or 3")
        if not isinstance(e.get("parties"), str) or not isinstance(e.get("law"), bool):
            errors.append(f"{w}: it needs its parties (a string) and whether it is a law (true or false)")
        srcs = e.get("sources")
        if not isinstance(srcs, list) or not srcs:
            errors.append(f"{w}: it rests on no page")
            srcs = []
        for s in srcs:
            _page(s.get("url") if isinstance(s, dict) else s, w, errors)
            if isinstance(s, dict) and (not s.get("primary") or not isinstance(s.get("passages"), list) or not s.get("read")):
                errors.append(f"{w}: a page needs its kind of primary page, its passages (a list, empty where none is held) and where its address was read")
            if isinstance(s, dict) and s.get("retrieved") and (not re.fullmatch(r"\d{4}-\d\d-\d\d", str(s["retrieved"])) or str(s["retrieved"]) > str(lst.get("built"))):
                errors.append(f"{w}: the day a page was read ({s['retrieved']!r}) is a day, YYYY-MM-DD, not after the list was built; empty where no held document gives it")
        own = first_hand(e)
        if own:
            if not e.get("said") or not e.get("read") or not any(s.get("passages") for s in srcs if isinstance(s, dict)):
                errors.append(f"{w}: a first-hand event needs its page's words, the day read and its passages")
        elif not e.get("from") or not e.get("said") or not isinstance(e.get("told_in"), list) or e.get("from") not in (e.get("told_in") or []):
            errors.append(f"{w}: it needs the held document it was read in, that document's words, and every document that tells it")
        st = e.get("state")
        if not isinstance(st, dict) or st.get("is") not in STATES_NOW:
            errors.append(f"{w}: its present state is not one of {', '.join(STATES)}")
            st = {}
        if "checked" in st or st.get("is") == "still open":
            if not first_hand(st):
                errors.append(f"{w}: a first-hand state names the second reader who marked it right, and the day")
            for k in ("what", "pages", "said", "read"):
                if not st.get(k):
                    errors.append(f"{w}: its state needs its {k}")
            for u in st.get("pages") or []:
                _page(u, f"{w}, its state", errors)
            if st.get("is") != "final" and not _DATE.fullmatch(str(st.get("date") or "")):
                errors.append(f"{w}: its state needs its day")
            st = {"is": ""}      # the checks below are of a state read off held words
        if st.get("is") in ("final", "open") and not st.get("by"):
            errors.append(f"{w}: a state read off its own words names the word")
        if st.get("is") in ("final", "open") and st.get("by") and str(st["by"]).lower() not in what.lower():
            errors.append(f"{w}: the word {st['by']!r} its state is read off is not in its sentence")
        if st.get("is") == "followed":
            for k in ("date", "what", "from", "said", "told_in", "pages"):
                if not st.get(k):
                    errors.append(f"{w}: a later line needs its {k}")
            if _DATE.fullmatch(str(st.get("date") or "")) and _DATE.fullmatch(date) and str(st["date"])[:len(date)] < date[:len(str(st["date"]))]:
                errors.append(f"{w}: the line that follows it ({st['date']}) is earlier than it")
            for u in st.get("pages") or []:
                _page(u, f"{w}, the later line", errors)
        g = gap_of(e)
        if g:
            want.append(g)
        if held:
            d = stands(e.get("said") or "", e.get("from") or "", w) if e.get("from") and not own else None
            if d:
                told = set(d[1])
                for path in e.get("told_in") or []:
                    other = doc(path)
                    if isinstance(other, str):
                        errors.append(f"{w}: its document {path!r} is not held ({other})")
                    else:
                        told |= set(other[1])
                errors += [f"{w}: {s['url']} is not a page a document that tells it cites" for s in srcs if isinstance(s, dict) and s.get("url") not in told]
            if st.get("is") == "followed" and st.get("from") and st.get("said"):
                d2 = stands(st["said"], st["from"], f"{w}, the later line")
                if d2:
                    told2 = set(d2[1])
                    for path in st.get("told_in") or []:
                        other = doc(path)
                        told2 |= set() if isinstance(other, str) else set(other[1])
                    errors += [f"{w}, the later line: {u} is not a page a document that tells it cites" for u in st.get("pages") or [] if u not in told2]
    top = [str(g) for g in lst["gaps"]]
    for g in want:
        if g not in top:
            errors.append(f"the gap {g!r} is not in the list's gaps")
    for g in top:
        if g not in want and not g.startswith(LEAD):
            errors.append(f"the list's gap {g!r} belongs to no event")
    return errors


def held_in_repo(path, root=ROOT):
    """A held document of the repository: its text and every address in it."""
    if os.path.isabs(path) or ".." in path.replace("\\", "/").split("/"):
        raise ValueError("a held document is a path inside the repository")
    with open(os.path.join(root, path), encoding="utf-8") as f:
        text = f.read()
    return text, set(re.findall(r"https?://[^\s)>\]|]+", text))


def counts(lst):
    ev = lst.get("events") or []
    by = {s: sum(1 for e in ev if (e.get("state") or {}).get("is") == s) for s in STATES}
    return {"events": len(ev), "laws": sum(1 for e in ev if e.get("law")), "final": by["final"], "followed": by["followed"], "open": by["open"],
            "not_known": by["not known"], "with_passages": sum(1 for e in ev if any(s.get("passages") for s in e.get("sources") or [])),
            "left_out": len(lst.get("left_out") or []), "leads": sum(1 for g in lst.get("gaps") or [] if g.startswith(LEAD))}


def leads_lines(lst):
    """The list's gaps as the lines of a leads file the events stage reads (events.py --leads-file: what is expected,
    then " | " and a search): first each event whose present state is not held, then what the readers named."""
    out = [f"# {lst['niche']}: the year list's gaps, as leads for the events stage (events.py --leads-file). Built {lst['built']} by chain 950.",
           "# A lead is not a fact: an event joins the store only from a page the stage reads."]
    for e in lst.get("events") or []:
        if (e.get("state") or {}).get("is") in GAP_STATES:
            names = "; ".join(p for p in str(e.get("parties") or "").split("; ") if p)
            what = str(e["what"]).replace(" | ", ", ")
            out.append(f"What became, by today, of this event of {e['date']}: {what} | {names or what[:80]} {e['date'][:4]} latest".replace("\n", " "))
    for x in lst.get("left_out") or []:
        if str(x.get("reason") or "").startswith("no primary page"):
            out.append(f"A primary page for this event of {x['date']}, which a held report tells from a page the stage does not count as primary: {str(x['what']).replace(' | ', ', ')}")
    for g in lst.get("gaps") or []:
        if g.startswith(LEAD):
            out.append(re.sub(r"\s*\([a-z]+_try\d [ab]\)$", "", g[len(LEAD):]).replace(" | ", ", "))
    return out
