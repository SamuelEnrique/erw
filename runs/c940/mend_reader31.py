"""Chain 940 (session 26023): mend 31 of runs/c925/large_load_rows.py, from reading the "asked" rows whose stage words
are requests, inquiries, a queue, submissions, eligibility, negotiations, discussions, an MOU or letters of intent (174
rows of table30, runs/c940/stage_read_asked_strong.out; 155 right). Four narrow rules:
- "In MISO queue for additional CCGT (CCS capable) developments that could support up to ~2.8 GW of new load" (DTE,
  S40, S42): what generation could serve, not load;
- "DTE Energy submitted energy contracts to the Michigan Public Service Commission ... to support Google's planned 1
  gigawatt (GW) data center" (S45): contracts submitted for approval are under agreement;
- "over 8,500MW (not shown) of requests for detailed engineering (at customer expense) are underway" (Dominion, S52):
  engineering under way is in study;
- FirstEnergy's state slides of 8 November 2024 (S60 to S62, and the "not stated" S76, S77): "2024 Data Center Peak
  load 160MW+" is load served that year (in service), and "9 large load studies >500MW in 2024 estimated at
  +8,800MW" is in study (the words are read across the threshold figure ">500MW", which cuts the figure's own
  segment). The same rule keeps New Jersey's "+2,700MW", which mend 18 could not reach. These were in Known limits
  ("FirstEnergy's 2024 load studies and peak load read as asked").
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader31.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    if REACH.search(before):  # "generation additions ... capable of supporting about 2.4 GW of this demand" (K16)\n',
     '    if re.search(r"\\b(?:CCGTs?|generation|developments?)\\b[^.;]{0,60}\\bthat could (?:support|serve)\\s+(?:up to\\s*)?~?\\s*$", before, re.I):\n'
     '        return False, "what generation can serve, not load"  # session 26023 (stage_read S40: DTE\'s CCGT developments)\n'
     '    if REACH.search(before):  # "generation additions ... capable of supporting about 2.4 GW of this demand" (K16)\n'),
    ('            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (stage_read S5, S6): the plan\'s own load (Black Hills)\n',
     '            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (stage_read S5, S6): the plan\'s own load (Black Hills)\n'
     '        sc = re.search(r"\\bsubmitted (?:\\w+ ){0,2}contracts?\\b", s[max(0, a - 200):a], re.I)\n'
     '        if stage_words.lower() == "submitted" and sc:\n'
     '            cls, stage_words, stage_basis = "under agreement", sc.group(0), "the sentence"  # 26023 (S45): DTE, Google\n'
     '        if re.match(r"\\s*(?:\\(not shown\\)\\s*)?of requests for detailed engineering\\b", after, re.I):\n'
     '            cls, stage_words, stage_basis = "in study", "detailed engineering", "the sentence"  # 26023 (S52): Dominion\n'
     '        if re.search(r"\\b20\\d\\d Data Center Peak load\\s*$", before, re.I):\n'
     '            cls, stage_words, stage_basis = "in service", "Data Center Peak load", "the sentence"  # 26023 (S60, S61): FirstEnergy\n'
     '        if cls != "in study" and re.search(r"\\blarge load studies\\b[^.;\\u2022]{0,40}\\bestimated at\\s*\\+?$", s[max(0, a - 80):a], re.I):\n'
     '            cls, stage_words, stage_basis = "in study", "large load studies", "the sentence"  # 26023 (S62): FirstEnergy\n'),
    ('        prev_taken = ok\n',
     '        if not ok and why == "no load word beside the figure" and \\\n'
     '                re.search(r"\\blarge load studies\\b[^.;\\u2022]{0,40}\\bestimated at\\s*\\+?$", s[max(0, m.start() - 80):m.start()], re.I):\n'
     '            ok, why, words = True, "", ("large load studies estimated at", "before")  # 26023 (S62; mend 18\'s FirstEnergy 2,700 MW)\n'
     '        prev_taken = ok\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 31: {len(EDITS)} edits")
