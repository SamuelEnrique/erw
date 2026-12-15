"""Chain 875: the sentences of ERCOT's TAC decks of July to November 2026 (saved zips, no request) that name energized
or approved large load, a peak, or a queue total, with the deck and its page."""
import importlib.util
import os
import re
import sys
import zipfile

RAW = sys.argv[1]
spec = importlib.util.spec_from_file_location("lls", os.path.join("warehouse", "connectors", "ercot_large_load_status.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
RX = re.compile(r"[^.\n]{0,160}(?:energiz|simultaneous|peak consumption|Approval to Energize|GW|MW)[^.\n]{0,160}", re.I)

for f in sorted(os.listdir(RAW)):
    if not f.lower().endswith(".zip") or not m.ZIP.search(f):
        continue
    z = zipfile.ZipFile(os.path.join(RAW, f))
    for inner in z.namelist():
        if not re.search(r"(?:July|Jul|Aug|Sep|Oct|Nov|0[7-9]2026|1[01]2026|2026(?:0[7-9]|1[01]))", inner) or "2025" in inner:
            continue
        pages = m.pages_of(inner, z.read(inner))
        print(f"== {inner}")
        for n, p in enumerate(pages, 1):
            for x in RX.finditer(p):
                s = " ".join(x.group(0).split())
                if re.search(r"\d", s):
                    print(f"   p{n}: {s[:300]}")
