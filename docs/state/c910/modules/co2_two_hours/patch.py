"""Chain 910 (session 23069): the eighth thirty's jc04 and jc07 in the grid CO2-rate answer. Each replacement must occur exactly once; the
file is read and written with its line ends as they are. Usage: patch_69.py <path of q_grid_co2_rate.py>"""
import sys

path = sys.argv[1]
src = open(path, encoding="utf-8", newline="").read()
EDITS = [
    # the match words
    ('AVOID = AVOID + ("credit", "fuel standard", "auction", "cap-and-trade", "cap and trade", "queue", "capacity")\n',
     'AVOID = AVOID + ("credit", "fuel standard", "auction", "cap-and-trade", "cap and trade", "queue", "capacity")\n'
     '# chain 910 (session 23069, the eighth thirty\'s jc04 and jc07): "at which hour of the day was CAISO\'s grid cleanest" held the first and\n'
     '# third groups and no word of the second, and "how much dirtier was ERCOT\'s grid at 7 p.m. than at noon" held none of the first two;\n'
     '# both were picked by no answer. The hours of the day, and a clock hour (two of them compared are read below), are words of the second\n'
     '# group; "cleaner" and "dirtier" of the first\n'
     'MATCH = [MATCH[0] + (" cleaner", " dirtier"),\n'
     '         MATCH[1] + ("hour of the day", "hours of the day", "hour of day", "time of day", "times of day", "which hour", "what hour",\n'
     '                     "average day", "typical day", " a m ", " p m ", " am ", " pm ", " noon ", " midnight "),\n'
     '         MATCH[2]]\n'),
    # two clock hours compared, read before the parts of the day are refused
    ('    parts = list(dict.fromkeys(m.group(1) for m in BY_HOUR.finditer(rest)))\n',
     '    # session 23069 (jc07): two clock hours set against each other ("at 7 p.m. than at noon") are read as two hours of the day, from the\n'
     '    # same 24 means; a window between two clock hours ("from 10 a.m. to 4 p.m.") stays a part of the day, refused below\n'
     '    named = _two_hours(question)\n'
     '    if named:\n'
     '        by_hour = True\n'
     '        rest = re.sub(r"\\b\\d{1,2} ?(?:a m|p m|am|pm)\\b|\\bnoon\\b|\\bmidnight\\b", " ", rest)\n'
     '    parts = list(dict.fromkeys(m.group(1) for m in BY_HOUR.finditer(rest)))\n'),
    ('        return _hours_of_day(in_dir, held, left, joint, total, words)\n',
     '        return _hours_of_day(in_dir, held, left, joint, total, words, named)\n'),
    ('def _hours_of_day(in_dir, held, left, joint, total, words):\n',
     'def _two_hours(question):\n'
     '    """Session 23069: (first, second), two clock hours of the day the question sets against each other ("at 7 p.m. than at noon", "at 6 a.m.\n'
     '    against 6 p.m."), as hours 0 to 23 on the grid\'s standard clock; None when it names fewer or more, or two joined as a window."""\n'
     '    q = (question or "").lower()\n'
     '    found = list(flat._CLOCK.finditer(q))\n'
     '    if len(found) != 2:\n'
     '        return None\n'
     '    between = q[found[0].end():found[1].start()]\n'
     '    if not re.search(r"\\b(?:than|against|versus|vs|compared (?:with|to))\\b", between):\n'
     '        return None\n'
     '    hours = []\n'
     '    for m in found:\n'
     '        if m.group(6):\n'
     '            hours.append(12 if m.group(6) == "noon" else 0)\n'
     '            continue\n'
     '        twelve = m.group(3) is not None\n'
     '        h, minutes = int(m.group(1) if twelve else m.group(4)), (m.group(2) if twelve else m.group(5))\n'
     '        if minutes not in (None, "00") or (twelve and not 1 <= h <= 12) or h > 24:\n'
     '            raise NoData(f"the question names a clock time this answer cannot read as a whole hour of the day ({m.group(0).strip()})")\n'
     '        hours.append((h % 12 + (12 if m.group(3).startswith("p") else 0)) if twelve else h % 24)\n'
     '    if hours[0] == hours[1]:\n'
     '        raise NoData("the question sets one hour of the day against itself")\n'
     '    return tuple(hours)\n'
     '\n'
     '\n'
     'def _hours_of_day(in_dir, held, left, joint, total, words, named=None):\n'),
    ('                         "table": flat.CI_TABLE, "tables": f"{flat.CI_TABLE} {flat.BA[g]} {flat.CI_VARIABLE}", "read": read})\n',
     '                         "table": flat.CI_TABLE, "tables": f"{flat.CI_TABLE} {flat.BA[g]} {flat.CI_VARIABLE}", "read": read,\n'
     '                         # session 23069: the two hours the question named, 1 and 2, on the rows of an answer that names them\n'
     '                         **({"named": 1 if k == named[0] else 2 if k == named[1] else 0} if named else {})})\n'),
    ('                  "hours_period": total, "left": left, "no_marginal": [], "by_hour": True, "days": days}\n',
     '                  "hours_period": total, "left": left, "no_marginal": [], "by_hour": True, "days": days, "named": named}\n'),
    # the numbers of the two hours named
    ('    if len(apart) > 1:\n        n["narrowest_grid"], n["widest_grid"] = min(apart, key=apart.get), max(apart, key=apart.get)\n',
     '        named = {int(float(r["named"])): int(float(r["hour_of_day"])) for r in rs if str(r.get("named", "")) not in ("", "0", "0.0")}\n'
     '        if len(named) == 2:      # session 23069: the first hour named less the second, from the means as printed to four decimals\n'
     '            a, b = named[1], named[2]\n'
     '            if f"{k}_h{a:02d}_kg_mwh" not in n or f"{k}_h{b:02d}_kg_mwh" not in n:\n'
     '                raise NoData(f"{g} holds no hourly CO2 rate in one of the two hours of the day named")\n'
     '            n[f"{k}_first_named_hour"], n[f"{k}_second_named_hour"] = a, b\n'
     '            n[f"{k}_first_less_second_kg"] = round(n[f"{k}_h{a:02d}_kg_mwh"] - n[f"{k}_h{b:02d}_kg_mwh"], 4)\n'
     '    if len(apart) > 1:\n        n["narrowest_grid"], n["widest_grid"] = min(apart, key=apart.get), max(apart, key=apart.get)\n'),
    # the card leads with the two hours named
    ('    sub += "".join(f". {x[\'grid\']} was named and is left out: it holds an hourly CO2 rate in {fmt(x[\'hours_held\'], 0)} of the period\'s "\n',
     '    if meta.get("named"):      # session 23069: the two hours named lead, and the cleanest and the dirtiest follow\n'
     '        def pair(g):\n'
     '            d = of(g, "first_less_second_kg")\n'
     '            return (f"on {g} the hour from {_clock(of(g, \'first_named_hour\'))} carried {fmt(of(g, \'h%02d_kg_mwh\' % of(g, \'first_named_hour\')), 1)} kg "\n'
     '                    f"of CO2 per MWh and the hour from {_clock(of(g, \'second_named_hour\'))} "\n'
     '                    f"{fmt(of(g, \'h%02d_kg_mwh\' % of(g, \'second_named_hour\')), 1)} kg, {fmt(abs(d), 1)} kg "\n'
     '                    f"{\'more\' if d > 0 else \'less\' if d < 0 else \'more or less: the same\'} ({ZONE[g]} all year)")\n'
     '        sub = (f"On an average day {meta[\'words\']}, " + flat._list([pair(g) for g in kept]) + f", {over}. "\n'
     '               + sub[0].upper() + sub[1:].replace(f", {over}", ""))\n'
     '    sub += "".join(f". {x[\'grid\']} was named and is left out: it holds an hourly CO2 rate in {fmt(x[\'hours_held\'], 0)} of the period\'s "\n'),
    # the reproduction file prints the two hours named
    ('    print("%%s_dirtiest_kg_mwh=%%.4f" %% (k, means[hi]))\n',
     '    print("%%s_dirtiest_kg_mwh=%%.4f" %% (k, means[hi]))\n'
     '    if "named" in x.columns and (x["named"] > 0).sum() == 2:      # the two hours the question named, first less second\n'
     '        a, b = int(x.loc[x["named"] == 1, "hour_of_day"].iloc[0]), int(x.loc[x["named"] == 2, "hour_of_day"].iloc[0])\n'
     '        ma = round(float(x.loc[x["named"] == 1, "sum"].iloc[0]) / int(x.loc[x["named"] == 1, "hours"].iloc[0]), 4)\n'
     '        mb = round(float(x.loc[x["named"] == 2, "sum"].iloc[0]) / int(x.loc[x["named"] == 2, "hours"].iloc[0]), 4)\n'
     '        print("%%s_first_named_hour=%%d" %% (k, a))\n'
     '        print("%%s_second_named_hour=%%d" %% (k, b))\n'
     '        print("%%s_first_less_second_kg=%%.4f" %% (k, ma - mb))\n'),
]
for old, new in EDITS:
    count = src.count(old)
    if count != 1:
        sys.exit(f"found {count} times, not once: {old[:90]!r}")
    src = src.replace(old, new)
open(path, "w", encoding="utf-8", newline="").write(src)
print(f"applied {len(EDITS)} edits")
