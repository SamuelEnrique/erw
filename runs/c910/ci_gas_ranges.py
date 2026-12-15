"""Chain 910 (find C910-F9): the lowest and highest of the ratios printed by ci_gas_ratio.py (by month) and ci_gas_ratio_days.py (by day).

    <python> runs\\c910\\ci_gas_ranges.py <monthly output> <daily output>

Three spans: before 12 December 2023, from that day to 15 December 2025, and from 17 December 2025 (16 December holds both sides).
By month only whole months of a span are counted (December 2023 and December 2025 are left out and printed apart).
By day: the days of each span, the lowest and highest day, and how many days lie at or below 0.43 and above it.
"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
monthly, daily = sys.argv[1], sys.argv[2]
A, B = "2023-12-12", "2025-12-16"
spans = {"before": [], "between": [], "after": []}
apart = []
for line in open(monthly, encoding="utf-8"):
    m = re.match(r"(\d{4}-\d\d)\s+\|\s*(\d+) \|.*\| ([\d.]+)\s*$", line)
    if not m:
        continue
    month, hours, ratio = m.group(1), int(m.group(2)), float(m.group(3))
    if month in ("2023-12", "2025-12"):
        apart.append((month, hours, ratio))
    else:
        spans["before" if month < "2023-12" else "between" if month < "2025-12" else "after"].append((ratio, month, hours))
for k, v in spans.items():
    print(f"by month, {k}: months {len(v)} | {min(v)[1]} to {max(v, key=lambda z: z[1])[1]} | lowest {min(v)[0]:.4f} ({min(v)[1]}) | highest {max(v)[0]:.4f} ({max(v)[1]})"
          f" | fewest hours in a month {min(z[2] for z in v)}")
print("left out of the months:", apart)
spans = {"before": [], "between": [], "after": []}
for line in open(daily, encoding="utf-8"):
    m = re.match(r"(\d{4}-\d\d-\d\d): hours\s+(\d+) \| tCO2 per MWh ([\d.]+)", line)
    if not m:
        continue
    day, hours, ratio = m.group(1), int(m.group(2)), float(m.group(3))
    if day == B:
        print("the day of the change:", line.strip())
        continue
    spans["before" if day < A else "between" if day < B else "after"].append((ratio, day, hours))
for k, v in spans.items():
    low = [z for z in v if z[0] <= 0.43]
    print(f"by day, {k}: days {len(v)} | {min(z[1] for z in v)} to {max(z[1] for z in v)} | lowest {min(v)[0]:.4f} ({min(v)[1]}) | highest {max(v)[0]:.4f} ({max(v)[1]})"
          f" | at or below 0.43: {len(low)} | above 0.43: {len(v) - len(low)}")
    odd = sorted(z[1] for z in (low if k == "between" else [z for z in v if z[0] > 0.43]))
    print(f"   the days on the other side of 0.43 ({len(odd)}): {', '.join(odd[:40])}{' ...' if len(odd) > 40 else ''}")
