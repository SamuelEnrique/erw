"""Chain 940 (session 26021): mend 14 of runs/c925/large_load_rows.py, from reading by eye every row of the 2022 and
2023 filings Part D added (table12). Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader14.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    # CMS's "2.5 GW of demand - side resources by 2040": demand-side resources are not load
    ('LOAD = re.compile(r"\\bload\\b|loads\\b|(?<!-)\\bdemand(?! response)|',
     'LOAD = re.compile(r"\\bload\\b|loads\\b|(?<!-)\\bdemand(?! response)(?!\\s*-\\s*side)|'),
    # PNM's "1.9 MW to supply energy to Columbus Electric Cooperative"; "The first 50 MW of these facilities began
    # commercial operations"; CMS's demand-side resources
    ('|existing capacity|\\binitiative\\b|\\bequipment\\b", re.I)',
     '|existing capacity|\\binitiative\\b|\\bequipment\\b|supply energy|commercial operations?|demand\\s*-\\s*side", re.I)'),
    # APS's "future extra-large projects (over 25 MW)"
    ('THRESH_PAREN = re.compile(r"(?:customers?|loads?|stud(?:y|ies)|facilit\\w+|users?|rates?|tariffs?|class)\\s*\\(',
     'THRESH_PAREN = re.compile(r"(?:customers?|loads?|stud(?:y|ies)|facilit\\w+|users?|rates?|tariffs?|class|projects?)\\s*\\('),
    # Idaho Power's "cryptocurrency mining operations smaller than 20 MW"
    ('    if re.search(r"(?:customers?|loads?|users?|facilit\\w+) (?:of )?(?:less|fewer|smaller) than\\s*$", before, re.I):',
     '    if re.search(r"(?:customers?|loads?|users?|facilit\\w+|operations) (?:of )?(?:less|fewer|smaller) than\\s*$", before, re.I):'),
    # Idaho Power's "large load service requirements in excess of 20 MW" and "requirements to exceed 20 MW" (the 20 MW
    # rule for a special contract); PNM's "solar-PV renewable resources totaling 1,440 MW to serve retail customers and
    # a data center" and "from wind, solar-PV, and geothermal facilities aggregated to 658 MW"; CMS's "storage
    # deployment (IRP opportunity - 550 MW)"
    ('    if re.search(r"\\bacquisition of\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):  # session 26020 (eye6 K39)',
     '    if re.search(r"\\brequirements?\\s+(?:in excess of|to exceed)\\s*$", before, re.I):  # session 26021 (Part D, Idaho Power)\n'
     '        return False, "a threshold, not load"\n'
     '    tail8 = " ".join(re.findall(r"[A-Za-z&\'-]+", before)[-9:])\n'
     '    if re.search(r"\\b(?:totaling|totalling|aggregated to|aggregating)\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I) \\\n'
     '            and NOT_LOAD.search(tail8) and not re.search(r"\\bload|demand|data[- ]cent|customers?\\b", tail8, re.I):\n'
     '        return False, "not load: " + NOT_LOAD.search(tail8).group(0)  # session 26021 (Part D, PNM)\n'
     '    op = before.rfind("(")\n'
     '    if op >= 0 and ")" not in before[op:] and len(before) - op <= 40:\n'
     '        head = " ".join(re.findall(r"[A-Za-z&\'-]+", before[:op])[-5:])\n'
     '        if NOT_LOAD.search(head) and not re.search(r"\\bload|demand|data[- ]cent|customers?\\b", head, re.I):\n'
     '            return False, "not load: " + NOT_LOAD.search(head).group(0)  # session 26021 (Part D, CMS)\n'
     '    if re.search(r"\\bacquisition of\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):  # session 26020 (eye6 K39)'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 14: {len(EDITS)} edits")

# 14b (same session): PNM's "The first 50 MW of these facilities began commercial operations" (the "after" words
# end at "facilities", so the rule is on the words that follow)
s = open(P, encoding="utf-8").read()
old = '    if re.search(r"\\brequirements?\\s+(?:in excess of|to exceed)\\s*$", before, re.I):  # session 26021 (Part D, Idaho Power)\n'
new = ('    if re.match(r"[^.;]{0,40}?\\b(?:began|begin|begins|commenced|entered) commercial operations?\\b", after, re.I):\n'
       '        return False, "not load: a facility\'s commercial operation"  # session 26021 (Part D, PNM)\n' + old)
if s.count(old) != 1 or "a facility's commercial operation" in s:
    raise SystemExit("14b: no single match, or already applied")
open(P, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))
print("mend 14b: 1 edit")
