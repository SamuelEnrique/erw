"""Chain 910: 'at least' and 'at most' are inclusive in q_premium_years_count.py (one pass; each old text must be there once)."""
import os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research", "q_premium_years_count.py")
s = open(P, encoding="utf-8").read()
PAIRS = [
    ('BELOW = ("below", "under", "less than", "smaller than", "lower than")',
     'BELOW = ("below", "under", "less than", "smaller than", "lower than", "at most")\n\n\ndef _hit(value, way, level):\n    """above and below are strict; "at least" and "at most" take the level itself."""\n    return {"above": value > level, "below": value < level, "at or above": value >= level, "at or below": value <= level}[way]'),
    ('    return ("above" if m.group(1) in ABOVE else "below"), float(m.group(2).replace(",", ""))',
     '    way = {"at least": "at or above", "at most": "at or below"}.get(m.group(1), "above" if m.group(1) in ABOVE else "below")\n    return way, float(m.group(2).replace(",", ""))'),
    ('"counted": int(prem[y][0] > level if way == "above" else prem[y][0] < level),', '"counted": int(_hit(prem[y][0], way, level)),'),
    ('hit = d["premium_usd_mwh"] > level if way == "above" else d["premium_usd_mwh"] < level',
     'v = d["premium_usd_mwh"]\nhit = {"above": v > level, "below": v < level, "at or above": v >= level, "at or below": v <= level}[way]'),
    ("""        'gen byte hit = cond(way == "above", premium_usd_mwh > level_usd_mwh, premium_usd_mwh < level_usd_mwh)',""",
     """        'gen byte hit = premium_usd_mwh > level_usd_mwh if way == "above"',\n        'replace hit = premium_usd_mwh < level_usd_mwh if way == "below"',\n        'replace hit = premium_usd_mwh >= level_usd_mwh if way == "at or above"',\n        'replace hit = premium_usd_mwh <= level_usd_mwh if way == "at or below"',"""),
]
bad = [(o[:50], s.count(o)) for o, _ in PAIRS if s.count(o) != 1]
if bad:
    raise SystemExit("not written: " + repr(bad))
for o, n in PAIRS:
    s = s.replace(o, n)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("written", len(PAIRS))
