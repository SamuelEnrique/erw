"""Chain 910 (session 23019): the second thirty of decision questions (thirty_b_c910.json), second batch of mends.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_second_thirty_b.py

d06  "How many MWh of solar did CAISO curtail in each month of 2025?" was given the year's total and its largest month
     (curtailment_year). Asked for each month, the first sentence now gives the range of the twelve and the year's sum,
     and the second paragraph the twelve.
n01  "In how many of the last twelve months did a 2-hour battery in ERCOT earn less than 3,000 dollars per MW?" was given
     the lowest and the highest month (battery_month_revenue). A level in dollars with above or below is now counted.
d05  "What share of the solar projects that entered CAISO's queue in 2019 have reached operation?" was given the share of
     those that had LEFT (queue_outcomes), a smaller denominator, said in the sentence. Asked of those that entered, the
     first sentence now gives the shares of all that entered, the still active among them.
Each old text must be there exactly once; nothing is written unless every file can be.
"""
import os

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research")


def patch(name, pairs, append=""):
    p = os.path.join(R, name)
    s = open(p, encoding="utf-8", newline="").read().replace("\r\n", "\n")
    bad = [(o[:70], s.count(o)) for o, _ in pairs if s.count(o) != 1]
    if bad or (append and append.strip().splitlines()[0] in s):
        raise SystemExit(f"{name}: not written: {bad or 'the appended text is already there'}")
    for o, n in pairs:
        s = s.replace(o, n)
    return p, s.rstrip("\n") + "\n" + (("\n\n" + append) if append else "")


todo = [
    patch("q_curtailment_year.py", [
        ('                  "what": what, "asks": f"How much {what} did {GRIDS[ent][0]} curtail in {year}, in MWh, against {before}? ({kind})"}\n',
         '                  "what": what,\n'
         '                  # chain 910 (session 23019, the second thirty\'s d06): "in each month of 2025" was given the year\'s total\n'
         '                  "each": bool(re.search(r"\\b(?:each|every) month\\b|\\bmonth by month\\b|\\bby month\\b|\\bmonthly\\b", (question or "").lower())),\n'
         '                  "asks": f"How much {what} did {GRIDS[ent][0]} curtail in {year}, in MWh, against {before}? ({kind})"}\n'),
        ('    out["top_month"], out["top_month_mwh"] = top, round(by[top], 6)\n',
         '    out["top_month"], out["top_month_mwh"] = top, round(by[top], 6)\n'
         '    low = min(by, key=by.get)      # session 23019: the smallest month, for a question that asks each month\n'
         '    out["low_month"], out["low_month_mwh"] = low, round(by[low], 6)\n'),
        ('    ms = sorted(by)\n    chart = {"kind": "bars_free", "x": ms, "x_label": f"Month of {meta[\'year\']}, {meta[\'name\']}",\n',
         '    ms = sorted(by)\n'
         '    if meta.get("each") and not meta.get("month"):      # session 23019 (d06): the range of the twelve first, then the twelve\n'
         '        sub = (f"In each month of {meta[\'year\']}, {meta[\'name\']} curtailed {meta[\'what\']}: from {fmt(n[\'low_month_mwh\'], 0)} MWh in {n[\'low_month\']} to "\n'
         '               f"{fmt(n[\'top_month_mwh\'], 0)} MWh in {n[\'top_month\']}, {fmt(n[\'mwh\'], 0)} MWh over the year")\n'
         '        why += " By month, MWh: " + "; ".join(f"{m} {fmt(by[m], 0)}" for m in ms) + "."\n'
         '    chart = {"kind": "bars_free", "x": ms, "x_label": f"Month of {meta[\'year\']}, {meta[\'name\']}",\n'),
        ('print("top_month_mwh=%%.3f" %% m.max())\n', 'print("top_month_mwh=%%.3f" %% m.max())\nprint("low_month_mwh=%%.3f" %% m.min())\n'),
    ]),
    patch("q_battery_month_revenue.py", [
        ('def _n(word):\n    return int(word) if word.isdigit() else COUNT[word]\n',
         'def _n(word):\n    return int(word) if word.isdigit() else COUNT[word]\n'
         '\n\n'
         '# chain 910 (session 23019, the second thirty\'s n01): "in how many of the last twelve months did it earn less than 3,000 dollars per MW"\n'
         '# was given the lowest and the highest month. A level in dollars with above or below is counted; the number must be followed by its\n'
         '# currency, so that "over the last 12 months" and "more than 2 hours" are not levels\n'
         'LEVEL = re.compile(r"\\b(less than|below|under|fewer than|smaller than|more than|above|over|greater than|at least|at most|at or above|at or below)\\s+"\n'
         '                   r"(?:usd\\s*|us\\$\\s*|\\$\\s*)?(\\d[\\d,]*(?:\\.\\d+)?)\\s*(?:usd|dollars?|\\$)")\n'
         '\n\n'
         'def _level(question):\n'
         '    """(way, level in USD per MW) when the question sets the months against a level in dollars, else None. above and below are strict."""\n'
         '    m = LEVEL.search((question or "").lower())\n'
         '    if not m:\n'
         '        return None\n'
         '    w = m.group(1)\n'
         '    way = ("at or above" if w in ("at least", "at or above") else "at or below" if w in ("at most", "at or below")\n'
         '           else "below" if w in ("less than", "below", "under", "fewer than", "smaller than") else "above")\n'
         '    return way, float(m.group(2).replace(",", ""))\n'),
        ('    rows = []\n    for mo in want:\n        b = by[mo]\n',
         '    level = _level(question)\n    rows = []\n    for mo in want:\n        b = by[mo]\n'),
        ('    said = (" (" + "; ".join(unsaid) + ")") if unsaid else ""\n',
         '    if level:      # the level and its direction are in every row, so the card\'s Python file counts from the CSV alone\n'
         '        for r in rows:\n'
         '            r["way"], r["level_usd_per_mw"] = level\n'
         '    said = (" (" + "; ".join(unsaid) + ")") if unsaid else ""\n'),
        ('                  "asks": (f"What did a modeled {dur}-hour battery at {hub_words} earn per MW of rated power, {STRATEGIES[strat][0]}, in each of the "\n',
         '                  "asks": (f"In how many of the {months} whole months from {label(want[0])} to {label(want[-1])} did a modeled {dur}-hour battery at "\n'
         '                           f"{hub_words} earn {level[0]} USD {fmt(level[1], 0)} per MW of rated power, {STRATEGIES[strat][0]}?{said}" if level else\n'
         '                           f"What did a modeled {dur}-hour battery at {hub_words} earn per MW of rated power, {STRATEGIES[strat][0]}, in each of the "\n'),
        ('    for r in rs:      # each month\'s own figure, as the card\'s paragraph and chart print it\n',
         '    if rs[0].get("level_usd_per_mw") is not None:      # session 23019: the months against a level named\n'
         '        lv, way = float(rs[0]["level_usd_per_mw"]), rs[0]["way"]\n'
         '        hit = {"above": lambda x: x > lv, "below": lambda x: x < lv, "at or above": lambda x: x >= lv, "at or below": lambda x: x <= lv}[way]\n'
         '        n["level_usd_per_mw"], n["months_counted"] = lv, sum(1 for r in rs if hit(r["revenue_total_usd_per_mw"]))\n'
         '    for r in rs:      # each month\'s own figure, as the card\'s paragraph and chart print it\n'),
        ('    each = "; ".join(f"{label(r[\'month\'])} {fmt(n[\'usd_per_mw_\' + r[\'month\']], 0)}" for r in rs)\n',
         '    if "months_counted" in n:      # session 23019: the count first, with the months it counts when they are few\n'
         '        lv, way = n["level_usd_per_mw"], rs[0]["way"]\n'
         '        hit = {"above": lambda x: x > lv, "below": lambda x: x < lv, "at or above": lambda x: x >= lv, "at or below": lambda x: x <= lv}[way]\n'
         '        which = [r for r in rs if hit(r["revenue_total_usd_per_mw"])]\n'
         '        named = (": " + ", ".join(f"{label(r[\'month\'])} (USD {fmt(n[\'usd_per_mw_\' + r[\'month\']], 0)})" for r in which)) if 0 < len(which) <= 6 else ""\n'
         '        sub = (f"A modeled {dur}-hour battery at {meta[\'hub_words\']} earned {way} USD {fmt(lv, 0)} per MW in {n[\'months_counted\']} of the "\n'
         '               f"{n[\'months\']} months from {label(n[\'first_month\'])} to {label(n[\'last_month\'])}, {STRATEGIES[strat][0]}{named}; the lowest month was USD "\n'
         '               f"{fmt(n[\'low_usd_per_mw\'], 0)} per MW and the highest USD {fmt(n[\'high_usd_per_mw\'], 0)}")\n'
         '    each = "; ".join(f"{label(r[\'month\'])} {fmt(n[\'usd_per_mw_\' + r[\'month\']], 0)}" for r in rs)\n'),
        ('for m, x in zip(d["month"], v):\n    print("usd_per_mw_%%s=%%.4f" %% (m, x))\n',
         'for m, x in zip(d["month"], v):\n    print("usd_per_mw_%%s=%%.4f" %% (m, x))\n'
         'if "level_usd_per_mw" in d.columns:      # the question set the months against a level\n'
         '    lv, way = float(d["level_usd_per_mw"].iloc[0]), d["way"].iloc[0]\n'
         '    hit = {"above": v > lv, "below": v < lv, "at or above": v >= lv, "at or below": v <= lv}[way]\n'
         '    print("level_usd_per_mw=%%.4f" %% lv)\n'
         '    print("months_counted=%%d" %% hit.sum())\n'),
    ], '# chain 910 (session 23019): conditions of the engine\'s list that this answer reads since it counts months against a level\n'
       'CONDITIONS_READ = (r"at least \\d[\\d,]*", r"(?:greater|smaller) than")\n'),
    patch("q_queue_outcomes.py", [
        ('                  "by_mw": bool(BY_MW.search((question or "").lower())),\n',
         '                  "by_mw": bool(BY_MW.search((question or "").lower())),\n'
         '                  # chain 910 (session 23019, the second thirty\'s d05): asked of the projects that ENTERED in a year, not of those that left\n'
         '                  "of_entered": year is not None and not re.search(r"\\b(left|exited|no longer)\\b", (question or "").lower()),\n'),
        ('            "hybrids": sum(int(r["hybrid"]) for r in left), "unsplit": sum(int(r["unsplit"]) for r in left),\n',
         '            # session 23019: the same counts over every request of the rows, those still waiting among them\n'
         '            "entered": len(rows), "operating_of_entered_pct": share(len(op), len(rows)), "withdrawn_of_entered_pct": share(len(wd), len(rows)),\n'
         '            "still_of_entered_pct": share(len(still), len(rows)),\n'
         '            "hybrids": sum(int(r["hybrid"]) for r in left), "unsplit": sum(int(r["unsplit"]) for r in left),\n'),
        ('    if meta.get("by_mw") and n["operating_mw_share_pct"] is not None:\n',
         '    if meta.get("of_entered") and not meta.get("by_mw"):      # session 23019 (d05): the shares of all that entered in the year\n'
         '        waiting = "still active or suspended" + (" or of unknown status" if n["unknown"] else "")\n'
         '        sub = (f"Of the {fmt(n[\'entered\'], 0)} {what} that entered {QUEUE[grid]} in {year}, {fmt(n[\'operating_of_entered_pct\'], 1)}% had reached "\n'
         '               f"operation by the end of 2025, {fmt(n[\'withdrawn_of_entered_pct\'], 1)}% had withdrawn and {fmt(n[\'still_of_entered_pct\'], 1)}% were "\n'
         '               f"{waiting} (Berkeley Lab\'s Queued Up file)")\n'
         '    if meta.get("by_mw") and n["operating_mw_share_pct"] is not None:\n'),
        ('print("active=%%d" %% (d["status"] == "active").sum())\n',
         'print("entered=%%d" %% len(d))\n'
         'print("operating_of_entered_pct=%%.6f" %% (len(op) / len(d) * 100))\n'
         'print("withdrawn_of_entered_pct=%%.6f" %% (len(wd) / len(d) * 100))\n'
         'print("still_of_entered_pct=%%.6f" %% (len(still) / len(d) * 100))\n'
         'print("active=%%d" %% (d["status"] == "active").sum())\n'),
    ]),
]
for p, s in todo:
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    print("written:", os.path.basename(p))
