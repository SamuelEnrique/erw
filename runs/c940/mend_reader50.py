"""Chain 940 (session 26023): mend 50 of runs/c925/large_load_rows.py, from eye read 13 (K51). Portland General's
slides of 17 February 2026: "PGE also has 1.7 GW of additional incremental large load requests through 2028 and 2032
430 MW Legislation passed in 2025", where the sentence before says "Executed contracts with five data center customers
for nearly 430 MW". The 430 MW took "requests" from the figure before it. When a figure's stage comes only from the
figure before it, and the same figure with its unit is in the sentence before with stage words in the 80 characters
before it, the figure takes that stage, the basis "the same figure in the sentence before".
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader50.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('        date_words = year = ""\n',
     '        if stage_basis == "the figure before it" and ctx:  # session 26023 (mend 50): the same figure in the sentence before\n'
     '            for fm50 in re.finditer(r"(?<![\\d.,])" + re.escape(m.group(1)) + r"\\s*" + re.escape(unit) + r"\\b", ctx):\n'
     '                h50 = [(mm.end(), c, mm.group(0)) for c, p in STAGES for mm in p.finditer(ctx[max(0, fm50.start() - 80):fm50.start()])]\n'
     '                if h50:\n'
     '                    _, cls, stage_words = max(h50)\n'
     '                    stage_basis = "the same figure in the sentence before"\n'
     '                    break\n'
     '        date_words = year = ""\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 50: {len(EDITS)} edits")
