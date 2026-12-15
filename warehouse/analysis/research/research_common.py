"""Research: a typed question answered from the warehouse (chain 825, part B). What every answer module shares.

Energy Research Warehouse (ERW). An answer module in this folder declares

    NAME       the answer's id (a slug)
    TITLE      the card's title in capitals, as the findings write it
    ASKS       the question it answers, in words (what the engine offers when it refuses)
    MATCH      groups of words: the question must hold a word of every group (engine.pick reads it)
    TABLES     the warehouse tables it reads
    compute(in_dir) -> (rows, meta): the rows behind the number, each with its table, publisher and read date
    numbers(rows) -> {key: value}: the card's numbers, computed from the rows alone
    card(rows, meta, n) -> the card's words and chart (engine.answer adds the rest)
    PY, DO     the Python and the Stata file that read the rows' CSV and print the same numbers

Every number on a card is a number of numbers(rows); the Python file prints them again from the CSV, and engine.answer
runs it and writes whether they match. Nothing here calls a model, fills a gap or estimates a missing value: a table that
is not on the machine is NoData, and the engine says so.
"""

import csv
import datetime as dt
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "findings"))
import findings_common as fc  # noqa: E402

NoData = fc.NoData
read_table = fc.read_table
fmt = fc.fmt
callout = fc.callout
do_file = fc.do_file
METHOD_PAGE = "/data/methods/research_typed_questions on the ERW site"
METHOD_URL = "https://github.com/SamuelEnrique/erw/blob/main/docs/methods/research_typed_questions.md"


def now_iso():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def in_dir_of(in_dir):
    return in_dir or fc.DEFAULT_IN_DIR


def publishers(table):
    """The publishers of a table as the license register names them (warehouse/metadata/license_tables.csv)."""
    p = os.path.join(ROOT, "warehouse", "metadata", "license_tables.csv")
    with open(p, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["table"] == table:
                return r["publishers"]
    return "not in the license register"


def license_of(table):
    """The table's license as the coverage file states it (its last column), and whether a grid's license is needed."""
    p = os.path.join(ROOT, "warehouse", "metadata", "coverage.csv")
    lic = "not in the coverage file"
    with open(p, encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    head = rows[0]
    for r in rows[1:]:
        if r and r[0] == table:
            lic = r[head.index("license")] if "license" in head and len(r) > head.index("license") else r[-1]
    p2 = os.path.join(ROOT, "warehouse", "metadata", "license_status.csv")
    with open(p2, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["table"] == table and r["status"] == "license needed":
                return "license needed"
    return lic


def held_publishers(table):
    """The publishers of a table held under a license the ERW does not have (license_status.csv's publishers column)."""
    p = os.path.join(ROOT, "warehouse", "metadata", "license_status.csv")
    with open(p, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["table"] == table and r["status"] == "license needed":
                return {x.strip() for x in r["publishers"].split(";") if x.strip()}
    return set()


def may_read(table, reads):
    """(ok, why): a public table may be read; a table marked "license needed" may be read only for the rows of
    publishers that are not held (`reads`: the publishers the module reads from it), as the findings withhold a held
    grid's rows and show the rest."""
    lic = license_of(table)
    if lic == "public":
        return True, ""
    held = held_publishers(table)
    if lic == "license needed" and reads and not (set(reads) & held):
        return True, f"{table}: only the rows of {', '.join(reads)} are read; {', '.join(sorted(held))} are held and not read"
    return False, f"{table} is not a public table ({lic})"


# chain 910 (the editor's read of 14 December 2026, cards 1 and 4): the lines by which the hub histories' daily append says
# it added rows after the table's own retrieval. The same two lines warehouse/metadata/build_coverage.py reads since chain
# 840 (row FW31, its EXTENDED): without them a card said "read 2026-09-26" of a table whose rows ran to December.
EXTENDED = (re.compile(r"Appended: (\d{4})(\d{2})(\d{2})T\d{6}Z \(UTC\) by warehouse/connectors/hub_history\.py"),
            re.compile(r"newest (?:appended )?run (\d{4})(\d{2})(\d{2})T\d{6}Z \(UTC\) by warehouse/connectors/hub_history\.py"))


def header_retrieved(table, in_dir=None):
    """The day the table was last read, as YYYY-MM-DD: its own "Retrieved:" line, or, where the header says a daily
    append added rows after that retrieval, the later day (chain 910; build_coverage.last_run's rule)."""
    path = os.path.join(in_dir_of(in_dir), table + ".csv")
    first, later = "", []
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            if not line.startswith("#"):
                break
            if not first:
                m = re.search(r"Retrieved:\s*(\d{4})-?(\d{2})-?(\d{2})", line)
                if m:
                    first = f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
            for rx in EXTENDED:
                later += [f"{m.group(1)}-{m.group(2)}-{m.group(3)}" for m in rx.finditer(line)]
    if not first:
        return ""
    return max([first] + later)


def table_line(table, in_dir=None):
    return {"table": table, "publisher": publishers(table), "license": license_of(table), "read": header_retrieved(table, in_dir)}


def day(ts):
    return str(ts)[:10]


MONTH_NAMES = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]


# chain 910 (session 23085, the tenth thirty's lb05, "ERCOT North's average day-ahead price over June to August 2025", refused as naming
# more than one month): June to August of a year named (through, and; or "June, July and August") is the summer of that year as the
# answers that read a summer read it (June, July and August, whole). An answer that reads a summer puts the months as "the summer of
# <year>" before it reads the question; any other answer reads them as before
SUMMER_SPAN = re.compile(r"\bjune(?:,? july,?)? (?:to|through|thru|until|and) august(?: of)? ((?:19|20)\d\d)\b", re.IGNORECASE)


def summer_span(question):
    return SUMMER_SPAN.sub(r"the summer of \1", question or "")


# chain 910 (session 23095, the eleventh thirty's ma03, "How much solar did CAISO curtail over March through May 2025?", given May
# alone): a span of whole months named, "March through May 2025", "from March to May 2025", "March 2025 to May 2025", "December 2024 to
# February 2025" (a first month after the last, with one year named, is of the year before it). "May" is a month here only beside the
# span's word or a year. An answer that reads months calls month_span before it reads one month named
_MON = "|".join(MONTH_NAMES)
MONTH_SPAN = re.compile(rf"\b({_MON})(?:,? ((?:19|20)\d\d))?(?: (?:to|through|thru|until|till|and) | ?- ?)({_MON}),? ((?:19|20)\d\d)\b",
                        re.IGNORECASE)


def month_span(question):
    """(first "YYYY-MM", last "YYYY-MM", the months as "YYYY-MM" in order, words such as "March to May 2025") or None. NoData for a span
    of more than twelve months or one whose end is before its start."""
    q = re.sub(r"[^a-z0-9, -]+", " ", (question or "").lower())
    m = MONTH_SPAN.search(re.sub(r"\s+", " ", q))
    if not m:
        return None
    a, b = MONTH_NAMES.index(m.group(1)) + 1, MONTH_NAMES.index(m.group(3)) + 1
    yb = int(m.group(4))
    ya = int(m.group(2)) if m.group(2) else (yb if a <= b else yb - 1)
    if (ya, a) > (yb, b):
        raise NoData("the question names a span of months whose last month is before its first")
    months, y, k = [], ya, a
    while (y, k) <= (yb, b):
        months.append(f"{y}-{k:02d}")
        y, k = (y + 1, 1) if k == 12 else (y, k + 1)
    if len(months) > 12:
        raise NoData("the question names a span of more than twelve months; an answer that reads months reads at most a year of them")
    if len(months) == 1:
        return None
    t = lambda k_: MONTH_NAMES[k_ - 1].title()      # noqa: E731
    words = f"{t(a)} to {t(b)} {yb}" if ya == yb else f"{t(a)} {ya} to {t(b)} {yb}"
    return months[0], months[-1], months, words


def named_month(question):
    """Chain 840 (D2): the month a question names with its year ("September 2026") as "YYYY-MM", or None when it names no
    month. A month named without a year, or more than one month, is NoData: the answer reads one month it can date."""
    q = re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())
    found = [(i + 1, m) for i, name in enumerate(MONTH_NAMES) for m in re.finditer(rf"\b{name}\b", q) if name != "may"]
    found += [(5, m) for m in re.finditer(r"\bmay ((?:19|20)\d\d)\b", q)]      # "may" only before a year: it is also a verb
    if not found:
        return None
    if len({k for k, _ in found}) > 1:
        raise NoData("the question names more than one month; this answer reads one")
    k, m = found[0]
    y = re.match(r"\s*((?:19|20)\d\d)\b", q[m.end():]) if k != 5 else re.match(r"may ((?:19|20)\d\d)", m.group(0))
    if not y:
        raise NoData("the question names a month without its year; this answer reads a month it can date")
    return f"{y.group(1)}-{k:02d}"


# chain 840 (D2, window 2's rows BW30 and BW33): words that name an hour of the day. An answer that reads every hour of a
# month or a year carries them in its AVOID, so that "the hour starting 5 pm" or "at noon" is not given the whole period's
# figure; the question then goes to the planner. Matched against engine.words(question), which keeps digits and spaces.
HOUR_OF_DAY = (" am ", " pm ", "pm ", " a m ", " p m ", "noon", "midnight", " o clock", "hour starting", "hour beginning", "hour ending",
               "hour of the day", "time of day", "hours of the day")


def pct_of(new, old):
    """The change from old to new in percent, unrounded, for a sentence to print to one place. Chain 840 (window 2's row
    BW45): a percentage rounded to two places for the card's numbers and then printed to one can round twice and go the
    wrong way (11.2504 became 11.25, then 11.2); the sentence prints from the figures themselves."""
    return None if old in (None, 0) or new is None else (float(new) - float(old)) / float(old) * 100


# chain 840 (window 2's row BW58, u16): the midday hours are hours of the day too
HOUR_OF_DAY = tuple(HOUR_OF_DAY) + ("midday", "mid-day", "middle of the day")



def month_taken_out(question):
    """Chain 840 (window 2's row BW71): a written answer that reads one file's latest month (EIA-860M) takes that month when it
    is named ("in October 2026", as its own line words it). Returns the question with the month and its year taken out (so the
    year is not read as a year of operation) and the month named, "YYYY-MM" or None; latest_month_check refuses any other."""
    m = named_month(question)
    if not m:
        return question, None
    import pandas as pd_
    name = pd_.Period(m, "M").strftime("%B %Y")
    return re.sub(re.escape(name), " ", question or "", flags=re.I), m


def latest_month_check(m, held):
    if m and m != held:
        import pandas as pd_
        raise NoData(f"EIA-860M is held for its latest month only, {pd_.Period(held, 'M').strftime('%B %Y')}; "
                     f"{pd_.Period(m, 'M').strftime('%B %Y')} is not held")


_MON = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
_SHORT = {"jan": 1, "feb": 2, "mar": 3, "apr": 4, "jun": 6, "jul": 7, "aug": 8, "sep": 9, "sept": 9, "oct": 10, "nov": 11, "dec": 12}


def dates_written_whole(question):
    """Chain 840 (window 2's row BW72): a day or a month however a US reader writes it, rewritten as the written answers read
    it: "October 1, 2026", "Oct 1 2026", "1 Oct 2026", "2026-10-01" and "10/1/2026" become "1 October 2026"; "Sept 2026",
    "Sep. 2026", "2026-09" and "09/2026" become "September 2026". A date that does not exist is left as typed (the answer
    refuses it), and nothing else in the question is changed."""
    q = question or ""
    Y = r"((?:19|20)\d\d)"

    def day(y, m, d):
        try:
            dt.date(int(y), int(m), int(d))
        except ValueError:
            return None
        return f"{int(d)} {_MON[int(m) - 1].title()} {int(y)}"

    def sub(rx, f):
        nonlocal q
        q = re.sub(rx, lambda m: f(m) or m.group(0), q, flags=re.I)
    short = "|".join(sorted(_SHORT, key=len, reverse=True))
    full = "|".join(_MON)
    sub(rf"\b{Y}-(\d\d)-(\d\d)\b", lambda m: day(m.group(1), m.group(2), m.group(3)))
    sub(rf"\b(\d{{1,2}})/(\d{{1,2}})/{Y}\b", lambda m: day(m.group(3), m.group(1), m.group(2)))
    sub(rf"\b({full})\.? (\d{{1,2}})(?:st|nd|rd|th)?,? {Y}\b", lambda m: day(m.group(3), _MON.index(m.group(1).lower()) + 1, m.group(2)))
    sub(rf"\b({short})\.? (\d{{1,2}})(?:st|nd|rd|th)?,? {Y}\b", lambda m: day(m.group(3), _SHORT[m.group(1).lower()], m.group(2)))
    sub(rf"\b(\d{{1,2}})(?:st|nd|rd|th)? ({short})\.?,? {Y}\b", lambda m: day(m.group(3), _SHORT[m.group(2).lower()], m.group(1)))
    sub(rf"\b({short})\.?,? {Y}\b", lambda m: f"{_MON[_SHORT[m.group(1).lower()] - 1].title()} {m.group(2)}")
    sub(rf"\b{Y}-(0[1-9]|1[0-2])\b(?!-)", lambda m: f"{_MON[int(m.group(2)) - 1].title()} {m.group(1)}")
    sub(rf"\b(0?[1-9]|1[0-2])/{Y}\b", lambda m: f"{_MON[int(m.group(1)) - 1].title()} {m.group(2)}")
    return q


_SHORT_STATES = {"calif": "California", "tex": "Texas", "fla": "Florida", "ariz": "Arizona", "colo": "Colorado", "conn": "Connecticut",
                 "okla": "Oklahoma", "minn": "Minnesota", "mich": "Michigan", "nev": "Nevada", "penn": "Pennsylvania", "mass": "Massachusetts"}
_WORD_CODES = {"IN", "OR", "ME", "OK", "HI"}      # postal codes that are also English words: read only after "in", "of", "for" and the like


def places_written_whole(question):
    """Chain 840 (window 2's row BW73): a state written short, as a US reader writes it ("TX", "CA", "Calif."), rewritten as its
    name, so the written answers read the state and not the country. A postal code is read only in capitals and only when the
    question is not typed in capitals; a code that is also a word (IN, OR, ME, OK, HI) only after a preposition."""
    q = question or ""
    letters = [c for c in q if c.isalpha()]
    if not letters or sum(c.isupper() for c in letters) > len(letters) / 2:
        return q
    from q_generation_mix import CODES, SHOWN
    names = {c: n.title() for n, c in CODES.items() if " " not in n or n.split()[0] not in ("washington",)}
    names.update({"DC": "the District of Columbia", "PR": "Puerto Rico"})

    def code(m):
        c = m.group(2)
        if c not in names or c == "LA" or (c in _WORD_CODES and not m.group(1)):      # LA is also Los Angeles
            return m.group(0)
        return (m.group(1) or "") + names[c]
    q = re.sub(r"(\b(?:in|of|for|from|across|than|and|or|to) )?\b([A-Z]{2})\b(?!\.\w)", code, q)
    q = re.sub(r"\b(" + "|".join(_SHORT_STATES) + r")\b\.?", lambda m: _SHORT_STATES[m.group(1).lower()], q, flags=re.I) if re.search(
        r"\b(" + "|".join(k for k in _SHORT_STATES if k != "mass") + r")\.?\b", q, flags=re.I) or re.search(r"\bMass\.", q) else q
    return q


# chain 910 (session 23068, the eighth thirty's jd05): "how much solar did CAISO curtail in the first quarter of 2025, against the first
# quarter of 2024" was given the two whole years. engine.pick reads a year and a month named (PERIOD) and no part of a year between them,
# so an answer that reads a whole year must refuse a quarter, a half or a season by name itself
SUB_YEAR = re.compile(r"\b(?:first|second|third|fourth|1st|2nd|3rd|4th|last|this|that|each) (?:quarter|half)\b|\bq[1-4]\b|\bh[12]\b|"
                      r"\bquarters?\b|\bhalf of (?:the year|(?:19|20)\d\d)\b|\b(?:summer|winter|spring|autumn)\b|\bthe fall\b|\bfall of\b|"
                      r"\byear[- ]to[- ]date\b|\bso far\b", re.I)


def refuse_part_of_year(question, reads="a whole calendar year"):
    """NoData when the question names a part of a year (a quarter, a half, a season, the year to date) that an answer reading `reads`
    does not read; nothing otherwise."""
    m = SUB_YEAR.search(question or "")
    if m:
        raise NoData(f"the question names a part of a year ({m.group(0)}); this answer reads {reads}, and gives no figure for a part of one")

