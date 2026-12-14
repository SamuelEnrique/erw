"""Chain 910 (session 23023): the mends the third thirty of decision questions called for (thirty_c_c910.json, written
before any table was opened for them). Of the 19 the branch answered at first asking, 17 were the question asked.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_third_thirty.py

x07  "Which three states have the most solar generating capacity operating?" was given the country's total
     (capacity_by_technology, an answer older than this chain). A ranking of states is not taken.
y01  "What did a 4-hour battery in ERCOT earn per MW in total over the last twelve months?" was given the lowest and the
     highest month; the sum sat in the second paragraph (battery_month_revenue). Asked in total, the sum leads.
y03  "What did ECRS pay on average in ERCOT's day-ahead market in 2024?" was refused because 2023, the year the answer
     sets beside it, is not held whole (ECRS began in June 2023): a false refusal of a question that named one year.
     One year named whose year before is not whole is now given alone, and the card says why.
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
    patch("q_capacity_by_technology.py", [],
          '# chain 910 (session 23023, the third thirty\'s x07): "which three states have the most solar capacity" was given the country\'s total\n'
          'AVOID = tuple(globals().get("AVOID", ())) + ("which state", "what state", "which states", "what states", "states have", "state has the most",\n'
          '                                             "top state", "by state", "three states", "five states", "ten states", "rank", "leading state")\n'),
    patch("q_battery_month_revenue.py", [
        ('                  "unsaid": unsaid, "after": after,\n',
         '                  "unsaid": unsaid, "after": after,\n'
         '                  # chain 910 (session 23023, the third thirty\'s y01): asked in total, the sum of the months leads the card\n'
         '                  "total": bool(re.search(r"\\b(in total|in all|altogether|total|sum|summed|added up|cumulative)\\b", (question or "").lower())),\n'),
        ('    if "months_counted" in n:      # session 23019: the count first, with the months it counts when they are few\n',
         '    if meta.get("total") and "months_counted" not in n:      # session 23023 (y01): the sum asked for, then the range\n'
         '        sub = (f"A modeled {dur}-hour battery at {meta[\'hub_words\']} earned USD {fmt(n[\'sum_usd_per_mw\'], 0)} per MW in total over the "\n'
         '               f"{n[\'months\']} months from {label(n[\'first_month\'])} to {label(n[\'last_month\'])}, {STRATEGIES[strat][0]}; the lowest month was USD "\n'
         '               f"{fmt(n[\'low_usd_per_mw\'], 0)} per MW ({label(n[\'low_month\'])}) and the highest USD {fmt(n[\'high_usd_per_mw\'], 0)} "\n'
         '               f"({label(n[\'high_month\'])})")\n'
         '    if "months_counted" in n:      # session 23019: the count first, with the months it counts when they are few\n'),
    ]),
    patch("q_ercot_as_price_year.py", [
        ('    kind = "the years named"\n    if not years:\n',
         '    kind = "the years named"\n    one_named = len(years) == 1\n    if not years:\n'),
        ('    rows = []\n    for y in sorted(years, reverse=True):      # the later year first, so a refusal names the year asked before the year it is read against\n'
         '        gone = lacking(y)\n        if gone:\n',
         '    rows = []\n    alone = None\n'
         '    for y in sorted(years, reverse=True):      # the later year first, so a refusal names the year asked before the year it is read against\n'
         '        gone = lacking(y)\n'
         '        if gone and one_named and y == min(years):\n'
         '            # chain 910 (session 23023, the third thirty\'s y03): one year was asked, and the year the answer sets beside it is not held\n'
         '            # whole. The year asked is given alone and the card says why; it was refused, which the question had not earned\n'
         '            alone = (f"{y} is held for {len(days_of(y)) - len(gone)} of its {len(days_of(y))} days"\n'
         '                     + (f" (lacking {spans(gone)})" if len(gone) < len(days_of(y)) else "") + ", so no year is set beside it")\n'
         '            continue\n'
         '        if gone:\n'),
        ('    for y in sorted(years):\n        for x in days_of(y):\n            b = by[x]\n',
         '    if alone:\n        years, kind = [max(years)], "one year was named: the year before is not held whole, so it is given alone"\n'
         '    for y in sorted(years):\n        for x in days_of(y):\n            b = by[x]\n'),
        ('    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "name": name, "kind": kind, "short": short,\n'
         '                  "asks": (f"What did {name} clear at on average in ERCOT\'s day-ahead market in {years[1]} against {years[0]}, in USD per MW per hour "\n'
         '                           f"(the mean of each year\'s daily means)? ({kind})")}\n',
         '    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "name": name, "kind": kind, "short": short, "alone": alone,\n'
         '                  "asks": (f"What did {name} clear at on average in ERCOT\'s day-ahead market in {years[0]}, in USD per MW per hour (the mean of the "\n'
         '                           f"year\'s daily means)? ({kind})" if alone else\n'
         '                           f"What did {name} clear at on average in ERCOT\'s day-ahead market in {years[1]} against {years[0]}, in USD per MW per hour "\n'
         '                           f"(the mean of each year\'s daily means)? ({kind})")}\n'),
        ('    ya, yb = sorted({r["year"] for r in rows})\n    a, b = [r for r in rows if r["year"] == ya], [r for r in rows if r["year"] == yb]\n',
         '    ys = sorted({r["year"] for r in rows})\n'
         '    if len(ys) == 1:      # session 23023: one year given alone\n'
         '        return {"year_b": ys[0], "mean_b": round(sum(r["mcpc_dam_mean"] for r in rows) / len(rows), 6), "days_b": len(rows),\n'
         '                "hours_b": sum(r["hours"] for r in rows)}\n'
         '    ya, yb = ys\n    a, b = [r for r in rows if r["year"] == ya], [r for r in rows if r["year"] == yb]\n'),
        ('    name = meta["name"]\n    way = "more" if n["change_usd"] > 0 else "less"\n',
         '    name = meta["name"]\n'
         '    if "year_a" not in n:      # session 23023 (y03): the year asked, alone\n'
         '        short = (f" {len(meta[\'short\'])} days hold fewer hours than they have; their means are of the hours held, not filled." if meta["short"] else "")\n'
         '        sub = (f"{name} in ERCOT\'s day-ahead market paid an average of USD {fmt(n[\'mean_b\'], 2)} per MW per hour in {n[\'year_b\']}; "\n'
         '               f"{meta[\'alone\']}")\n'
         '        why = (f"ERCOT\'s day-ahead market clearing price for capacity (MCPC) of {name}, from the ERW\'s daily roll-up of ERCOT\'s hourly prices "\n'
         '               "(ercot_as_prices_daily, variable mcpc_dam_mean; docs/methods/ercot_as_prices_rollup.md). The year\'s figure is the plain mean of its "\n'
         '               f"daily means, every day of the year held: {fmt(n[\'days_b\'], 0)} days and {fmt(n[\'hours_b\'], 0)} hours in {n[\'year_b\']}, each day the "\n'
         '               f"mean of its hours on ERCOT\'s Central clock.{short} USD per MW per hour is the payment for 1 MW of capacity held for one hour; it is "\n'
         '               "not USD per MWh. Left out: ERCOT\'s real-time reserve prices (not held), the MW ERCOT bought, whether a given offer cleared, and any "\n'
         '               f"energy sold or bought when a reserve is deployed. ({meta[\'kind\'].capitalize()}.)")\n'
         '        chart = {"kind": "bars_free", "x": [str(n["year_b"])], "x_label": f"Year, ERCOT day-ahead market, {name}",\n'
         '                 "series": [{"name": f"{name}, mean of the daily means, USD per MW per hour", "type": "bar", "unit": "USD/MW-hour",\n'
         '                             "values": [round(n["mean_b"], 4)]}], "y_left_label": "USD per MW per hour", "decimals": 2}\n'
         '        return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,\n'
         '                "callouts": [callout(name + ", day-ahead", str(n["year_b"]), f"USD {fmt(n[\'mean_b\'], 2)}", "the year before", "not held whole",\n'
         '                                     "per MW per hour")]}\n'
         '    way = "more" if n["change_usd"] > 0 else "less"\n'),
        ('ya, yb = sorted(d["year"].unique())\n',
         'ys = sorted(d["year"].unique())\n'
         'if len(ys) == 1:      # one year given alone: the year before was not held whole\n'
         '    print("year_b=%%d" %% ys[0])\n'
         '    print("mean_b=%%.6f" %% d["mcpc_dam_mean"].mean())\n'
         '    print("days_b=%%d" %% len(d))\n'
         '    print("hours_b=%%d" %% d["hours"].sum())\n'
         '    raise SystemExit(0)\n'
         'ya, yb = ys\n'),
    ]),
]
for p, s in todo:
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    print("written:", os.path.basename(p))
