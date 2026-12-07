"""D7: count em dashes and en dashes in every d7_* file of this folder, and each file's size. Reads only."""
import glob
import os

HERE = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd/"
EM, EN = chr(0x2014), chr(0x2013)
total = 0
for p in sorted(glob.glob(HERE + "d7_*")):
    if os.path.isdir(p):
        continue
    t = open(p, encoding="utf-8", errors="replace").read()
    a, b = t.count(EM), t.count(EN)
    total += a + b
    print(f"{os.path.basename(p)} | {os.path.getsize(p):,} bytes | em {a} | en {b}")
    if a + b:
        for i, ln in enumerate(t.split("\n"), 1):
            if EM in ln or EN in ln:
                print("    line", i, ":", ln[:160])
print("dashes in all:", total)
