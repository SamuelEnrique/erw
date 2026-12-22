"""Chain 950 (session 28001), mend 5 of docs/reviews/thesis-diagnosis-2026-12-17.md: the rule in code for what may stand
in the money section (Capital) of a Thesis Builder report, and in what order.

Energy Research Warehouse (ERW). No model call, no network, no write. The diagnosis of 17 December: in chain 930's 64
verdicts the money section was named thin or holding the wrong things in 57 and held the score down in 29: a refinancing
shown as the largest new money (RNG try 4), grants of under USD 1 million as rounds (EV try 3), a project's cost beside
money raised (LNG try 3), a section that never said no venture round was found (EV try 4, wood pellets try 2). Chain 930
told the writer each of these (C18, C27, C33, C43, C65, C98) and took a project's cost out of the table (C45); this
module is the rule itself, kept by the assembly whatever the writer wrote:

  1. Every row has a class, read from the words of its own kind (and, in a run, from the passages it cites): new money
     (an equity round, a public offering, an investment, debt) or not new money (a refinancing, a part refinancing, a
     grant or award, a project's cost, a sale of tax credits, a change of owner, a guarantee).
  2. New money leads. In the table the rows of new money of the twelve months come first, in the order they stood. In
     the lead the first sentence is one whose first-named row is new money of the twelve months: a sentence is moved,
     never rewritten; when no sentence of the lead can open it, one is written from the largest such row; when no row is
     new money of the twelve months the lead opens by saying so.
  3. A refinancing, a grant or a project's cost is labelled as such: its row's kind says the word, and a lead that names
     the row without the word gains a sentence that says it.
  4. Where the section holds rows and none of the twelve months is a venture or growth round, the lead says none was
     found and says where the tool looked: how many sources the report cites, which private companies' own pages and how
     many SEC filings are among them, and whether any is a venture database. The words are of the money and the sources,
     never of the rows or of the tool's own reading (chain 905's reader on "The rows hold no public money"; chain 930's
     C56). A section with no row at all is left as the writer wrote it (C98 tells the writer what to say there).

Nothing is taken out: every row and every sentence the section held is still in it. `by_rule(capital, ...)` returns the
section and the list of what it did, each with its reason, for the run's log and for a test.
"""

import copy
import datetime as dt
import re

NEW = ("equity round", "public offering", "investment", "debt")
NOT_NEW = ("refinancing", "part refinancing", "grant or award", "project cost", "sale of tax credits", "change of owner", "guarantee")
LABELLED = ("refinancing", "part refinancing", "grant or award", "project cost")      # the classes the mend says are labelled as such
OLDER = "older money"

_REFI = re.compile(r"\brefinanc\w*|\b(?:repa(?:y|ys|id|ying)|redeem\w*|retir(?:e|ed|es|ing)|repurchas\w*|pa(?:y|id) (?:down|off))\b[^;]{0,90}?\b(?:borrowings?|debt|notes?|loans?|"
                   r"facilit(?:y|ies)|credit agreements?|bonds?|preferred)\b|\bto reduce (?:its|the) (?:credit facility )?borrowings\b", re.I)
_PART = re.compile(r"\b(?:part(?:ly|ial(?:ly)?)?|in part|a portion|some of the (?:net )?proceeds)\b|\bof which\b|"
                   r"\bUSD [\d.,]+ (?:million|billion) (?:of the (?:net )?proceeds|(?:fully )?(?:redeem|repa|repurchas)\w*)\b", re.I)
_MAY = re.compile(r"\b(?:may|might|could) include\b", re.I)
_COST = re.compile(r"\(project cost\)|\bproject cost\b|\bconstruction start\b|\bstart of construction\b", re.I)
_FID = re.compile(r"(?i:\bfinal investment decision\b)|\bFID\b")
_MONEY_WORD = re.compile(r"\b(?:financ\w+|invest(?:ment|or)s?\b(?! decision)|loan|facility|notes?|bonds?|equity|round|offering|raise[ds]?)\b", re.I)
_TAX = re.compile(r"\b(?:sale|transfer|sold|monetiz\w+) of[^.;]{0,40}\btax credits?\b|\btax credit (?:sale|transfer)s?\b(?! bridge)", re.I)
_GRANT = re.compile(r"\bgrants?\b|\bawards?\b|\bselect(?:ion|ions|ed)\b|\bincentive (?:package|award)s?\b|\bcooperative agreement\b|\btask orders?\b|\bfederal funding\b|\bcost[- ]share\b", re.I)
_OWNER = re.compile(r"\bacqui(?:sition|red|res)\b|\bmerger\b|\bcombination\b|\btake[- ]private\b|\bto take private\b|\bsale of (?:an? )?(?:\d+(?:\.\d+)?% )?(?:equity )?(?:interest|stake)\b|"
                    r"\bagreement to sell\b|\bbuyout\b|\btender offer\b|\btaken as shares\b|\bexchange of debt\b", re.I)
_GUARANTEE = re.compile(r"^(?:federal |state )?loan guarantee\b(?!\s*:)", re.I)
_OFFERING = re.compile(r"\b(?:initial )?public offering\b|\bIPO\b|\bat-the-market\b|\boffering of (?:its )?(?:class [a-z] )?common (?:stock|shares)\b|\brights offering\b", re.I)
_INSTRUMENT = re.compile(r"\bnotes?\b|\bbonds?\b|\bloans?\b|\bcredit (?:facility|agreement)\b|\bdebt\b", re.I)
_VENTURE = re.compile(r"\bpre-seed\b|\bseed\b|\bseries [a-k]\d?\b|(?<!joint )\bventure\b|\bgrowth (?:equity|round|investment|capital)\b|\b(?:funding|equity) round\b|^round\b|"
                      r"\bstrategic growth investment\b", re.I)
_ROUND = re.compile(_VENTURE.pattern + r"|\bfinancing round\b|\bstrategic investment\b", re.I)
_DEBT = re.compile(r"\bfacilit(?:y|ies)\b|\bproject financ\w+\b|\bfinancing package\b|\bconditional commitment\b|\brevolv\w+\b|\bfinancing:", re.I)
_GENERAL = {"llc", "inc", "corp", "corporation", "company", "holdings", "energy", "power", "partners", "group", "project", "phase", "the", "and", "its",
            "borrower", "subsidiary", "limited", "plc", "fuels", "renewables", "technologies", "resources", "systems", "services", "station", "storage"}
VENTURE_DATABASES = ("crunchbase.com", "pitchbook.com", "harmonic.ai", "cbinsights.com", "dealroom.co", "tracxn.com", "preqin.com")


def _head(kind):
    """The first clause of a row's kind: what the row is, before what it paid for or who took it."""
    return re.split(r"[,:;(]", kind, maxsplit=1)[0].strip() if not re.match(r"\s*\(", kind) else kind


def class_of(row, texts=()):
    """The class of a Capital row. The first clause of its kind says what the row is, and the rest of the kind only when
    the first clause names no kind of money; the whole kind says whether its proceeds repaid earlier debt. `texts` are
    the passages its sources give, read only for a debt row whose kind does not say what the money is for. One of NEW
    or NOT_NEW."""
    kind = str(row.get("kind") or row.get("round") or "")
    head = _head(kind)
    if _COST.search(kind):
        return "project cost"
    if _FID.search(head) and not _MONEY_WORD.search(head):      # a decision with no cost given and its investors named is their investment
        return "project cost" if _figure(row.get("amount")) or not _said(row.get("investors")) else "investment"
    if _TAX.search(head):
        return "sale of tax credits"
    if _REFI.search(kind) and not _MAY.search(kind):
        return "part refinancing" if _PART.search(kind) else "refinancing"
    c = _what(head) or _what(kind) or "investment"
    return refinancing_in(texts, row) or c if c == "debt" else c


def _what(t):
    if _GUARANTEE.search(t):
        return "guarantee"
    if _OFFERING.search(t):
        return "public offering"
    if _OWNER.search(t):
        return "change of owner"
    if re.search(r"\bpreferred (?:stock|equity|shares|units)\b", t, re.I):
        return "investment"
    if _INSTRUMENT.search(t):
        return "debt"
    if _ROUND.search(t):
        return "equity round"
    if _GRANT.search(t):
        return "grant or award"
    if _DEBT.search(t):
        return "debt"
    return ""


def _said(v):
    return isinstance(v, str) and bool(v.strip()) and not re.match(r"(?:not (?:disclosed|stated|named)|nd|none)\b", v.strip(), re.I)


def refinancing_in(texts, row):
    """A run's check of a debt row whose kind does not say what the money is for: "refinancing" (or "part refinancing")
    when a sentence of its cited passages holds the row's own amount and says the proceeds repay, refinance or redeem
    earlier debt; else "". With no amount the passages are not read: a release often tells two financings."""
    fig = _figure(row.get("amount"))
    if not fig:
        return ""
    for t in texts or ():
        for s in re.split(r"(?<=[.!?;])\s+", t or ""):      # chain 975: one clause, one financing (LNG: a shipping loan read as the redemption told before its semicolon)
            if re.search(fig, s, re.I) and _REFI.search(s) and not _MAY.search(s):
                return "part refinancing" if _PART.search(s) else "refinancing"
    return ""


def _figure(amount):
    """A row's amount as a pattern that finds it in a sentence ("3.25 billion" finds "USD 3.25 billion"), or ""."""
    m = re.search(r"(\d[\d,]*(?:\.\d+)?)\s*(thousand|million|billion)?", amount) if isinstance(amount, str) else None
    if not m or (not m.group(2) and len(m.group(1).replace(",", "")) < 5):
        return ""
    return rf"(?<![\d.,]){re.escape(m.group(1))}" + (rf"\s*{m.group(2)}" if m.group(2) else r"(?![\d,])")


def usd(amount):
    """A row's amount in millions of USD, or None when its words give no figure with a scale."""
    m = re.search(r"([\d,]+(?:\.\d+)?)\s*(thousand|million|billion)", amount) if isinstance(amount, str) else None
    if not m:
        return None
    return float(m.group(1).replace(",", "")) * {"thousand": 1e-3, "million": 1.0, "billion": 1e3}[m.group(2)]


def is_new(cls):
    return cls in NEW


def is_venture(row):
    """A venture or growth round: a seed, a lettered series, a round its page calls venture or growth."""
    return class_of(row) == "equity round" and bool(_VENTURE.search(str(row.get("kind") or "")))


def in_window(row, today):
    """Whether a row's date is inside the twelve months the tool reads (from the month a year before `today`). A date
    of a year alone is inside only when the whole year is. A row with no date a rule can read counts as inside; with no
    `today` every row does."""
    d = row.get("date")
    m = re.match(r"(\d{4})(?:-(\d{2}))?", d) if isinstance(d, str) else None
    if not today or not m:
        return True
    return (int(m.group(1)), int(m.group(2) or 1)) >= (today.year - 1, today.month)


_SAYS = {"refinancing": r"\brefinanc", "part refinancing": r"\brefinanc", "project cost": r"\bproject cost\b",
         "grant or award": r"\bgrants?\b|\bawards?\b|\bselect(?:ion|ed)\b|\bincentive\b|\btask orders?\b"}
_WORD = {"refinancing": "Refinancing", "part refinancing": "Part refinancing", "grant or award": "Grant or award", "project cost": "Project cost"}


def label(row, cls):
    """The row's kind with its class said, when the class is one the mend names and the kind's own words do not say it."""
    kind = str(row.get("kind") or "")
    if cls not in _SAYS or re.search(_SAYS[cls], kind, re.I):
        return kind
    return f"{_WORD[cls]}: {kind}" if kind else _WORD[cls]


def keys_of(company):
    """The words of a company's name that name it in a sentence: each capitalised word of three letters or more that is
    not a form of company (LLC, Energy, Partners), the words in its brackets the same way (the project, the parent)."""
    out = []
    for w in re.findall(r"[A-Z][A-Za-z0-9&-]{2,}", company or ""):
        if w.lower() not in _GENERAL and w not in out:
            out.append(w)
    return out


def named_rows(sentence, rounds):
    """The rows a sentence names, in the order it names them: a row is named when the sentence holds a word of its
    company's name and, where another row shares that word, the row's own amount."""
    hits = []
    keys = [keys_of(x.get("company", "")) for x in rounds]
    for i, x in enumerate(rounds):
        k = min((m.start() for key in keys[i] for m in [re.search(rf"\b{re.escape(key)}\b", sentence)] if m), default=None)
        if k is None:
            continue
        fig = _figure(x.get("amount"))
        m = re.search(fig, sentence, re.I) if fig else None
        shared = any(j != i and set(keys[j]) & set(keys[i]) for j in range(len(rounds)))
        if m:
            hits.append((m.start(), i))
        elif not shared:
            hits.append((k, i))
    return [i for _, i in sorted(hits)]


_LEANS = re.compile(r"^(?:Next|Then|These|Those|This|That|Such|It|They|Its|Their|The rest|Both|Either|Neither|Bonds followed|Also|Beside|In the same|In addition|"
                    r"The other|Other|Of these|Among them|Investors added)\b|^[^.]{0,60}\b(?:was|were|is|are) (?:larger|smaller|more|less)\b", re.I)
_NONE_FOUND = re.compile(r"\bno (?:(?:venture|equity|growth|private)\b[^.]{0,80}?\b(?:rounds?|money|financings?)|rounds?)\b[^.]{0,160}?\b(?:(?:was|were|is|are) (?:found|disclosed|announced)|exists?)\b|"
                         r"\bannounce none\b", re.I)
_WHERE = re.compile(r"\b(?:newsrooms?|news pages?|own (?:news )?pages?|filings|sources cited|databases?)\b", re.I)
_ROUND_TOLD = re.compile(r"\b(?:pre-seed|seed|series [a-k]\d?|venture|growth)\b[^.]{0,40}\bround\b|\bseries [a-k]\d?\b(?! (?:preferred|convertible|senior|notes|units|bonds|and )\b)", re.I)
_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def _month_words(date):
    m = re.match(r"(\d{4})-(\d{2})", date) if isinstance(date, str) else None
    return f"{_MONTHS[int(m.group(2)) - 1]} {m.group(1)}" if m and 1 <= int(m.group(2)) <= 12 else (date if isinstance(date, str) and re.fullmatch(r"\d{4}", date) else "")


def _amount_words(amount):
    """"3.25 billion USD" as "USD 3.25 billion"; an amount led by its currency, or with words of its own, as written;
    an amount with no figure as nothing."""
    if not isinstance(amount, str) or not re.search(r"\d", amount):
        return ""
    return re.sub(r"^((?:up to |more than |about |over |approximately )?)([\d.,]+ (?:thousand|million|billion)) USD$", r"\1USD \2", amount.strip())


def _short_kind(kind):
    """A row's kind cut at its first comma, colon, semicolon or bracket, in lower case unless it is a name (Series B)."""
    k = " ".join(_head(re.sub(r"^(?:Refinancing|Part refinancing|Grant or award|Project cost): ", "", str(kind or ""))).split()[:8])
    if re.fullmatch(r"(?:pre-)?seed", k, re.I):
        return k.lower() + " round"
    if re.match(r"Series [A-K]\b", k) or k[:2].isupper() or re.match(r"\d", k):
        return k
    return k[:1].lower() + k[1:]


def _name(x):
    return re.sub(r"\s*\([^)]*\)", "", str(x.get("company") or "")).strip()


def _row_words(x, of=True):
    """A row in words: "Fervo Energy's initial public offering of about USD 2.174 billion (May 2026)"; with of=False
    "Fervo Energy's initial public offering (about USD 2.174 billion, May 2026)"."""
    amt, when, name = _amount_words(x.get("amount")), _month_words(x.get("date")), _name(x)
    lead = f"{name}{chr(39) if name.endswith('s') else chr(39) + 's'} {_short_kind(x.get('kind'))}"
    if of:
        return lead + (f" of {amt}" if amt else "") + (f" ({when})" if when else "")
    inside = ", ".join(p for p in (amt, when) if p)
    return lead + (f" ({inside})" if inside else "")


def _list(words):
    return ", ".join(words[:-1]) + " and " + words[-1] if len(words) > 1 else (words[0] if words else "")


def where_looked(sources, players):
    """Where the tool looked for rounds, said of the sources the report cites (a report speaks of its sources, never of
    the tool's own reading: chain 930, C56): how many, the private companies of its table whose own site is among them,
    how many are SEC filings, and whether any is a venture database's. `sources` are dicts with a "url"."""
    hosts = []
    for s in sources or []:
        m = re.match(r"https?://(?:www\.)?([^/:?#]+)", str(s.get("url") or ""))
        if m:
            hosts.append(m.group(1).lower())
    if not hosts:
        return ""
    labels = {h.split(".")[-2].replace("-", "") if h.count(".") else h for h in hosts}
    own = []
    for p in players or []:
        if str(p.get("status") or "").lower() != "private":
            continue
        key = "".join(w.lower() for w in re.findall(r"[A-Za-z0-9]+", _name({"company": p.get("name")})) if w.lower() not in _GENERAL)
        if len(key) >= 4 and any(len(lab) >= 4 and (lab.startswith(key) or key.startswith(lab)) for lab in labels) and _name({"company": p["name"]}) not in own:
            own.append(_name({"company": p["name"]}))
    sec = sum(1 for h in hosts if h == "sec.gov" or h.endswith(".sec.gov"))
    bases = sorted({b for b in VENTURE_DATABASES for h in hosts if h == b or h.endswith("." + b)})
    parts = (["the own pages of " + _list(own)] if own else []) + ([f"{sec} SEC filing{'s' if sec != 1 else ''}"] if sec else [])
    n = len(hosts)
    if n == 1:
        return "The 1 source cited here is the place looked; it is " + ("a venture database." if bases else "no venture database.")
    out = f"The {n} sources cited here " + (f"include {_list(parts)}" if parts else "are the places looked")
    return out + (f"; {_list(bases)} {'is a venture database' if len(bases) == 1 else 'are venture databases'}." if bases else "; no venture database is among them.")


_PLURAL = {"refinancing": "refinancings", "part refinancing": "part refinancings", "grant or award": "grants and awards", "project cost": "projects' costs",
           "sale of tax credits": "sales of tax credits", "change of owner": "changes of owner", "guarantee": "guarantees", OLDER: OLDER}
_UNSAID = {"refinancing": ("A refinancing, not new money", r"refinanc|repa(?:y|id)|redeem"), "part refinancing": ("In part a refinancing", r"refinanc|repa(?:y|id)|redeem|repurchas"),
           "grant or award": ("A grant or award, not money from investors", r"\bgrants?\b|\bawards?\b|\bselect\w+|\bincentives?\b|\btask orders?\b|public money|\bfederal funding\b"),
           "project cost": ("A project's cost, not money raised", r"\bcosts?\b|\bvalued at\b|\bdecided at\b")}


def by_rule(capital, players=None, looked="", texts_of=None, today=None, log=None, led=False):
    """The money section by the rule: rows classed, labelled and ordered, the lead led by new money, and where no venture
    round of the twelve months stands, the sentence that says so and where the tool looked. Returns (section, done):
    `done` lists each thing the rule did as {"what", "text", "because"}. `texts_of(ids)` gives a row's cited passages in
    a run; `looked` is `where_looked`'s sentence; `today` a date, for the twelve months."""
    cap = copy.deepcopy(capital)
    rounds = cap.get("rounds") or []
    fact = cap.get("fact") if isinstance(cap.get("fact"), dict) else {"text": str(cap.get("fact") or ""), "sources": []}
    done = []

    def did(what, text, because):
        done.append({"what": what, "text": text, "because": because})
        if log:
            log(f"    capital by rule ({what}): {because}: {text[:120]!r}")

    classes = [class_of(x, texts_of(x.get("sources") or []) if texts_of else ()) for x in rounds]
    inside = [in_window(x, today) for x in rounds]
    shown = [c if ok else OLDER for c, ok in zip(classes, inside)]
    # 3. labelled as such, in the table
    for x, c in zip(rounds, classes):
        named = label(x, c)
        if named != str(x.get("kind") or ""):
            did("labelled", f"{x.get('company')}: {named}", f"the row is {c} and its kind did not say so")
            x["kind"] = named
    # 2. new money leads, in the table
    lead_rows = [i for i, c in enumerate(classes) if is_new(c) and inside[i]]
    order = lead_rows + [i for i in range(len(rounds)) if i not in lead_rows]
    # chain 975 (six readers of six reports: "The Capital table is not in date order", "no visible order"): beside a checked
    # store the lead names the largest of each kind of money and each row's kind says what it is, so the table keeps its dates
    if order != list(range(len(rounds))) and not led:
        first_other = next(i for i in range(len(rounds)) if i not in lead_rows)
        moved = [i for i in lead_rows if i > first_other]
        did("rows ordered", f"{len(moved)} row(s) of new money moved above {_name(rounds[first_other])}'s row ({shown[first_other]})",
            "new money of the twelve months comes first in the table")
        cap["rounds"] = [rounds[i] for i in order]
    # 2. new money leads, in the lead
    sents = _sentences(fact.get("text", ""))
    named = [named_rows(s, rounds) for s in sents]
    kind_of = ["new" if n and n[0] in lead_rows else "other" if n else "none" for n in named]
    added = []
    if sents and lead_rows and not led and kind_of[0] != "new" and not (kind_of[0] == "none" and "other" not in kind_of and "new" not in kind_of):
        can = next((j for j, k in enumerate(kind_of) if k == "new" and not _LEANS.match(sents[j])), None)
        opened = f"{_name(rounds[named[0][0]])}'s row ({shown[named[0][0]]})" if named[0] else "a sentence that names no row"
        if can is not None:
            did("lead reordered", sents[can], f"the lead opened with {opened}; its own sentence on new money opens it")
            sents.insert(0, sents.pop(can))
            named.insert(0, named.pop(can))
        else:
            top = max(lead_rows, key=lambda i: (usd(rounds[i].get("amount")) or 0, -i))
            line = f"Among the new money found in the twelve months is {_row_words(rounds[top])}."
            did("lead sentence written", line, f"the lead opened with {opened} and no sentence of its own could open it")
            sents.insert(0, line)
            named.insert(0, [top])
            added += rounds[top].get("sources") or []
    elif rounds and not lead_rows and not re.search(r"\bno (?:wholly )?(?:new )?money of the twelve months was found\b", fact.get("text", ""), re.I):
        kinds = sorted(set(shown), key=lambda c: (NOT_NEW + NEW + (OLDER,)).index(c))
        if kinds == [OLDER]:
            line = "No money of the twelve months was found: every sum below is older."
        else:
            line = f"No {'wholly ' if 'part refinancing' in kinds else ''}new money of the twelve months was found: the {'sums' if any(usd(x.get('amount')) for x in rounds) else 'deals'} below are {_list([_PLURAL.get(k, k) for k in kinds])}."
            if len(rounds) == 1 and _PLURAL.get(kinds[0], kinds[0]) != kinds[0]:      # wood pellets try 6: "the deals below are changes of owner" over one row
                line = f"No {'wholly ' if 'part refinancing' in kinds else ''}new money of the twelve months was found: the one {'sum' if usd(rounds[0].get('amount')) else 'deal'} below is a {kinds[0]}."
        did("lead sentence written", line, "no row is new money of the twelve months and the lead did not say so")
        sents.insert(0, line)
        named.insert(0, [])
    # 3. labelled as such, in the lead
    unsaid = {}
    for s, n in zip(sents, named):
        for i in n:
            c = classes[i]
            if c in _UNSAID and not re.search(_UNSAID[c][1], s, re.I) and i not in unsaid.get(c, []):
                unsaid.setdefault(c, []).append(i)
    told = {i for c in unsaid for i in unsaid[c]}
    for s, n in zip(sents, named):      # a row one sentence names without the word and another names with it is labelled
        for i in n:
            if i in told and re.search(_UNSAID[classes[i]][1], s, re.I):
                unsaid[classes[i]].remove(i)
                told.discard(i)
    for c in LABELLED:
        if unsaid.get(c):
            line = f"{_UNSAID[c][0]}: {'; '.join(_row_words(rounds[i], of=False) for i in unsaid[c])}."
            did("lead sentence written", line, f"the lead named a {c} without the word")
            sents.append(line)
            added += [s_ for i in unsaid[c] for s_ in rounds[i].get("sources") or []]
    # 4. no venture round found: say so, and where the tool looked. A sentence on the money, never on the rows (chain
    # 905: "The rows hold no public money" reads as a machine's). A section with no row at all is the writer's (C98)
    # chain 975 (both crude readers: "No venture or growth round ... was found" two lines above Sixth Street's purchase of over
    # USD 1.5 billion of Kpler's shares): money for a private company's own shares is told by its row, whatever it is called
    # (LNG try 5: "No venture or growth round ... was found" after "The largest equity round below is MidOcean Energy's", and over a
    # row of GHGSat's convertible notes: a private company's equity raise or convertible paper is a round of its own)
    shares_ = re.compile(r"\bshares? by (?:a |an )?new investors?\b|^equity raise\b|^convertible notes?\b|^series [a-h]\d?\b", re.I)      # (renewable diesel try 6: LanzaJet's "Series A preferred stock ... and an earlier UK government grant", read as a grant)
    if rounds and not any(re.match(r"No (?:wholly )?(?:new )?money of the twelve months was found: the one ", s) for s in sents) and not any(ok and (is_venture(x) or shares_.search(str(x.get("kind") or ""))) for x, ok in zip(rounds, inside)) and not any(_round_told(s, today) for s in sents):
        at = next((j for j, s in enumerate(sents) if _NONE_FOUND.search(s)), None)
        if at is None:
            line = "No venture or growth round of the twelve months was found." + (f" {looked}" if looked else "")
            did("none found written", line, "no row of the twelve months is a venture or growth round and the lead did not say so")
            sents.append(line)
        elif looked and looked not in " ".join(sents) and not _WHERE.search(" ".join(sents[at:at + 2])):
            did("where it looked written", looked, "the lead says no round was found and not where the tool looked")
            sents.insert(at + 1, looked)
    cap["fact"] = dict(fact, text=" ".join(s for s in sents if s), sources=list(dict.fromkeys(list(fact.get("sources") or []) + added)))
    return cap, done


def _round_told(sentence, today):
    """Whether a sentence of the lead tells of a venture or growth round of the twelve months (one the rows may not
    hold): it names a seed, a lettered series or a venture or growth round, does not say none was found, and gives no
    month, or one inside the twelve months."""
    if not _ROUND_TOLD.search(sentence) or _NONE_FOUND.search(sentence):
        return False
    m = _ROUND_TOLD.search(sentence)
    near = sentence[max(0, m.start() - 60):m.end() + 60]
    when = [(int(y), _MONTHS.index(mo) + 1) for mo, y in re.findall(r"\b(" + "|".join(_MONTHS) + r") (\d{4})\b", near)]
    return not today or not when or any(w >= (today.year - 1, today.month) for w in when)


_ABBR = re.compile(r"(?:\b(?:U\.S|Inc|Corp|Co|Ltd|No|Nos|L\.P|L\.L\.C|N\.A|S\.A|vs?|St|Dr|Mr|Ms|Jr|Sr|e\.g|i\.e|H\.R|S\.B)\.|\b[A-Z]\.)$")


def _sentences(t):
    out = []
    for p in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"(])", t or ""):
        if out and _ABBR.search(out[-1]):
            out[-1] += " " + p
        elif p.strip():
            out.append(p.strip())
    return out


def today_of(built):
    """The day a report was built, from its "built" stamp (2026-12-15T14:37:19Z), or None."""
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", str(built or ""))
    return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else None
