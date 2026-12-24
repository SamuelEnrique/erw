#!/usr/bin/env python3
"""Thesis Builder: the year's list and the laws of a niche with a checked store (chain 975, session 31006). INTERNAL.

Energy Research Warehouse (ERW). No model call, no network. The nine writers of chain 975's second try each retold the
store's events, and the assembly's rules for unchecked lines then merged two events into one, told a present state twice,
moved a day, or cut a line by weight before the laws had left the list. The store's sentences were read on their pages and
marked right by a second reader, so they are the list:

  lines()    the year's list: each checked event of the first and second rank once, with where it stands now
  policy()   the laws, orders and rules among them, told once, under Policy, and taken out of the list
"""

import datetime as dt
import re

import events as ev

MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
_TOK = re.compile(r"\d[\d,.]*\d|\d|[a-z]{4,}")
_AGENCY = re.compile(r"\b(?:Department|Commission|Courts?|Agency|Administration|Bureau|Board|Congress|House|Senate|Treasury|President|Governor|Legislature|Council|Parliament|"
                     r"[Gg]overnments?|General Assembly|Ministry|Office of|Revenue Service|Cooperative Service|Federal Register|White House|EPA|FERC|NRC|DOE|USDA|IRS|PUCT?|CPUC|CARB|ERCOT|CAISO|California ISO|"
                     r"Independent System Operator|Reliability Council|PJM|SPP|Southwest Power Pool|MISO|NYISO|ISO New England|European Union|Ofgem|Attorneys? General|Interior|States? of|states?)\b")
# a company's own affair, whatever body it stands before
_NOT_PUBLIC = re.compile(r"\b(?:Defense Council|Club|Alliance|Association|Coalition|Manufacturers|Foundation|Energy Council|Trade Council|Ltd|LLC|Inc|Corp|announces?|approves?|issues?|orders?|signed|proposes?|suing|sues?)\b", re.I)
_COURT = re.compile(r"\b(?:the )?((?:US |U\.S\. )?(?:Court of Appeals for the )?(?:D\.C\.|First|Second|Third|Fourth|Fifth|Sixth|Seventh|Eighth|Ninth|Tenth|Eleventh|Federal) Circuit|"
                    r"(?:US |U\.S\. )?District Court for the [A-Z]\w+ District of [A-Z]\w+(?: [A-Z]\w+)?)")
_OWN_AFFAIR = re.compile(r"\b(?:class action|securities|arbitrat\w+|shareholders?|delist\w*|bid price|closing bid|Nasdaq|its shares|settle(?:d|ment)|penalt\w+|fined)\b|"
                         r"\b(?:sold|sells|sale of)\b[^.]{0,60}\b(?:tax )?credits\b", re.I)
_ONE_CASE = re.compile(r"\b(?:licen[cs]es?|licen[cs]ed|permits?|application|petition of|expansion|corrective action|complaint by)\b", re.I)
_PROGRAMME = re.compile(r"\b(?:programmes?|programs?|round of|grants?|states|solicitation|funding opportunity)\b", re.I)


def share(text, other):
    """The share of `other`'s words and numbers that `text` holds."""
    want = set(_TOK.findall(str(other).lower()))
    return len(want & set(_TOK.findall(str(text).lower()))) / len(want) if want else 0.0


_HAPPENED = (r"\b(?:was|were) (?:held in|vetoed|signed|rejected|withdrawn|tabled|struck down)\b|\bdied in\b", r"\bbeg[au]n\b|\bstarted\b", r"\bcompleted\b|\bfinished\b", r"\bno decision\b|\bundecided\b|\bnot (?:yet )?decided\b", r"\bresumed\b", r"\brejected\b|\bdenied\b",
             r"\bwithdr[ae]wn?\b", r"\bvacated\b", r"\bnot (?:yet )?(?:signed|closed|begun|started|approved|issued|running)\b")


def told(text, state):
    """Does a line already say what its present state says: six of ten of its words, or six words of it in a row?"""
    if not state:
        return True
    # chain 975 (uranium try 3: "plans to begin a campaign ... in December" kept, "the campaign had begun in December" taken
    # for its repeat; EV: "no decision had been made" on the offer): a state that says it happened, or did not, is news
    if any(re.search(x, str(state), re.I) and not re.search(x, str(text), re.I) for x in _HAPPENED):
        return share(text, state) >= 0.95
    # biodiesel try 2: "971 million gallons in the first eight months of 2026, against 775 million" taken for a repeat of the
    # yearly counts: figures the line does not hold are news
    figs = lambda t: {n.rstrip(".,") for n in re.findall(r"(?<![\w.])\d[\d,.]*", str(t))} - {str(y) for y in range(2000, 2100)}      # noqa: E731
    if len({n for n in figs(state) - figs(text) if len(n) >= 3}) >= 2:
        return False
    if share(text, state) >= 0.6:
        return True
    ws, run = (re.findall(r"[a-z0-9]+", str(t).lower()) for t in (state, text))
    joined = " " + " ".join(run) + " "
    return any(" " + " ".join(ws[i:i + 6]) + " " in joined for i in range(len(ws) - 5))


def plain(t):
    """A store cell's words without what they say of the reading itself ("the page gives no shares", "no later page read
    says it has been taken up again"): true, and nothing a report's reader can use."""
    t = str(t or "")
    # chain 975 (crude try 1: "$1.5bn", "$50m" beside "USD 2.55 billion"): money in one form
    t = re.sub(r"(?<![A-Za-z])(?:US)?\$\s?(\d[\d,]*(?:\.\d+)?)(?:\s?(bn|billion|mn|m|million|k|tn|trillion)\b)?",
               lambda m: f"USD {m.group(1)}" + ({"b": " billion", "m": " million", "k": ",000", "t": " trillion"}[m.group(2)[0].lower()] if m.group(2) else ""), t)
    t = re.sub(r"\s*\([^()]*\bpage\b[^()]*\)", "", t)
    t = re.sub(r"^No (?:later )?page read [^:.]*:\s*(\w)", lambda m: m.group(1).upper(), t)
    t = re.sub(r"[;,]\s*(?:no (?:later )?page read|the page (?:does not|gives no|names no))[^.;]*", "", t, flags=re.I)
    t = re.sub(r",? the only backers? named on the page", "", t)
    t = re.sub(r"[;,]\s*(?:and )?no [^.;,]* is on the page|[;,]\s*(?:the update read|the page) says nothing[^.;]*| at the last dated page found|", "", t)
    t = re.sub(r", as [A-Z]\w+ stated(?: it)?(?: in ([^,.;]+))?", lambda m: f" ({m.group(1)})" if m.group(1) else "", t)
    t = re.sub(r"\b([Ll])icence(s?)\b", r"\1icense\2", t).replace("programme", "program").replace("Programme", "Program")      # the site's American spelling
    t = re.sub(r",? (?:the only raise|the latest) its pages tell of|,? whom the page does not name", "", t)      # "machine voice", both biodiesel readers
    t = re.sub(r"\bthe page gives the rest as\b", "the rest are", t)
    t = re.sub(r",? its stage not named in the filing(?: \([^)]*\))?", "", t)
    t = re.sub(r",? beside a noncontrolling interest the page does not name", ", beside a noncontrolling interest", t)
    t = re.sub(r"(?:^|(?<=[.!?]))\s*[^.!?]*\b(?:no (?:later|further|newer) [^.!?]* (?:was|were|is) found|stands? on [^.!?]* page)\b[^.!?]*[.!?]", "", t, flags=re.I)
    t = re.sub(r",? of which [^,;]*conversion of SAFEs", "", t)
    t = re.sub(r"[;,] (?:and )?no [^.;]*\bread here\b", "", t)      # home solar: "no finding stands among the Federal Register's later notices ... read here"
    t = re.sub(r",? (?:is|are) (?:its|the)(?: only)?(?: named)? (?:backers?|investors?|owners?)(?: it names| it named| named)?(?: in its latest round)?(?=[.,;]|$)", "", t)      # "Backed by TSG ..., is its named backer"
    return "" if re.fullmatch(r"\s*not named on the (?:page|form)\.?\s*", t, re.I) else re.sub(r"\s{2,}", " ", t).strip()


def in_words(day):
    m = re.fullmatch(r"(\d{4})-(\d\d)(?:-(\d\d))?", str(day or ""))
    return "" if not m else (f"{int(m.group(3))} " if m.group(3) else "") + f"{MONTHS[int(m.group(2)) - 1]} {m.group(1)}"


def stands(e):
    """Where a matter that moved on, or is still open, stands now, with its day when the sentence gives none; "" else."""
    s = e.get("state") or {}
    t = plain(s.get("what"))
    if s.get("is") == "final" and e.get("law") and t:
        # chain 975 (the writer of geothermal try 3: "H.R. 2347 says only 'reforms federal permitting'", its terms for geothermal in the
        # state of the same event): what a finished law or order sets, when it brings figures its line does not
        figures_ = lambda x: set(re.findall(r"(?<![\w.])\d[\d,.]*(?:%|(?=\b))", re.sub(r"\b(?:\d{1,2} )?(?:" + "|".join(MONTHS) + r")(?: \d{4})?\b", " ", str(x)))) - {str(y) for y in range(1990, 2100)}      # noqa: E731
        return "" if len(figures_(t) - figures_(e.get("what"))) < 2 else t if t.endswith((".", "!", "?")) else t + "."
    if s.get("is") not in ("followed", "still open") or not t:
        return ""
    if not re.search(r"\b(?:19|20)\d\d\b|\b(?:" + "|".join(MONTHS) + r")\b", t) and in_words(s.get("date")) and s["date"] != e.get("date"):
        t = t.rstrip(".") + f" (as of {in_words(s['date'])})."
    return t if t.endswith((".", "!", "?")) else t + "."


def same_event(a, b):
    """Two events of the store that are one: a page in common, the same month or the same present state, and most of the
    shorter one's words (the curtailment store held one decision of the utilities' commission twice)."""
    near = a["date"][:7] == b["date"][:7]
    one_state = bool((a.get("state") or {}).get("what")) and (a.get("state") or {}).get("what") == (b.get("state") or {}).get("what")
    alike = max(share(a["what"], b["what"]), share(b["what"], a["what"]))
    # (an act and the act that answers it weeks later share a present state and are two: biodiesel, the exemptions of 31
    # August and the proposal of 13 October)
    days = abs((_day(a["date"]) - _day(b["date"])).days)
    return (near and set(a["ids"]) & set(b["ids"]) and alike >= 0.6) or (one_state and alike >= 0.45 and days <= 31)


def lines(events, checked_ids, since, most_rank=2):
    """The year's list from the checked events: [{date, what, sources, ev}], the weightier of two that are one."""
    out = []
    for y in sorted(events, key=lambda y: (int(y.get("rank") or 3), [-ord(c) for c in y["date"]])):
        if int(y.get("rank") or 3) > most_rank or not set(y["ids"]) & checked_ids or len(y["date"]) < 7:
            continue
        if y["date"] < (since.isoformat() if len(y["date"]) == 10 else since.isoformat()[:7]):
            continue
        if any(same_event(y, z["ev"]) for z in out):
            continue
        twin = next((z for z in out if len(y["date"]) == 10 and z["date"] == y["date"] and z["ev"]["ids"][:1] == y["ids"][:1] and y.get("actor") and z["ev"].get("actor") == y["actor"]), None)
        # (renewable diesel try 6, writer and both readers: four of EPA's facts of 27 March 2026 on one line of 200 words): two short
        # lines are joined; a longer one is a line of its own, which stands or falls by its own weight
        if twin is not None and not told(twin["what"], plain(y["what"])) and len(f"{twin['what']} {plain(y['what'])}".split()) > 60:
            twin = None
        if twin is not None:      # EV: one announcement of IONNA and Circle K on two lines
            if not told(twin["what"], plain(y["what"])):
                twin["what"] = twin["what"].rstrip() + " " + plain(y["what"])
            continue
        what, now = plain(y["what"]), stands(y)
        due = re.search(r",? with [^.,;]{3,60} due (?:by|on) (\d{1,2} [A-Z][a-z]+ \d{4})\.$", what)
        if due and due.group(1) in now:      # crude try 1: the day notices are due, told in the event and again in the sentence after it
            what = what[:due.start()] + "."
        s = y.get("state") or {}
        add = bool(now) and not told(what, now)
        out.append({"date": y["date"], "what": what + (" " + now if add else ""), "sources": list(dict.fromkeys(list(y["ids"]) + (list(s.get("ids") or []) if add else []))), "ev": y})
    # a present state that is itself an event of the list is told there (LanzaJet's notes, on their own line and on February's)
    for z in out:
        s, now = z["ev"].get("state") or {}, stands(z["ev"])
        # a license since vacated, an outlook since cut: a reader of the older line must see it there too (crude try 1)
        # (nor does a law lose it: the order that waived the Graham Act was then left out by weight, and its duties of 500% stood
        # as in force: uranium try 5, its writer and reader b)
        if now and z["what"].endswith(now) and not z["ev"].get("law") and not _TURNED.search(now) and any(y is not z and y["date"] == s.get("date") and share(y["what"], s.get("what")) >= 0.6 for y in out):
            z["what"] = z["what"][:-len(now)].rstrip()
            z["sources"] = list(z["ev"]["ids"])
    return out


def agency(e, line, publisher):
    """The body an act is by: the event's own maker when it is a public body or a grid operator, else its page's publisher
    (pellets: a state's penalty on a company stood under the company's name), else ""."""
    for x in (ev.opens_with(line), e.get("actor"), *[p.strip() for p in str(e.get("parties") or "").split(";")][:1], publisher):
        x = re.sub(r"^[Tt]he ", "", str(x or "").strip())
        if re.search(r"\b(?:Bill|Note|Enrolled|Resolution|Docket|Act)\b|\d", x):      # home solar try 1: "Fiscal and Policy Note, House Bill 1532" is a paper, no body
            continue
        own = re.match(r"(.+?)['\u2019]s\b", x)      # "Bureau of Land Management's Utah" is the bureau; "California's Air Resources Board" the board
        x = own.group(1) if own and _AGENCY.search(own.group(1)) else x
        if x and _AGENCY.search(x) and len(x.split()) <= 12 and not _NOT_PUBLIC.search(x):
            return x
    m = re.match(r"(?:The )?((?:[A-Z][\w.&'-]*|of|for|the|and)(?: (?:[A-Z][\w.&'-]*|of|for|the|and))*)(?: \([A-Z]{3,}\))?(?= )", line)      # who the sentence opens with
    if m and _AGENCY.search(m.group(0)) and not _NOT_PUBLIC.search(m.group(0)):
        return m.group(1).strip()
    m = _COURT.search(line)      # a suit of others is before its court
    return m.group(1) if m else ""


_TURNED = re.compile(r"\b(?:vacat|waiv|suspend|cut\b|lower|revers|withdr|cancel|closed\b|replac|overturn|postpon|delay|den(?:y|ied)|block|paus|stopp|fell|struck|revok|sued|expired|bankrupt)", re.I)


def still_worth(why, title, today=None):
    """A present state under Policy without a deadline that has passed ("It is a proposed rule, with comments due by 13
    October 2026", read in December), and nothing when all it adds is that a proposal is a proposal."""
    today = today or dt.date.today()

    def past(m):
        day = dt.date(int(m.group(4)), MONTHS.index(m.group(3)) + 1, int(m.group(2)))
        return "" if day < today else m.group(0)
    out = re.sub(r"(,? (?:with|and) comments (?:were )?due (?:by|on) )(\d{1,2}) (" + "|".join(MONTHS) + r") (\d{4})", past, why)
    return "" if re.fullmatch(r"(?:It is|This is|The rule is)(?: still)? (?:a|only a)? ?propos(?:ed rule|al|ed)[^.,;:]{0,20}\.", out.strip()) and re.search(r"\bpropos", title) else out


def is_policy(e, line):
    """Is an event of the store a law, an order, a rule or a programme, not one company's own affair?"""
    kind = e.get("kind")
    if kind not in ev.POLICY_KINDS or _OWN_AFFAIR.search(line):
        return False
    if kind == ev.KINDS[1]:
        return bool(_PROGRAMME.search(line))
    return not (kind == ev.KINDS[5] and _ONE_CASE.search(line))


def policy(changed, actions, fact, by_src, log, most=14):
    """(the Policy actions, the year's list without them). changed: [{date, text: {text, sources}, ev}]."""
    told_, keep = [], []
    for x in changed:
        y = x.get("ev")
        line = x["text"]["text"].strip()
        page = next((by_src[i] for i in (y or {}).get("ids", []) if i in by_src and by_src[i].get("checked")), None)
        if not y or not page or len(told_) >= most or not is_policy(y, line):
            keep.append(x)
            continue
        now = stands(y)
        title = plain(y["what"]) if line.startswith(plain(y["what"])) else line      # as the number check left it
        who = agency(y, title, str(page.get("title") or "").split(":")[0]) or ("Congress" if re.search(r"\b(?:Act|Public Law|H\.R\.|bill)\b", title) else "")
        # (geothermal try 3: the credit's end for wind and solar in the paragraph, and its years for geothermal nowhere: the act's own line
        # stands, and the paragraph that names the same law goes)
        sets_ = (y.get("state") or {}).get("is") == "final" and now and re.search(r"\bPublic Law \d+-\d+|\bH\.R\. ?\d+", title)
        if not who or share(fact or "", title) >= 0.6 and not sets_:
            keep.append(x)      # nobody's act, or what the Policy paragraph tells already
            continue
        why = still_worth("" if told(title, now) or not line.endswith(now) else now, title)
        told_.append((x, {"date": x["date"], "agency": who, "title": title, "why": why, "url": page["url"], "read": "", "event": line, "checked": True, "sources": list(x["text"]["sources"])}))
    # one act on two days (a plan published and approved within weeks, a rule proposed and adopted): the later stands
    out = []
    for x, a in sorted(told_, key=lambda t: t[1]["date"], reverse=True):
        # (two events of one day are two acts: FERC's two rehearing orders of 22 January 2026, for two operators; time to connect try 5)
        twin = next((b for b in out if a["date"] != b["date"] and abs((_day(a["date"]) - _day(b["date"])).days) <= 60 and max(share(a["title"], b["title"]), share(b["title"], a["title"])) >= 0.6), None)
        # (a draft whose present state is the approval listed a week later: time to connect, the 2025-2026 plan)
        s = x["ev"].get("state") or {}
        twin = twin or next((b for b in out if s.get("date") and s["date"] == b["date"] and share(b["title"], s.get("what")) >= 0.5), None)
        # renewable diesel try 5: EPA's 29 exemptions from 1.76 billion credits, lost to a later line that gives neither
        told_fig = lambda t: set(re.findall(r"\d[\d,.]*\d|\d", str(t))) - {str(y_) for y_ in range(1990, 2100)}      # noqa: E731
        if twin is not None and len(told_fig(a["title"]) - told_fig(twin["event"]) - set(a["date"].split("-"))) >= 2:
            twin = None
        if twin is not None:
            log(f"    policy: the act of {a['date']} is told by the line of {twin['date']}: {a['title'][:90]!r}")
            twin["sources"] = list(dict.fromkeys(twin["sources"] + a["sources"]))
            continue
        out.append(a)
    # where the act stands now is part of its line, as in the year's list: under "why" it read as a reason (five writers of try 3)
    for a in out:
        a["title"], a["why"] = (a["title"].rstrip() + " " + a["why"]).strip(), ""
    if told_:
        if len(out) >= 4:      # biodiesel: four laws of the store, each told again under its Federal Register title
            # (the writer of crude try 6: the rule on oil pipelines' yearly rates, told by no line of the store, went without a word)
            again = lambda a: any(abs((_day(a["date"]) - _day(b["date"])).days) <= 60 and share(b["title"], a["title"]) >= 0.2 for b in out)      # noqa: E731
            gone = [a for a in actions if "federalregister.gov" in str(a.get("url")) and (len(a["date"]) < 7 or again(a) or _ONE_FIRM.search(str(a["title"])))]
            for a in gone:
                why_ = "a notice on one company's project" if _ONE_FIRM.search(str(a["title"])) else "its act the store's own lines tell"
                log(f"    policy: a document of the Federal Register, {why_}; not listed: {a['title'][:90]!r}")
            actions = [a for a in actions if a not in gone]
        rest = [a for a in actions if not any(len(a["date"]) >= 7 and abs((_day(a["date"]) - _day(b["date"])).days) <= 45 and share(b["title"], a["title"]) >= 0.4 for b in out)]
        log(f"    policy: {len(out)} law(s), order(s) and rule(s) of the checked store told under Policy, once, and not in the year's list")
        return sorted(rest + out, key=lambda a: a["date"], reverse=True), keep
    return actions, keep


# (LNG replayed: "Longboard TerminalCo, LLC; Notice of Scoping Period Requesting Comments on ..." is a filing on one plant, not policy)
_ONE_FIRM = re.compile(r"(?:\b(?:LLC|Inc|L\.?P|Corp|Corporation|Company|Co|Partners|Ltd)\b\.?|\bet al\.?);|^Notice of (?:Scoping|Intent|Application|Request|Filing|Availability)\b", re.I)
_MEASURED = re.compile(r"\b(?:counted|averaged|found that the (?:share|number|cost|price)|came from|carried a|made [\d,.]+ [GMT]Wh|rose|fell|grew|stood at|estimated|assume"
                       r"|(?:said|reported|wrote) (?:that )?[^.]*\b(?:averaged|rose|fell|cost))\b")
_ACTED = re.compile(r"\b(?:agree|b[ou]+ght|buy|s[eo]ld|sell|clos|sign|filed|sued|announce|beg[au]n|open|issue|approv|vacat|complet|start|raise|cut|launch|took|pric(?:ed|ing) an?|merge|acqui|won\b|lost|reject|grant"
                    r"|propos|authoriz|designat|end(?:ed|s)\b|stop|purchas|buil[dt]|licen[sc]|export(?:ed)? its first|contract|commit|invest|bankrupt|adding|execut|gave up|waive|ask|set\b|sent\b|join|put into|in service"
                    r"|enter|plac|order|default|dumped|unjust|qualify|record\b)")


def is_count(what):
    """Is a line of the year a measurement (a customs count, a price averaged over a quarter) and no act of anyone? Six readers of the last
    tries: "a statistic, not an event". It is weighed after the acts of its own rank, so that it stands where there is room."""
    first = re.split(r"(?<=[a-z\d)])\. (?=[A-Z])", str(what or ""))[0]
    return bool(_MEASURED.search(first)) and not _ACTED.search(first)


def _day(d):
    return dt.date.fromisoformat((d + "-15" if len(d) == 7 else d)[:10])
