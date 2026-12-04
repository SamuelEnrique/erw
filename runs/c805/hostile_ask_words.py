"""Chain 805 (session 12410): window 3's hostile read, faults A6, A9, A10, A11 and A15 on /ask, mended in the page's words;
and the answer's status label out of styled capitals (docs/brand.md). Run from the repository root."""
from pathlib import Path


def edit(path, reps):
    p = Path(path)
    s = p.read_text(encoding="utf-8")
    for a, b in reps:
        assert s.count(a) == 1, (path, a[:70])
        s = s.replace(a, b)
    assert chr(0x2014) not in s
    p.write_text(s, encoding="utf-8")


edit("site/app/ask/page.tsx", [
    # A9: what Ask can answer, said as it is (prices for the three grids whose prices are public)
    ('"A question about US power and gas, answered from the warehouse\'s own tables."',
     '"A question about ERCOT, CAISO and SPP prices, US demand and generation, or fuel spot prices, answered from the warehouse\'s own tables."'),
    # A6: the check is against the query results, not a table beside each figure
    ('{" "}Every figure is shown beside the table it came from.',
     '{" "}Every figure is checked against the results of the queries made for it.'),
    # A15 (demand for CAISO and PJM holds 31 days) and A11 (the review link's daily cap)
    ("""              Each answer is written from queries of the tables the site reads. A number that cannot be traced to a query is
              not shown, and a figure the warehouse does not hold is said to be missing. Power prices and demand cover the last
              35 days. At most 10 questions an hour.""",
     """              Each answer is written from queries of the tables the site reads. A number that cannot be traced to a query is
              not shown, and a figure the warehouse does not hold is said to be missing. Power prices and demand cover about the
              last month. At most 10 questions an hour, and 20 a day for each review link."""),
])

edit("site/app/ask/AskWarehouse.tsx", [
    # A10: 90.6 s was seen; the server allows 120
    ('An answer takes several queries, up to a minute.', 'An answer takes several queries, up to two minutes.'),
    # A6, in the answer's own tip
    ("Every number in an answer comes from a query of a table; a number that cannot be traced to one is not shown.",
     "Every number in an answer is checked against the results of the queries made for it; a number that is not found there is not shown."),
    # docs/brand.md: no capitals by style, no letter-spacing
    ('<p className="mt-1 text-xs font-semibold uppercase tracking-wide text-accent">\n        {STATUS[r.status] ?? r.status}',
     '<p className="mt-1 text-xs font-semibold text-accent">\n        {STATUS[r.status] ?? r.status}'),
])
print("ok")
