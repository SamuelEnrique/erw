"""Chain 910 (session 23019): the battery month answer's level reads a currency written before the number ("$7,500 per MW")
as well as after it ("3,000 dollars per MW"). Found by its own test.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_level_currency.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research", "q_battery_month_revenue.py")
PAIRS = [
    ('                   r"(?:usd\\s*|us\\$\\s*|\\$\\s*)?(\\d[\\d,]*(?:\\.\\d+)?)\\s*(?:usd|dollars?|\\$)")\n',
     '                   r"(?:(?:usd\\s*|us\\$\\s*|\\$\\s*)(\\d[\\d,]*(?:\\.\\d+)?)|(\\d[\\d,]*(?:\\.\\d+)?)\\s*(?:usd|dollars?|\\$))")\n'),
    ('    return way, float(m.group(2).replace(",", ""))\n', '    return way, float((m.group(2) or m.group(3)).replace(",", ""))\n'),
]
s = open(P, encoding="utf-8", newline="").read().replace("\r\n", "\n")
bad = [(o[:60], s.count(o)) for o, _ in PAIRS if s.count(o) != 1]
if bad:
    raise SystemExit(f"not written: {bad}")
for o, n in PAIRS:
    s = s.replace(o, n)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("written")
