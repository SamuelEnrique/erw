"""Chain 900, part A, section 2: California's data-center capacity requests as the California Energy Commission's
decks print them, read from the copies saved in runs/c900/raw_cec/ (fetched 14 December 2026 after robots; addresses and
sha256 in runs/c900/raw_cec/manifest.csv). No request. Prints each figure with the deck's own words around it.
    python runs/c900/cec_read.py
"""
import os
import re

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw_cec")


def text(name):
    return open(os.path.join(HERE, name), encoding="utf-8", errors="replace").read()


def mw(s):
    return int(s.replace(",", ""))


a = text("Data_Center_Data_Collection_and_Forecasting_ada.txt")  # 2026-08 deck
tot = re.search(r"Capacity \(MW\)\s+[\d,]+\s+([\d,]+)\s+([\d,]+) MW", a)
print("CEC, Data Center Data Collection and Forecasting (August 2026), slide 'California Data Center Landscape':")
print("  ", re.search(r"In December 2025, utilities\s+.*", a).group(0)[:60].strip(), "... operating in CAISO reported:")
t, inq = mw(tot.group(1)), mw(tot.group(2))
nums = [mw(x) for x in re.findall(r"([\d,]+) MW", a[tot.start(): tot.start() + 900])]
print(f"   total {t:,} MW; the chart's labels, in order: {', '.join(f'{n:,}' for n in nums)}")
labels = re.findall(r"(Inquiries|Active Applications|Signed Agreements)\s*$", a[tot.start(): tot.start() + 1400], re.M)
print(f"   labels below them: {labels}")
inq, app, sig = nums[0], nums[1], nums[2]
print(f"   inquiries {inq:,} + active applications {app:,} + signed agreements {sig:,} = {inq + app + sig:,} MW (the deck prints {t:,})")
for m in re.finditer(r"(Signed agreements|Active applications|Inquiries): ([\d.]+) GW", a):
    print(f"   the text: {m.group(1)}: {m.group(2)} GW")
b = text("2025_IEPR_Preliminary_Data_Center_Forecast_ada.txt")  # 2025-11 deck
print("CEC, 2025 IEPR Preliminary Data Center Forecast (November 2025), 'PG&E and SCE Capacity Requests: 2024 and 2025'"
      " ('December 2024 compared to summer 2025 data'; 'Does not include inquiries'):")
for m in re.finditer(r"(PG&E|SCE) (2024|2025): ([\d,]+) MW", b):
    print(f"   {m.group(1)} {m.group(2)}: {mw(m.group(3)):,} MW")
