#!/usr/bin/env python3
"""Part D, item D2: count em and en dashes in every d2 file of this folder that is text (scripts, outputs, the result
file, the report; not the large extracts). Read only; prints."""
import glob
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EM, EN = chr(0x2014), chr(0x2013)
total = 0
for path in sorted(glob.glob(os.path.join(HERE, "d2_*"))):
    name = os.path.basename(path)
    if name.startswith(("d2_x_", "d2_wb_")):
        continue
    text = open(path, encoding="utf-8").read()
    n = text.count(EM) + text.count(EN)
    total += n
    print(f"{name}: {n}")
print("total", total)
sys.exit(1 if total else 0)
