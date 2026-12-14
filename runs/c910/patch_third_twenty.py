"""Chain 910 (session 23017): the mends the third twenty of near neighbours called for (twenty_c_c910.json, written and
committed before any was asked). Each old text must be there exactly once in its file; nothing is written otherwise.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_third_twenty.py

k01  queue_fuel_shares gave solar's share and battery storage's share to "solar projects paired with storage". A pairing
     of two technologies is refused by name.
k04  queue_fuel_shares gave today's share to "compared with a year ago"; the queue card (q_queue_mw, an answer older than
     this chain) did the same with its MW. A comparison with an earlier day is refused by name in both.
k10  flat_load_dollars_tons gave day-ahead dollars to "real-time energy". Real-time is refused by name, and the first
     sentence now says "at day-ahead prices" whenever it gives dollars.
k12  battery_spread_hubs led with the widest and the narrowest hub when the question named others. The hubs named lead.
k16  premium_years_count was not picked for "ERCOT's Houston hub": the word is a place it did not list. Not a wrong
     answer, a missed one.
"""
import os

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research")
THEN = ('re.search(r" (a year ago|year ago|a year earlier|year earlier|the year before|last year|years ago|a month ago|changed|change|grown|growth|grew|'
        'risen|rose|fallen|fell|trend|over time|since|than it was|than before) ", q)')


def patch(name, pairs):
    p = os.path.join(R, name)
    s = open(p, encoding="utf-8", newline="").read().replace("\r\n", "\n")
    bad = [(o[:70], s.count(o)) for o, _ in pairs if s.count(o) != 1]
    if bad:
        raise SystemExit(f"{name}: not written: {bad}")
    for o, n in pairs:
        s = s.replace(o, n)
    return p, s


todo = [
    patch("q_queue_fuel_shares.py", [
        ('    fat = {f: min(q.find(w) for w in words if w in q) for f, words in queue.ASKED_FUEL.items() if any(w in q for w in words)}\n',
         '    # chain 910 (session 23017, the third twenty\'s k01 and k04): a pairing of two technologies, and a comparison with an earlier day\n'
         '    pair = re.search(r" (paired with|paired|pairs|hybrids?|co located|colocated|combined with|together with|plus|with (?:battery |energy )?storage|"\n'
         '                     r"with batter\\w*|with solar|with wind) ", q)\n'
         '    if pair:\n'
         '        raise NoData(f"the question asks about projects \\"{pair.group(1)}\\"; this answer counts a project under each fuel it names and gives no "\n'
         '                     "share for a pairing of two (its second paragraph says how many of a fuel\'s projects name another technology)")\n'
         '    then = ' + THEN + '\n'
         '    if then:\n'
         '        raise NoData(f"the question says \\"{then.group(1)}\\"; a queue is read as its report stands on one day, and this answer does not compare "\n'
         '                     "it with an earlier day")\n'
         '    fat = {f: min(q.find(w) for w in words if w in q) for f, words in queue.ASKED_FUEL.items() if any(w in q for w in words)}\n'),
    ]),
    patch("q_queue_mw.py", [
        ('    status = "withdrawn" if " withdr" in q else "completed" if any(w in q for w in (" completed ", " operating ", " operational ", " in service ")) else "active"\n'
         '    if re.search(r"\\b(19|20)\\d\\d\\b", q):\n',
         '    # chain 910 (session 23017, the third twenty\'s k04): "compared with a year ago" was given the report as it stands, with no comparison\n'
         '    then = ' + THEN + '\n'
         '    if then:\n'
         '        raise NoData(f"the question says \\"{then.group(1)}\\"; the queue is read as its report stands on one day, and this answer does not compare "\n'
         '                     "it with an earlier day")\n'
         '    status = "withdrawn" if " withdr" in q else "completed" if any(w in q for w in (" completed ", " operating ", " operational ", " in service ")) else "active"\n'
         '    if re.search(r"\\b(19|20)\\d\\d\\b", q):\n'),
    ]),
    patch("q_flat_load_dollars_tons.py", [
        ('    if " marginal " in w:      # chain 910 (n03): refused by name, where before the question went to no answer at all\n',
         '    # chain 910 (session 23017, the third twenty\'s k10): "real-time energy" was given day-ahead dollars\n'
         '    rt = re.search(r" (real time|realtime|rtm|rt|spot|15 minute|five minute|5 minute) ", " " + re.sub(r"[^a-z0-9]+", " ", (question or "").lower()) + " ")\n'
         '    if rt:\n'
         '        raise NoData(f"the question asks for {rt.group(1)} prices; this answer prices the load at each grid\'s day-ahead hourly prices and reads no "\n'
         '                     "real-time price")\n'
         '    if " marginal " in w:      # chain 910 (n03): refused by name, where before the question went to no answer at all\n'),
        ('    sub = f"A flat {fmt(mw, 0)} MW load {meta[\'words\']}: " + "; ".join(f"{g} {of(g)}" for g in kept) + f", {over}"\n',
         '    # session 23017: the first sentence names the price whenever it gives dollars\n'
         '    sub = (f"A flat {fmt(mw, 0)} MW load {meta[\'words\']}" + (", at day-ahead prices" if has_usd else "") + ": "\n'
         '           + "; ".join(f"{g} {of(g)}" for g in kept) + f", {over}")\n'),
    ]),
    patch("q_battery_spread_hubs.py", [
        ('    asks = (f"At which ERCOT trading hub was the average daily gap between {_ends(k)} widest, {words}?"\n'
         '            + ("" if stated else " (No number of hours was named: four at each end.)"))\n'
         '    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "asks": asks, "words": words, "days": len(days),\n'
         '                  "days_period": sum(pd.Period(m, "M").days_in_month for m in months), "k": k}\n',
         '    # chain 910 (session 23017, the third twenty\'s k12): the hubs the question names lead the first sentence. All four are still\n'
         '    # computed and ranked; a hub named is read by its word, and "West Texas" is not the West hub\n'
         '    ql = (question or "").lower()\n'
         '    asked = [name for name in HUBS.values() if re.search(rf"\\b{name.lower()}\\b(?! texas)", ql)]\n'
         '    asked = asked if 0 < len(asked) < len(HUBS) else []\n'
         '    asks = ((f"At ERCOT\'s {_and(asked)} hub{\'s\' if len(asked) > 1 else \'\'}, what was the average daily gap between {_ends(k)}, {words}, and at which "\n'
         '             "of the four trading hubs was it widest?" if asked else\n'
         '             f"At which ERCOT trading hub was the average daily gap between {_ends(k)} widest, {words}?")\n'
         '            + ("" if stated else " (No number of hours was named: four at each end.)"))\n'
         '    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "asks": asks, "words": words, "days": len(days),\n'
         '                  "days_period": sum(pd.Period(m, "M").days_in_month for m in months), "k": k, "asked": asked}\n'
         '\n\n'
         'def _and(parts):\n'
         '    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]\n'),
        ('           f"ERCOT\'s {n[\'widest_hub\']} hub, USD {fmt(n[\'widest_gap_usd_mwh\'], 2)} per MWh, and narrowest at {n[\'narrowest_hub\']}, USD {fmt(n[\'narrowest_gap_usd_mwh\'], 2)}")\n',
         '           f"ERCOT\'s {n[\'widest_hub\']} hub, USD {fmt(n[\'widest_gap_usd_mwh\'], 2)} per MWh, and narrowest at {n[\'narrowest_hub\']}, USD {fmt(n[\'narrowest_gap_usd_mwh\'], 2)}")\n'
         '    asked = meta.get("asked") or []\n'
         '    if asked and set(asked) != {n["widest_hub"], n["narrowest_hub"]}:      # the hubs asked first, then where they stand among the four\n'
         '        said = _and([f"USD {fmt(n[a.lower() + \'_gap_usd_mwh\'], 2)} per MWh at {\'ERCOT\' + chr(39) + \'s\' if i == 0 else \'the\'} {a} hub" for i, a in enumerate(asked)])\n'
         '        sub = (f"{meta[\'words\'][0].upper() + meta[\'words\'][1:]}, the average daily gap between {_ends(k)} was {said}; of the four trading hubs it was "\n'
         '               f"widest at {n[\'widest_hub\']} (USD {fmt(n[\'widest_gap_usd_mwh\'], 2)}) and narrowest at {n[\'narrowest_hub\']} "\n'
         '               f"(USD {fmt(n[\'narrowest_gap_usd_mwh\'], 2)})")\n'),
    ]),
    patch("q_premium_years_count.py", [
        ('PLACES = {"texas", "ercot"}\n',
         'PLACES = {"texas", "ercot", "houston"}      # session 23017 (the third twenty\'s k16): ERCOT\'s Houston hub is a hub this answer reads\n'),
    ]),
]
for p, s in todo:
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    print("written:", os.path.basename(p))
