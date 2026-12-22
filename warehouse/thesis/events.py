"""Thesis Builder: the year's events, a stage before the writer (chain 845, session 16000, 10 December 2026).

Energy Research Warehouse (ERW). Eighteen verdicts of 10 December said the same thing of three reports: every figure
matched its table, and the events of the year a principal opens the report for were missing (docs/state/c845/
missing_year.md: 39 leads, four causes). The search never asked for an event by its kind, the outcome of a filing or a
pause was not followed, the list kept the newest ten and not the ones that matter, and an event stood in one section
and not in another.

This stage finds the year's events before anything is written:

  1. one search pass asks for the niche's events of the last twelve months kind by kind (agreements with a named
     buyer, loans and awards, rounds and project finance, listings and mergers, orders of a regulator or a governor,
     laws, tax guidance and tariffs, market designs gone live, first operations and failures), and of each what became
     of it;
  2. the events are listed (one call), and each is kept only when a PRIMARY page the run read holds it: the company's
     own release, an agency's, a regulator's or a grid operator's own page, an SEC filing, or the established trade
     and business press (primary_kind); its date must be written on that page and its figures in the passage cited;
  3. each kept event is stored with its date, the page's address and the passage (the events store, one JSON file a
     niche), so that a later run reads it again without paying for the search;
  4. a fresh reader, given only the niche and the list, says what a principal would expect and does not find. What it
     names is a LEAD, not a fact: a model's memory of the year is only a list of things to search for. Each lead is
     searched, and an event enters the store only from a page read, by the same rule as step 2.

The writer's run reads the store (run.py --events-from): the events reach the notes both structure calls read, and
the list of the last twelve months keeps the first rank before the newest (keep_first_rank).

No PitchBook figure is asked for, read or stored: the search's blocked hosts are build.SEARCH_BLOCKED, as everywhere.

Usage:
  python warehouse/thesis/events.py --niche "..." --geography US --store-dir <dir> [--names STATE.json] [--max-usd 0.8]
  python warehouse/thesis/events.py --niche "..." --geography US --store-dir <dir> --no-search     (completeness only)
"""

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)


def _load(name, path):
    """A neighbouring module by its path, under the name run.py loads it by (one copy of build.py in a process)."""
    import importlib.util
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


tb = _load("erw_thesis_build", os.path.join(HERE, "build.py"))
pg = _load("erw_thesis_pages", os.path.join(HERE, "pages.py"))      # the pages a run cites, fetched in code (session 147)

SMALL = "claude-haiku-4-5"
VERSION = 1
KINDS = ("agreement with a buyer or a supplier", "loan, guarantee, award or programme", "private round or project finance",
         "listing or filing to list", "acquisition or merger", "order or decision of a regulator, a commission, a governor or a court",
         "law, tax guidance or tariff", "market design or grid operator's rule", "licence or permit",
         "construction, first operation or restart step", "failure, fire or closure", "record or published count", "other")

# The trade press the stage counts beside build.ESTABLISHED (the pages a reader knows, session 14500). These six are
# the titles the readers of 10 December themselves read the storage, Texas and nuclear events on; each reports with its
# own byline and names its source. A law firm's note, a tracker, a newsletter of other pages and a list of companies
# are not primary whoever writes them.
PRESS_ADDED = {"energy-storage.news", "pv-magazine-usa.com", "pv-magazine.com", "rtoinsider.com", "texastribune.org", "nucnet.org",
               # chain 845: trade press the readers of tries 4 and 5 read without objection, for the floor under a figure
               "datacenterknowledge.com", "datacenterfrontier.com", "ess-news.com", "renewablesnow.com"}
# grid operators and the reliability body: their own releases, notices and published counts
OPERATORS = {"ercot.com", "caiso.com", "pjm.com", "misoenergy.org", "nyiso.com", "iso-ne.com", "spp.org", "nerc.com", "westerneim.com"}
# The agencies, commissions and offices the first search is limited to, beside the operators, the press and the
# newswires (SEARCH_HOSTS): the search tool takes hosts by name, so the federal bodies and the two states whose grids
# the ERW may show are named. A company's own host is added for each company an earlier run of the niche read on its
# own page (company_hosts). The reader's leads are searched on the open web (less the blocked hosts) and are held to
# the same rule after: only a primary page keeps an event.
AGENCIES = ("energy.gov", "nrc.gov", "ferc.gov", "sec.gov", "federalregister.gov", "irs.gov", "treasury.gov", "congress.gov", "ustr.gov",
            "eia.gov", "epa.gov", "whitehouse.gov", "commerce.gov", "doi.gov", "gov.texas.gov", "puc.texas.gov", "tceq.texas.gov",
            "cpuc.ca.gov", "energy.ca.gov", "gov.ca.gov")
# a page that sums up other pages is not primary whoever hosts it (nuclear try 3: an event read off a country profile)
_SUMMARY = re.compile(r"world-nuclear\.org/information-library|wikipedia\.org|/(?:tags?|topics?|category|categories|search)/", re.I)
_HOST_LABELS = {"www", "www2", "investor", "investors", "ir", "news", "newsroom", "about", "media", "corporate", "press", "blog", "blogs",
                "com", "org", "net", "co", "io", "us", "inc", "energy", "ai"}
_GENERIC = {"energy", "power", "corp", "corporation", "company", "holdings", "group", "inc", "llc", "the", "and", "department", "commission",
            "nuclear", "electric", "resources", "partners", "capital", "systems", "technologies", "solutions", "industries", "international",
            "global", "united", "states", "national", "american", "generation", "clean", "center", "centre", "project", "plant", "services",
            "ventures", "storage", "grid", "data", "office", "federal", "state", "public", "utility", "utilities", "regulatory", "governor",
            "texas", "california", "station", "unit", "units", "with", "from", "infrastructure", "management", "investment", "investments",
            "financing", "security", "treasury", "internal", "revenue", "service", "council", "reliability", "operator", "independent", "system"}
_SUFFIX = r"(?:energy|power|corp|inc|group|co|company|holdings|international|nuclear|solar|electric|storage|global|usa|us|ai|hq|llc|plc|technologies|tech)*"


def host_of(url):
    try:
        return (urllib.parse.urlsplit(url or "").hostname or "").lower()
    except ValueError:
        return ""


def party_keys(parties):
    """The words of the parties' names a company's own host would carry (four letters or more, no general word)."""
    return [w for w in dict.fromkeys(re.findall(r"[a-z0-9]{4,}", (parties or "").lower())) if w not in _GENERIC]


def primary_kind(url, parties=""):
    """What kind of primary page an address is, or "" when it is none: "SEC filing", "agency or regulator" (a .gov or
    .mil host, a state's own host), "grid operator", "company release" (a newswire, or a host that carries a party's
    name: constellationenergy.com for Constellation, investor.vistracorp.com for Vistra), "trade or business press"
    (build.ESTABLISHED and PRESS_ADDED). A blocked host (a licensed database, a report mill) is never primary."""
    host = host_of(url)
    if not host or tb.blocked_host(url) or _SUMMARY.search(url or ""):
        return ""
    if host == "sec.gov" or host.endswith(".sec.gov"):
        return "SEC filing"
    if host.endswith(".gov") or host.endswith(".mil") or re.search(r"\.state\.[a-z]{2}\.us$", host):
        return "agency or regulator"
    if any(host == h or host.endswith("." + h) for h in OPERATORS):
        return "grid operator"
    if any(host == h or host.endswith("." + h) for h in tb.NEWSWIRES):
        return "company release"
    labels = [x.replace("-", "") for x in host.split(".") if x not in _HOST_LABELS]
    for k in party_keys(parties):
        for lab in labels:
            if re.fullmatch(re.escape(k) + _SUFFIX, lab) or (len(k) >= 6 and lab.endswith(k)):
                return "company release"
    if any(host == h or host.endswith("." + h) for h in (tb.ESTABLISHED | PRESS_ADDED)):
        return "trade or business press"
    return ""


_MONTH_NO = {m.lower(): i for i, m in enumerate(tb.MONTHS, 1)}
_MONTH_NO.update({m[:3].lower(): i for i, m in enumerate(tb.MONTHS, 1)})
_MONTH_NO["sept"] = 9


# Hosts the search tool will not read: their publishers refuse its crawler, and the API refuses a list of allowed hosts
# that names one (HTTP 400, 10 December 2026: "The following domains are not accessible to our user agent"). They stay
# pages a reader knows (build.ESTABLISHED): a passage of theirs can still reach a run through another search.
NOT_SEARCHED = {"apnews.com", "economist.com", "ft.com", "nytimes.com", "politico.com", "reuters.com", "wsj.com"}


def search_hosts(extra=()):
    """The hosts the first search is limited to: the agencies, the grid operators (never a paused publisher), the
    established press and the newswires, and the companies' own hosts given."""
    paused = set(pg.NEVER_HOSTS) | set(pg.paused_hosts() or ())
    hosts = list(AGENCIES) + sorted(OPERATORS) + sorted(tb.ESTABLISHED | PRESS_ADDED) + list(tb.NEWSWIRES) + list(extra)
    # world-nuclear.org is the association's library of country profiles, pages that sum up other pages (its news is
    # world-nuclear-news.org): the search of 10 December answered six events from one profile, and none could stand
    return [h for h in dict.fromkeys(hosts) if h not in paused and h not in NOT_SEARCHED and h != "world-nuclear.org"
            and not tb.blocked_host("https://" + h + "/")]


def research_on(r, what, system, prompt, searches, hosts, log):
    """One search pass limited to the hosts given. A host the search tool refuses to read (the API names it and bills
    nothing) is taken off the list and the pass is asked once more."""
    import anthropic
    try:
        return r.research(what, system, prompt, searches, erw_tools=False, model=SMALL, domains=hosts)
    except anthropic.BadRequestError as exc:
        m = re.search(r"not accessible to our user agent: \[([^\]]*)\]", str(exc))
        if not m or not hosts:
            raise
        refused = set(re.findall(r"[a-z0-9.-]+\.[a-z]{2,}", m.group(1)))
        log(f"  the search tool does not read {', '.join(sorted(refused))}; asked once more without them")
        return r.research(what, system, prompt, searches, erw_tools=False, model=SMALL, domains=[h for h in hosts if h not in refused])


def company_hosts(state):
    """From a saved run of the niche: the hosts of the companies it names, where the run read a company on its own
    page (a source whose host carries the company's name). For the search's list of hosts only."""
    names = "; ".join(str(p.get("name") or "") for p in ((state.get("m2") or {}).get("incumbents") or {}).get("players") or [])
    out = []
    for s in (state.get("sources") or {}).values():
        url = s.get("url") or ""
        host = host_of(url)
        if not host or host.endswith(".gov") or any(host == h or host.endswith("." + h) for h in list(tb.NEWSWIRES) + sorted(tb.ESTABLISHED | PRESS_ADDED | OPERATORS)):
            continue
        if primary_kind(url, names) == "company release":
            out.append(".".join(host.split(".")[-2:]))
    return list(dict.fromkeys(out))[:25]


def page_day(age, today=None):
    """The day a page carries, as YYYY-MM-DD, from the search's own words ("October 6, 2026", "6 October 2026",
    "2026-10-06", "12 days ago"); the month alone (YYYY-MM) for an age in weeks; "" when it gives none."""
    t = (age or "").strip()
    today = today or dt.date.today()
    m = re.fullmatch(r"(\d+) (hour|day|week)s? ago", t)
    if m:      # an age counted back from the search's own day is good for the month, not for the day
        n, unit = int(m.group(1)), m.group(2)
        return (today - dt.timedelta(days=0 if unit == "hour" else n if unit == "day" else 7 * n)).isoformat()[:7]
    if t == "yesterday":
        return (today - dt.timedelta(days=1)).isoformat()[:7]
    m = re.search(r"\b(\d{4})-(\d{2})-(\d{2})\b", t)
    if m:
        return m.group(0)
    m = re.search(r"\b([A-Za-z]{3,9})\.? (\d{1,2}), (\d{4})\b", t)
    if m and m.group(1).lower() in _MONTH_NO:
        return f"{m.group(3)}-{_MONTH_NO[m.group(1).lower()]:02d}-{int(m.group(2)):02d}"
    m = re.search(r"\b(\d{1,2}) ([A-Za-z]{3,9})\.? (\d{4})\b", t)
    if m and m.group(2).lower() in _MONTH_NO:
        return f"{m.group(3)}-{_MONTH_NO[m.group(2).lower()]:02d}-{int(m.group(1)):02d}"
    return ""


_MON3 = "Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec"


def dateline(text, head=1200):
    """The day a fetched page carries near its head (its dateline: "August 13, 2026" under the headline), as
    YYYY-MM-DD, else ""."""
    # a dateline stands alone on its line; a day inside a sentence (a photograph's caption, "the governor's August 3,
    # 2026 directive" on a slide) is not one: the first form of this rule read both as datelines and moved two true dates
    m = None
    for line in (text or "")[:head].split("\n"):
        # chain 875: World Nuclear News writes its dateline after the weekday ("Thursday, 17 September 2026")
        m = re.fullmatch(rf"(?:(?:Published|Posted|Updated|Date)(?: on)?:? )?(?:(?:Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day,? )?"
                         rf"(?:({_MON3})[a-z]*\.? (\d{{1,2}})(?:st|nd|rd|th)?,? (20\d\d)|(\d{{1,2}})(?:st|nd|rd|th)? ({_MON3})[a-z]*\.?,? (20\d\d))"
                         r"(?: \d+ min read)?", line.strip())
        if m:
            break
    if not m:
        # chain 875 (POWER's page on Google and Constellation, 890 MW: "Sonal C. Patel Wednesday, October 7, 2026 SHARE:",
        # a byline, the weekday and the day on one line of a page kept without its line breaks): a day written after its
        # weekday is a dateline wherever it stands in the head, unless a sentence runs through it ("the governor's
        # Thursday, 17 September 2026 directive": a possessive before it, a word in small letters after it)
        m = re.search(rf"(?<!'s )(?<!’s )\b(?:Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day,? (?:({_MON3})[a-z]*\.? (\d{{1,2}})(?:st|nd|rd|th)?,? (20\d\d)|"
                      rf"(\d{{1,2}})(?:st|nd|rd|th)? ({_MON3})[a-z]*\.?,? (20\d\d))\b(?! [a-z])", (text or "")[:2000])
    if not m:
        return ""
    mon, d, y = (m.group(1), m.group(2), m.group(3)) if m.group(1) else (m.group(5), m.group(4), m.group(6))
    try:
        return dt.date(int(y), _MON3.split("|").index(mon) + 1, int(d)).isoformat()
    except ValueError:
        return ""


def day_without_year(y, mo, d, texts, own_days, most_days=180):
    """Chain 875: does a text write the day and month of y-mo-d with no year after it ("on 30 August", "August 30"), on a
    page whose own day (own_days, YYYY-MM-DD) is that day or up to most_days after it, in the same year?"""
    try:
        when = dt.date(int(y), int(mo), int(d))
    except ValueError:
        return False
    if not any(x[:4] == str(y) and 0 <= (dt.date.fromisoformat(x) - when).days <= most_days for x in own_days if re.fullmatch(r"\d{4}-\d\d-\d\d", x)):
        return False
    mon = tb.MONTHS[int(mo) - 1][:3]
    rx = rf"\b{int(d)}(?:st|nd|rd|th)? {mon}[a-z]*\b(?!\.?,? \d)|\b{mon}[a-z]*\.? {int(d)}(?:st|nd|rd|th)?\b(?!,? \d)"
    return bool(re.search(rx, " ".join(t for t in texts if t), re.I))


def date_checked(date, texts, page_ages=(), today=None, pages=(), cited=None):
    """A date (YYYY-MM-DD or YYYY-MM) at the precision a cited page writes it: the day when a passage writes that day
    or the page itself carries it, else the month when a passage writes the month and year or the page is of that
    month, else "": a date no page holds is no date."""
    m = re.fullmatch(r"(\d{4})-(\d{2})(?:-(\d{2}))?", (date or "").strip())
    if not m or not 1 <= int(m.group(2)) <= 12:
        return ""
    y, mo, d = m.groups()
    pool = tb._norm(" ".join(t for t in texts if t))
    days = [page_day(a, today) for a in page_ages]
    # chain 845 (both readers of storage try 5: Form Energy's round of 12 August stood in three places as December 2026;
    # the search called the page "8 days old", and the page's own dateline said August 13, 2026): where a fetched page
    # carries its dateline, the search's age of the page says nothing against it, and an event cannot be later than the
    # page that tells of it: it takes the dateline's month
    lines_ = [x for x in (dateline(t) for t in pages if t) if x]
    said = tb._norm(" ".join(t for t in (cited if cited is not None else texts) if t))
    if cited is not None and any(tb._norm(f) in said for f in (tb.date_forms(f"{y}-{mo}-{d}")[:6] if d else tb.date_forms(f"{y}-{mo}"))):
        lines_ = []      # a cited passage itself writes the date: a page that lists many dated things has no one dateline
    if lines_:
        days = [x for x in days if any(x[:7] == l[:7] for l in lines_)]
        if f"{y}-{mo}" > max(lines_)[:7] and len({l[:7] for l in lines_}) == 1:
            return lines_[0][:7]
    if d and (any(tb._norm(f) in pool for f in tb.date_forms(f"{y}-{mo}-{d}")[:6]) or f"{y}-{mo}-{d}" in days):
        return f"{y}-{mo}-{d}"
    # the whole day written anywhere on a page the run fetched (a dateline under a long menu) is that page's word for it
    whole = tb._norm(" ".join(t for t in pages if t))
    if d and whole and any(tb._norm(f) in whole for f in tb.date_forms(f"{y}-{mo}-{d}")[:6]):
        return f"{y}-{mo}-{d}"
    # chain 875 (both readers of nuclear try 6: fuel loading at Palisades began "on 30 August", as pages of 17 September
    # and 30 November 2026 write it, and the list gave September, the day of the page that told it): a day and month
    # written without a year is that day of the year of the page's own dateline, when the dateline falls on that day or
    # up to 180 days after it
    if d and day_without_year(y, mo, d, list(texts) + list(pages), [x for x in (dateline(t) for t in pages if t) if x] + [x for x in days if len(x) == 10]):
        return f"{y}-{mo}-{d}"
    if any(tb._norm(f) in pool for f in tb.date_forms(f"{y}-{mo}")) or any(x.startswith(f"{y}-{mo}") for x in days):
        return f"{y}-{mo}"
    name = tb.MONTHS[int(mo) - 1]
    if re.search(rf"\b{name[:3]}[a-z]*\.? \d{{1,2}}(?:st|nd|rd|th)?,? {y}\b|\b\d{{1,2}}(?:st|nd|rd|th)? {name[:3]}[a-z]*\.?,? {y}\b", " ".join(t for t in texts if t), re.I):
        return f"{y}-{mo}"
    return ""


_NUM = re.compile(r"(?<![A-Za-z\d.,])\d[\d,]*(?:\.\d+)?")
_WORD_NUM = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10",
             "eleven": "11", "twelve": "12", "fifteen": "15", "twenty": "20"}


_TERM = re.compile(r"\b\d+[- ](?:years?|months?|weeks?|days?)\b|\b(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|fifteen|twenty)[- ](?:years?|months?|weeks?|days?)\b", re.I)


def quantities(text):
    """Chain 875: the figures of a sentence that tell its event apart: no year, and no term ("20-year", "a 15-year
    supply agreement"), which two agreements of one seller share."""
    return _numbers(_TERM.sub(" ", text or "")) - {str(y) for y in range(2000, 2100)}


def _numbers(text):
    out = set()
    for m in _NUM.finditer(text or ""):
        v = m.group(0).replace(",", "").rstrip(".")
        out.add(v)
        if "." in v:
            out.add(v.rstrip("0").rstrip("."))
    for w, v in _WORD_NUM.items():
        if re.search(rf"\b{w}\b", text or "", re.I):
            out.add(v)
    return out


def figures_missing(what, texts):
    """The figures of an event's sentence that no cited passage holds (a sentence with none of them missing may be
    written). A figure is compared as a number: "1,460,005" and "1460005" are one."""
    pool = _numbers(" ".join(t for t in texts if t))
    return sorted(v for v in _numbers(what) if v not in pool)


def _sentences(text):
    out = []
    for line in (text or "").split("\n"):
        out += [s.strip()[:600] for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(])", line) if s.strip()]
    return out


def passage_from(text, what, parties="", most=5):
    """The sentences of a page the run fetched that hold the event: those that carry a figure of the event's sentence
    (the ones that also name a party first), in the page's order; for a sentence with no figure, those that name a
    party. "" when the page holds none."""
    figs = _numbers(what)
    keys = party_keys(parties)
    hits = []
    for n, s in enumerate(_sentences(text)):
        got = len(figs & _numbers(s))
        named = any(re.search(rf"\b{re.escape(k)}", s, re.I) for k in keys)
        if got or (named and not figs):
            hits.append((-(got + (2 if named else 0)), n, s))
    chosen = sorted(sorted(hits)[:most], key=lambda h: h[1])
    return " ".join(s for _, _, s in chosen)


def read_pages(r, rows, pages_store, run_id, day, log, count=None, most=40, get=None):
    """The primary pages the listed events cite, fetched in code (pages.fetch_run, as the owner allowed it on 7 October
    2026: one plain GET an address under the ERW's own name, robots.txt read first and obeyed, no paused publisher, no
    licensed database, the ceilings of pages.py). A page held from this day is not asked again. Returns {address: the
    page's text} for the pages that gave text; a page that refuses holds none, and its event then stands or falls on
    the passage the search itself cited."""
    by_id = {s["id"]: s for s in r.sources.values()}
    want = []
    for row in rows:
        for i in row.get("sources") or []:
            s = by_id.get(i)
            if s and s["url"] not in want and primary_kind(s["url"], str(row.get("parties") or "")):
                want.append(s["url"])
    want = want[:most]
    if not want:
        return {}
    tally = pg.fetch_run(pages_store, want, run_id, day, log=log, count=count, get=get, max_run=most)
    got = {u: pages_store["pages"][u]["text"] for u in want if pg.holds_good((pages_store.get("pages") or {}).get(u))}
    log(f"  events, the pages: {len(want)} primary pages cited, {len(got)} gave their text ({tally.get('requested', 0)} requested, {tally.get('held', 0)} held from today, "
        f"robots.txt refused {tally.get('robots_disallowed', 0)}, unreadable robots.txt {tally.get('robots_unreadable', 0)}, failed {tally.get('failed', 0)}; {tally.get('requests', 0)} requests)")
    return got


def in_span(date, today, days=365):
    """Is a date (YYYY-MM or YYYY-MM-DD) inside the twelve months that end today (from the first of the month a year back)?"""
    m = re.fullmatch(r"(\d{4})-(\d{2})(?:-(\d{2}))?", (date or "").strip())
    if not m:
        return False
    try:
        day = dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3) or 1))
    except ValueError:
        return False
    since = today - dt.timedelta(days=days)
    return dt.date(since.year, since.month, 1) <= day <= today


# ---------------------------------------------------------------------------------------------
# the store: one JSON file a niche, each event with its date, its pages' addresses and the passages
# ---------------------------------------------------------------------------------------------

def slug_of(niche, geography=""):
    return re.sub(r"[^a-z0-9]+", "-", f"{niche} {geography}".lower()).strip("-")[:70]


def store_path(store_dir, niche, geography=""):
    return os.path.join(store_dir, f"events_{slug_of(niche, geography)}.json")


_BROKEN = re.compile(r"\d-(?!\d)[.,; ]|\s[.,;]|\(\s*\)|\b(?:on|of|to|for|at|in|by|from|with|and|or|than|totalling|about|approximately|up to)\s*[.,;]?\s*$"
                     r"|\b(?:including|comprising|totalling|with|for|from)\s+(?:of|and|or)\b", re.I)

# The grids the ERW holds for a license (run.HELD_GRID, the owner's bar of 6 December: no held grid's figure). The
# writer cuts any sentence that names one of them beside a quantity, whoever published the figure. An agreement between
# two companies is not the grid's figure, and the first report written with the year's events lost its largest
# agreement to that cut ("... from three Vistra nuclear plants in the PJM Interconnection"). The stage therefore offers
# such a sentence without the grid's name where the grid is only the place: no party of the event is a grid operator
# and the sentence says nothing a grid measures (a price, an auction, a queue, load, a record).
_HELD_PLACE = re.compile(r",?\s+(?:in|within|across|on|inside)\s+(?:the\s+)?(?:PJM|MISO|Midcontinent ISO|Midcontinent Independent System Operator|NYISO|New York ISO|"
                         r"ISO-NE|ISO New England|SPP|Southwest Power Pool)(?:\s+Interconnection)?(?:\s+(?:region|footprint|grid|territory|market|system|area))?\b")
_HELD_HOST = re.compile(r"(?:^|\.)(?:pjm\.com|misoenergy\.org|nyiso\.com|iso-ne\.com|spp\.org)$")
_HELD_ADJ = re.compile(r"\b(?:PJM|MISO|NYISO|ISO-NE|SPP)\s+(?=(?:nuclear\s+|power\s+)?(?:units?|reactors?|plants?|sites?|stations?)\b)")
_HELD_NAME = re.compile(r"\b(?:PJM|MISO|Midcontinent|NYISO|New York ISO|ISO-NE|ISO New England|SPP|Southwest Power Pool)\b")
_GRID_MEASURES = re.compile(r"\bper\b|%|\bpercent|\bprices?\b|\bauctions?\b|\bcleared\b|\bqueues?\b|\bload\b|\bdemand\b|\bpeak\b|\bforecasts?\b|\brecord\b|\bcapacity market\b"
                            r"|\bcurtail|\bcongestion\b|\binterconnection requests?\b", re.I)


_GRID_WAITS = re.compile(r"\b(?:wait|waits|waiting|waited)\b[^.]{0,40}\b(?:months|years)\b|\b(?:months|years)\b[^.]{0,30}\b(?:to connect|to interconnect|in the queue)\b", re.I)


def place_only(what, parties=""):
    """The sentence without a held grid's name where the grid is only the place of a company's own event."""
    if not _HELD_NAME.search(what):
        return what
    # "at 11 PJM units" is the place too; a grid that acts ("PJM announced ...") keeps its name, and so the sentence stays whole
    again = _HELD_ADJ.sub("", _HELD_PLACE.sub("", what))
    if _HELD_NAME.search(again) or _GRID_MEASURES.search(again) or not whole_sentence(again):
        return what
    # chain 845 (datacenter run 41dc6a: "Active projects in PJM and ERCOT wait 36 to 48 months" became "Active projects and
    # ERCOT wait 36 to 48 months"): a held grid named beside another grid ("in PJM and ERCOT") is not the place of one
    # company's event, and how long projects wait to connect is what a grid measures: the sentence stays whole, and is cut
    if re.search(_HELD_PLACE.pattern + r"\s*(?:,|and|or)\s+(?:the\s+)?(?:ERCOT|CAISO|[A-Z]{3,6}\b)", what) or _GRID_WAITS.search(what):
        return what
    return again


def tidy_cut(what):
    """What a cut figure leaves behind, mended where the mend is certain: "including of operating output and 433 MW"
    reads "including 433 MW"."""
    return re.sub(r"\b(including|comprising|with)\s+of\s[^,;.]*?\sand\s", r"\1 ", str(what or ""))


def whole_sentence(what):
    """False for a sentence a figure was cut out of badly: a dangling "2026-.", a comma after a space, empty brackets,
    an ending on a preposition."""
    what = " ".join(str(what or "").split())
    return bool(what) and not _BROKEN.search(what + " ")


def load_store(path, niche="", geography=""):
    if path and os.path.exists(path):
        st = json.load(open(path, encoding="utf-8"))
        if st.get("version") != VERSION:
            raise RuntimeError(f"the events store {path} is of version {st.get('version')}, this code reads {VERSION}")
        # held lines pass the rule as it stands today: two lines of one event become one, a broken sentence goes
        held, st["events"] = st.get("events") or [], []
        for e in held:
            e["what"] = tidy_cut(e.get("what"))
            if e.get("checked") and any(s.get("checked") for s in e.get("sources") or []):
                # chain 975 (uranium try 4: a license of 30 November 2026 on Cameco's page of prices of the same day): an event
                # a second reader went through on its own page is one event, whatever else stands on that day or that page.
                # 40 of 679 were lost here, Berkeley Lab's own counts nearly all, and 17 others took a page not theirs
                if not any(_key(x) == _key(e) for x in st["events"]):
                    st["events"].append(e)
            elif whole_sentence(e.get("what") or ""):
                add_event(st, e)
        return st
    return {"version": VERSION, "niche": niche, "geography": geography, "events": [], "leads": [], "left_out": [], "passes": []}


def save_store(path, store):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    tmp = path + ".tmp"
    json.dump(store, open(tmp, "w", encoding="utf-8"), indent=1, default=str)
    os.replace(tmp, path)


def _key(e):
    return (e["date"][:7], re.sub(r"[^a-z0-9]+", " ", e["what"].lower()).strip())


def _day_span(date):
    """The first and last day a date (YYYY-MM-DD or YYYY-MM) stands for, or None."""
    try:
        if re.fullmatch(r"\d{4}-\d\d-\d\d", date or ""):
            d = dt.date.fromisoformat(date)
            return d, d
        m = re.fullmatch(r"(\d{4})-(\d\d)", date or "")
        if m:
            first = dt.date(int(m.group(1)), int(m.group(2)), 1)
            return first, (first + dt.timedelta(days=32)).replace(day=1) - dt.timedelta(days=1)
    except ValueError:
        pass
    return None


def same_event(a, b):
    """Two stored lines of one event: the same month and a page in common; or parties in common and either the same
    day, or the same month, kind and a figure in common (one commitment of USD 5 billion told by the agency and by the
    company); or the same month and the same sentence."""
    if a["date"][:7] != b["date"][:7]:
        # 30 November and 1 December are a day apart; chain 875: so are 30 November and a line of December alone
        # (Palisades in cold shutdown, 30 November, and the loading completed and the head back on, "December 2026")
        ra, rb = _day_span(a["date"]), _day_span(b["date"])
        if not ra or not rb or max(ra[0], rb[0]) - min(ra[1], rb[1]) > dt.timedelta(days=3):
            return False
    pa, pb = set(party_keys(a.get("parties", ""))), set(party_keys(b.get("parties", "")))
    # two sentences that each give figures and share none are two events, whatever page tells both (a commitment of
    # USD 5 billion to one owner and one of USD 4.2 billion to another, three weeks apart, on one agency's pages: the
    # store of 10 December made one event of them and the second was lost). Chain 875: a term is not a figure of the
    # event (Google's agreement for 890 MW of Constellation's uprates and Amazon's for 690 MW at Calvert Cliffs, a week
    # apart, were one event by their "20-year" alone, and the larger was lost from every report of 11 December)
    na, nb = (quantities(x["what"]) for x in (a, b))
    if na and nb and not na & nb:
        return _key(a) == _key(b)
    if {s["url"] for s in a["sources"]} & {s["url"] for s in b["sources"]} and a["kind"] == b["kind"]:
        if not pa or not pb or pa & pb:
            return True
    # one launch told by the agency and by the press: the same day, the same kind and a figure in common (the parties'
    # names can differ: "the Department of Energy", "the US Department of Energy")
    if len(a["date"]) == 10 and a["date"] == b["date"] and a["kind"] == b["kind"] and na & nb:
        return True
    if pa & pb:
        if len(a["date"]) == 10 and a["date"] == b["date"]:
            return True
        if a["kind"] == b["kind"] and na & nb:
            return True
        # one step told a day apart by two pages (fuel loaded and the head back on, 30 November and 1 December)
        wa, wb = (set(re.findall(r"[a-z]{4,}", x["what"].lower())) for x in (a, b))
        if len(wa & wb) >= 0.55 * len(wa | wb):
            return True
        # chain 875 (fuel loading at Palisades held twice, 30 August and 1 September, the second line longer by a clause
        # on what the plant is set to be): one kind, a few days apart, and the shorter sentence's words nearly all in the longer
        if a["kind"] == b["kind"] and min(len(wa), len(wb)) >= 5 and len(wa & wb) >= 0.8 * min(len(wa), len(wb)):
            return True
    return _key(a) == _key(b)


def add_event(store, e):
    """Add an event, or its pages to the line already held. Returns True when it is new."""
    for old in store["events"]:
        if same_event(old, e):
            have = {s["url"] for s in old["sources"]}
            old["sources"] += [s for s in e["sources"] if s["url"] not in have]
            old["rank"] = min(int(old.get("rank") or 3), int(e.get("rank") or 3))
            if len(e["date"]) > len(old["date"]):
                old["date"] = e["date"]
            # chain 875 (fuel loading at Palisades, held as 1 September from the age of the page that told it, came
            # again as 30 August from pages that write "on 30 August"): a day a passage writes wins over one none writes
            elif len(e["date"]) == len(old["date"]) == 10 and e["date"] != old["date"] and day_written(e) and not day_written(old):
                old["date"] = e["date"]
            return False
    store["events"].append(e)
    return True


def tidy(store, log=lambda *_: None, pages=None, today=None):
    """Chain 875: the lines already held pass today's rules: a line drawn from a regulator's letter on another subject
    goes (other_subject, with the pages' texts); a page that holds none of a line's figures while another of its pages
    does is no longer cited for it (fitting_sources); a clause that tells another held line's event is cut (one_event);
    then the lines are merged by today's rule of one event (same_event), the line of first rank and with a day kept
    first; their pages joined, the day a passage writes kept. No model call. Returns how many lines went."""
    texts = {u: (p or {}).get("text") or "" for u, p in ((pages or {}).get("pages") or {}).items()}
    held = []
    for e in store.get("events") or []:
        other = other_subject(e["what"], [texts.get(s["url"], "") for s in e.get("sources") or []])
        if other:
            log(f"  events, tidied: {e['date']} {e['what'][:100]!r} left out: its letter is on another subject ({other[:80]})")
            store.setdefault("left_out", []).append({"date": e["date"], "what": e["what"], "reason": f"the regulator's letter it cites is on another subject ({other[:100]})",
                                                     "pages": [s["url"] for s in e["sources"]][:4], "found_by": "tidy", "day": (today or dt.date.today()).isoformat()})
            continue
        fitting_sources(e, log, texts)
        held.append(e)
    for e in held:
        one_event(e, [x for x in held if x is not e], log)
    held = sorted(held, key=lambda e: (int(e.get("rank") or 3), -len(e["date"]), e["date"]))
    out = {"events": []}
    for e in held:
        if not add_event(out, e):
            log(f"  events, tidied: {e['date']} {e['what'][:100]!r} is a line already held; its pages joined to it")
    gone = len(store.get("events") or []) - len(out["events"])
    store["events"] = sorted(out["events"], key=lambda e: e["date"])
    return gone


def fitting_sources(e, log=lambda *_: None, texts=None):
    """Chain 875 (both readers of nuclear try 7: POWER's page on Google's agreement for 890 MW of Constellation's uprates
    was cited for Amazon's 690 MW at Calvert Cliffs and for Vistra's USD 4.2 billion loan, and the event it tells was in
    no line): a page whose passages hold none of a line's figures is not cited for that line when another of its pages
    holds one. A page is judged on its whole text where the stage kept it (texts), since a stored passage is cut short;
    a page with no text kept is left as it is. Returns the pages taken off."""
    want = quantities(e.get("what"))
    if not want or len(e.get("sources") or []) < 2:
        return []
    texts = texts or {}
    holds = [not texts.get(s["url"]) or bool(want & quantities(texts[s["url"]] + " " + " ".join(s.get("passages") or []))) for s in e["sources"]]
    if all(holds) or not any(h and texts.get(s["url"]) for s, h in zip(e["sources"], holds)):
        return []
    gone = [s["url"] for s, h in zip(e["sources"], holds) if not h]
    if gone:
        e["sources"] = [s for s, h in zip(e["sources"], holds) if h]
        log(f"  events, tidied: {e['date']} {e['what'][:80]!r}: {len(gone)} page(s) holding none of its figures no longer cited for it: {', '.join(gone)[:200]}")
    return gone


def one_event(e, others, log=lambda *_: None):
    """Chain 875 (both readers of nuclear try 7: "A Nuclear Regulatory Commission inspection report revealed two low-level
    violations at Palisades ...; a fuel-loading incident involving a partially used fuel assembly delayed the restart
    indefinitely", dated August, while the incident and the delay of 28 September stood as their own line): a clause
    after a semicolon whose words are nearly all another held line's, on a party in common, is that line's event and is
    cut. Returns True when the line changed."""
    parts = [p.strip() for p in re.split(r";\s+", e.get("what") or "")]
    if len(parts) < 2:
        return False
    keep = [parts[0]]
    pe = set(party_keys(e.get("parties", "")))
    for p in parts[1:]:
        wp = set(re.findall(r"[a-z]{4,}", p.lower()))
        dup = len(wp) >= 5 and any(pe & set(party_keys(o.get("parties", ""))) and
                                   len(wp & set(re.findall(r"[a-z]{4,}", o["what"].lower()))) >= 0.6 * len(wp) for o in others)
        if dup:
            log(f"  events, tidied: {e['date']} the clause {p[:90]!r} tells another held line's event; cut")
        else:
            keep.append(p)
    if len(keep) == len(parts):
        return False
    what = "; ".join(keep).rstrip(".") + "."
    e["what"] = what[0].upper() + what[1:]
    return True


def day_written(e):
    """Chain 875: does a passage of a stored line write its day and month in words ("30 August", "August 30, 2026")?"""
    m = re.fullmatch(r"(\d{4})-(\d\d)-(\d\d)", str(e.get("date") or ""))
    if not m or not 1 <= int(m.group(2)) <= 12:
        return False
    mon, d = tb.MONTHS[int(m.group(2)) - 1][:3], int(m.group(3))
    text = " ".join(p for s in e.get("sources") or [] for p in s.get("passages") or [])
    return bool(re.search(rf"\b{d}(?:st|nd|rd|th)? {mon}[a-z]*\b|\b{mon}[a-z]*\.? {d}(?:st|nd|rd|th)?\b|\b{m.group(0)}\b", text, re.I))


_POWER_CLAIM = re.compile(r"\b(?:megawatts? thermal|MWt|power levels?|uprates?|thermal power)\b", re.I)
_POWER_SUBJECT = re.compile(r"(?i)uprate|power level|power increase|thermal power|measurement uncertainty|\bMUR\b|\bEPU\b|\bpower\b")


def letter_subject(text):
    """Chain 875: the subject a regulator's letter names on its SUBJECT line ("COMANCHE PEAK NUCLEAR POWER PLANT, UNIT
    NOS. 1 AND 2 - ISSUANCE OF AMENDMENT NOS. 197 AND 197, RESPECTIVELY, RE: APPLICATION TO REVISE TECHNICAL
    SPECIFICATIONS TO ADOPT TSTF-547 ..."): its action part, after the plant's name, or ""."""
    m = re.search(r"\bSUBJECT:\s*(.{20,500}?)(?=\s*\(EPID|\s+Dear\b|$)", (text or "")[:4000], re.S)
    if not m:
        return ""
    subject = " ".join(m.group(1).split())
    action = re.split(r"\s+[-" + chr(0x2013) + r"]\s+", subject, maxsplit=1)
    return action[-1]


def other_subject(what, texts):
    """Chain 875 (both readers of nuclear try 7: "The NRC authorized Vistra Operations Company to operate Comanche Peak at
    reactor core power levels up to 3,458 megawatts thermal ..." stood as an uprate; the letter, ML26181A038, issues an
    amendment on rod position rules, and the power sentence is the licence's standing condition, reprinted on its
    amended page): a sentence that tells of a power level or an uprate, drawn from a regulator's letter whose SUBJECT line
    names neither, is not that letter's event. Returns the letter's subject when that is so, else ""."""
    if not _POWER_CLAIM.search(what or ""):
        return ""
    subjects = [letter_subject(t) for t in texts if t]
    subjects = [s for s in subjects if s]
    if subjects and not any(_POWER_SUBJECT.search(re.sub(r"(?i)nuclear power (?:plant|station)|power (?:plant|station)", " ", s)) for s in subjects):
        return subjects[0]
    return ""


def checked_events(r, rows, today, log, found_by, run_day, page_texts=None, retry=None):
    """The listed events that stand: each cites a known source, at least one of them primary; its date is written on a
    primary page it cites, inside the twelve months; every figure of its sentence is in a passage of those pages: the
    passage the search cited, or the sentences of the page itself where the run fetched it (page_texts, read_pages).
    Returns (kept, left_out): the kept as stored lines, the left out with the reason, for the log and the store."""
    by_id = {s["id"]: s for s in r.sources.values()}
    page_texts = page_texts or {}
    kept, out = [], []
    for row in rows:
        what = re.sub(r"\s+", " ", str(row.get("what") or "")).strip()
        date = str(row.get("date") or "").strip()
        parties = str(row.get("parties") or "")
        srcs = [by_id[i] for i in dict.fromkeys(row.get("sources") or []) if i in by_id]
        prim = [(s, primary_kind(s["url"], parties)) for s in srcs]
        prim = [(s, k) for s, k in prim if k]

        def no(reason):
            out.append({"date": date, "what": what, "reason": reason, "pages": [s["url"] for s in srcs][:4], "found_by": found_by, "day": run_day})
            log(f"    event left out ({reason}): {date} {what[:110]!r}")
        if not what or len(what.split()) < 5:
            continue
        if not srcs:
            no("it cites no page the run read")
            continue
        if not prim:
            no("no primary page among " + ", ".join(sorted({host_of(s["url"]) for s in srcs})[:4]))
            continue
        own = {s["url"]: passage_from(page_texts.get(s["url"], ""), what, parties) for s, _ in prim}
        texts = [t for s, _ in prim for t in (s.get("cited") or []) + [s.get("title") or "", own[s["url"]]]]
        whole = [page_texts[s["url"]] for s, _ in prim if page_texts.get(s["url"])]
        heads = [t[:6000] for t in whole]      # a page's dateline stands in its first lines, under its menu
        got = date_checked(date, texts + heads, [s.get("page_age") or "" for s, _ in prim], today, whole, cited=texts)
        if not got:
            no(f"its date {date!r} is written on no primary page it cites")
            continue
        if not in_span(got, today):
            no(f"its date {got} is outside the twelve months")
            continue
        other = other_subject(what, [page_texts.get(s["url"], "") for s, _ in prim])
        if other:
            no(f"the regulator's letter it cites is on another subject ({other[:100]}); the power level it names is the licence's standing condition")
            continue
        miss = figures_missing(what, texts)
        if miss and retry is not None:      # asked once more without the figures no page holds (without_figures)
            retry.append(dict(row, missing=miss))
            continue
        if miss:
            no("a figure no cited passage holds: " + ", ".join(miss[:4]))
            continue
        kind = row.get("kind") if row.get("kind") in KINDS else "other"
        rank = row.get("rank") if row.get("rank") in (1, 2, 3) else 3
        kept.append({"date": got, "what": what if what.endswith(".") else what + ".", "kind": kind, "rank": rank, "parties": parties,
                     "sources": [{"url": s["url"], "title": s.get("title") or "", "page_age": s.get("page_age") or "",
                                  "passages": list(s.get("cited") or []) + ([own[s["url"]]] if own[s["url"]] else []),
                                  "read": "the page, fetched by the run" if page_texts.get(s["url"]) else "the passage the search cited",
                                  "retrieved": s.get("retrieved") or run_day, "primary": k} for s, k in prim],
                     "found_by": found_by, "lead": str(row.get("lead_text") or ""), "day": run_day})
    return kept, out


# ---------------------------------------------------------------------------------------------
# the prompts
# ---------------------------------------------------------------------------------------------

PRIMARY_PAGES = (
    "Read primary pages only: the company's own release (its newsroom or investor pages, or its release on a newswire), "
    "the agency's, the regulator's, the governor's or the grid operator's own page, docket or notice, an SEC filing, the "
    "law's own text, or the established trade and business press that reports with its own byline (Reuters, Bloomberg, "
    "Utility Dive, ANS Nuclear Newswire, World Nuclear News, POWER, E&E News, Canary Media, Latitude Media, Heatmap, "
    "Data Center Dynamics, Energy-Storage.news, pv magazine USA, RTO Insider, The Texas Tribune, Axios, TechCrunch, S&P "
    "Global). Never a blog, a law firm's note, a tracker, a database of companies or deals, a newsletter or a page that "
    "sums up other pages: when only such a page gives an event, search again for the page it came from, and when you "
    "find none, leave the event out. ")

SYSTEM = (
    "You research one niche for an investor's market report, for the Energy Research Warehouse (ERW). Niche: {niche}. "
    "Geography: {geography}. Rules: state facts with their dates and numbers exactly as the page gives them, and cite the "
    "page. Never invent a company, a number, a date, a round or an investor, and never write from memory what you did not "
    "read on a page in this session. No one reads your reply before the report is built and no one can answer a "
    "question: never ask one or wait for one. The report is neutral: never say what to invest in or which company or "
    "approach is better.")

EVENTS_SEARCH = (
    "Today is {today}. You look for one thing only: the dated events of this niche from {since} to today that a principal "
    "at a venture fund expects to find in a market report on it. Search kind by kind, and across the whole twelve months, "
    "the first months as well as the latest weeks:\n"
    "(1) supply or offtake agreements with a named buyer: the buyer, the seller, the plant or project, the MW, the term;\n"
    "(2) federal and state loans, guarantees and awards: the agency, the recipient, the amount, and whether it is a "
    "conditional commitment or closed; and, first of all, the programme, office or rule an agency made this year for "
    "this niche itself: its name, the day it was launched, its targets and what it pays for;\n"
    "(3) the largest private funding rounds and project financings in each part of the niche: the company, the round's "
    "name, the amount, the lead investor;\n"
    "(4) a filing to list on an exchange and what became of it (listed, postponed, withdrawn); an acquisition or a merger "
    "of a company in the niche;\n"
    "(5) an order or a decision of a regulator, a commission, a governor or a court that opened, paused, froze or lifted "
    "approvals, permits or connections in the niche, and whether it is still in force today;\n"
    "(6) a law signed, a tax credit's guidance issued, a tariff that took effect: what its text provides for the niche;\n"
    "(7) a grid operator's market design or rule that went live and changes how the niche is paid or connected, and a "
    "record or a count the operator or an agency published;\n"
    "(8) a first operation, a construction start, a step of a restart, a failure, a fire, a closure;\n"
    "(9) a new candidate of the niche that an official or an owner named this year (a call to restart a plant, a project "
    "proposed, a site chosen), with the cost or the size the page gives.\n"
    "Of each event that was a filing, a pause, a plan or a conditional commitment, find what became of it, with that date. "
    + PRIMARY_PAGES +
    "Write one short passage for each event: its day (its month when the page gives no day), who did what, and its "
    "figures exactly as the page gives them; quote the page's own sentence that holds the date and the figures. Write "
    "nothing about an event you did not read on a page, and nothing about what a page does not say.{names}")

LEADS_SEARCH = (
    "Today is {today}. Below are leads: a reader's expectations of events of this niche since {since}. A lead is not a "
    "fact: the event may not have happened, and its date, parties and figures may be wrong. With web search, look each "
    "one up, the first leads first; one search can serve two leads. For each lead a primary page confirms, write "
    "\"Lead N:\" and one short passage: its day (its month when the page gives no day), who did what, and the figures "
    "exactly as the page gives them, quoting the page's own sentence that holds the date and the figures; where the page "
    "differs from the lead, the page stands. For a lead no page confirms, write \"Lead N: not found.\" and nothing more "
    "about it. " + PRIMARY_PAGES + "Write nothing you did not read on a page.\n\nThe leads:\n{leads}")

LIST_SYSTEM = (
    "You turn research notes into a list of dated events, as JSON. Use only events the notes state and cite: each event "
    "carries the ids of the sources (S#) its passage cites, and only ids that support it. Never add an event, a date or a "
    "figure from your own memory.")

LIST_TASK = (
    "List every dated event of the niche \"{niche}\" ({geography}) that the notes hold from {since} to {today}. For each: "
    "date, as YYYY-MM-DD when a cited passage or its page gives the day, else YYYY-MM; what, one sentence of at most "
    "forty words that stands alone: who did what, each party named in full (never \"the company\"), with the figures the "
    "notes give for it, copied exactly as the notes write them (each is checked against the page afterwards, and one "
    "wrong figure loses the event: when unsure of a figure, leave it out), and no date in it except, where the notes say what became of the "
    "event (withdrawn, lifted, closed, still in force), that outcome and its date in words; kind; parties, the "
    "companies, agencies and plants it names, separated by semicolons; rank, 1 when a principal at a venture fund opens "
    "the report for it (the year's largest agreements and financings in the niche, the order, law or market rule that "
    "changed how the niche is paid, permitted or connected), 2 when a principal expects it, 3 when it is minor or local; "
    "sources, the ids its passage cites; lead, the number of the lead it answers, or 0. Two announcements are two events; "
    "one event told by two pages is one event citing both. Leave out an event of a neighbouring subject, an event outside "
    "the geography, an event the notes date by its year alone, and a line the notes mark as not found. Name a grid "
    "operator (PJM, MISO, NYISO, ISO-NE, SPP, ERCOT, CAISO) only when the operator itself acted; for where a plant "
    "stands, name its state. Say what the page itself says was done, in its own verb: a letter that completes a review "
    "is a review completed, not the guarantee it concerns; a conditional commitment is not a loan given or closed; a "
    "report that a filing is planned is not a filing. Rank 1 is for the niche's own subject: an agreement, a purchase or "
    "a listing of a company that only neighbours the niche is rank 3 however large it is. "
    "Money is written as USD before the figure (USD 1.9 billion). No em dashes.")

READER_SYSTEM = (
    "You are a principal at a climate venture fund. You are handed a niche and the list of dated events that a market "
    "report on it will carry for the last twelve months, and nothing else. You did not write the list and you owe it "
    "nothing. Say what you would expect to see in it and do not find.")

READER_TASK = (
    "Today is {today}. Niche: {niche}. Geography: {geography}. The list ({n} events since {since}):\n{lines}\n\n"
    "Name what a principal would expect in this list and does not find, the most important first, at most {most}. Think "
    "through each kind: the largest supply or offtake agreements with named buyers; the largest federal loans and "
    "awards; the largest private rounds and project financings in each part of the niche; filings to list and what "
    "became of them; acquisitions; orders and rules of regulators, commissions, governors and grid operators, and "
    "whether each is still in force; laws, tax guidance and tariffs; market designs gone live; records an operator "
    "published; first operations, restart steps, failures and closures. For every event in the list that was a filing, "
    "a pause, a plan or a conditional commitment, ask for its outcome by today unless the list gives it. You may not "
    "know what happened in the latest months: then name what must have had an outcome by today and should be looked "
    "up. Each line of yours is a lead for a search and is never printed: expect, what you expect, naming the parties "
    "where you can; why, one line; search, the web search that would find its primary page (the parties' names, the "
    "kind of event, the year). Do not repeat an event the list holds, and do not ask for anything that is not a dated "
    "event (a forecast, a market size, a comparison).")

ROW = tb.obj({"date": tb.S_STR, "what": tb.S_STR, "kind": {"type": "string", "enum": list(KINDS)}, "parties": tb.S_STR,
              "rank": {"type": "integer", "enum": [1, 2, 3]}, "sources": tb.S_IDS, "lead": {"type": "integer"}})
SCHEMA_LIST = tb.obj({"events": {"type": "array", "items": ROW}})
SCHEMA_LEADS = tb.obj({"leads": {"type": "array", "items": tb.obj({"expect": tb.S_STR, "why": tb.S_STR, "search": tb.S_STR})}})

# chain 875 (Samuel's line of 11 December: "the check that a fresh reader's list of expected events is searched for, not
# trusted"). Chain 845's reader was shown the gathered list first and asked only for what its neighbours suggested: the
# readers of datacenter try 5 found TAR's round, the Texas commission's rule 25.194 and VoltaGrid's equity never asked
# for (docs/state/c875/missing_year.md, cause D). This reader is shown the niche and the twelve months and nothing else;
# each of its leads is matched to the store, or searched on primary hosts, or written down as not found.
READER_BLIND_SYSTEM = (
    "You are a principal at a climate venture fund. You are handed the name of a niche and a span of twelve months, and "
    "nothing else: you have seen no list of its events and you will not. Say which dated events of that span you would "
    "expect a market report on the niche to carry.")

READER_BLIND_TASK = (
    "Today is {today}. Niche: {niche}. Geography: {geography}. The span: {since} to {today}.\n\n"
    "Name the dated events of the span that a principal would expect a market report on this niche to carry, the most "
    "important first, at most {most}. Think through each kind: the largest supply or offtake agreements with named "
    "buyers; the federal and state loans, guarantees, awards and programmes; the largest private rounds and project "
    "financings in each part of the niche; filings to list and what became of them; acquisitions; orders and rules of "
    "regulators, commissions, governors, courts and grid operators, and whether each is still in force; laws, tax "
    "guidance and tariffs; market designs gone live; records an operator or an agency published; first operations, "
    "construction starts, restart steps, failures, fires, closures and bankruptcies; a new candidate an owner or an "
    "official named. You may not know what happened in the latest months: then name what must have had an outcome by "
    "today (a filing, a pause, a plan with a date, a conditional commitment, a proceeding) and should be looked up. "
    "Each line of yours is a lead for a search and is never printed: expect, what you expect, naming the parties, the "
    "plant or project and the month where you can; why, one line; search, the web search that would find its primary "
    "page (the parties' names, the kind of event, the year). Do not ask for anything that is not a dated event (a "
    "forecast, a market size, a comparison, a standing rule).")

MATCH_SYSTEM = (
    "You compare a reader's leads with a list of events already read on primary pages. A lead is not a fact: its date, "
    "parties or figures may be wrong. Answer only from the two lists.")

MATCH_TASK = (
    "The leads:\n{leads}\n\nThe events held (each read on a primary page):\n{lines}\n\n"
    "For each lead, give the numbers of the held events that are the event the lead asks for: the same act by the same "
    "parties (the same agreement, loan, round, order, filing or step), even where the lead's date or figure differs. "
    "Another step of the same project, a like deal of another company, or an event the lead only touches is not the "
    "same event. A lead that asks for what became of something is answered only by a held event that states that "
    "outcome. Give an empty list when no held event is the one asked for.")

SCHEMA_MATCH = tb.obj({"matches": {"type": "array", "items": tb.obj({"lead": {"type": "integer"},
                                                                      "events": {"type": "array", "items": {"type": "integer"}}})}})


def ask_json(r, what, system, user, schema, model=None, max_tokens=8000):
    """One call that answers JSON in the schema given, charged to the run (the cost ledger records it too)."""
    m = model or r.model
    resp = r.client.messages.create(
        model=m, max_tokens=max_tokens, system=system, messages=[{"role": "user", "content": user}],
        output_config={**({} if "haiku" in m else {"effort": "medium"}), "format": {"type": "json_schema", "schema": schema}})
    r.charge(resp, what, model)
    if resp.stop_reason != "end_turn":
        raise RuntimeError(f"{what}: stop_reason {resp.stop_reason}")
    return json.loads(next(b.text for b in resp.content if b.type == "text"))


def day_words(day):
    return f"{day.day} {tb.MONTHS[day.month - 1]} {day.year}"


def sources_cited(r, notes, chars=700, spans=8):
    """The sources the notes cite, each with its address, the day its page carries and the passages cited from it."""
    ids = set(re.findall(r"\bS\d+\b", notes))
    out = []
    for s in r.sources.values():
        if s["id"] in ids:
            cited = " | ".join(c[:chars] for c in (s.get("cited") or [])[:spans])
            out.append(f"{s['id']} | {(s.get('title') or '')[:140]} | {s['url']} | page dated: {s.get('page_age') or 'not given'} | cited: {cited or 'none'}")
    return "\n".join(out)


def list_events(r, niche, geography, notes, today, since, what, leads=None):
    """The events the notes hold, as rows (one call on the run's model, from the notes and the sources they cite only)."""
    lead_lines = ("\n\nThe leads the notes answer (a lead is not a fact; only what a cited page states is listed):\n"
                  + "\n".join(f"Lead {n}: {x['expect']}" for n, x in enumerate(leads, 1))) if leads else ""
    user = (f"Research notes (bracketed ids are the sources each passage cites):\n{notes}\n\nThe sources cited (id, title, address, the day the page "
            f"carries, the passages cited from it):\n{sources_cited(r, notes)}{lead_lines}\n\n"
            + LIST_TASK.format(niche=niche, geography=geography or "any", since=day_words(since), today=day_words(today)))
    rows = ask_json(r, what, LIST_SYSTEM, user, SCHEMA_LIST, max_tokens=12000).get("events") or []
    for row in rows:
        n = row.get("lead") or 0
        row["lead_text"] = leads[n - 1]["expect"] if leads and 1 <= n <= len(leads) else ""
    return rows


SCHEMA_AGAIN = tb.obj({"sentences": {"type": "array", "items": tb.obj({"n": {"type": "integer"}, "what": tb.S_STR})}})


def without_figures(r, rows):
    """The listed events whose sentence held a figure no page holds, each written once more without that figure (one
    small call for all of them): the event itself was read on the page, and it is not lost for a sum the notes made
    (two readers' year opened with an agreement of 2,176 MW and 433 MW that the notes wrote as 2,609 MW)."""
    if not rows:
        return []
    lines = "\n".join("{}. {} | figures to take out: {}".format(n, " ".join(str(row.get("what") or "").split()), ", ".join(row["missing"]))
                      for n, row in enumerate(rows, 1))
    got = ask_json(r, "events: sentences written again without a figure no page holds",
                   "You rewrite sentences. For each numbered sentence, take out the figures named after the bar, with the words that hang on each "
                   "(its unit, what it counts, a word such as \"totalling\"), and change nothing else: every other figure, name and word stays "
                   "exactly as written. Never add a figure or a fact. The sentence must still read as a sentence. No em dashes.",
                   lines, SCHEMA_AGAIN, model=SMALL, max_tokens=3000)
    by_n = {x.get("n"): tidy_cut(x.get("what")) for x in got.get("sentences") or []}
    # a sentence the call did not give back is checked as it was, and then falls for its figure, with the reason kept
    # and so is a sentence that came back broken ("took effect on 2026-.")
    return [{k: v for k, v in dict(row, what=by_n.get(n) if whole_sentence(by_n.get(n)) else row.get("what")).items() if k != "missing"}
            for n, row in enumerate(rows, 1)]


SCHEMA_TOLD = tb.obj({"verdicts": {"type": "array", "items": tb.obj({
    "n": {"type": "integer"}, "passages_say": tb.S_STR, "verdict": {"type": "string", "enum": ["stated", "detail", "other_act"]}})}})

_RECHECK_WHY = "the passages of its own pages do not state it"


def redate(store, pages_store, log, today=None):
    """Chain 845: every stored event's date read once more against its own passages and the pages kept from the day it
    was read, by today's date check (date_checked: an event is not later than the dateline of the page that tells of
    it). No model and no request. A date the check now gives otherwise is written; one it no longer finds stays, and is
    logged. Returns how many dates changed."""
    kept, changed = (pages_store or {}).get("pages") or {}, 0
    for e in store.get("events") or []:
        srcs = e.get("sources") or []
        texts = [t for s in srcs for t in list(s.get("passages") or []) + [s.get("title") or ""]]
        whole = [str((kept.get(s["url"]) or {}).get("text") or "") for s in srcs]
        whole = [t for t in whole if t]
        got = date_checked(e["date"], texts + [t[:6000] for t in whole], [s.get("page_age") or "" for s in srcs], today, whole, cited=texts)
        if got and got != e["date"] and not got.startswith(e["date"]) and not e["date"].startswith(got):
            log(f"  events: the date of a stored event read again on its page: {e['date']} -> {got}: {e['what'][:100]!r}")
            e.setdefault("date_was", e["date"])      # the date it was first stored with, kept
            e["date"], changed = got, changed + 1
        elif not got:
            log(f"  events: today's date check does not find the date of a stored event on its page; it stays: {e['date']} {e['what'][:90]!r}")
    return changed


def told_by_page(r, store, log, run_day=""):
    """Chain 845 (all four readers of datacenter and storage try 4: a letter that completed an environmental review
    stood as "issued a federal loan guarantee", a conditional commitment as loans "given"; the date and the figures of
    each had been found on its page, and the verb was the notes'): every stored event is read once more against the
    passages kept from its own pages, in one call of the writer's model that is told to use nothing else and gives a
    verdict on every sentence (the first form of this check asked only for the sentences at fault: it passed the letter
    and took out four events for a detail). An event whose passages tell of another act or another party is taken out
    of the store, kept whole under left_out with what the passages say, and held as a lead, which --again looks up as
    any lead (a lead is not a fact). An event whose passages state the act and lack a detail stays. Returns how many
    were taken out."""
    # what an earlier recheck took out is held as a lead once, so that a search can bring back what a page does state
    for x in store.get("left_out") or []:
        if str(x.get("why") or "").startswith(_RECHECK_WHY) and not x.get("lead"):
            x["lead"] = True
            say = str(x.get("why") or "").split("they say: ", 1)[-1]
            store.setdefault("leads", []).insert(0, {"expect": f"{say} ({x.get('date', '')})"[:300], "why": "a recheck took the stored sentence out: " + str(x.get("what") or "")[:160],
                                                     "search": " ".join(str(x.get("what") or "").split()[:14]), "found": False, "day": run_day})
    rows = [e for e in store.get("events") or [] if any(s.get("passages") for s in e["sources"])]
    if not rows:
        return 0

    def block(n, e):
        titles = "; ".join(dict.fromkeys(" ".join(str(s.get("title") or "").split())[:140] for s in e["sources"] if s.get("title")))
        passages = " / ".join(dict.fromkeys(" ".join(str(p).split())[:700] for s in e["sources"] for p in (s.get("passages") or [])[:3]))[:2400]
        return f"{n}. SENTENCE ({e['date']}): {e['what']}\n   PAGE TITLES: {titles}\n   PASSAGES: {passages}"
    got = ask_json(r, "events: each stored sentence read against the passages of its own pages",
                   "You check sentences against passages. Each numbered sentence says that an event happened; under it are the titles and the "
                   "passages of the pages it was read on. Give a verdict on every sentence, in order, none skipped. First write passages_say: "
                   "in at most fifteen words, who did what according to the titles and passages alone (the act in their own verb: completed a "
                   "review, announced a conditional commitment, closed a loan, filed, plans to file). Then the verdict. other_act: the titles "
                   "and passages tell of a different act or a different party than the sentence does (they say an environmental review was "
                   "completed for possible inclusion in a guarantee where the sentence says a guarantee was issued; a conditional commitment "
                   "where the sentence says a loan was given or closed; a plan, or a report that something is planned, where the sentence says "
                   "it was filed, agreed or closed). detail: they state the same act by the same party, and the sentence adds a figure, a name "
                   "or a purpose they do not hold. stated: they state the sentence's act, also when the sentence leaves details out or words "
                   "it differently. A title counts as the page's own words. A day or a month is not your concern (it was checked on the page). "
                   "Use nothing you know beyond the titles and passages.",
                   "\n".join(block(n, e) for n, e in enumerate(rows, 1)), SCHEMA_TOLD, max_tokens=8000)
    gone = {}
    for x in got.get("verdicts") or []:
        if not (isinstance(x.get("n"), int) and 1 <= x["n"] <= len(rows)):
            continue
        e, say = rows[x["n"] - 1], " ".join(str(x.get("passages_say") or "").split())[:200]
        if x.get("verdict") == "other_act":
            gone[id(e)] = say
        elif x.get("verdict") == "detail":
            log(f"  events: its pages' passages state the act and lack a detail of the sentence; it stays: {e['date']} {e['what'][:90]!r} (the passages: {say!r})")
    for e in [e for e in store["events"] if id(e) in gone]:
        log(f"  events: its own pages' passages do not state it; taken out of the store: {e['date']} {e['what'][:110]!r} (the passages: {gone[id(e)]!r})")
        store.setdefault("left_out", []).append({"date": e["date"], "what": e["what"], "why": f"{_RECHECK_WHY}; they say: {gone[id(e)]}",
                                                "sources": [s["url"] for s in e["sources"]], "event": e, "lead": True})
        store.setdefault("leads", []).insert(0, {"expect": f"{gone[id(e)]} ({e['date']})"[:300], "why": "a recheck took the stored sentence out: " + e["what"][:160],
                                                 "search": " ".join(e["what"].split()[:14]), "found": False, "day": run_day})
    store["events"] = [e for e in store["events"] if id(e) not in gone]
    return len(gone)


def lines_of(events):
    """The stored events as the lines a reader is shown: first rank first, then newest first."""
    order = sorted(events, key=lambda e: (int(e.get("rank") or 3), [-ord(c) for c in e["date"]]))
    return "\n".join(f"- {e['date']} ({e['kind']}): {e['what']}" for e in order)


def build(r, niche, geography, store, log, today=None, searches=12, lead_searches=12, most_leads=12, names="", search=True, rounds=1,
          hosts=None, read=None, again=False):
    """The stage: search the year's events (unless search is False: the store's own list stands), list and check them,
    then a fresh reader's leads, each searched. hosts: the first search's hosts (search_hosts); read: a function that
    fetches the pages the listed rows cite and returns {address: text} (read_pages), or None for no fetch. The store is
    changed in place; the caller saves it. Returns a summary."""
    today = today or dt.date.today()
    since = today - dt.timedelta(days=365)
    run_day = today.isoformat()
    system = SYSTEM.format(niche=niche, geography=geography or "any, US first")
    summary = {"day": run_day, "new": 0, "left_out": 0, "leads": 0, "leads_found": 0}
    read = read or (lambda rows: {})

    def stand(rows, found_by):
        texts, again = read(rows), []
        kept, out = checked_events(r, rows, today, log, found_by, run_day, texts, retry=again)
        if again:
            k2, o2 = checked_events(r, without_figures(r, again), today, log, found_by, run_day, texts)
            log(f"  events: {len(again)} sentences held a figure no page holds; written again without it, {len(k2)} stand")
            kept, out = kept + k2, out + o2
        return kept, out
    if search:
        hint = f"\n\nNames an earlier research pass holds, for your searches only (report nothing from this line): {names[:1500]}" if names else ""
        notes = research_on(r, "events: the year's events, kind by kind", system,
                            EVENTS_SEARCH.format(today=day_words(today), since=day_words(since), names=hint), searches, hosts, log)
        rows = list_events(r, niche, geography, notes, today, since, "events: the list")
        kept, out = stand(rows, "search")
        new = sum(1 for e in kept if add_event(store, e))
        store["left_out"] += out
        summary["new"] += new
        summary["left_out"] += len(out)
        log(f"  events, the search: {len(rows)} listed, {len(kept)} stand on a primary page ({new} new to the store), {len(out)} left out")
    for n_round in range(rounds):
        if not store["events"]:
            log("  events: the store holds none; no reader is asked about an empty list")
            break
        if again:      # the leads no primary page answered are looked up once more; no reader is asked
            open_ = [x for x in store["leads"] if not x.get("found") and not x.get("again")][:most_leads]
            for x in open_:
                x["again"] = run_day
            leads = [dict(x) for x in open_]
            log(f"  events, the leads no primary page answered, looked up once more: {len(leads)}")
        else:
            got = ask_json(r, "events: a fresh reader, what a principal would expect and is missing", READER_SYSTEM,
                           READER_TASK.format(today=day_words(today), niche=niche, geography=geography or "any", n=len(store["events"]),
                                              since=day_words(since), lines=lines_of(store["events"]), most=most_leads),
                           SCHEMA_LEADS, max_tokens=4000)
            asked = {x["expect"].lower()[:80] for x in store["leads"]}
            leads = [x for x in (got.get("leads") or []) if x.get("expect") and x["expect"].lower()[:80] not in asked][:most_leads]
            log(f"  events, the fresh reader (round {n_round + 1}): {len(leads)} leads")
        if not leads:
            break
        lead_lines = "\n".join(f"Lead {n}: {x['expect']} (a search: {x['search']})" for n, x in enumerate(leads, 1))
        # the leads are looked up on the same hosts as the first search: on the open web the pass of 10 December answered
        # eleven leads from pages that are not primary (a newsletter, a law firm, a tracker), and none of them could stand
        notes = research_on(r, "events: the reader's leads, each looked up", system,
                            LEADS_SEARCH.format(today=day_words(today), since=day_words(since), leads=lead_lines), lead_searches, hosts, log)
        rows = list_events(r, niche, geography, notes, today, since, "events: the list from the leads", leads=leads)
        kept, out = stand(rows, "lead")
        new = sum(1 for e in kept if add_event(store, e))
        answered = {e["lead"] for e in kept if e.get("lead")}
        if again:
            for x in store["leads"]:
                if x.get("again") == run_day and x["expect"] in answered:
                    x["found"] = True
        else:
            for x in leads:
                store["leads"].append({"expect": x["expect"], "why": x.get("why", ""), "search": x.get("search", ""), "found": x["expect"] in answered, "day": run_day})
        store["left_out"] += out
        summary["new"] += new
        summary["left_out"] += len(out)
        summary["leads"] += len(leads)
        summary["leads_found"] += len(answered)
        log(f"  events, the leads: {len(leads)} searched, {len(answered)} answered by a primary page, {len(rows)} events listed, "
            f"{len(kept)} stand ({new} new), {len(out)} left out")
    store["passes"].append(dict(summary, usd=round(r.cost, 4), searches=r.searches, calls=r.calls, search=bool(search)))
    return summary


# ---------------------------------------------------------------------------------------------
# chain 875: the pages the stage holds, read for their events; a blind reader's leads, each searched
# ---------------------------------------------------------------------------------------------

def anchors_of(store, niche=""):
    """The words a passage of this niche names: the words of the stored events' parties (plants, companies, agencies:
    five letters or more, no general word) and the niche's own words."""
    words = set()
    for e in store.get("events") or []:
        words.update(party_keys(e.get("parties", "")))
    # the niche's own words by their stem ("uprate" finds a passage on one uprate and on several)
    words.update(re.sub(r"(?<=[a-z]{4})s$", "", w) for w in re.findall(r"[a-z]{5,}", (niche or "").lower()) if w not in _GENERIC)
    return sorted(w for w in words if len(w) >= 5)


def page_passages(text, anchors, today, most_chars=2200):
    """The sentences of a kept page that may tell an event of the niche: each names an anchor; those that also carry a
    year of the span, and those that name more anchors, are taken first; then put back in the page's order, up to
    most_chars. "" when no sentence names an anchor."""
    first_year = today.year - 1
    scored = []
    for n, s in enumerate(_sentences(text)):
        low = s.lower()
        hits = sum(1 for a in anchors if a in low)
        if not hits or len(s) < 40:
            continue
        dated = any(int(y) >= first_year for y in re.findall(r"\b(20\d\d)\b", s))
        scored.append((-(hits + (3 if dated else 0)), n, s))
    out, size = [], 0
    for _, n, s in sorted(scored):
        if size + len(s) + 1 > most_chars:
            continue
        out.append((n, s))
        size += len(s) + 1
    return " ".join(s for _, s in sorted(out))


def title_of(url):
    """A kept page's name from its address (the store keeps no title): its last path part's words."""
    path = [p for p in urllib.parse.urlsplit(url or "").path.split("/") if p]
    last = re.sub(r"\.(?:html?|pdf|aspx?|php)$", "", path[-1] if path else "", flags=re.I)
    words = re.sub(r"[-_]+", " ", last).strip()
    host = re.sub(r"^www\.", "", host_of(url))
    return f"{host}: {words}" if words else host


def _stand_rows(r, rows, today, log, found_by, run_day, texts):
    """The listed rows checked as the stage checks a searched row; a row with a figure no page holds is written once
    more without it."""
    again = []
    kept, out = checked_events(r, rows, today, log, found_by, run_day, texts, retry=again)
    if again:
        k2, o2 = checked_events(r, without_figures(r, again), today, log, found_by, run_day, texts)
        log(f"  events: {len(again)} sentences held a figure no page holds; written again without it, {len(k2)} stand")
        kept, out = kept + k2, out + o2
    return kept, out


_HEAD_FIGURE = re.compile(r"(?i)(?:\$|usd ?)?\b(\d[\d,.]*)\s*(?:-|\s)?(?:mw|gw|mwe|mwt|megawatts?|gigawatts?|billion|million|bn|b|m)\b")


def headline_figures(url, text):
    """Chain 875: the figures a page's headline gives (its address's words, "google-deal-backs-890-mw-of-constellation-
    nuclear-uprates-at-11-pjm-reactors"; else the first sentence of its text), as quantities."""
    found = set()
    for words in (title_of(url), (text or "")[:300]):
        for m in _HEAD_FIGURE.finditer(words.replace("-", " ")):
            found |= quantities(m.group(1))
        if found:
            break
    return found


def headline_passage(text, figures, anchors, today, most_chars=2200):
    """Chain 875: a page's sentences that hold its headline's figures first (the lead of the article), then those that
    name the niche, in the page's order, up to most_chars."""
    out, size = [], 0
    sents = list(enumerate(_sentences(text)))
    first = [(n, s) for n, s in sents if quantities(s) & figures and len(s) >= 40]
    for n, s in first[:4]:
        if size + len(s) + 1 <= most_chars and s not in [x for _, x in out]:
            out.append((n, s))
            size += len(s) + 1
    rest = page_passages(text, anchors, today, max(0, most_chars - size))
    passage = " ".join(s for _, s in sorted(out))
    return (passage + " " + rest).strip() if rest and rest not in passage else passage


def from_pages(r, niche, geography, store, pages_store, log, today=None, most_pages=60, most_chars=2200, batch=20, headlines=False):
    """Chain 875 (cause C of docs/state/c875/missing_year.md: the NRC's chilled work environment finding at Palisades,
    PSEG's Salem uprate, FERC's waiver for Crane and the Licensing Board's denial on Duane Arnold were each on a page the
    stage had fetched and kept, and no event was drawn from them): the primary pages the stage holds are read again,
    passage by passage, for the dated events they state. Each listed event passes the checks a searched one passes,
    against the whole page. No search and no request: the pages are the store's own. Returns a summary."""
    today = today or dt.date.today()
    since = today - dt.timedelta(days=365)
    run_day = today.isoformat()
    anchors = anchors_of(store, niche)
    parties = "; ".join(dict.fromkeys(e.get("parties", "") for e in store.get("events") or []))
    chosen = []
    # chain 875 (POWER's page on Google's agreement for 890 MW of Constellation's uprates was read, and its event was
    # joined to another line by a term in common; both readers of nuclear try 7 named the agreement missing): with
    # headlines, the pages whose headline gives a figure that no held line gives, read around that figure
    held_figures = set()
    for e in store.get("events") or []:
        held_figures |= quantities(e.get("what"))
    for url, rec in (pages_store.get("pages") or {}).items():
        if not pg.holds_good(rec) or not primary_kind(url, parties):
            continue
        if headlines:
            figs = headline_figures(url, rec["text"])
            if not figs or figs & held_figures:
                continue
            passage = headline_passage(rec["text"], figs, anchors, today, most_chars)
        else:
            passage = page_passages(rec["text"], anchors, today, most_chars)
        if passage:
            chosen.append((url, rec, passage))
    chosen = chosen[:most_pages]
    summary = {"day": run_day, "new": 0, "left_out": 0, "leads": 0, "leads_found": 0, "pages": len(chosen), "headlines": headlines}
    log(f"  events, the pages held{' (headlines)' if headlines else ''}: {len(chosen)} primary pages hold a passage that names the niche ({len(anchors)} words looked for)")
    for at in range(0, len(chosen), batch):
        blocks, texts = [], {}
        for url, rec, passage in chosen[at:at + batch]:
            day = dateline(rec["text"])
            sid = r.source(url, title_of(url), day, passage)
            if not sid:
                continue
            texts[url] = rec["text"]
            blocks.append(f"[{sid}] {title_of(url)} ({url}; the page's dateline: {day or 'none found'}): {passage}")
        if not blocks:
            continue
        rows = list_events(r, niche, geography, "\n\n".join(blocks), today, since, "events: the list from the pages held")
        kept, out = _stand_rows(r, rows, today, log, "page held", run_day, texts)
        new = sum(1 for e in kept if add_event(store, e))
        store["left_out"] += out
        summary["new"] += new
        summary["left_out"] += len(out)
        log(f"  events, the pages held (from page {at + 1}): {len(rows)} events listed, {len(kept)} stand ({new} new to the store), {len(out)} left out")
    store["passes"].append(dict(summary, usd=round(r.cost, 4), searches=r.searches, calls=r.calls, search=False))
    return summary


def blind_check(r, niche, geography, store, log, today=None, most=20, lead_searches=12, hosts=None, read=None):
    """Chain 875: the check that the year is whole, made before the writer's paid run. A fresh reader is handed the niche
    and the twelve months and no list, and names what a principal would expect (READER_BLIND_TASK). Its answer is a list
    of leads and nothing more: each lead is matched to an event the store holds from a primary page (MATCH_TASK, one
    call), and a lead no held event answers is searched on the primary hosts (LEADS_SEARCH); an event found joins the
    store only through checked_events, and a lead no primary page answers is written down as not found and adds
    nothing. The check is kept in the store (checks) with each lead's state: held, found or not found."""
    today = today or dt.date.today()
    since = today - dt.timedelta(days=365)
    run_day = today.isoformat()
    read = read or (lambda rows: {})
    system = SYSTEM.format(niche=niche, geography=geography or "any, US first")
    got = ask_json(r, "events: a blind reader, what the twelve months should hold", READER_BLIND_SYSTEM,
                   READER_BLIND_TASK.format(today=day_words(today), niche=niche, geography=geography or "any",
                                            since=day_words(since), most=most), SCHEMA_LEADS, max_tokens=5000)
    leads = [x for x in got.get("leads") or [] if str(x.get("expect") or "").strip()][:most]
    log(f"  events, the blind reader (it saw no list): {len(leads)} leads")
    held = [e for e in store.get("events") or [] if in_span(e["date"], today)]
    matched = {}
    if leads and held:
        ans = ask_json(r, "events: the blind reader's leads against the store", MATCH_SYSTEM,
                       MATCH_TASK.format(leads="\n".join(f"Lead {n}: {x['expect']}" for n, x in enumerate(leads, 1)),
                                         lines="\n".join(f"{n}. {e['date']} ({e['kind']}): {e['what']}" for n, e in enumerate(held, 1))),
                       SCHEMA_MATCH, max_tokens=3000)
        for m in ans.get("matches") or []:
            n = m.get("lead")
            ids = [i for i in m.get("events") or [] if isinstance(i, int) and 1 <= i <= len(held)]
            if isinstance(n, int) and 1 <= n <= len(leads) and ids:
                matched[n] = [held[i - 1] for i in dict.fromkeys(ids)]
    open_ = [(n, x) for n, x in enumerate(leads, 1) if n not in matched]
    found = {}
    if open_:
        sub = [x for _, x in open_]
        notes = research_on(r, "events: the blind reader's leads, each looked up", system,
                            LEADS_SEARCH.format(today=day_words(today), since=day_words(since),
                                                leads="\n".join(f"Lead {k}: {x['expect']} (a search: {x.get('search', '')})" for k, x in enumerate(sub, 1))),
                            lead_searches, hosts, log)
        rows = list_events(r, niche, geography, notes, today, since, "events: the list from the blind reader's leads", leads=sub)
        kept, out = _stand_rows(r, rows, today, log, "blind lead", run_day, read(rows))
        store["left_out"] += out
        for e in kept:
            add_event(store, e)
            k = next((k for k, x in enumerate(sub, 1) if e.get("lead") and e["lead"] == x["expect"]), 0)
            if k:
                found.setdefault(open_[k - 1][0], []).append(e)
    check = {"day": run_day, "kind": "blind", "leads": []}
    for n, x in enumerate(leads, 1):
        evs = matched.get(n) or found.get(n) or []
        state = "held" if n in matched else "found" if n in found else "not found"
        check["leads"].append({"expect": x["expect"], "why": x.get("why", ""), "search": x.get("search", ""), "state": state,
                               "events": [{"date": e["date"], "what": e["what"], "url": (e.get("sources") or [{}])[0].get("url", "")} for e in evs]})
        store.setdefault("leads", []).append({"expect": x["expect"], "why": x.get("why", ""), "search": x.get("search", ""),
                                              "found": state != "not found", "day": run_day, "blind": True})
    store.setdefault("checks", []).append(check)
    n_held, n_found = len(matched), len(found)
    log(f"  events, the blind check: {len(leads)} leads; {n_held} held by the store, {n_found} found on a primary page now, "
        f"{len(leads) - n_held - n_found} not found (written down, nothing added)")
    summary = {"day": run_day, "new": n_found, "left_out": 0, "leads": len(leads), "leads_found": n_held + n_found, "blind": True}
    store["passes"].append(dict(summary, usd=round(r.cost, 4), searches=r.searches, calls=r.calls, search=bool(open_)))
    return summary


_RAISE_TITLE = re.compile(r"^\s*(?:Exclusive:\s*|Scoop:\s*)?([A-Z][\w&.'-]*(?: [A-Z][\w&.'-]*){0,3}?) (?:Raises|Raised|Secures|Secured|Closes|Closed|Lands|Bags|Nabs|Launches [Ww]ith)\b"
                          r".{0,80}\b(?:Series [A-F]|[Ss]eed|[Rr]ound|[Ff]unding|[Mm]illion|[Bb]illion|\$\d)")


def round_names(state):
    """Chain 875 (both readers of datacenter try 5 of chain 845: Emerald AI's Series A of USD 150 million was in the
    report's references and in no table, and TAR's Series A was not found): the private companies a saved run names: its
    Companies rows not listed on an exchange, its Capital rows, and the companies whose raise a page it read announces in
    its title ("Emerald AI Raises $150 Million Series A ...")."""
    names, public = [], set()
    m2 = state.get("m2") or {}
    for p in (m2.get("incumbents") or {}).get("players") or []:
        status = str(p.get("status") or "").strip().lower()
        if status == "public" or str(p.get("ticker") or "").strip() or re.search(r"subsidiar|cooperative|government|federal|owned by", status):
            public.update(k for k in party_keys(str(p.get("name") or "")))
            continue
        names.append(str(p.get("name") or ""))
    for x in (m2.get("capital") or {}).get("rounds") or []:
        names.append(str(x.get("company") or ""))
    srcs = state.get("sources") or {}
    for s in srcs.values() if isinstance(srcs, dict) else srcs:
        m = _RAISE_TITLE.search(str(s.get("title") or ""))
        if m:
            names.append(m.group(1))
    out = []
    for n in names:
        n = " ".join(n.split()).strip(" .,")
        if (len(n) >= 2 and n.lower() not in {x.lower() for x in out} and not re.search(r"(?i)department|commission|agency|office|^DOE$", n)
                and not set(party_keys(n)) & public and " and " not in n):
            out.append(n)
    # a name that is the first word of a longer name of the list is that company ("Prometheus" of "Prometheus
    # Hyperscale": asked alone, it found another Prometheus's Series B of USD 12 billion)
    return [n for n in out if not any(o != n and o.lower().startswith(n.lower() + " ") for o in out)]


def rounds_check(r, niche, geography, store, log, names, today=None, most=16, lead_searches=10, hosts=None, read=None):
    """Chain 875: each private company a saved run names is a lead, "its latest funding round": looked up on primary
    pages as the blind reader's leads are (LEADS_SEARCH), and a round found joins the store only through checked_events.
    A company whose latest round the store already holds in the span is not asked again. Returns a summary."""
    today = today or dt.date.today()
    since = today - dt.timedelta(days=365)
    run_day = today.isoformat()
    read = read or (lambda rows: {})
    # a round held from the last four months is taken as the latest; an older one may have been followed (TAR's seed of
    # June 2026 was held, its Series A of September was not)
    recent = today - dt.timedelta(days=120)
    held = " ".join(e["what"] for e in store.get("events") or [] if e.get("kind") == KINDS[2] and in_span(e["date"], today)
                    and (_day_span(e["date"]) or (today, today))[1] >= recent).lower()
    asked = [n for n in names if not re.search(rf"\b{re.escape(n.lower())}\b", held)][:most]      # a word, not a part of one ("TAR" in "start-up")
    log(f"  events, the rounds check: {len(names)} private companies named, {len(asked)} without a round held: {', '.join(asked)[:300]}")
    if not asked:
        return {"day": run_day, "new": 0, "left_out": 0, "leads": 0, "leads_found": 0}
    leads = [{"expect": f"{n}: its latest funding round, if any, from {day_words(since)} to {day_words(today)} (the round's name, the amount, "
                        f"the month, the lead investor), as the company or the press announced it",
              "search": f"{n} raises Series funding round 2026"} for n in asked]
    system = SYSTEM.format(niche=niche, geography=geography or "any, US first")
    notes = research_on(r, "events: the companies' latest rounds, each looked up", system,
                        LEADS_SEARCH.format(today=day_words(today), since=day_words(since),
                                            leads="\n".join(f"Lead {k}: {x['expect']} (a search: {x['search']})" for k, x in enumerate(leads, 1))),
                        lead_searches, hosts, log)
    rows = list_events(r, niche, geography, notes, today, since, "events: the list from the companies' rounds", leads=leads)
    kept, out = _stand_rows(r, rows, today, log, "round lead", run_day, read(rows))
    store["left_out"] += out
    new = sum(1 for e in kept if add_event(store, e))
    check = {"day": run_day, "kind": "rounds", "leads": [{"expect": x["expect"], "search": x["search"],
                                                          "state": "found" if any(e.get("lead") == x["expect"] for e in kept) else "not found"} for x in leads]}
    store.setdefault("checks", []).append(check)
    log(f"  events, the rounds check: {len(rows)} events listed, {len(kept)} stand ({new} new to the store), {len(out)} left out")
    summary = {"day": run_day, "new": new, "left_out": len(out), "leads": len(leads), "leads_found": len(kept), "rounds": True}
    store["passes"].append(dict(summary, usd=round(r.cost, 4), searches=r.searches, calls=r.calls, search=True))
    return summary


def leads_check(r, niche, geography, store, log, leads, today=None, lead_searches=10, hosts=None, read=None, who="a person"):
    """Chain 875: leads written down beforehand (a file, one a line: what is expected, then " | " and a search), each
    looked up on primary pages as the blind reader's leads are (LEADS_SEARCH). A lead is not a fact: an event joins the
    store only through checked_events, from a page read in this pass, and a lead no page answers adds nothing and is
    written down as not found. Used for the events earlier readers named missing, which a later reader has not seen."""
    today = today or dt.date.today()
    since = today - dt.timedelta(days=365)
    run_day = today.isoformat()
    read = read or (lambda rows: {})
    leads = [x for x in leads if str(x.get("expect") or "").strip()]
    log(f"  events, the leads of {who}: {len(leads)}")
    if not leads:
        return {"day": run_day, "new": 0, "left_out": 0, "leads": 0, "leads_found": 0}
    system = SYSTEM.format(niche=niche, geography=geography or "any, US first")
    notes = research_on(r, "events: the leads written down, each looked up", system,
                        LEADS_SEARCH.format(today=day_words(today), since=day_words(since),
                                            leads="\n".join(f"Lead {k}: {x['expect']} (a search: {x.get('search') or x['expect']})" for k, x in enumerate(leads, 1))),
                        lead_searches, hosts, log)
    rows = list_events(r, niche, geography, notes, today, since, "events: the list from the leads written down", leads=leads)
    kept, out = _stand_rows(r, rows, today, log, "written lead", run_day, read(rows))
    store["left_out"] += out
    new = sum(1 for e in kept if add_event(store, e))
    check = {"day": run_day, "kind": "leads", "who": who, "leads": [{"expect": x["expect"], "search": x.get("search") or "",
                                                                     "state": "found" if any(e.get("lead") == x["expect"] for e in kept) else "not found"} for x in leads]}
    store.setdefault("checks", []).append(check)
    log(f"  events, the leads of {who}: {len(rows)} events listed, {len(kept)} stand ({new} new to the store), {len(out)} left out")
    summary = {"day": run_day, "new": new, "left_out": len(out), "leads": len(leads), "leads_found": len(kept), "written_leads": who}
    store["passes"].append(dict(summary, usd=round(r.cost, 4), searches=r.searches, calls=r.calls, search=True))
    return summary


def leads_of_file(path):
    """The leads of a file: one a line, what is expected, then optionally " | " and a search; # begins a note."""
    out = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        expect, _, search = line.partition(" | ")
        out.append({"expect": expect.strip(), "search": search.strip()})
    return out


def check_markdown(store):
    """The latest blind check as a page a person reads: each lead, its state and the event and page that answer it."""
    checks = [c for c in store.get("checks") or [] if c.get("kind") == "blind"]
    if not checks:
        return ""
    c = checks[-1]
    states = [x["state"] for x in c["leads"]]
    out = [f"# The year's check: {store.get('niche', '')} ({store.get('geography') or 'any'}), {c['day']}", "",
           "A fresh reader was handed the niche and the twelve months and no list, and named what a principal would expect. "
           "Each lead was matched to an event the store holds from a primary page, or searched on primary hosts. A lead is "
           "not a fact: one that no primary page answered is written down here and adds nothing to a report.", "",
           f"Leads: {len(states)}; held by the store {states.count('held')}; found now {states.count('found')}; not found {states.count('not found')}.", "",
           "| # | The reader's lead | State | The event that answers it, with its page |", "|---|---|---|---|"]
    for n, x in enumerate(c["leads"], 1):
        ans = "; ".join(f"{e['date']}: {e['what']} ({e['url']})" for e in x["events"]) or ""
        out.append(f"| {n} | {x['expect'].replace('|', '/')} | {x['state']} | {ans.replace('|', '/')} |")
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------------------------
# for the writer's run (run.py --events-from)
# ---------------------------------------------------------------------------------------------

# the kinds of event that are policy: listed under a report's Policy section as well as in its year (run.market_report)
POLICY_KINDS = (KINDS[1], KINDS[5], KINDS[6], KINDS[7])


def money_forms(what):
    """The ways a page may write the sentence's amounts of money ("USD 4.2 billion": "4.2 billion", "$4.2b", "4.2b"), lower case."""
    out = []
    for num, unit in re.findall(r"(?:USD|US\$|\$)\s*([\d][\d,.]*)\s*(billion|million|bn|mn|b|m)\b", what, re.I):
        u = unit.lower()[0]
        word = "billion" if u == "b" else "million"
        out += [f"{num} {word}", f"{num}{u}", f"{num} {u}n", f"{num}{u}n", f"{num}-{word}"]
    return out


def actor_of(what, parties):
    """The party the sentence opens with (the agency, commission or governor that acted), else the first party named."""
    names = [p.strip() for p in str(parties or "").split(";") if p.strip()]
    low = what.lower()
    first = sorted((low.find(n.lower()), n) for n in names if n.lower() in low)
    return first[0][1] if first else (names[0] if names else opens_with(what))


_NAME_WORD = r"(?:[A-Z][\w.&'-]*|of|for|the|and|on)"


def opens_with(what):
    """The name a sentence opens with ("The Public Utility Commission of Texas approved ..." gives "Public Utility
    Commission of Texas"; "ERCOT transmitted ..." gives "ERCOT"), else "". Datacenter run 51e9b8 listed four of the
    year's orders under Policy with no agency before the colon, their stored events naming no parties."""
    m = re.match(rf"(?:The |A |An )?([A-Z][\w.&'-]*(?: {_NAME_WORD})*)", str(what or ""))
    if not m:
        return ""
    name = re.sub(r"(?: (?:of|for|the|and|on))+$", "", m.group(1)).strip()
    return name if len(name) >= 3 else ""


def load_pages(path):
    """Chain 875: the texts the stage read for a store, {url: text}, from the pages store beside it; {} when none."""
    p = (path or "")[:-5] + "_pages.json"
    if not path or not os.path.exists(p):
        return {}
    return {u: x.get("text") or "" for u, x in (json.load(open(p, encoding="utf-8")).get("pages") or {}).items() if x.get("text")}


def dateline_passage(text, date):
    """Chain 875 (datacenter try 6: VoltaGrid's raise of USD 1 billion lost its Capital row, "no cited source dates it",
    while its page carries "May 12, 2026" under the headline, outside the passages kept): the words of the page around its
    dateline, when the dateline is the event's own month; "" otherwise."""
    day = dateline(text)
    if not day or not date or day[:7] != str(date)[:7]:
        return ""
    y, mo, d = day.split("-")
    name = dt.date(int(y), int(mo), 1).strftime("%B")
    m = re.search(rf"\b(?:{name[:3]}[a-z]*\.? {int(d)}(?:st|nd|rd|th)?,? {y}|{int(d)}(?:st|nd|rd|th)? {name[:3]}[a-z]*\.?,? {y})\b", text[:2000])
    if not m:
        return ""
    return re.sub(r"\s+", " ", text[max(0, m.start() - 160):m.end() + 40]).strip()


_NAME_NUMBER = re.compile(r"\b(?:Cycle|Unit|Phase|Cluster|Batch|Window|Part|Section|Order No\.|Order|Docket No\.|Transition Cycle) \d+\b")

# Chain 930 (the readers of LNG tries 9 and 10, curtailment tries 1 and 2, storage tries 2 and 3: investors and lenders
# written "not disclosed" where the event's own pages name them). The store of LNG held Caturus's page of 10 June 2026
# naming the twenty banks of Commonwealth LNG's financing ("The lending group includes: ..."), and register() dropped it
# as a source because it does not repeat the amount; Delfin's investor group stood in a passage. The agent writer of
# chain 930 named them from those words. For an event of money, the line of its pages that names who pays is now
# carried with the event into the notes, and a page that names them is a source of it even when it does not hold the
# amount.
_PAYER = re.compile(r"\b(?:lending group|lenders\b|lender group|syndicate of|(?:initial |joint )?(?:coordinating )?lead arrangers?|"
                    r"bookrunners?|group of investors|investors? (?:led by|including|includes?)|led by|co-led by|"
                    r"equity (?:investors?|partners?|commitments? from)|backed by|investment from)", re.I)
_PAYER_MONEY = re.compile(r"\b(?:lending group|lenders\b|lender group|syndicate of|lead arrangers?|bookrunners?|group of investors|"
                          r"investors?\b|equity (?:investors?|partners?|commitments?))", re.I)
_MONEY_WORDS = re.compile(r"\b(?:invest\w*|financ\w*|fund(?:ing|ed|s)?\b|round|raise[ds]?|capital|equity|loans?|notes|bonds?|"
                          r"credit|debt|banks?|USD|US\$|\$\s?\d)", re.I)
_MONEY_KIND = re.compile(r"\b(?:round|financ\w*|loan|award|grant|guarantee|notes|bonds?|equity|investment)\b", re.I)


def payer_passage(text, limit=900):
    """Chain 930: the first line of a page or passage that names who pays (a lending group, a lead investor, an investor
    group) with at least two names (a list) or a lead, whitespace folded, at most `limit` characters; "" when none."""
    for line in re.split(r"\n+|(?<=[a-z0-9)])\.\s+(?=[A-Z])", text or ""):
        line = re.sub(r"\s+", " ", line.replace("**", "")).strip()
        if len(line) < 40 or not _PAYER.search(line):
            continue
        if line.count(";") + line.count(",") < 2 and not re.search(r"\b(?:co-)?led by\b", line, re.I):
            continue
        # chain 930 (the curtailment packet: "The research group led by Professor Martin Green has published ..."): a lead
        # or a backer is one of money only in a line about money
        if not _PAYER_MONEY.search(line) and not _MONEY_WORDS.search(line):
            continue
        return line[:limit]
    return ""


# Chain 930 (both readers of LNG try 1 of chain 930, 4 and 4: ten company rows "Not stated", the owners of the terminals
# never named; the store's pages named several: "Golden Pass LNG was developed by a joint venture of QatarEnergy (70%
# ownership) and ExxonMobil (30% ownership)", "Plaquemines Expansion and its affiliate, Venture Global Plaquemines LNG",
# "XRG, owned by the Abu Dhabi National Oil Company"; the writer saw only the cited passages). The line of an event's
# pages that names who owns one of its parties is carried with it into the notes.
_OWNS = re.compile(r"\b(?:(?:a |an )?(?:wholly[- ]owned |indirect |direct |majority[- ]owned )?subsidiary of|an affiliate of|its affiliates?,?|"
                   r"(?:wholly |jointly |majority[- ]|partly )?owned by|joint venture (?:of|between|among)|parent(?: company)?,?)\s+[A-Z(]")


def owner_passage(text, names, limit=600):
    """Chain 930: the first line of a page or passage that names who owns one of `names` (a subsidiary of, an affiliate,
    owned by, a joint venture of), whitespace folded, at most `limit` characters; "" when none. The line must name one
    of the names by its first word (four letters or more)."""
    keys = {k.split()[0] for n in names or [] for k in tb.corp_keys(n) if k and len(k.split()[0]) >= 4}
    if not keys:
        return ""
    for line in re.split(r"\n+|(?<=[a-z0-9)])\.\s+(?=[A-Z])", text or ""):
        line = re.sub(r"\s+", " ", line.replace("**", "")).strip()
        if len(line) < 40 or not _OWNS.search(line):
            continue
        if any(re.search(rf"\b{re.escape(k)}\b", line, re.I) for k in keys):
            return line[:limit]
    return ""


# Chain 930 (both readers of LNG try 1 of chain 930: "Trains 4 and 5, authorized at 515 Bcf/yr" for an order of 30 April
# 2026 that vacated Train 5 and cut the volume to 350 Bcf/yr; the store's line said only "an extension of its export
# commencement deadline", and the two passages shown were the order's opening, which quotes the old terms). For an
# order or decision, the line of its page that says what it grants, denies, vacates or authorizes, with a figure or its
# enumerated parts, is carried first among its passages.
_DECIDES = re.compile(r"\b(?:DOE|FERC|the Commission|the Department|the Court|the Board|NRC|EPA|it|this Order) (?:is (?:hereby )?(?:granting|denying|approving|authorizing|vacating)|"
                      r"(?:hereby )?(?:grants|denies|approves|authorizes|vacates|rescinds|grants in part))\b|\(\s*1\s*\) To [a-z]+ .{10,}?\(\s*2\s*\) To [a-z]+", re.I)


def decision_passage(text, limit=700):
    """Chain 930: the words of an order's page around the first place the agency says what it decides (DOE is granting,
    FERC approves, ... ) or lists the order's numbered parts ("(1) To extend ...; (2) To vacate ..."): from the start of
    that sentence (at most 200 characters back) to at most `limit` characters, cut at a word, whitespace folded; a table
    of contents is not read; "" when none. A page's text from a PDF has no line ends to split on, so the words are taken
    around the match."""
    flat = re.sub(r"\s+", " ", (text or "").replace("**", ""))
    for m in _DECIDES.finditer(flat):
        if "....." in flat[max(0, m.start() - 120):m.end() + 120]:
            continue      # a table of contents
        stop = flat.rfind(". ", max(0, m.start() - 200), m.start())
        start = stop + 2 if stop >= 0 else max(0, flat.rfind(" ", 0, max(0, m.start() - 200)) + 1)
        words = flat[start:start + limit]
        if len(flat) > start + limit:
            words = words.rsplit(" ", 1)[0]
        return words.strip()
    return ""


def money_event(e):
    """Chain 930: an event about money paid to a named recipient (a round, a financing, a loan, an award), by its kind or
    by an amount in its sentence."""
    return bool(_MONEY_KIND.search(str(e.get("kind") or "")) or money_forms(str(e.get("what") or "")))


# Chain 930 (LNG try 2 of chain 930, the agent writer's references: "UNITED STATES OF AMERICA DEPARTMENT OF ENERGY" for
# six orders of DOE, "RECEIVED" for Golden Pass's report, "555 Eleventh Street, N.W., Suite 1000 ..." for Delfin's): a
# page's first line taken as its title is a letterhead, a stamp or an address. Such a title is written as the order the
# page heads ("Department of Energy, Order No. 5404"), else as the event the page is cited for.
_LETTERHEAD = re.compile(r"^\s*(?:UNITED STATES OF AMERICA\b|RECEIVED\s*$|FILED\s*$|\d+ [A-Z][A-Za-z]* (?:Street|Avenue|Road|Boulevard)\b)")


def page_title(title, text, what=""):
    """Chain 930: the title a store page is listed under: its own when it is one, else the order its page heads in
    capitals in its first 3,000 characters ("ORDER NO. 3846-C"), with the agency its letterhead names, else the event's
    sentence cut at a word."""
    title = re.sub(r"\s+", " ", str(title or "")).strip()
    if title and not _LETTERHEAD.search(title):
        return title
    m = re.search(r"\bORDER NO\. ?(\d{3,5}(?:-[A-Z]{1,2})?)\b", (text or "")[:3000])
    if m:
        agency = "Department of Energy, " if re.search(r"DEPARTMENT OF ENERGY", title + " " + (text or "")[:600]) else ""
        return f"{agency}Order No. {m.group(1)}"
    words = re.sub(r"\s+", " ", str(what or "")).strip()
    if len(words) > 100:
        words = words[:100].rsplit(" ", 1)[0] + " ..."
    return words or title


_A_DAY = re.compile(r"\b(?:\d{1,2} )?(?:January|February|March|April|May|June|July|August|September|October|November|December)(?: \d{1,2},)?(?: (?:19|20)\d\d)?\b"
                    r"|\b(?:19|20)\d\d\b|\bwithin \d+ days\b|\bOrder No\. \d+(?:-[A-Z])?|\bMarkets\+")


# a ruling of the federal regulator or a court on one project: its size and its deposit are the company's, in the regulator's docket
RULING = re.compile(r"^(?:FERC|The Federal Energy Regulatory Commission|The (?:US|U\.S\.) Court)\b[^.]*\b(?:denied|refused|rejected|granted|vacated|held)\b")


def without_held(what, read=False):
    """The event's words with nothing a held grid measures, "" when nothing is left to tell. A date, a year and an order's number are
    no figures of a grid. Chain 975 (the mender of time to connect v11): of the store's checked events thirteen vanished with no word,
    since a grid held for a license stood anywhere beside any digit: FERC's refusal of USD 44.1 million to two solar projects, Berkeley
    Lab's 41 percent of signed capacity that left, two public utilities that joined Markets+ in 2028. For an event a second reader
    went through, only the sentence that holds both the grid and a figure goes, and a ruling of the federal regulator or a court on one
    project keeps that project's own size."""
    fig = lambda t: re.search(r"\d", _NAME_NUMBER.sub("", _A_DAY.sub(" ", t))) is not None      # noqa: E731
    if not _HELD_NAME.search(what) or not fig(what):
        return what
    if not read:
        return ""
    parts = re.split(r"(?<=[.!?]) (?=[A-Z])", what)
    kept = [p for p in parts if not (_HELD_NAME.search(p) and fig(p)) or RULING.search(p)]
    return " ".join(kept) if kept and kept[0] == parts[0] else ""


def register(r, store, today=None, pages=None, older=False):
    """The store's events as this run's sources: each page is a source of the run with its passages (a blocked host as
    the list stands today is not carried, and an event left with no primary page is not offered). Returns the events
    offered: [{date, what, kind, rank, ids}]. With pages ({url: text}, load_pages), a page whose dateline is the event's
    month carries the words around it as one more passage."""
    today = today or dt.date.today()
    out = []
    # chain 975: a list a second reader went through offers only the events whose page he marked right
    read_ = any(s.get("checked") for e in store.get("events") or [] for s in e.get("sources") or [])
    for e in store.get("events") or []:
        # chain 975 (both uranium readers: "once the waivers end" with no date, while the store held the Act of 2024 that ends
        # them; pellets: Drax's contract of November 2025, the EU's new start of 19 December 2025): with older=True, the
        # checked events of the first rank from before the span, which still govern the market
        if older and (in_span(e["date"], today) or int(e.get("rank") or 3) != 1 or not (e.get("state") or {}).get("checked")):
            continue
        if (not older and not in_span(e["date"], today)) or (read_ and not any(s.get("checked") for s in e.get("sources") or [])):
            continue
        what = re.sub(r"\b([Dd])ata (center)", r"\1ata\2", place_only(e["what"], e.get("parties", "")))      # chain 975: the house's spelling
        # chain 905 (time to connect try 3: "PJM Interconnection's Cycle 1 interconnection review", a name's number, kept
        # Tapestry's HyperQ event out as a held grid's figure): a name's own number (Cycle 1, Order No. 2023, Section 2110)
        # is not a figure
        what = without_held(what, any(s.get("checked") for s in e.get("sources") or []))
        if not what:
            # a held grid's own figure (an auction's megawatts): the writer would cut the sentence, and its page would
            # stand among the references with the figure in its title or address (a reader of nuclear try 4)
            continue
        ids = []
        money = money_forms(what)
        holds = [s for s in e["sources"] if any(f in " ".join([s.get("title") or ""] + list(s.get("passages") or [])).lower() for f in money)]
        payers, payer_ids = "", []
        owners, owner_ids = "", []
        names_ = [p.strip() for p in str(e.get("parties") or "").split(";") if p.strip()] or [actor_of(what, e.get("parties", ""))]
        for s in e["sources"]:
            # chain 975: a page a second reader marked right as the event's own primary page is one, whatever its host
            if not s.get("checked") and not primary_kind(s["url"], e.get("parties", "")):      # primary by the rule as it stands today
                continue
            # chain 930: the words of an event of money that name who pays, from its passages or its page
            who = payer_passage("\n".join(list(s.get("passages") or []) + [(pages or {}).get(s["url"], "")])) if money_event(e) else ""
            if holds and s not in holds and not who:      # a page that does not hold the event's amount is not its source
                continue
            # (chain 975: a federal order kept on a grid's own site, "20260924-el26-101-000.PDF", held no figure but its day and its docket,
            # and seven checked events of the queue and the time to connect went with it)
            address = re.sub(r"(?i)\b20\d\d(?:[01]\d(?:[0-3]\d)?)?\b|\b(?:er|el|rm|ad)\d\d-\d+(?:-\d{3})*", " ", (s["url"].split("/", 3)[-1] + " " + (s.get("title") or "")).replace("_", " "))
            if _HELD_HOST.search(host_of(s["url"])) and re.search(r"\d{3}", address if s.get("checked") else s["url"].split("/", 3)[-1] + " " + (s.get("title") or "")):
                continue      # a held grid's own page whose address or title carries a figure is not made a reference
            sid = None
            if holds and s not in holds:      # chain 930: a page kept for the names of who pays alone
                passages = [who]
            else:
                said = dateline_passage((pages or {}).get(s["url"], ""), e["date"])
                passages = (s.get("passages") or [None]) + ([said] if said else [])
            title_ = page_title(s.get("title", ""), (pages or {}).get(s["url"], ""), what)      # chain 930
            for passage in passages:
                passage = re.sub(r"\bc\.(\d[\d.]*)(Mt|bn|m|GW|MW|TWh)\b", r"c. \1 \2", passage) if passage else passage      # "c.3Mt" read as no 3 (pellets try 3)
                sid = r.source(s["url"], title_, s.get("page_age", ""), passage)
            if sid:
                r.sources[s["url"]]["retrieved"] = s.get("retrieved") or r.sources[s["url"]]["retrieved"]
                ids.append(sid)
                if s.get("checked"):
                    claim(r, s["url"], e["date"], e["what"])
                if who and not payers:
                    payers, payer_ids = who, [sid]
                    # the passage that names who pays is read first: a source shows three passages to the writer
                    cited = r.sources[s["url"]]["cited"]
                    if who in cited:
                        cited.remove(who)
                    cited.insert(0, who)
                # chain 930: what an order decides, in its page's words, read first among the order's passages
                if str(e.get("kind") or "").startswith("order or decision"):
                    rule_ = decision_passage((pages or {}).get(s["url"], ""))
                    if rule_:
                        r.source(s["url"], title_, s.get("page_age", ""), rule_)
                        cited = r.sources[s["url"]]["cited"]
                        cited.remove(rule_)
                        cited.insert(0, rule_)
                # chain 930: the line of its page that names who owns a party, read after who pays
                owns = "" if owners else owner_passage("\n".join(list(s.get("passages") or []) + [(pages or {}).get(s["url"], "")]), names_)
                if owns:
                    owners, owner_ids = owns, [sid]
                    cited = r.sources[s["url"]]["cited"]
                    if owns in cited:
                        cited.remove(owns)
                    cited.insert(1 if who and cited and cited[0] == who else 0, owns)
        if ids:
            out.append({"date": e["date"], "what": what, "kind": e["kind"], "rank": int(e.get("rank") or 3),
                        "ids": list(dict.fromkeys(ids)), "actor": actor_of(what, e.get("parties", "")), "law": bool(e.get("law")),
                        "payers": payers, "payer_ids": payer_ids, "owners": owners, "owner_ids": owner_ids, **_state(r, e)})
    return out


def claim(r, url, date, what):
    """Chain 975 (all five writers of try 0: 6 to 25 of the year's checked events lost a run, "the date is in no cited
    passage", "dated by its year alone"): the second reader opened the page and marked the whole claim right, its date
    with it, while the passage kept is a sentence of the page that often writes no year. The claim as it was checked is
    one more text of its source, after the page's own words, so that every later check of a date or a figure reads it."""
    m = re.fullmatch(r"(\d{4})-(\d{2})(?:-(\d{2}))?", str(date or ""))
    when = ""
    if m:
        when = f"{int(m.group(3))} " if m.group(3) else ""
        when = f"{when}{dt.date(int(m.group(1)), int(m.group(2)), 1):%B} {m.group(1)} ({date}): "
    r.source(url, "", "", f"Checked on this page by a second reader: {when}{what}")
    r.sources[url]["checked"] = True


def _state(r, e):
    """Chain 975: the present state of an event of the checked store, its page a source of the run: {} when the store has none."""
    s = e.get("state")
    if not isinstance(s, dict) or not s.get("checked") or s.get("is") not in ("final", "followed", "still open") or not s.get("what"):
        return {}
    ids = [i for i in (r.source(u, s.get("publisher") or "", "", s.get("said") or None) for u in s.get("pages") or []) if i]
    for u in (s.get("pages") or []) if ids else []:
        if u in r.sources:
            claim(r, u, s.get("date"), s["what"])
    return {"state": {"is": s["is"], "date": s.get("date") or "", "what": s["what"], "ids": ids}} if ids else {}


def notes_block(offered, store):
    """The events as the head of the notes both structure calls read."""
    if not offered:
        return ""
    days = sorted({p["day"] for p in store.get("passes") or [] if p.get("day")})
    order = sorted(offered, key=lambda e: (e["rank"], [-ord(c) for c in e["date"]]))
    # chain 930: an event of money carries the words of its page that name who pays, so that its capital row and its
    # company's latest round name them where the page does
    lines = "\n".join(f"- {e['date']} | rank {e['rank']} | {e['kind']} | {e['what']} [{', '.join(e['ids'])}]"
                      + (f" Who pays, in its page's words: \"{e['payers']}\" [{', '.join(e.get('payer_ids') or [])}]" if e.get("payers") else "")
                      + (f" Who owns, in its page's words: \"{e['owners']}\" [{', '.join(e.get('owner_ids') or [])}]" if e.get("owners") else "")
                      + (f" Where it stands now ({e['state']['is']}, {e['state']['date']}): {e['state']['what']} [{', '.join(e['state']['ids'])}]" if (e.get("state") or {}).get("is") in ("followed", "still open") else "")
                      for e in order)
    return (f"The year's events ({len(offered)}, found by the events stage" + (f" on {', '.join(days)}" if days else "") + "). Each line was read on the "
            "primary page it cites: a company's own release, an agency's, a regulator's or a grid operator's own page, an SEC filing or the established "
            "press. Rank 1 is what a principal opens the report for. Where a line and a later passage differ on one fact, the line stands:\n" + lines)


_OWN_PAGE = ("SEC filing", "agency or regulator", "grid operator", "company release")


def told_by_its_maker(store, others, log=print):
    """Chain 845 (both readers of datacenter try 4: a conditional commitment of up to USD 5 billion stood four times as
    "loans" the administration "gave", from one press headline, while the nuclear niche's store held the Department of
    Energy's own release of the day before): an event this store holds on the press alone, and that a store of another
    niche in the same folder holds on a page of the agency, the operator or the company itself, is told as that page
    tells it: its sentence, its date and its pages (this store's own pages kept after them). Returns how many changed."""
    n = 0
    for e in store.get("events") or []:
        if any(primary_kind(s["url"], e.get("parties", "")) in _OWN_PAGE for s in e["sources"]):
            continue
        for other in others:
            hit = next((o for o in other.get("events") or [] if o.get("kind") == e.get("kind") and same_event(e, o)
                        and any(primary_kind(s["url"], o.get("parties", "")) in _OWN_PAGE for s in o["sources"])), None)
            if not hit:
                continue
            log(f"  events: {e['date']} {e['what'][:70]!r} stands on the press alone; told as the {other.get('niche', 'other')} store's own-page event of {hit['date']}: {hit['what'][:90]!r}")
            urls = {s["url"] for s in hit["sources"]}
            e.update(what=hit["what"], date=hit["date"], parties=hit.get("parties", e.get("parties", "")),
                     sources=list(hit["sources"]) + [s for s in e["sources"] if s["url"] not in urls])
            n += 1
            break
    return n


def sibling_stores(path):
    """The other niches' stores kept in the folder of this one (read only)."""
    out = []
    folder = os.path.dirname(os.path.abspath(path))
    for name in sorted(os.listdir(folder)):
        full = os.path.join(folder, name)
        if name.startswith("events_") and name.endswith(".json") and not name.endswith("_pages.json") and os.path.abspath(full) != os.path.abspath(path):
            try:
                out.append(load_store(full))
            except Exception:      # noqa: BLE001  a sibling that cannot be read is not this run's fault
                continue
    return out


LATEST_DAYS = 45


def effective_rank(e, today=None):
    """Chain 875 (both readers of datacenter try 6, and try 7's list again: Texas left in the state of September, while the
    store held the governor's election of 3 November and ERCOT's verification of 10 December as second-rank lines): a
    second-rank event of the last 45 days tells where a matter stands now, and is ranked with the first (the newest of a
    rank come first)."""
    today = today or dt.date.today()
    span = _day_span(e.get("date") or "")
    # try 7's run: Holtec's fuel loading at Palisades and a power purchase agreement of 200 MW came in on the same rule;
    # a deal, a round or a plant's step is no word on where a matter stands: decisions, rules, counts and the rest only
    if e.get("kind") in (KINDS[0], KINDS[2], KINDS[3], KINDS[4], KINDS[9]):
        return int(e.get("rank") or 3)
    if int(e.get("rank") or 3) == 2 and span and span[0] >= today - dt.timedelta(days=LATEST_DAYS):
        return 1
    return int(e.get("rank") or 3)


def quarter(date):
    """The quarter a day of the year's list falls in; a day given by its year alone is a group of its own."""
    return date[:4] + (f"Q{(int(date[5:7]) + 2) // 3}" if len(date) >= 7 else "")


def keep_first_rank(changed, offered, n=12, rounds=None, weighty=None, must=None, light=None):
    """The list of the last twelve months, cut to n by weight and not by recency (the verdicts of 10 December: "the list
    is chosen by recency, not weight"). An event of the report is ranked by the stage's event of the same month that
    shares a source with it; one the stage did not find ranks between the second and the third. A line that is a row of
    the Capital table (its month and a source of the row) ranks just under the first: both readers of nuclear try 5
    missed the report's one private round in the list. Newest first.

    `must` (chain 975, a niche with a checked store: both readers of LNG try 4, whose sixteen lines of the first rank were the newest
    sixteen, so that the year began on 13 July and the closing of the Strait of Hormuz was not in it): the texts the store says the
    year cannot be told without; they stand, and the places left go to the first rank a quarter at a time. `light` says of a text that
    it is a measurement and no act: it is weighed after the acts of its rank."""
    def rank(x):
        return weight(x) + (0.25 if light is not None and light(x["text"].get("text")) else 0)

    def weight(x):
        ids = set(x["text"].get("sources") or [])
        hit = [effective_rank(e) for e in offered if e["date"][:7] == x["date"][:7] and ids & set(e["ids"])]
        if any(isinstance(row.get("date"), str) and row["date"][:7] == x["date"][:7] and ids & set(row.get("sources") or []) for row in rounds or []):
            hit.append(1.5)
        if (x["date"], x["text"].get("text")) in (weighty or ()):      # a dated sentence of a Risk, or a Capital row in its own words
            hit.append(1.5)
        return min(hit) if hit else 2.5
    order = sorted(changed, key=lambda x: (rank(x), [-ord(c) for c in x["date"]]))
    if must is not None:
        named = [x for x in order if x["text"].get("text") in must]
        held = {}
        for x in named:
            held[quarter(x["date"])] = held.get(quarter(x["date"]), 0) + 1
        rest = [x for x in order if x["text"].get("text") not in must]
        while rest and len(named) < n:
            top = [x for x in rest if rank(x) == rank(rest[0])]
            x = min(top, key=lambda y: held.get(quarter(y["date"]), 0))      # the first of the least told quarter; ties keep the newest
            held[quarter(x["date"])] = held.get(quarter(x["date"]), 0) + 1
            named.append(x)
            rest.remove(x)
        order = named
    order = order[:n]
    return sorted(order, key=lambda x: x["date"] + "-00" * (2 - x["date"].count("-")), reverse=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Thesis Builder: the year's events of a niche, from primary pages, kept in a store")
    ap.add_argument("--niche", required=True)
    ap.add_argument("--geography", default="")
    ap.add_argument("--store-dir", required=True)
    ap.add_argument("--max-usd", type=float, default=0.8)
    ap.add_argument("--searches", type=int, default=12)
    ap.add_argument("--lead-searches", type=int, default=12)
    ap.add_argument("--leads", type=int, default=12, help="the most leads a fresh reader may name in a round")
    ap.add_argument("--rounds", type=int, default=1, help="rounds of the fresh reader's completeness check")
    ap.add_argument("--no-search", action="store_true", help="no first search pass: the fresh reader reads the store's own list")
    ap.add_argument("--again", action="store_true", help="no first search and no reader: the held leads no primary page answered are looked up once more, each once")
    ap.add_argument("--no-fetch", action="store_true", help="ask for no page: an event stands on the passage the search cited alone")
    ap.add_argument("--names", metavar="STATE.json", help="a saved run of the niche: the companies it names are told to the search, for its queries only")
    ap.add_argument("--redate", action="store_true", help="no model and no request: every stored event's date read once more against its own pages by today's date check")
    ap.add_argument("--recheck", action="store_true", help="no search and no reader: every stored event is read once more against the passages of its own pages")
    ap.add_argument("--from-pages", action="store_true", help="chain 875: no search and no request: the primary pages the store holds are read for the dated events they state")
    ap.add_argument("--pages-most", type=int, default=60, help="chain 875: with --from-pages, the most pages read")
    ap.add_argument("--headlines", action="store_true",
                    help="chain 875: with --from-pages, only the pages whose headline gives a figure no held line gives, each read around that figure")
    ap.add_argument("--tidy", action="store_true", help="chain 875: no model call: the lines held merged by today's rule of one event")
    ap.add_argument("--leads-file", metavar="LEADS.txt",
                    help="chain 875: leads written down beforehand (one a line, what is expected, then \" | \" and a search), each looked up on primary pages")
    ap.add_argument("--rounds-check", metavar="STATE.json",
                    help="chain 875: each private company a saved run names (its rows, its rounds, a page title announcing a raise) is looked up for its latest round")
    ap.add_argument("--blind-check", action="store_true",
                    help="chain 875: a reader shown no list names what the twelve months should hold; each lead is matched to the store or searched on primary hosts, else written down as not found")
    args = ap.parse_args(argv)
    path = store_path(args.store_dir, args.niche, args.geography)
    log_path = path[:-5] + ".log"

    def log(line):
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(f"{dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')} {line}\n")
    os.makedirs(args.store_dir, exist_ok=True)
    store = load_store(path, args.niche, args.geography)
    names, own_hosts = "", []
    if args.names:
        st = json.load(open(args.names, encoding="utf-8"))
        names = "; ".join(dict.fromkeys(str(p.get("name") or "") for p in ((st.get("m2") or {}).get("incumbents") or {}).get("players") or [] if p.get("name")))
        own_hosts = company_hosts(st)
    if args.rounds_check and not args.names:      # chain 875: the companies asked are searched on their own hosts too (Alva Energy on alvaenergy.io)
        own_hosts = company_hosts(json.load(open(args.rounds_check, encoding="utf-8")))
    hosts = search_hosts(own_hosts)
    pages_path = path[:-5] + "_pages.json"
    pages_store = json.load(open(pages_path, encoding="utf-8")) if os.path.exists(pages_path) else {}
    count = pg.Count(os.path.join(args.store_dir, "fetch_count.json"))
    now = dt.datetime.now(dt.timezone.utc)
    run_id = "events-" + now.strftime("%Y%m%dT%H%M%SZ")
    r = tb.Researcher(log, args.max_usd)
    log(f"events stage: niche {args.niche!r}; geography {args.geography or 'any'}; store {os.path.relpath(path, ROOT)} ({len(store['events'])} events held); "
        f"writer {r.model}, small model {SMALL}; stop at USD {args.max_usd:.2f}; the first search is limited to {len(hosts)} hosts "
        f"({len(own_hosts)} of them companies' own: {', '.join(own_hosts) or 'none'})")
    rc, summary = 0, {}

    def read(rows):
        return {} if args.no_fetch else read_pages(r, rows, pages_store, run_id, dt.date.today().isoformat(), log, count)
    try:
        if args.redate:
            n = redate(store, pages_store, log, dt.date.today())
            summary = {"day": dt.date.today().isoformat(), "new": 0, "left_out": 0, "leads": 0, "leads_found": 0, "redated": n}
            store["passes"].append(dict(summary, usd=0.0, searches=0, calls=0))
        elif args.recheck:
            out = told_by_page(r, store, log, dt.date.today().isoformat())
            summary = {"day": dt.date.today().isoformat(), "new": 0, "left_out": out, "leads": 0, "leads_found": 0, "recheck": True}
            store["passes"].append(dict(summary, usd=round(r.cost, 4), searches=r.searches, calls=r.calls))
        elif args.tidy:
            gone = tidy(store, log, pages_store, dt.date.today())
            summary = {"day": dt.date.today().isoformat(), "new": 0, "left_out": 0, "leads": 0, "leads_found": 0, "tidied": gone}
            store["passes"].append(dict(summary, usd=0.0, searches=0, calls=0, search=False))
        elif args.from_pages:
            summary = from_pages(r, args.niche, args.geography, store, pages_store, log, dt.date.today(), most_pages=args.pages_most, headlines=args.headlines)
        elif args.leads_file:
            summary = leads_check(r, args.niche, args.geography, store, log, leads_of_file(args.leads_file), dt.date.today(),
                                  lead_searches=args.lead_searches, hosts=hosts, read=read, who=os.path.basename(args.leads_file))
        elif args.rounds_check:
            names = round_names(json.load(open(args.rounds_check, encoding="utf-8")))
            summary = rounds_check(r, args.niche, args.geography, store, log, names, dt.date.today(), most=args.leads,
                                   lead_searches=args.lead_searches, hosts=hosts, read=read)
        elif args.blind_check:
            summary = blind_check(r, args.niche, args.geography, store, log, dt.date.today(), most=args.leads,
                                  lead_searches=args.lead_searches, hosts=hosts, read=read)
            with open(path[:-5] + "_check.md", "w", encoding="utf-8") as f:
                f.write(check_markdown(store))
        else:
            summary = build(r, args.niche, args.geography, store, log, searches=args.searches, lead_searches=args.lead_searches, most_leads=args.leads,
                            names=names, search=not args.no_search and not args.again, rounds=args.rounds, hosts=hosts, read=read, again=args.again)
    except tb.Budget as exc:
        log(f"the stage stopped at its spending limit: {exc}; what was found is kept")
        store["passes"].append({"day": dt.date.today().isoformat(), "stopped": str(exc)[:200], "usd": round(r.cost, 4), "searches": r.searches, "calls": r.calls})
        rc = 4
    finally:
        save_store(path, store)
        if pages_store:
            json.dump(pages_store, open(pages_path + ".tmp", "w", encoding="utf-8"), default=str)
            os.replace(pages_path + ".tmp", pages_path)
    ranks = [int(e.get("rank") or 3) for e in store["events"]]
    line = (f"events stage: {len(store['events'])} events in the store (rank 1: {ranks.count(1)}, rank 2: {ranks.count(2)}, rank 3: {ranks.count(3)}); "
            f"this pass: {summary.get('new', 0)} new, {summary.get('left_out', 0)} left out, {summary.get('leads_found', 0)} of {summary.get('leads', 0)} leads answered; "
            f"{r.calls} calls, {r.searches} searches, USD {r.cost:.4f}; store {os.path.relpath(path, ROOT)}")
    log(line)
    print(line)
    return rc


if __name__ == "__main__":
    sys.exit(main())
