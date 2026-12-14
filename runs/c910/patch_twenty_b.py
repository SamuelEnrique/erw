"""Chain 910: three mends the second twenty of near neighbours called for (each old text must be there exactly once).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_twenty_b.py

m02  premium_years_count gave the bus average's premium to a question naming ERCOT's West hub. The table holds the four
     trading hubs, the hub average and the bus average: the hub is now read from the question (the bus average when none
     is named, said), and a zone, a node or a region of Texas is refused.
m04  spot_price_years gave calendar years to "each of the last five winters". A season, a quarter or a month is refused.
m11  capacity_by_technology gave the latest month to "at the end of each of the last five years". A run of year-ends
     joins its AVOID (the battery card's builder proposed the same for q_battery_capacity; that one is not applied).
"""
import os

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research")


def patch(name, pairs):
    p = os.path.join(R, name)
    s = open(p, encoding="utf-8", newline="").read().replace("\r\n", "\n")
    bad = [(o[:70], s.count(o)) for o, _ in pairs if s.count(o) != 1]
    if bad:
        raise SystemExit(f"{name}: not written: {bad}")
    for o, n in pairs:
        s = s.replace(o, n)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    print(name, "written:", len(pairs))


patch("q_premium_years_count.py", [
    ('HUB = "HB_BUSAVG"\n',
     'HUB = "HB_BUSAVG"      # the hub read when the question names none\n'
     '# chain 910 (the second twenty, m02): the hubs the table holds, and the words that name each\n'
     'HUBS = {"HB_BUSAVG": ("ERCOT\'s bus average", (" bus average ", " hb busavg ")), "HB_HUBAVG": ("ERCOT\'s hub average", (" hub average ", " hb hubavg ")),\n'
     '        "HB_NORTH": ("ERCOT\'s North hub", (" north hub ", " hb north ")), "HB_HOUSTON": ("ERCOT\'s Houston hub", (" houston hub ", " hb houston ")),\n'
     '        "HB_SOUTH": ("ERCOT\'s South hub", (" south hub ", " hb south ")), "HB_WEST": ("ERCOT\'s West hub", (" west hub ", " hb west "))}\n'
     '\n\n'
     'def _hub(question):\n'
     '    """(the hub\'s node, whether the question named it): one hub, the bus average when none is named; a zone, a node or a region is NoData."""\n'
     '    q = " " + re.sub(r"[^a-z0-9]+", " ", (question or "").lower()) + " "\n'
     '    q = re.sub(r" (north|houston|south|west) (?:trading )?hub s? ?", lambda m: f" {m.group(1)} hub ", q)\n'
     '    named = [node for node, (_, words) in HUBS.items() if any(w in q for w in words)]\n'
     '    if len(named) > 1:\n'
     '        raise NoData("the question names more than one hub; this answer reads one")\n'
     '    other = re.search(r" (load zone|zone|lz \\w+|node|nodal|panhandle|west texas|north texas|south texas|east texas|houston|dallas|austin|san antonio) ", q)\n'
     '    if other and not named:\n'
     '        raise NoData(f"the question names {other.group(1)}; the premium is held at ERCOT\'s four trading hubs (North, Houston, South, West), its hub "\n'
     '                     "average and its bus average, not at a zone, a node or a region")\n'
     '    return (named[0] if named else HUB), bool(named)\n'),
    ('    way, level = _level(question)\n    back, since = _span(question)\n    p = read_table("ercot_peak_premium_annual", in_dir, keep=lambda c: (c["entity"] == f"ercot:{HUB}") & c["variable"].isin(["peak_minus_midday_median", "n_intervals"]))',
     '    way, level = _level(question)\n    back, since = _span(question)\n    hub, hub_named = _hub(question)\n'
     '    p = read_table("ercot_peak_premium_annual", in_dir, keep=lambda c: (c["entity"] == f"ercot:{hub}") & c["variable"].isin(["peak_minus_midday_median", "n_intervals"]))'),
    ('    rows = [{"year": int(y), "hub": HUB, "premium_usd_mwh"', '    rows = [{"year": int(y), "hub": hub, "premium_usd_mwh"'),
    ('''"asks": f"In how many of the {len(years)} whole years from {years[0]} to {years[-1]} was the Texas evening price premium {way} USD {fmt(level, 2)} per MWh?"}''',
     '''"asks": f"In how many of the {len(years)} whole years from {years[0]} to {years[-1]} was the Texas evening price premium at {HUBS[hub][0]} {way} USD {fmt(level, 2)} per MWh?"\n'''
     '''                          + ("" if hub_named else " (No hub was named: the bus average.)")}'''),
    ('    sub = (f"The Texas evening premium was {n[\'way\']} USD',
     '    place = HUBS[rows[0]["hub"]][0]\n    sub = (f"The Texas evening premium at {place} was {n[\'way\']} USD'),
    ('. The premium is the ERW\'s ERCOT peak premium at the bus average "\n           "(HB_BUSAVG): the median real-time price',
     '. The premium is the ERW\'s ERCOT peak premium at {place} "\n           f"({rows[0][\'hub\']}): the median real-time price'),
])
patch("q_spot_price_years.py", [
    ('def compute(in_dir=None, question=None):\n',
     '# chain 910 (the second twenty, m04): "each of the last five winters" was given calendar years. A season, a quarter or a month is not a year\n'
     'NOT_A_YEAR = re.compile(r"\\b(winters?|summers?|springs?|autumns?|heating seasons?|injection seasons?|quarters?|q[1-4]|months?|weeks?|january|february|march|april|"\n'
     '                        r"june|july|august|september|october|november|december)\\b")\n\n\n'
     'def compute(in_dir=None, question=None):\n'
     '    part = NOT_A_YEAR.search((question or "").lower())\n'
     '    if part:\n'
     '        raise NoData(f"the question asks about {part.group(1)}; this answer reads whole calendar years, each the plain mean of its trading days")\n'),
])
patch("q_capacity_by_technology.py", [
    ('AVOID = tuple(globals().get("AVOID", ())) + (" or more", " or larger", "at least ", "larger than", "bigger than", "greater than", "smaller than", "less than")',
     'AVOID = tuple(globals().get("AVOID", ())) + (" or more", " or larger", "at least ", "larger than", "bigger than", "greater than", "smaller than", "less than")\n\n\n'
     '# chain 910 (the second twenty, m11): "at the end of each of the last five years" was given the latest month; EIA-860M is held for\n'
     '# its latest month only, so a run of year-ends is not this card\'s figure\n'
     'AVOID = tuple(globals().get("AVOID", ())) + ("at the end of each", "end of each year", "each of the last", "each year", "year by year", "by year", "year-end", "year end")'),
])
