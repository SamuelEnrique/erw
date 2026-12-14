"""Chain 910 (session 23021): the mends the fifth twenty of near neighbours called for (twenty_e_c910.json, written and
committed before any was asked; aimed at what sessions 23019 and 23020 had added in the hour before). Eight were
answered: two the question asked, six not. One more went to no answer that an answer should take.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_fifth_twenty.py

e05  "the highest real-time price ... in each month of 2025" was given the year's highest (ercot_hub_price, session 23020)
e06  "the second-highest real-time price" was given the highest (the same)
e07  "how many times did the real-time price reach the price cap" was given the year's means (the same answer, older)
e10  "less than 3,000 dollars per MW from energy alone" was counted on energy and ancillary together (battery_month_revenue)
e13  "what share of the MW that entered CAISO's queue in 2020 has reached operation" was given the MW of those that had
     left (queue_outcomes, session 23019: the shares of all that entered were given by count only)
e14  "how long did the solar projects that entered CAISO's queue in 2019 and withdrew stay in the queue" was given the
     projects that reached operation in 2019 (interconnection_time, an answer older than this chain)
e12  "what share of the battery projects that entered ERCOT's queue in 2021 are still active" went to no answer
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
    patch("q_ercot_hub_price.py", [
        ('    if re.search(r"\\b(which|what) day\\b", ql) and not highest:\n',
         '    # chain 910 (session 23021, the fifth twenty\'s e05 to e07): one period\'s figures are not a figure for each month, the second-highest\n'
         '    # price is not the highest, and a count of how often something happened needs a level in USD per MWh\n'
         '    each = re.search(r"\\b(?:each|every) (?:month|day|week|hour|quarter)\\b|\\bmonth by month\\b|\\bby month\\b|\\bmonthly\\b|\\bdaily\\b|\\bday by day\\b", ql)\n'
         '    if each:\n'
         '        raise NoData(f"the question asks for \\"{each.group(0)}\\"; this answer gives one period\'s figures (a month or a year), not a figure for each "\n'
         '                     "part of it")\n'
         '    rank = re.search(r"\\b(second|third|fourth|fifth|\\d+(?:st|nd|rd|th))[- ](?:highest|largest|dearest)\\b|\\btop (?:\\d+|two|three|five|ten)\\b", ql)\n'
         '    if rank:\n'
         '        raise NoData(f"the question asks for \\"{rank.group(0)}\\"; this answer holds a period\'s highest price and its time, and no other rank")\n'
         '    if re.search(r"\\b(how often|how many times)\\b", ql) and threshold_of(question) is None and not re.search(\n'
         '            r"below zero|negative|under zero|less than zero", ql):\n'
         '        raise NoData("the question counts how often something happened to the price and names no level in USD per MWh; this answer counts the "\n'
         '                     "intervals and hours above a level named in dollars, or below zero")\n'
         '    if re.search(r"\\b(which|what) day\\b", ql) and not highest:\n'),
    ], '# chain 910 (session 23021, the fifth twenty\'s e07): a price cap is not a level this answer reads\n'
       'AVOID = tuple(globals().get("AVOID", ())) + ("price cap", "offer cap", " the cap", "ceiling", "scarcity", "ordc")\n'),
    patch("q_battery_month_revenue.py", [],
          '# chain 910 (session 23021, the fifth twenty\'s e10): "from energy alone" was counted on energy and ancillary services together\n'
          'AVOID = tuple(globals().get("AVOID", ())) + ("energy alone", "from energy", "energy revenue", "energy market alone", "ancillary alone",\n'
          '                                             "without ancillary", "no ancillary")\n'),
    patch("q_interconnection_time.py", [],
          '# chain 910 (session 23021, the fifth twenty\'s e14): "the projects that entered the queue in 2019 and withdrew" were given the projects\n'
          '# that reached operation in 2019. The year this answer reads is the year of operation, and it reads only projects that reached it\n'
          'AVOID = tuple(globals().get("AVOID", ())) + ("withdr", "entered", "stay in the queue", "stayed in the queue", "still waiting", "cancel")\n'),
    patch("q_queue_outcomes.py", [
        ('         ("left", "exited", "no longer active",',
         '         ("left", "exited", "still active", "still waiting", "still in the queue", "remain", "no longer active",'),
        ('            "still_of_entered_pct": share(len(still), len(rows)),\n',
         '            "still_of_entered_pct": share(len(still), len(rows)),\n'
         '            # session 23021 (the fifth twenty\'s e13): the same three by MW\n'
         '            "entered_mw": round(sum(float(r["mw"]) for r in rows), 6),\n'
         '            "operating_mw_of_entered_pct": share(op_mw, sum(float(r["mw"]) for r in rows)),\n'
         '            "withdrawn_mw_of_entered_pct": share(wd_mw, sum(float(r["mw"]) for r in rows)),\n'
         '            "still_mw_of_entered_pct": share(sum(float(r["mw"]) for r in still), sum(float(r["mw"]) for r in rows)),\n'),
        ('               f"{fmt(n[\'operating_share_pct\'], 1)}% and {fmt(n[\'withdrawn_share_pct\'], 1)}% of {fmt(n[\'left\'], 0)} projects (Berkeley Lab\'s Queued Up file)")\n',
         '               f"{fmt(n[\'operating_share_pct\'], 1)}% and {fmt(n[\'withdrawn_share_pct\'], 1)}% of {fmt(n[\'left\'], 0)} projects (Berkeley Lab\'s Queued Up file)")\n'
         '    if meta.get("of_entered") and meta.get("by_mw") and n["operating_mw_of_entered_pct"] is not None:      # session 23021 (e13)\n'
         '        waiting = "still active or suspended" + (" or of unknown status" if n["unknown"] else "")\n'
         '        sub = (f"Of the {fmt(n[\'entered_mw\'], 0)} MW of {what} that entered {QUEUE[grid]} in {year}, {fmt(n[\'operating_mw_of_entered_pct\'], 1)}% had "\n'
         '               f"reached operation by the end of 2025, {fmt(n[\'withdrawn_mw_of_entered_pct\'], 1)}% had withdrawn and "\n'
         '               f"{fmt(n[\'still_mw_of_entered_pct\'], 1)}% were {waiting}, by MW; by count, {fmt(n[\'operating_of_entered_pct\'], 1)}%, "\n'
         '               f"{fmt(n[\'withdrawn_of_entered_pct\'], 1)}% and {fmt(n[\'still_of_entered_pct\'], 1)}% of {fmt(n[\'entered\'], 0)} projects "\n'
         '               "(Berkeley Lab\'s Queued Up file)")\n'),
        ('print("still_of_entered_pct=%%.6f" %% (len(still) / len(d) * 100))\n',
         'print("still_of_entered_pct=%%.6f" %% (len(still) / len(d) * 100))\n'
         'print("entered_mw=%%.3f" %% d["mw"].sum())\n'
         'if d["mw"].sum() > 0:\n'
         '    print("operating_mw_of_entered_pct=%%.6f" %% (op["mw"].sum() / d["mw"].sum() * 100))\n'
         '    print("withdrawn_mw_of_entered_pct=%%.6f" %% (wd["mw"].sum() / d["mw"].sum() * 100))\n'
         '    print("still_mw_of_entered_pct=%%.6f" %% (still["mw"].sum() / d["mw"].sum() * 100))\n'),
    ]),
]
for p, s in todo:
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    print("written:", os.path.basename(p))
