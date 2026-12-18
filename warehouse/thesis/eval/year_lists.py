"""Chain 950 (session 28003): the year list of each niche (warehouse/thesis/year_list.py, mend 3 of the diagnosis of
17 December), its events and laws, filled from what the store already holds and from nowhere else.

Energy Research Warehouse (ERW). No model call, no network. The held documents are chain 930's stored reports
(docs/state/c930/reports/<key>_try<N>.md) and, for the three niches whose events store chain 905 built, the final
packet that prints the store (docs/state/c930/packets/final/<key>.md: each event with its rank, and each page with the
passages the store held of it). For every niche this script reads, newest first:

  the packet's events    as the store held them on 14 December: date, rank, kind, sentence, pages and their passages
  each try's twelve months    "- DATE: sentence [ids]" under Timing: the sentence as it stands, the pages its ids name
  each try's Policy rows      "- DATE Agency: Title | why: ... | address": a law, a rule or an order, with its own page

and makes one list of them by the events stage's own rule of one event (events.same_event) and by one_telling below
(one order told by its number, by its agency and a name, or one event told on the same date in the same plain words):
the first telling's sentence stands, the packet's before a report's and a newer report's before an older, and every
telling's pages are kept. A line is left out, with its reason, as the stage leaves one out: no page, no primary page
(events.primary_kind), a date outside the twelve months, a sentence cut badly. A line that names a held grid beside a
figure is left out and its sentence is not written down, and no such title or passage is copied (events.register's rule).

THE PRESENT STATE of each event is then read off held words only (year_list.py says the four states):
  final       its own words say the act is done: completed, shipped its first cargo, denied, issued, signed. A law, a
              rule or an order is final where its words say it was made, and open where it is proposed, in draft,
              under appeal or only applied for
  followed    a later held line of a fitting kind names the same matter (one order, bill or notice number; or a company
              and one more name in common; or three names in common): the latest such line is the state. The pair is
              made by rule and listed in the gaps page for a reader to confirm
  open        its own words leave it open (proposed, will acquire, a final investment decision, force majeure) and
              nothing held follows it: a gap
  not known   neither: a gap
A kind and a state read off words are this chain's reading by rule, not a reader's judgment; the words they were read
off are kept beside them. One reader's pass was then made by hand (lists/events/by_hand.json, each entry with its
reason): two held lines no rule is sure of are one event, and a pair the rule of one matter made does not hold. The
day a page was read is the day a held document gives (a report's "read 15 December 2026", the day a packet says the
stage found its events), or empty: nothing was fetched to build a list. The events and laws a reader of the last judged try named as missing, or as told only to
their start, are gaps of the niche and leads for the events stage (chain 945's codes EVENT, LAW and STALE, in
docs/state/c950/event_faults_c945.json). Each list's gaps are also written as a leads file the stage reads.

    python warehouse/thesis/eval/year_lists.py                # the table of what each list holds and lacks
    python warehouse/thesis/eval/year_lists.py --write        # the nine lists, their leads files, docs/state/c950/year_gaps.md
    python warehouse/thesis/eval/year_lists.py --check        # validate the lists on disk against the held documents

Exit 0; 1 when a list does not validate.
"""

import argparse
import datetime as dt
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
PACKETS = os.path.join(REPO, "docs", "state", "c930", "packets", "final")
FAULTS = os.path.join(REPO, "docs", "state", "c950", "event_faults_c945.json")
GAPS_DOC = os.path.join(REPO, "docs", "state", "c950", "year_gaps.md")
BUILT = "2026-12-18"
TODAY = dt.date(2026, 12, 18)
KEYS = ("lng", "queue", "ev", "rng", "geo", "pellets", "uranium", "tc", "curt")      # LNG first, then the six with no events store, then the two that have one
NO_STORE = ("queue", "ev", "rng", "geo", "pellets", "uranium")      # the six niches chain 905 gave no events store
NUMBER = {"lng": "01", "queue": "02", "ev": "03", "rng": "04", "geo": "05", "tc": "06", "curt": "07", "pellets": "08", "uranium": "09"}
FOUND_BY = "chain 950, from the documents chain 930 stored"


def _load(name, path):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


yl = _load("erw_thesis_year_list_c", os.path.join(HERE, "..", "year_list.py"))
bl = _load("erw_thesis_company_lists_c", os.path.join(HERE, "company_lists.py"))      # the tries, a report's pages by id, a company named in a line
ev = _load("erw_thesis_events", os.path.join(HERE, "..", "events.py"))      # the stage's own rules: one event, a primary page, the twelve months
K = yl.KINDS
LAW_KINDS = (K[5], K[6])

# a kind read off a line's words, the first rule that fits; a line no rule fits is "other"
KIND_RULES = [
    (K[10], r"\bfire\b|ruptur|explosion|\boutage|\battack\b|force majeure|bankrupt|chapter 11|\bclosure\b|shut down|impairment|in default|suspended|halted"),
    (K[3], r"initial public offering|\bIPO\b|began trading|listed on|\blisting\b|registration statement|\bS-1\b|went public|delist"),
    (K[4], r"\bacquir|\bmerger\b|\bmerged?\b|purchase of\b|\bbought\b|to buy\b|take[- ]private|for (?:potential )?sale|\bsold (?:its|a|the)\b|sale of (?:its|a|the)\b"),
    (K[6], r"signed into law|\bAct\b|Public Law|\bH\.R\.|\bbill\b|\btariffs?\b(?! revisions)|tax credit|\b45[A-Z]\b|\b30C\b|Notice 20\d\d|Treasury|Internal Revenue|\bIRS\b|"
           r"Renewable Fuel Standard|final rule|\bregulation\b|\bRegulation\b"),
    (K[5], r"\bFERC\b|Federal Energy Regulatory Commission|\bCommission\b|\bcourt\b|\bCourt\b|Circuit|tribunal|arbitration|Order No\.|\border\b|\bOrder\b|\bruled\b|\bruling\b|"
           r"Department of Energy (?:issued|authorized|granted|extended)|\bEPA\b|\bNRC\b|[Gg]overnor|Administration issued"),
    (K[8], r"licen[cs]e|\bpermit(?:s|ted)?\b"),
    (K[7], r"market design|\bEDAM\b|\bWEIM\b|Markets\+|tariff revisions|\b[Cc]luster\b|interconnection process|went live|go-live|capacity market|[Dd]ay-[Aa]head [Mm]arket"),
    (K[2], r"\bround\b|Series [A-G]\b|\braised\b|\bfinancing\b|financial close|credit facility|term loan|[Ss]enior (?:[Ss]ecured )?[Nn]otes|notes due|project finance|\boffering of\b"),
    (K[1], r"\bloan\b|guarantee|\baward(?:ed|s)?\b|\bgrant\b|funding opportunity|\bselected\b|\bprogramme\b|\bprogram\b"),
    (K[0], r"sales? and purchase agreement|\bSPA\b|offtake|agreed to (?:buy|sell|supply|purchase)|supply agreement|\bcontract(?:ed)?\b|power purchase|\bagreements?\b"),
    (K[9], r"final investment decision|began (?:commercial )?operat|commercial operation|first (?:cargo|LNG|power|production)|\bcompleted\b|commission(?:ed|ing)|broke ground|"
           r"\bconstruction\b|start-?up|\brestart|came online|in service|began operating"),
    (K[11], r"\brecord\b|highest|lowest|\bpublished\b|\bedition\b|\breported\b|\bguidance\b|\bcount\b"),
]
POLICY_KINDS = (K[1], K[5], K[6], K[7], K[8])

# the present state, read off an event's own words: done for good, left open, or done as an act
DONE = (r"\bcompleted\b|shipped its first cargo|began commercial operations?|achieved first|\bdenied\b|\brejected\b|\bdismissed\b|\bupheld\b|\bvacat\w+|\bwithdrew\b|\bwithdrawn\b|"
        r"\bterminated\b|\bcancell?ed\b|emerged from|signed into law|\benacted\b|became law|formally adopted|closed its investigation|\bacquired\b")
OPEN = (r"\bpropos\w+|\bwill (?:officially )?(?:acquire|sell|build|begin|start|retire|become|join|appeal|take over)\b|conditional commitment|non-binding|award negotiations|\bplans? to\b|\bplanned\b|\bexpects? to\b|expected to|\bintends? to\b|"
        r"agreed to (?:acquire|buy|sell|merge)|agreement to (?:acquire|buy|sell|merge)|launched a process|\bpending\b|subject to|"
        r"filed (?:for|an application|a petition|suit|a complaint)|applied for|[Nn]otice of [Pp]roposed [Rr]ulemaking|\bdraft\b|force majeure|\bsuspended\b|\bpaused\b|\bdelay\w*|"
        r"\bpostpon\w+|under construction|began construction|broke ground|final investment decision|\bscheduled\b|could take|\bappeal\w*|\bchalleng\w+|\binvestigation\b|"
        r"offer(?:ed)? to (?:buy|acquire)|letter of intent|memorandum of understanding|in default|\blowered its\b|is set to|\banticipated\b|\brecommended\b|"
        r"\bdamaged\b|\bruptured\b|\battack\b|\bdeadline\b|\binterim\b|\bstayed\b|\bremand\w*|\bintroduced\b|passed the (?:House|Senate)")
ACT = (r"\bannounced\b|\bsigned\b|entered into|\bissued\b|\bgranted\b|\bauthoriz\w+|\bapproved\b|\baccepted\b|\bextended\b|\bpublished\b|\breported\b|\braised\b|\bappointed\b|"
       r"\bnamed\b|\bbecame\b|\bsucceed\w+|\bfound\b|\bruled\b|\bawarded\b|\bvoted\b|\bpriced\b|\bclosed\b|\bbegan\b|\bopened\b|\bjoined\b|\bselected\b|\bheld\b|\badopted\b|"
       r"\bAmending\b|\bGranting\b|\bOrder\b|\bRegulation\b|\bNotice\b|\bRule\b|\bAct\b|\bamendment\b|\bsignature\b|\bsaid\b|\bexported\b|\bproduced\b|\bexecuted\b|"
       r"\bdeclared\b|\bbrought\b|\bentered\b|\bset\b|\breleased\b|\btook\b|\bchose\b|\bshipped\b|\bfiled\b|\bsurpassed\b|\breorganized\b|\bagreed\b|\badded\b|\bretires?\b|"
       r"\blowered\b|\blaunched\b|\bstates\b|\btold\b|\brose\b|\bhad\b|\bsent\b|\bmakes\b|\bDecision\b|\bCredit\b|\bAmendment\b")

_STRONG = re.compile(r"(?:Order No\.? ?|H\.R\. ?|Public Law |Notice |Docket No\.? ?|Section )(\d+(?:[-.]?\w+)*)")
_TOKEN = re.compile(r"\b[A-Z][A-Za-z0-9&'+-]*\b|\b[A-Za-z]+\d\w*\b")
_STOP = set("""the a an of for and in on at to from by with its it this that these those january february march april may june july august september october november december
lng rng us usa united states america american department energy federal commission regulatory order no notice section act public law rule final new first second third
phase train trains stage unit units project projects terminal facility expansion program programme inc llc corp corporation company co lp ltd plc group holdings partners
alabama alaska arizona arkansas california colorado connecticut delaware florida georgia hawaii idaho illinois indiana iowa kansas kentucky louisiana maine maryland massachusetts
michigan minnesota mississippi missouri montana nebraska nevada hampshire jersey mexico york carolina dakota ohio oklahoma oregon pennsylvania rhode tennessee texas utah vermont
virginia washington wisconsin wyoming north south west east gulf coast county parish city europe european asia asian eu uk japan korea china russia russian qatari
usd bcf mtpa mw gw mwh twh mmcf million billion per year years month months quarter annual
long term long-term authorization export exports liquefied natural gas non non-free free trade agreement nations countries amending granting application applications intent prepare
environmental impact statement proposed request requesting comments scoping period issues doe hgeo fecm docket partially vacating blanket office hydrocarbons geothermal
with after under following their two three four five six seven eight nine ten""".split())
# a law, a rule or an order: what leaves it open as a proposal, what says it is made, and what leaves it open as an application
LAW_PROPOSED = (r"\bto propose\b|\bproposes\b|[Nn]otice of [Pp]roposed|\(proposed rule\)|\b[Pp]roposed (?:rule|regulations?|modification|rulemaking)\b|\bNOPR\b|\bdraft\b|\bpending\b|"
                r"\bappeal\w*|\bstayed\b|\bremand\w*|\binterim\b|\bintroduced\b|passed the (?:House|Senate)|\bbill\b|\bpetitions?\b")
LAW_MADE = (r"\bissued\b|\bgranted\b|\bauthorized\b|\bapproved\b|\baccepted\b|\badopted\b|\bextended\b|Order Granting|Order Amending|\bOrder No\.|\bOrder on\b|[Ff]inal rule|\bset the\b|"
            r"\breleased\b|\bDecision\b|\bruled\b|\bawarded\b|\bPublic Law\b|\bAmendment to\b")
LAW_ASKED = r"\b[Aa]pplications?\b|Notice of Intent|Scoping Period|Request(?:ing)? (?:for )?Comments|\bfiled\b"


_MONTHS = {m: i + 1 for i, m in enumerate("January February March April May June July August September October November December".split())}


def read_days(text):
    """The day a stored report says it read each page, {address: YYYY-MM-DD}, from its numbered sources
    ("- S101 (web, read 15 December 2026): title address")."""
    out = {}
    for m in re.finditer(r"^- S\d+ \(web, read (\d{1,2}) ([A-Z][a-z]+) (\d{4})\): .*?(https?://\S+)\s*$", text, re.M):
        if m.group(2) in _MONTHS:
            out.setdefault(m.group(4), f"{m.group(3)}-{_MONTHS[m.group(2)]:02d}-{int(m.group(1)):02d}")
    return out


def packet_of(key):
    """The store's events as a final packet prints them, and the packet's pages: ([{date, rank, kind, what, ids}], {id: {title, url, passages}}, path)."""
    path = os.path.join(PACKETS, f"{key}.md")
    if not os.path.exists(path):
        return [], {}, ""
    text = open(path, encoding="utf-8").read()
    rel = os.path.relpath(path, REPO).replace("\\", "/")
    i = text.find("\nThe year's events (")
    if i < 0:
        return [], {}, rel
    rows = []
    for line in text[i + 1:].split("\n")[1:]:
        if not line.startswith("- "):
            break
        m = re.match(r"- (\d{4}-\d\d(?:-\d\d)?) \| rank ([123]) \| ([^|]+) \| (.+?) \[((?:[SE]\d+(?:, )?)+)\]", line)
        if m:
            rows.append({"date": m.group(1), "rank": int(m.group(2)), "kind": m.group(3).strip(), "what": m.group(4).strip(), "ids": m.group(5).split(", ")})
    j = text.find("\nNumbered web sources", i)
    k = text.find("\nWarehouse sources", j)
    pages = {}
    if j >= 0:
        block = text[j:k if k > j else len(text)]
        parts = re.split(r"\n(S\d+) \| ", block)
        for sid, body in zip(parts[1::2], parts[2::2]):
            m = re.search(r" \| (https?://\S+)(?: \| cited: (.*))?", body, re.S)
            if m:
                pages[sid] = {"title": body[:m.start()].strip(), "url": m.group(1), "passages": [p.strip() for p in (m.group(2) or "").split(" | ") if p.strip()]}
    return rows, pages, rel


def held_figure(text):
    """A held grid named beside a figure, by the stage's own rule (events.register): such a sentence is never offered to a
    writer, and this list does not write it down. A name's own number (Order No. 2023, Cycle 1) is no figure."""
    return bool(ev._HELD_NAME.search(text or "") and re.search(r"\d", ev._NAME_NUMBER.sub("", text or "")))


def held_page(url, title=""):
    """A held grid's own page whose address or title carries a figure (events.register does not make it a reference)."""
    return bool(ev._HELD_HOST.search(ev.host_of(url)) and re.search(r"\d{3}", url.split("/", 3)[-1] + " " + (title or "")))


def kind_of(text, only=None):
    for kind, rx in KIND_RULES:
        if (only is None or kind in only) and re.search(rx, text):
            return kind
    return None


def own_state(what, law=False):
    """The state an event's own words give: ("final", word), ("open", word) or None. A law, a rule or an order is open
    where it is proposed, in draft or under appeal, or where it is only applied for; an order that moves a project's
    deadline is itself made."""
    for state, rx in ((("final", DONE), ("open", LAW_PROPOSED), ("final", LAW_MADE), ("open", LAW_ASKED), ("final", ACT)) if law else (("final", DONE), ("open", OPEN), ("final", ACT))):
        m = re.search(rx, what)
        if m:
            return state, m.group(0)
    return None


def named(what, company, shared=()):
    """Whether a sentence names a company of the niche's list: by a word of its name that is its own (not a word of the
    trade, a state or a word another company of the niche shares), and not where that word names a parish or a county
    (Cameron Parish is not Cameron LNG); a company with no such word is named only by its whole name."""
    keys = [k for k in bl.money.keys_of(company) if k.lower() not in bl._COMMON and k.lower() not in shared and k.lower() not in _STOP]
    if keys:
        return any(re.search(rf"\b{re.escape(k)}\b(?! (?:Parish|County|Bay|Island)\b)", what) for k in keys)
    plain = re.sub(r"\s*\([^)]*\)", "", company)
    plain = re.sub(r",?\s+(?:Inc|LLC|L\.L\.C|L\.P|LP|Ltd|Corp|Corporation|SE|AG)\.?$", "", plain).strip()
    return bool(re.search(rf"\b{re.escape(plain)}\b", what))


def shared_words(companies):
    words = [k.lower() for c in companies for k in set(bl.money.keys_of(c))]
    return {w for w in words if words.count(w) > 1}


def names_in(what, companies, shared=(), actor=""):
    """The names a sentence turns on: (the companies of the niche's list it names and the name it opens with, its other
    name words, its order, bill and notice numbers)."""
    who = {c for c in companies if named(what, c, shared)}
    who = who or ({actor} if actor else set())      # the name it opens with stands for a company only where the list names none (QatarEnergy)
    taken = {w.lower() for c in who for w in re.findall(r"[A-Za-z0-9&+]+", c)}
    words = {re.sub(r"'s$", "", w.lower()) for w in _TOKEN.findall(what)}
    words = {w for w in words if len(w) >= 3 and w not in _STOP and w not in taken and w not in shared and not re.fullmatch(r"\d+", w)}
    return who, words, set(_STRONG.findall(what))


def same_matter(a, b):
    """Two lines on one matter: an order, bill or notice number in common; or a company in common and one more name in
    common; or three names in common that are no company's."""
    return bool(a[2] & b[2]) or (bool(a[0] & b[0]) and len(a[0] & b[0]) + len(a[1] & b[1]) >= 2) or len(a[1] & b[1]) >= 3


_PLAIN = set("""that this with from which were have been will would their there under over more than into after before about also said says each such when where while what
whose within between among through during against other first second third largest total nearly approximately about million billion percent year years company companies""".split())


def content_words(what, companies=(), shared=()):
    """A sentence's plain words of four letters or more, a plural's s taken off: not a word of a company's name, of the
    niche's own name, or of every sentence."""
    taken = {w.lower() for c in companies for w in re.findall(r"[A-Za-z]+", c)}
    words = {re.sub(r"(?:'s|s)$", "", w.lower()) for w in re.findall(r"[A-Za-z][A-Za-z']{3,}", what)}
    return {w for w in words if len(w) >= 4 and w not in _PLAIN and w not in taken and w not in shared and w + "s" not in shared}


def same_party(a, b):
    """A party in common: the same name, or one the initials of the other (EPA, Environmental Protection Agency)."""
    pa, pb = ([x.strip() for x in p.split(";") if x.strip()] for p in (a, b))
    short = lambda n: "".join(w[0] for w in re.findall(r"[A-Z][a-z]+", n))
    return any(x.lower() == y.lower() or x == short(y) or y == short(x) for x in pa for y in pb)


def one_telling(a, b, companies=(), shared=()):
    """Two tellings of one event that the stage's rule keeps apart because one gives a figure the other does not: the
    same day, a page in common and either the same kind or the same matter by its names; or the same day, both a law,
    rule or order, and an order or notice number in common. One page can tell two events of one day (a quarter's
    release): they stay two."""
    n = min(len(a["date"]), len(b["date"]))
    if a["date"][:n] != b["date"][:n]:
        return False
    na, nb = names_in(a["what"], companies, shared), names_in(b["what"], companies, shared)
    if a["law"] and b["law"] and (set(_STRONG.findall(a["what"] + " " + a["said"])) & set(_STRONG.findall(b["what"] + " " + b["said"]))
                                  or (same_party(a["parties"], b["parties"]) and na[1] & nb[1])):
        return True      # one rule told by its title and by a sentence: the same agency, the same day or month, a name in common
    # one event told in two sections of a report, or by two reports: the same date as written, no two different companies, no name
    # of its own on each side (Revolution Wind, Empire Wind), and three plain words in common that are no party's name
    who_a, who_b = ({c for c in companies if named(x["what"], c, shared)} for x in (a, b))
    actors = list(companies) + [x for e in (a, b) for x in e["parties"].split(";")] + ["Federal Energy Regulatory Commission Department Agency Administration Bureau Office Service Court"]
    if (a["date"] == b["date"] and (who_a & who_b or not who_a or not who_b) and (na[1] <= nb[1] or nb[1] <= na[1])
            and len(content_words(a["what"], actors, shared) & content_words(b["what"], actors, shared)) >= 3):
        return True
    if len(a["date"]) != 10 or len(b["date"]) != 10:
        return False
    if {s["url"] for s in a["sources"]} & {s["url"] for s in b["sources"]}:
        if a["kind"] == b["kind"] or same_matter(na, nb) or ev.quantities(a["what"]) & ev.quantities(b["what"]):
            return True
    return False


# the kinds a later line must be of to say what became of an event: a project's money and its building, a law's steps,
# a deal's steps, a failure and the restart after it; any other kind is followed only by its own
_GROUPS = [{K[2], K[9]}, {K[5], K[6], K[7], K[8]}, {K[3], K[4]}, {K[10], K[9]}]


def can_follow(a_kind, b_kind):
    return a_kind == b_kind or any(a_kind in g and b_kind in g for g in _GROUPS)


def later(a, b):
    """Is date a strictly later than date b (a month alone is later than a day only when the month is later)?"""
    n = min(len(a), len(b))
    return a[:n] > b[:n]


def actor_of(what, agency=""):
    """The name a sentence opens with, as a party: none for a title, a preposition or a number."""
    if agency:
        return agency
    first = re.split(r"'s\b", ev.opens_with(what))[0].strip()
    return "" if not first or first.split()[0].lower() in _STOP or len(first) < 3 else first


def parties_of(what, agency, companies, shared=()):
    names = [actor_of(what, agency)] + [c for c in companies if named(what, c, shared)]
    out = []
    for n in names:
        if n and not any(n.lower() in o.lower() or o.lower() in n.lower() for o in out):
            out.append(n)
    return "; ".join(out)


def candidates(key, ts, companies):
    """Every held line of the niche's year, newest telling first, each as an event in the store's form with what this list adds."""
    out = []
    rows, pages, ppath = packet_of(key)
    # the day the stage read its pages, as the packet says it ("found by the events stage on 2026-12-14. Each line was read on the primary page it cites")
    stage = re.search(r"found by the events stage on (\d{4}-\d\d-\d\d)\)?\. Each line was read on the primary page it cites", open(os.path.join(REPO, ppath), encoding="utf-8").read()) if ppath else None
    for row in rows:
        srcs = [dict(pages[i], read=f"the events store's passages, as {ppath} prints them", retrieved=stage.group(1) if stage else "") for i in row["ids"] if i in pages]
        out.append({"date": row["date"], "what": row["what"], "kind": row["kind"] if row["kind"] in K else "other", "rank": row["rank"], "law": row["kind"] in LAW_KINDS,
                    "agency": "", "srcs": srcs, "from": ppath, "said": row["what"]})
    for path, rep, _ in reversed(ts):
        by = {s["id"]: s for s in rep.get("sources") or []}
        days = read_days(open(os.path.join(REPO, path), encoding="utf-8").read())      # the day the report says it read each page
        for c in rep["timing"]["changed"]:
            what = re.sub(r"\s+", " ", c["text"]["text"]).strip()
            srcs = [{"title": by[i].get("title") or "", "url": by[i]["url"], "passages": [], "read": f"cited by {path}; its passage is not held here", "retrieved": days.get(by[i]["url"], "")}
                    for i in c["text"].get("sources") or [] if i in by and by[i].get("url")]
            kind = kind_of(what) or "other"
            out.append({"date": c["date"], "what": what, "kind": kind, "rank": 3, "law": kind in LAW_KINDS, "agency": "", "srcs": srcs, "from": path, "said": what})
        for a in (rep["policy"] or {}).get("actions") or []:
            title, why, agency = (re.sub(r"\s+", " ", str(a.get(k) or "")).strip() for k in ("title", "why", "agency"))
            if not title:
                continue
            what = f"{title} ({agency})" + (f": {why}" if why else "")
            own = re.search(r"https?://\S+", str(a.get("url") or ""))      # the row's own address; ids printed after it name more pages
            ids = list(a.get("sources") or []) + re.findall(r"\b[SE]\d+\b", str(a.get("url") or "")[own.end():] if own else "")
            urls = ([own.group(0)] if own else []) + [by[i]["url"] for i in ids if i in by and by[i].get("url")]
            srcs = [{"title": title if own and u == own.group(0) else (next((x.get("title") or "" for x in by.values() if x.get("url") == u), "")), "url": u, "passages": [],
                     "read": f"cited by {path}; its passage is not held here", "retrieved": days.get(u, "")} for u in dict.fromkeys(urls)]
            said = f"{a.get('date')} {agency}: {title}" + (f" | why: {why}" if why else "")
            out.append({"date": str(a.get("date") or ""), "what": what if what.endswith(".") else what + ".", "kind": kind_of(f"{agency} {title} {why}", POLICY_KINDS) or K[5], "rank": 3,
                        "law": True, "agency": agency, "srcs": srcs, "from": path, "said": said})
    return out


HAND = os.path.join(yl.LISTS, "by_hand.json")      # a reader's pass, written by hand: which held lines are one event, which pairs are not one matter


def by_hand(key, path=None):
    """The entries of the hand-written file for one niche: (same, not_one_matter)."""
    path = path or HAND
    if not os.path.exists(path):
        return [], []
    d = json.load(open(path, encoding="utf-8"))
    return [x for x in d.get("same") or [] if x["key"] == key], [x for x in d.get("not_one_matter") or [] if x["key"] == key]


def the_one(events, name, what):
    """The one event a hand-written entry names by its date and the words it opens with; an entry that names none or two
    stops the build, so that an entry never outlives the list it was written for."""
    got = [e for e in events if e["date"] == name[0] and e["what"].startswith(name[1])]
    if len(got) != 1:
        raise ValueError(f"by_hand.json, {what}: {name[0]} {name[1]!r} names {len(got)} events, not one")
    return got[0]


def build(key, faults, hand=None):
    ts = bl.tries(key)
    clist = bl.cl.load(key) or {"companies": []}
    companies = [c["name"] for c in clist["companies"]]
    shared = shared_words(companies) | {w.lower() for w in re.findall(r"[A-Za-z]+", ts[-1][1]["niche"])}      # a word of the niche's own name tells no two lines apart
    events, left = [], []
    for c in candidates(key, ts, companies):
        what = ev.tidy_cut(c["what"])
        what = what if what.endswith(".") else what + "."

        def no(reason):
            left.append({"date": c["date"], "what": what, "reason": reason, "pages": [s["url"] for s in c["srcs"]][:4], "found_by": FOUND_BY, "day": BUILT, "from": c["from"]})

        if held_figure(what) or held_figure(c["said"]):
            left.append({"date": c["date"], "what": "(not written down: the line names a held grid beside a figure)", "reason": "a held grid's figure: the stage offers no such line",
                         "pages": [], "found_by": FOUND_BY, "day": BUILT, "from": c["from"]})
            continue
        c["srcs"] = [s for s in c["srcs"] if not held_page(s["url"], s["title"])]
        if not re.fullmatch(r"\d{4}-\d\d(?:-\d\d)?", c["date"]):
            no(f"its date {c['date']!r} is neither a day nor a month")
            continue
        if not ev.in_span(c["date"], TODAY):
            no(f"its date {c['date']} is outside the twelve months to {BUILT}")
            continue
        if len(what.split()) < 5 or not ev.whole_sentence(what):
            no("its sentence is cut")
            continue
        if not c["srcs"]:
            no("it cites no page")
            continue
        parties = parties_of(what, c["agency"], companies, shared)
        # a title or a passage that names a held grid beside a figure is not copied into the list (the stage's rule for a sentence, kept here for every string)
        srcs = [{"url": s["url"], "title": "" if held_figure(s["title"]) else s["title"], "page_age": "", "passages": [x for x in s["passages"] if not held_figure(x)],
                 "read": s["read"] if not s["passages"] or any(not held_figure(x) for x in s["passages"]) else f"cited by {c['from']}; its passage names a held grid beside a figure and is not held here",
                 "retrieved": s.get("retrieved") or "", "primary": ev.primary_kind(s["url"], parties)} for s in c["srcs"]]
        srcs = [s for s in srcs if s["primary"]]
        if not srcs:
            no("no primary page among " + ", ".join(sorted({ev.host_of(s["url"]) for s in c["srcs"]})[:4]))
            continue
        e = {"date": c["date"], "what": what, "kind": c["kind"], "rank": c["rank"], "parties": parties, "sources": srcs, "found_by": FOUND_BY, "lead": "", "day": BUILT,
             "law": c["law"], "from": c["from"], "said": c["said"], "told_in": [c["from"]]}
        old = next((o for o in events if ev.same_event(o, e) or one_telling(o, e, companies, shared)), None)
        if old is None:
            events.append(e)
            continue
        have = {s["url"] for s in old["sources"]}      # as events.add_event: the pages join the line already held, the fuller date and the better rank stand
        old["sources"] += [s for s in e["sources"] if s["url"] not in have]
        old["rank"] = min(old["rank"], e["rank"])
        if len(e["date"]) > len(old["date"]):
            old["date"] = e["date"]
        old["law"] = old["law"] or e["law"]
        if e["from"] not in old["told_in"]:
            old["told_in"].append(e["from"])
    # a reader's pass, by hand: two tellings no rule is sure of are one event (the first sentence and its date stand)
    same, apart = by_hand(key) if hand is None else hand
    applied, joined = [], []
    for x in same:
        keep, join = the_one(events, x["keep"], "same"), the_one(events, x["join"], "same")
        have = {s["url"] for s in keep["sources"]}
        keep["sources"] += [s for s in join["sources"] if s["url"] not in have]
        keep["rank"], keep["law"] = min(keep["rank"], join["rank"]), keep["law"] or join["law"]
        keep["told_in"] += [t for t in join["told_in"] if t not in keep["told_in"]]
        events.remove(join)
        joined.append(join)
        applied.append({"same": x["keep"], "joined": x["join"], "why": x["why"]})
    undone = set()
    for x in apart:
        undone.add((id(the_one(events, x["event"], "not_one_matter")), id(the_one(events, x["later"], "not_one_matter"))))
        applied.append({"not_one_matter": x["event"], "later": x["later"], "why": x["why"]})
    # the present state of each: its own words, else the latest later held line on the same matter
    names = [names_in(e["what"], companies, shared, "" if e["law"] else actor_of(e["what"])) for e in events]
    for i, e in enumerate(events):
        own = own_state(e["what"], e["law"])
        after = [(o["date"], j) for j, o in enumerate(events) if j != i and later(o["date"], e["date"]) and can_follow(e["kind"], o["kind"]) and same_matter(names[i], names[j])
                 and (id(e), id(o)) not in undone]
        if own and own[0] == "final":
            e["state"] = {"is": "final", "by": own[1]}
        elif after:
            o = events[max(after)[1]]
            e["state"] = {"is": "followed", "date": o["date"], "what": o["what"], "from": o["from"], "said": o["said"], "told_in": list(o["told_in"]), "pages": [s["url"] for s in o["sources"]]}
        elif own:
            e["state"] = {"is": "open", "by": own[1]}
        else:
            e["state"] = {"is": "not known"}
    # a line left out once is listed once, and not at all where the list holds the same event from another document
    head = lambda d, w: (d, " ".join(re.findall(r"[a-z0-9]+", w.lower())[:8]))
    seen, once = {head(e["date"], e["what"]) for e in events + joined} | {head(e["date"], e["said"].split(": ", 1)[-1]) for e in events + joined}, []
    for x in left:
        h = head(x["date"], x["what"])
        if h not in seen:
            seen.add(h)
            once.append(x)
    left = once
    events.sort(key=lambda e: (e["rank"], [-ord(ch) for ch in e["date"]]))
    gaps = [g for e in events for g in [yl.gap_of(e)] if g]
    judged = sorted({f["verdict"].split("_verdict_")[0] for f in faults if f["verdict"].startswith(key + "_try")})
    for f in faults:
        if judged and f["verdict"].startswith(judged[-1] + "_verdict_") and not held_figure(f["about"]):
            gaps.append(f"{yl.LEAD}{f['about']} ({f['verdict'].replace('_verdict_', ' ')})")
    packet = packet_of(key)[2]
    return {"version": yl.VERSION, "key": key, "niche": ts[-1][1]["niche"], "geography": "United States", "built": BUILT,
            "built_from": ([packet] if packet and packet_of(key)[0] else []) + [t[0] for t in ts] + ["docs/state/c950/event_faults_c945.json"],
            "events": events, "leads": [], "left_out": left, "passes": [], "gaps": gaps, "by_hand": applied}


def build_all():
    faults = json.load(open(FAULTS, encoding="utf-8"))
    return {k: build(k, faults) for k in KEYS}


def table(lists):
    head = ["Niche", "Events", "of them laws, rules, orders", "With the page's passages", "State: final", "followed", "Gaps: open", "not known", "Readers' leads", "Left out"]
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    tot = {}
    for k, lst in lists.items():
        n = yl.counts(lst)
        for a, b in n.items():
            tot[a] = tot.get(a, 0) + b
        lines.append(f"| {NUMBER[k]} {lst['niche']}{'' if k in NO_STORE else ' (has an events store)'} | {n['events']} | {n['laws']} | {n['with_passages']} | {n['final']} | {n['followed']} | "
                     f"{n['open']} | {n['not_known']} | {n['leads']} | {n['left_out']} |")
    lines.append(f"| **All nine** | **{tot['events']}** | **{tot['laws']}** | **{tot['with_passages']}** | **{tot['final']}** | **{tot['followed']}** | **{tot['open']}** | "
                 f"**{tot['not_known']}** | **{tot['leads']}** | **{tot['left_out']}** |")
    return "\n".join(lines)


def gaps_doc(lists):
    out = ["# The year lists' gaps, by niche (chain 950, session 28003)", "",
           "Written by `warehouse/thesis/eval/year_lists.py --write`. Each list is `warehouse/thesis/lists/events/<key>.json`, in the events store's own form;",
           "its schema and validator are `warehouse/thesis/year_list.py`. A gap is an event whose present state no held line gives: its own words leave it open,",
           "or it was told once. A reader's line is a lead. Each niche's gaps are also `warehouse/thesis/lists/events/<key>_leads.txt`, a leads file for",
           "`events.py --leads-file`. The niches come in the order of the work: LNG, the six with no events store, then the two that have one.", "", table(lists), ""]
    for k, lst in lists.items():
        out += [f"## {NUMBER[k]} {lst['niche']} (`{k}.json`)", ""]
        opens = [yl.gap_of(e) for e in lst["events"] if e["state"]["is"] == "open"]
        unknown = [yl.gap_of(e) for e in lst["events"] if e["state"]["is"] == "not known"]
        leads = [g[len(yl.LEAD):] for g in lst["gaps"] if g.startswith(yl.LEAD)]
        followed = [f"{yl.head_of(e)} -> {yl.head_of(e['state'])}" for e in lst["events"] if e["state"]["is"] == "followed"]
        hand = [(f"one event: {x['same'][0]} {x['same'][1]} = {x['joined'][0]} {x['joined'][1]} ({x['why']})" if "same" in x else
                 f"not one matter: {x['not_one_matter'][0]} {x['not_one_matter'][1]} -/-> {x['later'][0]} {x['later'][1]} ({x['why']})") for x in lst.get("by_hand") or []]
        for title, rows in (("Left open by its own words, nothing held after it", opens), ("Told once, nothing held after it", unknown),
                            ("Followed by a later held line on the same matter, paired by rule and kept by a reader's pass of 18 December (not counted as a gap)", followed),
                            ("By hand, a reader's pass of 18 December (`by_hand.json`)", hand),
                            ("What a reader of the last judged try named as missing or told only to its start (leads)", leads)):
            if rows:
                out += [f"**{title} ({len(rows)}).**", ""] + [f"- {g}" for g in rows] + [""]
        if lst["left_out"]:
            out += [f"**Left out of the list ({len(lst['left_out'])}).**", ""] + [f"- {x['date']} {' '.join(x['what'].split()[:12]).rstrip('.,;:')}: {x['reason']} ({os.path.basename(x['from'])[:-3]})"
                                                                              for x in lst["left_out"]] + [""]
    return "\n".join(out)


def check(lists):
    bad = 0
    for k, lst in lists.items():
        errors = yl.validate(lst, held=yl.held_in_repo)
        bad += len(errors)
        for e in errors:
            sys.stderr.write(f"{k}: {e}\n")
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--write", action="store_true", help="write the nine lists, their leads files and the gaps document")
    ap.add_argument("--check", action="store_true", help="validate the lists on disk, not the lists as built")
    args = ap.parse_args()
    lists = {k: yl.load(k) for k in KEYS} if args.check else build_all()
    if args.check and any(v is None for v in lists.values()):
        sys.stderr.write("a list is not on disk: " + ", ".join(k for k, v in lists.items() if v is None) + "\n")
        return 1
    bad = check(lists)
    sys.stdout.write(table(lists) + "\n")
    if bad:
        sys.stderr.write(f"{bad} thing(s) wrong; nothing written\n")
        return 1
    if args.write:
        for k, lst in lists.items():
            yl.save(lst)
            with open(os.path.join(yl.LISTS, f"{k}_leads.txt"), "w", encoding="utf-8", newline="\n") as f:
                f.write("\n".join(yl.leads_lines(lst)) + "\n")
        with open(GAPS_DOC, "w", encoding="utf-8", newline="\n") as f:
            f.write(gaps_doc(lists) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
