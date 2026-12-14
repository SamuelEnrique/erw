"""Chain 910 (session 23016): a near neighbour of the thirty's b04: "in each of the last twelve months" was given the
twelve months' one mean. A question that asks for each month is refused by name (the months are in the card's chart and
CSV, but the card's figure is one for the period).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_retail_each_month.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research", "q_retail_power.py")
OLD = ('    if months_back(question) is not None and years:\n'
       '        raise NoData("the question names a span of months ending now and a year; this answer reads one period")\n')
NEW = (OLD
       + '    each = re.search(r" (?:each|every) (?:of the |one of the )?(?:last |past |previous )?(?:\\w+ )?months? | month by month | by month ", q)\n'
         '    if each:      # session 23016: "in each of the last twelve months" was given the twelve months\' one mean\n'
         '        raise NoData(f"the question asks for {each.group(0).strip()}; this answer gives one figure for its period (a month, a year, or the last "\n'
         '                     "months held together), not a figure for each month")\n')
s = open(P, encoding="utf-8", newline="").read().replace("\r\n", "\n")
if s.count(OLD) != 1:
    raise SystemExit(f"not written: the old text is there {s.count(OLD)} times")
open(P, "w", encoding="utf-8", newline="\n").write(s.replace(OLD, NEW))
print("written")
