"""Chain 910 (session 23016): the thirty's b04, the last of the 24 still refused: "What did industrial customers pay per
kWh for electricity in Texas over the last twelve months, against Arizona and against Ohio?" The retail power answer
refused a span of months ending now by name (session 23014). It now reads one: the last N months the tables hold
(2 to 36), consecutive, summed as it sums a year (sales summed, the price weighted by each month's sales, customers
the monthly mean). The period's last month is in the first sentence: the span ends with the latest month held, not today.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_retail_months_back.py

Each old text must be there exactly once; nothing is written otherwise.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research", "q_retail_power.py")
PAIRS = [
    ('year not held is not filled: it is not answered. Chain 840 (part D2, the sixty\'s c02): a month named with its year is read too.\n"""\n',
     'year not held is not filled: it is not answered. Chain 840 (part D2, the sixty\'s c02): a month named with its year is read too.\n'
     'Chain 910 (session 23016, the thirty\'s b04): "over the last twelve months" is read too: the last N months held (2 to 36),\n'
     'consecutive, summed as a year is; the span ends with the latest month held, which the first sentence names.\n"""\n'),
    ('ASKS = "What did electricity cost retail customers, how much was sold and to how many, in a state or the US, in the latest month held or a whole year?"\n',
     'ASKS = ("What did electricity cost retail customers, how much was sold and to how many, in a state or the US, in the latest month held, a whole "\n'
     '        "year, or the last months held (two to 36)?")\n'),
    ('def read_question(question):\n    q = " " + re.sub(r"\\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "\n    states = states_in(q)      # chain 840 (BW62)\n',
     'ROLL = re.compile(r" (?:last|past|previous|trailing|latest|recent) (\\d+|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|eighteen|twenty four) months? ")\n'
     'NUMBER = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "eighteen": 18,\n'
     '          "twenty four": 24}\n'
     'NUMBER_WORD = {**{v: k for k, v in NUMBER.items()}, 24: "twenty-four"}\n'
     '\n\n'
     'def months_back(question):\n'
     '    """N when the question asks for the last N months (chain 910, session 23016), None when it names no such span; an N outside 2 to 36 is NoData."""\n'
     '    q = " " + re.sub(r"\\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "\n'
     '    m = ROLL.search(q)\n'
     '    if m is None:\n'
     '        return None\n'
     '    n = int(m.group(1)) if m.group(1).isdigit() else NUMBER[m.group(1)]\n'
     '    if not 2 <= n <= 36:\n'
     '        raise NoData(f"the question asks for the last {n} months; this answer sums a span of 2 to 36 months ending with the latest month held")\n'
     '    return n\n'
     '\n\n'
     'def read_question(question):\n    q = " " + re.sub(r"\\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "\n    states = states_in(q)      # chain 840 (BW62)\n'),
    ('    # chain 910 (session 23014, the thirty\'s b04): a span of months ending now ("over the last twelve months") is not read\n'
     '    # here; it was given the latest month alone, a neighbouring figure. It is refused by name, and nothing is summed for it\n'
     '    roll = re.search(r" (?:last|past|previous|trailing|latest|recent) (?:\\d+|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|eighteen) months? ", q)\n'
     '    if roll:\n'
     '        raise NoData(f"the question asks for the {roll.group(0).strip()}; this answer reads the latest month held, a month named with its year, "\n'
     '                     "or a calendar year held whole, not a span of months ending now")\n',
     '    # chain 910 (session 23014, the thirty\'s b04): a span of months ending now ("over the last twelve months") was given the latest\n'
     '    # month alone, a neighbouring figure, and was then refused by name. Session 23016: it is read (months_back, summed in compute);\n'
     '    # beside a year named it is two periods, and refused\n'
     '    if months_back(question) is not None and years:\n'
     '        raise NoData("the question names a span of months ending now and a year; this answer reads one period")\n'),
    ('    if month is not None:\n        if month not in full:\n',
     '    back = months_back(question)\n'
     '    if back is not None:      # chain 910 (session 23016): the last N months held, consecutive; a missing month is not filled\n'
     '        if month is not None:\n'
     '            raise NoData("the question names a span of months ending now and a month; this answer reads one period")\n'
     '        span = full[-back:]\n'
     '        if len(span) < back:\n'
     '            raise NoData(f"the tables hold {len(full)} months for {place}, {SECTORS[sector]}, fewer than the {back} asked")\n'
     '        if len(pd.period_range(span[0], span[-1], freq="M")) != back:\n'
     '            raise NoData(f"the last {back} months held for {place}, {SECTORS[sector]} are not consecutive ({span[0]} to {span[-1]}); a month not held "\n'
     '                         "is not filled")\n'
     '        label = f"the {NUMBER_WORD.get(back, back)} months to {pd.Period(span[-1], \'M\').strftime(\'%B %Y\')}"\n'
     '        kind = f"the last {back} months held: the span ends with the latest month held, not with today"\n'
     '    elif month is not None:\n        if month not in full:\n'),
    ('                  "kind": kind, "measure": measure}\n',
     '                  "kind": kind, "measure": measure, "back": back}\n'),
    ('           + ("The year\'s price is the monthly prices weighted by each month\'s sales, which is the year\'s revenue over its sales; customers are the "\n'
     '              "monthly mean. " if n["months"] > 1 else "")\n',
     '           + ((f"The {\'period\' if meta.get(\'back\') else \'year\'}\'s price is the monthly prices weighted by each month\'s sales, which is the "\n'
     '               f"{\'period\' if meta.get(\'back\') else \'year\'}\'s revenue over its sales; customers are the monthly mean. ") if n["months"] > 1 else "")\n'),
]
s = open(P, encoding="utf-8", newline="").read().replace("\r\n", "\n")
bad = [(o[:70], s.count(o)) for o, _ in PAIRS if s.count(o) != 1]
if bad:
    raise SystemExit(f"not written: {bad}")
for o, n in PAIRS:
    s = s.replace(o, n)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("written:", len(PAIRS))
