"""Chain 940 (session 26010): after runs/c940/mend_reader7.py. A figure said to come later ("an additional 50 MW expected
to be fully online by the end of the second quarter of 2026", MDU) does not take the figure before it's "in service".
    python -I runs/c940/mend_reader7b.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "c925", "large_load_rows.py")
OLD = '''            not re.search(r"\\b(?:load|demand)\\b[^.;]{0,40}\\b(?:is|are|will|expected)\\b", tail, re.I):  # session 26008'''
NEW = '''            not re.search(r"\\b(?:load|demand)\\b[^.;]{0,40}\\b(?:is|are|will|expected)\\b", tail, re.I) and \\
            not (inherit[0] == "in service" and re.match(r"\\s*(?:[\\w-]+\\s+){0,3}?(?:expected|scheduled|planned|anticipated|will)\\b", after, re.I)):  # 26008, 26010'''
s = open(P, encoding="utf-8").read()
if s.count(OLD) != 1:
    raise SystemExit(f"edit not applied: {s.count(OLD)} matches")
with open(P, "w", encoding="utf-8", newline="\n") as f:
    f.write(s.replace(OLD, NEW))
print("1 edit applied")
