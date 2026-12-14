"""Chain 910: two small mends the twenty near neighbours called for, applied once (each old text must be there exactly once).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_neighbours.py

1. q_battery_spread_hubs.py: one hour at each end is said in the singular ("the dearest and the cheapest real-time hour").
2. q_spot_price.py: a question that asks for each month is not given a year's or a day's figure (n20): the words join its AVOID.
"""
import os

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research")


def patch(name, pairs):
    p = os.path.join(R, name)
    s = open(p, encoding="utf-8").read()
    bad = [(o[:60], s.count(o)) for o, _ in pairs if s.count(o) != 1]
    if bad:
        raise SystemExit(f"{name}: not written: {bad}")
    for o, n in pairs:
        s = s.replace(o, n)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    print(name, "written:", len(pairs))


patch("q_battery_spread_hubs.py", [
    ('    asks = (f"At which ERCOT trading hub was the average daily gap between the {k} dearest and the {k} cheapest real-time hours widest, {words}?"',
     '    asks = (f"At which ERCOT trading hub was the average daily gap between {_ends(k)} widest, {words}?"'),
    ('''the average daily gap between the {k} dearest and the {k} cheapest real-time hours was widest at "''',
     '''the average daily gap between {_ends(k)} was widest at "'''),
    ('def compute(in_dir=None, question=None):\n    k, stated = _n_hours(question)',
     'def _ends(k):\n    """The hours at each end of the day, in words: one hour is said in the singular (chain 910, the near neighbours\' n04)."""\n'
     '    return f"the {k} dearest and the {k} cheapest real-time hours" if k > 1 else "the dearest and the cheapest real-time hour"\n\n\n'
     'def compute(in_dir=None, question=None):\n    k, stated = _n_hours(question)'),
])
patch("q_spot_price.py", [
    ("# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)\nEXAMPLE = 'What was the spot price of Henry Hub",
     "# chain 910 (the twenty near neighbours, n20): \"in each month of 2025\" was given the year's mean; a run of months is not this card's figure\n"
     "AVOID = tuple(globals().get(\"AVOID\", ())) + (\"each month\", \"every month\", \"by month\", \"month by month\", \"monthly\")\n\n\n"
     "# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)\nEXAMPLE = 'What was the spot price of Henry Hub"),
])
