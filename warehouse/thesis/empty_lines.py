"""Chain 950 (session 28000), mend 2 of docs/reviews/thesis-diagnosis-2026-12-17.md: the lines of a finished report that
say nothing are taken out in code, before a reader sees them.

Energy Research Warehouse (ERW). No model call, no network, no write. Chain 930's 64 verdicts named a line that says
nothing in 62 and held the score down for it in 46; one more instruction to the writer did not end it, so the lines are
found by rule. Three kinds go, and no other:

  1. A line that only counts its table: a lead sentence whose subject is the rows themselves ("The companies are six
     listed owners ..., four jointly owned terminals ...") or that points at the list under it ("the list below holds
     the year's orders"). A sentence with a sum of money, a share or a physical quantity in it says something, and stays.
  2. A Policy line with no link to the niche: neither its title nor its why names a word of the niche's own name, of a
     sub-segment or of a term the report defines, nor a company or an asset of the Companies table. A why line that is
     its title again is taken off its line; the line stays (counted apart, as "why is its title").
  3. A second telling of one event: a Policy line with no words of its own for an act the last twelve months already
     tell (the title alone, or a why line the twelve months' sentence already holds), the second of two Policy lines
     for one document, and the shorter of two lines of the twelve months for one act. The twelve months keep every
     event: a reader looks there for the year (chain 930, LNG try 5 reader a, fault 5).

What is left alone, because a reader may want it and no rule here can tell: a Policy line that says in words of its own
what an act of the twelve months does (both tellings stay, and `take_out` counts them for a person to rule on), the
stage's word, an out-of-scope item, a term, a risk and an open question.

`take_out(report, url_of)` returns the report, the list of what it took out, each with its rule and its reason, and the
acts two sections still tell, so a run's log and a test can show every line by name. Nothing is rewritten: a line stays
as its writer wrote it, or goes. The report gains no key: what was taken out is in the run's log.
"""

import copy
import re

RULES = ("counts_its_table", "no_link_to_the_niche", "why_is_its_title", "second_telling")

_ABBR = re.compile(r"(?:\b(?:U\.S|Inc|Corp|Co|Ltd|No|Nos|L\.P|L\.L\.C|N\.A|S\.A|vs?|St|Dr|Mr|Ms|Jr|Sr|e\.g|i\.e|H\.R|S\.B|H\.B|A\.B|D\.C)\.|\b[A-Z]\.)$")


def sentences(t):
    """The text in sentences, as run.sentences splits them: after . ! ? before a capital, a digit, a quote or a
    bracket, never after an abbreviation."""
    out = []
    for p in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"(])", t or ""):
        if out and _ABBR.search(out[-1]):
            out[-1] += " " + p
        elif p.strip():
            out.append(p.strip())
    return out


# --- rule 1: a line that only counts its table -------------------------------------------------------------------------

# a figure that says something of the market: money, a share, a physical quantity. A count of rows ("six listed owners"),
# a year and a day do not.
_SAYS = re.compile(r"(?:USD|US\$|\$|EUR|GBP|CAD|AUD)\s?\d|\d[\d,.]*\s?(?:%|percent\b|(?:thousand|million|billion|trillion)\b|[kMGT]W(?:h|e)?\b|"
                   r"Bcf\b|MMcf\b|Mcf\b|mtpa\b|MMBtu\b|bcm\b|tons?\b|tonnes?\b|pounds?\b|lb\b|SWU\b|gallons?\b|barrels?\b|RINs?\b|ports\b|stalls\b|"
                   r"miles\b|acres\b|months\b|GW\b)", re.I)
# the rows as the sentence's subject, sorted or described in the present tense
_ROWS_SUBJECT = re.compile(r"^(?:The|These|All|All of the|Each of the)\s+(?:(?:\w+|\d+)\s+)?(?:companies|firms|players|rows|organi[sz]ations)\s+"
                           r"(?:(?:in|of|on) (?:the|this) (?:table|list|niche|report|section)\s+|(?:listed|named|shown)(?: (?:below|here))?\s+|here\s+|below\s+)?"
                           r"(?:are|is|fall|include|comprise|range|make|sell|span|divide|split|form|come|cover|run|own|build|develop|operate|supply|"
                           r"buy|hold|can be|group|sort|belong|consist|number|count|work|serve|sit|stand)\b", re.I)
# the table or the list as the sentence's subject
_TABLE_SUBJECT = re.compile(r"^(?:The|This)\s+(?:table|list|section)\s+(?:below\s+|above\s+)?(?:holds|lists|has|shows|names|counts|gives|sets out|"
                            r"covers|includes|contains|groups|sorts)\b", re.I)
_POINTS = re.compile(r"\b(?:the\s+(?:list|table|rows?|lines?|actions?|items?|orders?|entries)\s+(?:below|that follow|above)|(?:listed|shown|set out|given)\s+below|"
                     r"below\s+(?:are|is|holds?|lists?)|the following (?:list|table|rows|lines|actions|items)|as follows)\b", re.I)
_CLAUSE = re.compile(r"[,;]\s+(?:and|while|so|with)\s+|;\s+", re.I)


def counts_its_table(sentence):
    """The reason a lead sentence only counts or points at its own table, or "". A sentence that states a sum of
    money, a share or a physical quantity is never one."""
    s = (sentence or "").strip()
    if not s or _SAYS.search(s):
        return ""
    if _ROWS_SUBJECT.match(s):
        return "its subject is the table's own rows, sorted by kind"
    if _TABLE_SUBJECT.match(s):
        return "its subject is the table itself"
    if _POINTS.search(s):
        return "it points at the list under it"
    return ""


def lead_kept(text):
    """A lead with the sentences that only count or point at its table taken out: (what stays, [(sentence, reason)]).
    A long sentence that points at its list only in its last clause loses that clause and keeps the rest."""
    kept, out = [], []
    for s in sentences(text):
        why = counts_its_table(s)
        if not why:
            kept.append(s)
            continue
        if why.startswith("it points"):
            m = None
            for m_ in _CLAUSE.finditer(s):      # the last clause boundary before the words that point
                if _POINTS.search(s[m_.end():]) and not _POINTS.search(s[:m_.start()]):
                    m = m_
            if m and len(s[:m.start()].split()) >= 8:
                kept.append(s[:m.start()].rstrip(" ,;") + ".")
                out.append((s[m.start():].lstrip(" ,;"), "its last clause points at the list under it"))
                continue
        out.append((s, why))
    return " ".join(kept), out


# --- rule 2: a Policy line with no link to the niche -------------------------------------------------------------------

# words every energy niche shares: they link nothing
GENERAL = set("""the a an of in on at to for and or by with from as is are was were be been its it their this that these those which who whom than
then into over under after before between through during per not no also both each other such more most less least about up out new old us u.s
united states american america federal national state states energy power electric electricity electrical utility utilities plant plants project
projects company companies market markets system systems program programs programme rule rules order orders act law laws bill time year years
public private large small first second third one two three four five industry sector niche technology technologies business service services
operators operator makers maker owners owner developers developer sellers seller buyers buyer users user hosts host own their where what how goes
go use used using made make makes price prices cost costs sale sales supply demand production capacity output generation generating commercial
total number share part parts kinds kind types type others general domestic foreign international global world north south east west transport
fuel fuels gas natural resources resource facility facilities site sites units unit data report reports standards standard final proposed notice
department commission agency office administration board council congress court district""".split())


def stem(w):
    """A word cut to what its forms share (charging, charger, chargers: charg; terminals: terminal)."""
    w = w.lower().strip(".-'")
    for end in ("ations", "ation", "ments", "ment", "ings", "ing", "ers", "er", "ies", "ed", "es", "s"):
        if len(w) - len(end) >= 4 and w.endswith(end):
            return w[: -len(end)]
    return w


def words(t):
    """The content words of a text, each as its stem; an acronym or a code of two characters counts (EV, D3)."""
    out = []
    for w in re.findall(r"[A-Za-z][A-Za-z0-9]*(?:[.-][A-Za-z0-9]+)*|\d[\dA-Za-z.-]*", t or ""):
        low = w.lower().strip(".-")
        if low in GENERAL or (len(low) < 3 and not (len(low) == 2 and (w.isupper() or any(c.isdigit() for c in w)))):
            continue
        out.append(stem(low))
    return out


def niche_words(report):
    """The niche's own words: of its name, of each sub-segment's name and of each term it defines, and the first
    distinctive word of each company and asset of the Companies table."""
    sc = report.get("scope") or {}
    own = set(words(report.get("niche", "")))
    for x in sc.get("sub_segments") or []:
        own.update(words(x.get("name", "")))
    for d in sc.get("definitions") or []:
        own.update(words(d.get("term", "")))
    firms = set()
    for p in (report.get("incumbents") or {}).get("players") or []:
        head = next((w for w in re.findall(r"[A-Za-z][A-Za-z0-9&-]{2,}", p.get("name", "")) if w.lower() not in GENERAL), "")
        if head:
            firms.add(head.lower())
    return own, firms


def linked(action, own, firms):
    """Whether a Policy line names the niche: a word of the niche in its title or its why (a longer word may hold it:
    connect in interconnection), or a company of the table."""
    if action.get("checked"):      # chain 975: an act of the niche's checked store is the niche's
        return True
    text = f"{action.get('title', '')} {action.get('why', '')} {action.get('read', '')} {action.get('event', '')}"
    got = set(words(text))
    if got & own or any(len(o) >= 5 and o in g for o in own for g in got):
        return True
    low = text.lower()
    return any(re.search(rf"\b{re.escape(f)}\b", low) for f in firms)


_CARRIERS = {"make", "makes", "made", "available", "across", "country", "nation", "nationwide", "usd", "united", "states", "announces", "announced", "says", "said"}


def why_is_title(action):
    """A why line whose every content word its title already holds. Chain 975 (both readers of geothermal try 6: "The Department of
    Energy makes USD 99 million available to 21 geothermal projects across the country" under a title of the same award): the words
    that only carry such a sentence are not counted."""
    why, title = set(words(action.get("why", ""))) - _CARRIERS, set(words(action.get("title", "")))
    return len(why) >= 3 and len(why & title) / len(why) >= 0.8


# --- rule 3: a second telling of one event -----------------------------------------------------------------------------

_DESIGNATOR = re.compile(r"\b(?:H\.?\s?R\.?|S\.?\s?B\.?|H\.?\s?B\.?|A\.?\s?B\.?|S\.)\s?\d{1,5}\b|\b\d{2,3}-\d{1,3}(?:-\d{2,4})?\b|\b[A-Z]{1,4}\d{2}-\d{1,5}(?:-\d{1,4})?\b|"
                         r"\b\d{4,5}(?:-[A-Z])?\b(?!\s?(?:MW|GW|MMcf|Bcf|percent|million|billion))|\b\d{3,4}-[A-Z]\b")


def designators(t):
    """The numbers that name a document: a bill's, an order's, a docket's, a public law's. A year is none."""
    out = set()
    for m in _DESIGNATOR.finditer(t or ""):
        d = re.sub(r"[\s.]", "", m.group(0)).upper()
        if not re.fullmatch(r"(?:19|20)\d\d", d):
            out.add(d)
    return out


def covered(a, b):
    """The share of a's content words that b holds."""
    a_, b_ = set(words(a)), set(words(b))
    return len(a_ & b_) / len(a_) if a_ else 0.0


def one_act(action, event, url_of):
    """Whether a Policy line and a line of the twelve months tell one act: the same month, and the same page, the same
    document's number, or the same day with most of the title's words."""
    if (action.get("date") or "")[:7] != (event.get("date") or "")[:7]:
        return False
    text = (event.get("text") or {}).get("text", "")
    # chain 975 (time to connect try 5: Section 2102 taken out for a line on Section 2106 of the same bill, on the same page)
    own_, its_ = (set(re.findall(r"\bSections? (\d+[A-Za-z]?)", t_)) for t_ in (action.get("title", ""), text))
    if own_ and its_ and not own_ & its_:
        return False
    if action.get("url") and any(url_of.get(i) == action["url"] for i in (event.get("text") or {}).get("sources") or []):
        return True
    if designators(action.get("title", "")) & designators(text):
        return True
    return action.get("date") == event.get("date") and len(action.get("date") or "") == 10 and covered(action.get("title", ""), text) >= 0.6


def take_out(report, url_of=None, log=None):
    """The report without its empty lines; what was taken out, a list of {"rule", "section", "text", "because"}; and
    `left`, the acts two sections still tell, each in words of its own ({"policy", "twelve_months"}).
    `url_of` maps a source id to its page's address (the run's sources); without it the report's own list is read."""
    rep = copy.deepcopy(report)
    url_of = url_of or {s.get("id"): s.get("url") for s in rep.get("sources") or []}
    taken, left = [], []

    def out(rule, section, text, because):
        taken.append({"rule": rule, "section": section, "text": text, "because": because})
        if log:
            log(f"    empty lines ({rule.replace('_', ' ')}): {section}: {because}; taken out: {text[:110]!r}")

    # 1. the Companies lead and the Policy lead
    inc = rep.get("incumbents") or {}
    if isinstance(inc.get("fact"), dict) and inc["fact"].get("text") and inc.get("players"):
        kept, gone = lead_kept(inc["fact"]["text"])
        for s, why in gone:
            out(RULES[0], "Companies lead", s, why)
        if gone:
            inc["fact"] = dict(inc["fact"], text=kept, sources=inc["fact"].get("sources", []) if kept else [])
    pol = rep.get("policy") or {}
    if isinstance(pol.get("fact"), str) and pol["fact"].strip() and pol.get("actions"):
        kept, gone = lead_kept(pol["fact"])
        for s, why in gone:
            out(RULES[0], "Policy lead", s, why)
        if gone:
            pol["fact"] = kept
            if not kept and "fact_sources" in pol:
                pol["fact_sources"] = []
    # 2. Policy lines with no link to the niche; a why line that is its title again
    own, firms = niche_words(rep)
    actions = []
    for a in pol.get("actions") or []:
        if own and not linked(a, own, firms):
            out(RULES[1], "Policy", _line(a), "neither its title nor its why names a word of the niche, a sub-segment, a term or a company of the table")
            continue
        if a.get("why") and why_is_title(a):
            out(RULES[2], "Policy", f"{a.get('title', '')} | why: {a['why']}", "its why line is its title again; the line stays without it")
            a = dict(a, why="")
        actions.append(a)
    # 3. second tellings
    changed = (rep.get("timing") or {}).get("changed") or []
    kept_actions, seen = [], []
    for a in actions:
        twin = next((b for b in seen if (a.get("url") and a.get("url") == b.get("url") and a.get("date") == b.get("date"))
                     or (a.get("date") == b.get("date") and designators(a.get("title", "")) and designators(a.get("title", "")) == designators(b.get("title", ""))
                         and covered(a.get("title", ""), b.get("title", "")) >= 0.8)), None)
        if twin is not None:
            out(RULES[3], "Policy", _line(a), f"the section already lists this document on {twin.get('date')}")
            continue
        told = next((e for e in changed if one_act(a, e, url_of)), None)
        if told is not None:
            said = (told.get("text") or {}).get("text", "")
            if not (a.get("why") or "").strip():
                # chain 975 (queue try 4: ERCOT's list of the loads that qualify, 180,072 MW, left out for another line of the same day
                # and page that gives none of its figures): a line whose own words the other does not hold stays
                figs = lambda x: set(re.findall(r"\d[\d,.]*\d|\d", re.sub(r"\b20\d\d\b", " ", x)))      # noqa: E731
                # (renewable gas try 6: EPA's finding that use in vehicles holds the supply back, left out for another line on the same rule)
                share_ = covered(a.get("title", ""), said)
                if share_ < 0.4 or share_ < 0.6 and len(figs(a.get("title", "")) - figs(said)) >= 2:
                    kept_actions.append(a)
                    seen.append(a)
                    continue
                out(RULES[3], "Policy", _line(a), f"the last twelve months tell this act on {told.get('date')}, and the line adds no word of its own")
                continue
            if covered(a["why"], said) >= 0.6:
                out(RULES[3], "Policy", _line(a), f"the last twelve months tell this act on {told.get('date')} in the words of its why line")
                continue
            left.append({"policy": _line(a), "twelve_months": f"{told.get('date')}: {said}"})
        seen.append(a)
        kept_actions.append(a)
    if "actions" in pol:
        pol["actions"] = kept_actions
    drop = set()
    for i, e in enumerate(changed):
        for j in range(i + 1, len(changed)):
            f = changed[j]
            if i in drop or j in drop or e.get("date") != f.get("date") or len(e.get("date") or "") != 10:
                continue
            te, tf = (e.get("text") or {}).get("text", ""), (f.get("text") or {}).get("text", "")
            same_page = set((e.get("text") or {}).get("sources") or []) & set((f.get("text") or {}).get("sources") or [])
            short, long_, k = (te, tf, i) if len(te) <= len(tf) else (tf, te, j)
            if (same_page or designators(te) & designators(tf)) and covered(short, long_) >= 0.75:
                drop.add(k)
                out(RULES[3], "The last twelve months", f"{changed[k].get('date')}: {short}", "a longer line of the same day tells the same act")
    if drop:
        rep["timing"]["changed"] = [e for i, e in enumerate(changed) if i not in drop]
    if log and left:
        log(f"    empty lines: {len(left)} act(s) stand under Policy and in the last twelve months, each line in words of its own; both kept")
    return rep, taken, left


def _line(a):
    return f"{a.get('date', '')} {a.get('agency', '')}: {a.get('title', '')}" + (f" | why: {a['why']}" if a.get("why") else "")
