"""Chain 805 (s14505, part D): a second search of the working folder's d13_, d16_ and d18_ files: any line holding a
long form (a value with three or more decimals) of a yearly figure of the five held-area drafts, whether or not the
line names the draft; and the short forms on a line within three lines after one that names the draft."""
import io
import os
import re
import sys

D ="C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07/working/"
R = "C:/Users/Shared/Documents/erw-w2d/"
NL = chr(10)
HELD = {"pair-side-gap-rg-midw-se": "trade", "pair-flow-rp-can-midw": "trade", "max-temp-wt-midw": "weather",
        "ba-co2-intensity-ba-isne": "authorities", "ba-co2-intensity-ba-miso": "authorities"}
long_forms, short_forms = set(), {}
for s, fam in HELD.items():
    short_forms[s] = set()
    for row in io.open(R + f"docs/findings/{fam}/{s}.csv", encoding="utf-8").read().splitlines():
        if row.startswith("#"):
            continue
        for cell in row.split(","):
            if re.fullmatch(r"-?\d+\.\d+", cell):
                whole, dec = cell.split(".")
                if len(dec) >= 3:
                    long_forms.add(whole + "." + dec[:3])
                if len(whole.lstrip("-")) >= 2:
                    short_forms[s].add(f"{float(cell):.1f}")
                    short_forms[s].add(f"{float(cell):,.0f}")
                    short_forms[s].add(f"{float(cell):.0f}")
print("long forms:", len(long_forms), "short forms:", sum(len(v) for v in short_forms.values()))
bad = 0
for name in sorted(os.listdir(D)):
    if not name.startswith(tuple(sys.argv[1:]) or ("d13_", "d16_", "d18_")):
        continue
    lines = io.open(D + name, encoding="utf-8", errors="replace").read().split(NL)
    hit_long = [i + 1 for i, x in enumerate(lines) if any(re.search(r"(?<![\d.])" + re.escape(f), x) for f in long_forms)]
    hit_short = []
    for i, x in enumerate(lines):
        for s in HELD:
            if s in x:
                for j in range(i, min(len(lines), i + 4)):
                    if any(re.search(r"(?<![\d.,])" + re.escape(f) + r"(?![\d.])", lines[j]) for f in short_forms[s]):
                        hit_short.append(j + 1)
    if hit_long or hit_short:
        bad += 1
        print(" ", name, "long", hit_long[:6], "short", sorted(set(hit_short))[:10])
print("files with a hit:", bad)
