"""Mend 92 (session 26023, eye read 46, K2 and K6). MDU's 10-Qs: "On March 4, 2023, the Company began to provide power for
Applied Digital Corporation's data center near Ellendale, North Dakota ..., and on June 6, 2023, the NDPSC unanimously
approved the Company's electric service agreement request. At full capacity, the data center requires 180 megawatts of
electricity". The figure's sentence names no state, MDU serves several, so the 180 MW (and the 430, 280, 60 and 50 MW of
Applied Digital's later sentences) had no state. When nothing in the sentence or the company gives a state, the text read
before the sentence now gives one if it names exactly one state, by its name, its commission or a place with its state;
the basis says so ("the text read before it names the state"). Not when the sentence names one of the parent's companies
(Alliant's "IPL's and WPL's currently executed electric service agreements", 2.1 GW in Iowa and Wisconsin, after a sentence
naming only Wisconsin) or several companies together (Southern's "traditional electric operating companies", nine GW in
three states, after a sentence naming Georgia)."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''    else:
        state, sb = "", "not stated" if not sts else "several named: " + ";".join(sts)
''',
    '''    else:
        state, sb = "", "not stated" if not sts else "several named: " + ";".join(sts)
        if not sts and not hits and not re.search(r"\\b(?:operating|utility) companies\\b|\\b(?:our|its|the) utilities\\b", s):  # mend 92
            cst = {code for nm, code in STATES.items() if re.search(r"(?<!West )\\b" + nm + r"\\b(?! Power| Electric| Public| Energy| Gas| Utilities| Edison)", ctx)}
            cst |= {st for c, st in COMMISSION.items() if re.search(r"\\b" + c + r"\\b", ctx)}
            cst |= {m.group(1) for m in re.finditer(r"\\b(?:in|near|at)\\s+[A-Z][a-z]+(?:\\s[A-Z][a-z]+)?,\\s([A-Z]{2})\\b", ctx)
                    if m.group(1) in set(STATES.values())}
            if len(cst) == 1:
                state, sb = cst.pop(), "the text read before it names the state"
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 92 applied")
