"""Chain 805 (session 12410): window 3's hostile read on /thesis, the builder's part (warehouse/thesis), so the next runs
are written right; the stored reports keep their words until they are run again.
  T2   a projection in an ERW table (eia411's x_projected) is not drawn as an observation
  T3   the report mills window 3 found are kept out of the web search; T4: so are the licensed databases (PitchBook,
       Crunchbase, Harmonic), the hosts the fetcher already refuses (pages.py LICENSED_HOSTS). Data vendors' public
       pages stay readable (the owner's ruling of 8 October 2026)
  T11  a number inside an identifier (CVE-2022-29303) is not checked as a figure; a sentence whose every figure fails is
       written "not confirmed" whole
  T12  a chart from an ERW table names the table's publishers (warehouse/metadata/license_tables.csv) in its source line
  T14  an amount that already carries its currency is not given it twice; an amount with no figure is left empty
Run from the repository root."""
from pathlib import Path


def edit(path, reps):
    p = Path(path)
    s = p.read_text(encoding="utf-8")
    for a, b, n in reps:
        assert s.count(a) == n, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    assert chr(0x2014) not in s
    p.write_text(s, encoding="utf-8")


edit("warehouse/thesis/series.py", [
    ("""        part = df[(df["entity"] == entry["entity"]) & (df["variable"] == entry["variable"])]
""",
     """        part = df[(df["entity"] == entry["entity"]) & (df["variable"] == entry["variable"])]
        # session 12410 (window 3's hostile read T2): a publisher's projection (eia411's x_projected, made in 2016) is
        # not an observation, and is not drawn as one
        if "x_projected" in part.columns:
            part = part[part["x_projected"].astype(str).str.lower() != "projected"]
""", 1),
])

edit("warehouse/thesis/build.py", [
    ("from voice import VOICE_NOTE  # noqa: E402\n",
     "from voice import VOICE_NOTE  # noqa: E402\n"
     "from pages import LICENSED_HOSTS  # noqa: E402\n\n"
     "# Session 12410 (window 3's hostile read T3 and T4): hosts the web search never returns. The licensed databases the\n"
     "# fetcher already refuses (pages.py LICENSED_HOSTS: their figures come only through the user's own account), and the\n"
     "# report mills whose market sizes the five runs of 4 December cited (marketintelo.com's in R2; verifiedmarketreports.com\n"
     "# behind R3's Series C for a public company). A data vendor's public page stays readable and labeled (the owner's\n"
     "# ruling of 8 October 2026, pages.py VENDORS).\n"
     "REPORT_MILLS = (\"marketintelo.com\", \"dataintelo.com\", \"verifiedmarketreports.com\", \"market.us\")\n"
     "SEARCH_BLOCKED = list(LICENSED_HOSTS) + list(REPORT_MILLS)\n", 1),
    ('tools = [{"type": "web_search_20250305" if small else "web_search_20260209", "name": "web_search", "max_uses": max_searches}]',
     'tools = [{"type": "web_search_20250305" if small else "web_search_20260209", "name": "web_search", "max_uses": max_searches,\n'
     '                  "blocked_domains": SEARCH_BLOCKED}]', 1),
    ("""    if bad:
        log(f"    {where}: numbers not in the cited sources {bad[:6]}; written as not confirmed")
""",
     """    # session 12410 (window 3's hostile read T11): a number inside an identifier (CVE-2022-29303, a docket number) is a
    # name, not a figure; and a sentence none of whose figures a cited source holds is not kept with its figures tagged
    ident = {n for m in re.findall(r"\\b[A-Z][A-Za-z]*-\\d+(?:-\\d+)+\\b", text) for n in re.findall(r"\\d+", m)}
    bad = [b for b in bad if b.replace(",", "") not in ident]
    figures = [n for n in re.findall(r"\\d[\\d,.]*", text) if n.rstrip(".,").replace(",", "") not in ident]
    if bad and pool and len({b.rstrip(".,") for b in bad}) >= len({f.rstrip(".,") for f in figures}):
        log(f"    {where}: no number in it is in the cited sources {bad[:6]}; written as not confirmed")
        return "not confirmed"
    if bad:
        log(f"    {where}: numbers not in the cited sources {bad[:6]}; written as not confirmed")
""", 1),
])

edit("warehouse/thesis/run.py", [
    ("""                       "amount": cell(f"{x['amount']} {x['currency']}".strip() if x["amount"] else "", r, ids, log, f"capital {x['company']}"),""",
     """                       "amount": cell(amount_words(x["amount"], x["currency"]), r, ids, log, f"capital {x['company']}"),""", 2),
    ('''def series_line(s):
    """The source line under a trend's chart, in the words each publisher's terms ask for."""
    if s["source"] == "ERW":
        return f"Source: ERW table {s['url'][4:]}" + (f", retrieved {day_words(s['retrieved'])}" if s.get("retrieved") else "") + "."''',
     '''def amount_words(amount, currency):
    """Session 12410 (window 3's hostile read T14): a round's amount with its currency once ("66 million USD", never
    "66 million USD USD"), and nothing for an amount with no figure in it ("not disclosed"), which the cell then marks."""
    a, c = (amount or "").strip(), (currency or "").strip()
    if not re.search(r"\\d", a):
        return ""
    return a if not c or re.search(rf"\\b{re.escape(c)}\\b", a) else f"{a} {c}"


def table_publishers(table):
    """Session 12410 (T12): a table's publishers as the license record resolves them, through the tables a derived table
    is computed from (warehouse/metadata/license_tables.csv, written by scripts/licenses.py); [] when it names none."""
    import csv
    path = os.path.join(ROOT, "warehouse", "metadata", "license_tables.csv")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row.get("table") == table:
                return [p.strip() for p in (row.get("publishers") or "").split(";") if p.strip() and not p.strip().startswith(("ERW", "Energy Research Warehouse"))]
    return []


def series_line(s):
    """The source line under a trend's chart, in the words each publisher's terms ask for."""
    if s["source"] == "ERW":
        # session 12410 (T12): the table's own publishers first, as their licenses ask (Berkeley Lab's CC BY 4.0)
        who = table_publishers(s["url"][4:])
        by = (who[0] if len(who) == 1 else ", ".join(who[:-1]) + " and " + who[-1]) + ", via " if who else ""
        return f"Source: {by}ERW table {s['url'][4:]}" + (f", retrieved {day_words(s['retrieved'])}" if s.get("retrieved") else "") + "."''', 1),
])
print("ok")
