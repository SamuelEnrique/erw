"""Chain 910 (session 23064): the hub spread answer gains a day-ahead reading. Each replacement must occur exactly once; the file is
read and written with LF line ends kept as they are. Usage: patch_64.py <path of q_battery_spread_hubs.py>"""
import sys

path = sys.argv[1]
src = open(path, encoding="utf-8", newline="").read()
EDITS = [
    ('AVOID = ("day-ahead", "day ahead", "forecast",',
     'AVOID = ("forecast",'),
    ('          "highest-priced", "lowest-priced", "highest priced", "lowest priced")]',
     '          "highest-priced", "lowest-priced", "highest priced", "lowest priced",\n'
     '          # chain 910 (session 23064, the seventh thirty\'s ib03): "the highest and the lowest day-ahead hour ... on an average day"\n'
     '          "highest and the lowest", "highest and lowest", "lowest and the highest", "lowest and highest")]'),
    ('def _n_hours(question):\n    q = (question or "").lower()\n',
     'def _n_hours(question):\n    q = (question or "").lower()\n'
     '    # session 23064: "the highest and the lowest day-ahead hour" names one hour at each end, in the singular\n'
     '    if re.search(r"\\b(?:highest|dearest|most expensive)\\b(?:(?!\\bhours\\b)[^?.])*\\b(?:lowest|cheapest|least expensive)\\b(?:(?!\\bhours\\b)[^?.])*'
     '\\bhour\\b(?!s)", q) \\\n'
     '            and not re.search(r"\\b(\\d|" + "|".join(WORDS) + r")\\s*[- ]?\\s*(?:dearest|cheapest|highest|lowest|hours?)\\b", q):\n'
     '        return 1, True\n'),
    ('def _ends(k):\n    """The hours at each end of the day, in words: one hour is said in the singular (chain 910, the near neighbours\' n04)."""\n'
     '    return f"the {k} dearest and the {k} cheapest real-time hours" if k > 1 else "the dearest and the cheapest real-time hour"',
     'def _ends(k, market="ercot_rtm"):\n    """The hours at each end of the day, in words: one hour is said in the singular (chain 910, the near neighbours\' n04)."""\n'
     '    kind = MARKETS[market][0]\n'
     '    return f"the {k} dearest and the {k} cheapest {kind} hours" if k > 1 else f"the dearest and the cheapest {kind} hour"\n\n\n'
     '# session 23064 (the seventh thirty\'s ib03): the day-ahead price is read too, when the question names it. (words, values a day, what an\n'
     '# hour\'s price is)\n'
     'MARKETS = {"ercot_rtm": ("real-time", 96, "Each hour\'s price is the plain mean of its 15-minute real-time settlement prices"),\n'
     '           "ercot_dam": ("day-ahead", 24, "Each hour\'s price is ERCOT\'s day-ahead settlement point price for the hour")}\n\n\n'
     'def _market(question):\n'
     '    q = (question or "").lower()\n'
     '    da, rt = bool(re.search(r"\\bday[- ]ahead\\b", q)), bool(re.search(r"\\breal[- ]time\\b", q))\n'
     '    if da and rt:\n'
     '        raise NoData("the question names both the day-ahead and the real-time price; this answer reads one of them")\n'
     '    # a highest and a lowest price with no day in the question may be the year\'s own highest and lowest hour, not a daily gap\n'
     '    if (re.search(r"\\b(?:highest|lowest)\\b", q) and not re.search(r"\\b(?:dearest|cheapest|most expensive|least expensive|top|bottom)\\b", q)\n'
     '            and not re.search(r"\\b(?:day|days|daily)\\b", q.replace("day-ahead", " ").replace("day ahead", " "))):\n'
     '        raise NoData("the question asks for the gap between the highest and the lowest price with no day named; this answer reads the mean daily "\n'
     '                     "gap (each day\'s dearest hours against its cheapest), and a period\'s own highest and lowest hour is another figure")\n'
     '    return "ercot_dam" if da else "ercot_rtm"'),
    ('    k, stated = _n_hours(question)\n',
     '    k, stated = _n_hours(question)\n    market = _market(question)\n    kind, per_day = MARKETS[market][0], MARKETS[market][1]\n'),
    ('keep=lambda c: (c["market"] == "ercot_rtm") & c["node"].isin(list(HUBS))',
     'keep=lambda c: (c["market"] == market) & c["node"].isin(list(HUBS))'),
    ('        raise NoData("no real-time prices of ERCOT\'s trading hubs are held for the period")',
     '        raise NoData(f"no {kind} prices of ERCOT\'s trading hubs are held for the period")'),
    ('all(cnt.loc[m].get(n, 0) >= 0.99 * pd.Period(m, "M").days_in_month * 96 for n in HUBS)',
     'all(cnt.loc[m].get(n, 0) >= 0.99 * pd.Period(m, "M").days_in_month * per_day for n in HUBS)'),
    ('            raise NoData("no whole month of real-time prices is held for the four hubs")',
     '            raise NoData(f"no whole month of {kind} prices is held for the four hubs")'),
    ('        need = 0.99 * pd.Period(m, "M").days_in_month * 96\n',
     '        need = 0.99 * pd.Period(m, "M").days_in_month * per_day\n'),
    ('lacking.append(f"{HUBS[node]} {m} ({got:,} of {pd.Period(m, \'M\').days_in_month * 96:,} intervals)")',
     'lacking.append(f"{HUBS[node]} {m} ({got:,} of {pd.Period(m, \'M\').days_in_month * per_day:,} {\'hours\' if per_day == 24 else \'intervals\'})")'),
    ('        raise NoData(f"the real-time prices {words} are not held at 99 percent for every hub: " + "; ".join(lacking[:6]))',
     '        raise NoData(f"the {kind} prices {words} are not held at 99 percent for every hub: " + "; ".join(lacking[:6]))'),
    ('"table": TABLES[0], "market": "ercot_rtm", "read": read.loc[m]})',
     '"table": TABLES[0], "market": market, "read": read.loc[m]})'),
    ('f"At ERCOT\'s {_and(asked)} hub{\'s\' if len(asked) > 1 else \'\'}, what was the average daily gap between {_ends(k)}, {words}',
     'f"At ERCOT\'s {_and(asked)} hub{\'s\' if len(asked) > 1 else \'\'}, what was the average daily gap between {_ends(k, market)}, {words}'),
    ('f"At which ERCOT trading hub was the average daily gap between {_ends(k)} widest, {words}?")',
     'f"At which ERCOT trading hub was the average daily gap between {_ends(k, market)} widest, {words}?")'),
    ('def card(rows, meta, n):\n    k = n["hours_each_end"]\n',
     'def card(rows, meta, n):\n    k = n["hours_each_end"]\n    market = rows[0].get("market", "ercot_rtm")\n'),
    ('    sub = (f"{meta[\'words\'][0].upper() + meta[\'words\'][1:]}, the average daily gap between {_ends(k)} was widest at "',
     '    sub = (f"{meta[\'words\'][0].upper() + meta[\'words\'][1:]}, the average daily gap between {_ends(k, market)} was widest at "'),
    ('        sub = (f"{meta[\'words\'][0].upper() + meta[\'words\'][1:]}, the average daily gap between {_ends(k)} was {said}; of the four trading hubs it was "',
     '        sub = (f"{meta[\'words\'][0].upper() + meta[\'words\'][1:]}, the average daily gap between {_ends(k, market)} was {said}; of the four trading hubs it was "'),
    ('f"{fmt(n[\'widest_hub_widest_day_gap_usd_mwh\'], 2)}; a mean of daily gaps is pulled up by a few such days. Each hour\'s price is the plain mean of its "\n'
     '           "15-minute real-time settlement prices, on ERCOT\'s own clock (Central prevailing time). The gap',
     'f"{fmt(n[\'widest_hub_widest_day_gap_usd_mwh\'], 2)}; a mean of daily gaps is pulled up by a few such days. {MARKETS[market][2]}, "\n'
     '           "on ERCOT\'s own clock (Central prevailing time). The gap'),
]
for old, new in EDITS:
    count = src.count(old)
    if count != 1:
        sys.exit(f"found {count} times, not once: {old[:90]!r}")
    src = src.replace(old, new)
open(path, "w", encoding="utf-8", newline="").write(src)
print(f"applied {len(EDITS)} edits")
