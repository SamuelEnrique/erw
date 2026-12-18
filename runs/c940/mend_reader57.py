"""Chain 940 (session 26023): mend 57 of runs/c925/large_load_rows.py, from eye read 15 (runs/c940/eye15/), K7.
Exelon's slides list news items each led by a state's two-letter label: "January 16, 2026 IL: Tract plans for 1GW Data
Center November 12, 2025 MD: BGE Battery Storage Proposal ...". The 1 GW took Baltimore Gas & Electric (MD), named
in the next item. When a sentence holds two or more such labels, an item runs from its label to the next, the company
counts only inside the figure's own item (as inside a bullet), and the item's label is the figure's state. The last
label's item can run on into other text ("IL: Digital Realty New Substation 17+ GW large load pipeline has been a key
contributor ...", Exelon's whole pipeline), so it gives its state only when it is short (120 characters to the end).
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader57.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('BULLET = re.compile("[\\u25a0\\u27a2\\u2022\\u25aa\\u25e6\\u25cf\\u2023]|(?:^|\\\\s)- ")\n',
     'BULLET = re.compile("[\\u25a0\\u27a2\\u2022\\u25aa\\u25e6\\u25cf\\u2023]|(?:^|\\\\s)- ")\n'
     'LIST_LABEL = re.compile(r"\\b(" + "|".join(sorted(set(STATES.values()))) + r"): (?=[A-Z])")  # session 26023 (mend 57): "IL: Tract plans ..."\n'),
    ('    bl = [m.end() for m in BULLET.finditer(s)]\n',
     '    bl = [m.end() for m in BULLET.finditer(s)]\n'
     '    labels = list(LIST_LABEL.finditer(s)) if len(LIST_LABEL.findall(s)) >= 2 else []  # mend 57: a list of news items by state\n'
     '    bl = sorted(bl + [m.start() for m in labels])\n'
     '    lm = [m for m in labels if m.start() <= pos]\n'
     '    lab = lm[-1].group(1) if lm and (lm[-1] is not labels[-1] or len(s) - lm[-1].start() <= 120) else ""  # the last item, when short\n'),
    ('    isos = [n for n, p in ISO if re.search(p, s + " " + ctx)]\n',
     '    if lab:\n'
     '        state, sb = lab, "the list item\'s state label"  # mend 57\n'
     '    isos = [n for n, p in ISO if re.search(p, s + " " + ctx)]\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 57: {len(EDITS)} edits")
