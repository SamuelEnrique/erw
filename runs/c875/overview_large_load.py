"""Chain 875: the passages of ERCOT's Monthly Operational Overviews (the saved bytes under runs/c875/raw_ercot/) that
speak of large loads, to see whether one states a queue total or a time in words. No request: the saved files only.
Usage: overview_large_load.py RAW_DIR"""
import glob
import io
import os
import re
import sys

import pdfplumber

for f in sorted(glob.glob(os.path.join(sys.argv[1], "*.pdf"))):
    with pdfplumber.open(f) as pdf:
        for i, p in enumerate(pdf.pages):
            t = " ".join((p.extract_text() or "").split())
            for m in re.finditer(r"(?i)large load|interconnection request|data cent", t):
                print(os.path.basename(f)[:8], i, "|", t[max(0, m.start() - 160):m.end() + 260])
