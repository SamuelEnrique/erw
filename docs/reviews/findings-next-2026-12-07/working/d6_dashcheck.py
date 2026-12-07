"""D6: counts em and en dashes in every d6_* file of runs/c805/partd (the rule: none), and words in the report."""
import glob
import os

D = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd"
EM, EN = chr(0x2014), chr(0x2013)
bad = 0
for f in sorted(glob.glob(D + "/d6_*")):
    s = open(f, encoding="utf-8").read()
    n = s.count(EM) + s.count(EN)
    bad += n
    print(f"{os.path.basename(f)}: em {s.count(EM)}, en {s.count(EN)}, bytes {len(s.encode('utf-8'))}")
print("total dashes:", bad)
rep = open(D + "/d6_report.md", encoding="utf-8").read()
print("report words:", len(rep.split()), "| lines:", rep.count("\n"))
