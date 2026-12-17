"""Chain 940 (session 26010): after runs/c940/mend_reader7b.py. The sentence-wide fallback for stage words keeps the rule
the figure's own segment keeps: words before the last separator that follows the figure before it are that figure's
("50 MW of the ... load is currently online with an additional 50 MW expected to be fully online", MDU, eye5 K12).
    python -I runs/c940/mend_reader7c.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "c925", "large_load_rows.py")
OLD = '''            and (pos is None or all(abs(mm.start() - pos) < abs(mm.start() - o) for o in others))'''
NEW = '''            and (pos is None or all(abs(mm.start() - pos) < abs(mm.start() - o) for o in others))
            and not (pos is not None and cut_b and mm.start() < pos - len(before) + cut_b[-1])  # session 26010'''
s = open(P, encoding="utf-8").read()
if s.count(OLD) != 1:
    raise SystemExit(f"edit not applied: {s.count(OLD)} matches")
with open(P, "w", encoding="utf-8", newline="\n") as f:
    f.write(s.replace(OLD, NEW))
print("1 edit applied")
