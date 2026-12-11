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


def header_retrieved(table, in_dir=None):
    """The day of the table's own "Retrieved:" line, as YYYY-MM-DD (its newest retrieval)."""
    path = os.path.join(in_dir_of(in_dir), table + ".csv")
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            if not line.startswith("#"):
                break
            m = re.search(r"Retrieved:\s*(\d{4})-?(\d{2})-?(\d{2})", line)
            if m:
                return f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    return ""


def table_line(table, in_dir=None):
    return {"table": table, "publisher": publishers(table), "license": license_of(table), "read": header_retrieved(table, in_dir)}


def day(ts):
    return str(ts)[:10]


MONTH_NAMES = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]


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
