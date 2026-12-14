"""Chain 910 (session 23019): the second thirty of decision questions (thirty_b_c910.json), first batch of mends.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_second_thirty_a.py

w02  "How much LNG did the United States export in 2025, against 2024?" was refused ("more than one year") by an answer
     that gives a year against the year before: a false refusal. Two years in a row are read as the later against the earlier.
d08  "Which county in Texas has the most battery storage operating?" was given the state's total (battery_capacity).
     A county, a city or a utility is not this answer's place; the generator card (capacity_by_technology) likewise.
n05  "the average day-ahead price at CAISO's NP15 hub in 2025, against SP15" was refused: the answer reads one hub. It can
     now be set side by side (engine.side_by_side), as SPP's hubs are.
w06  "MW of battery storage ... in ERCOT at the end of each of the last three years, against CAISO" was refused: one area.
     The areas can now be set side by side on the latest year-end; each side's own paragraph gives its years.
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


PLACE = ('# chain 910 (session 23019, the second thirty\'s d08): "which county in Texas has the most" was given the state\'s total\n'
         'AVOID = tuple(globals().get("AVOID", ())) + (" county", " counties", " city ", " cities", " utility ", " utilities", "zip code")\n')
todo = [
    patch("q_lng_exports.py", [
        ('    if not asked and years:\n        if len(years) > 1:\n',
         '    if not asked and years:\n'
         '        if len(years) == 2 and int(years[1]) - int(years[0]) == 1:\n'
         '            # chain 910 (session 23019, the second thirty\'s w02): "in 2025, against 2024" is the later year against the year before,\n'
         '            # which is what this answer gives; it was refused as two years\n'
         '            years = [years[1]]\n'
         '        if len(years) > 1:\n'),
    ]),
    patch("q_battery_capacity.py", [], PLACE),
    patch("q_capacity_by_technology.py", [], PLACE),
    patch("q_hub_price_year.py", [],
          '# chain 910 (session 23019, the second thirty\'s n05): side by side (engine.side_by_side), as SPP\'s hubs are since session 23014. The\n'
          '# three hubs are this answer\'s interchangeable entities; the one number they are compared on is the figure the question asks for:\n'
          '# the mean unless it asks for the hours below zero, the highest hour or the lowest hour, and no card when it asks for more than one\n'
          'SIDES = ("sp15", "np15", "zp26")\n'
          '\n\n'
          'def SIDE_NUMBER(question, meta, n):      # noqa: N802\n'
          '    q = " " + re.sub(r"\\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "\n'
          '    y = meta["year"]\n'
          '    asked = [k for k, rx in (("negative_hours", r" below zero | negative | under zero | less than zero "), ("max_usd", r" (highest|maximum|max|dearest) "),\n'
          '                             ("min_usd", r" (lowest|minimum|min|cheapest) "), ("mean_usd", r" (average|mean|averaged) ")) if re.search(rx, q)]\n'
          '    if len(asked) > 1:\n'
          '        raise NoData("the question asks for more than one figure of the hub\'s year (its mean, its highest hour, its lowest hour, its hours below zero); "\n'
          '                     "side by side sets one figure against the other")\n'
          '    key = asked[0] if asked else "mean_usd"\n'
          '    return {"negative_hours": (key, f"Hours of {y} with a day-ahead price below zero", "hours", 0),\n'
          '            "max_usd": (key, f"Highest hourly day-ahead price of {y}", "USD {} per MWh", 2),\n'
          '            "min_usd": (key, f"Lowest hourly day-ahead price of {y}", "USD {} per MWh", 2),\n'
          '            "mean_usd": (key, f"Mean day-ahead price over {y}", "USD {} per MWh", 2)}[key]\n'),
    patch("q_battery_fleet_years.py", [],
          '# chain 910 (session 23019, the second thirty\'s w06): side by side (engine.side_by_side). The balancing areas are this answer\'s\n'
          '# interchangeable entities (the United States is not: it holds them). The one number they are compared on is the MW operating at the\n'
          '# latest year-end read; each side\'s own paragraph gives its other year-ends, and the engine refuses when the sides\' years differ\n'
          'SIDES = (("ercot",), ("caiso",), ("spp", "southwest power pool"))\n'
          '\n\n'
          'def SIDE_NUMBER(question, meta, n):      # noqa: N802\n'
          '    return ("last_mw", f"Battery storage operating at the end of {n[\'last_year\']}", "MW", 0)\n'),
]
for p, s in todo:
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    print("written:", os.path.basename(p))
