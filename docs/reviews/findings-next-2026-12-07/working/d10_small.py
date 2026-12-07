"""d10 (cold reader): small divisions and counts quoted in d10_report.md, each from figures printed in the working papers."""
import csv
import datetime
import io

W = "C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07/"

# 1. d2_report.md table (lines 40 and 46, column 'By demand') over d2_checks.out line 49 ('highest' of the year)
for year, demand, top in ((2019, 68.884, 87.4), (2025, 85.446, 112.6)):
    print(f"ERCOT solar {year}: demand-hours share {demand} over the year's highest hour {top} = {demand / top:.3f}")
# 2. d1_report.md totals table (lines 56 and 59)
print("five tests, all 23 folders: 2140 / 292 =", round(2140 / 292, 2), "| not a dry run: 2122 / 284 =", round(2122 / 284, 2), "| per draft loaded, 23 folders: 2140 / 284 =", round(2140 / 284, 2))
# 3. the weekly hunt's run days (d1_report.md lines 110 to 120)
for d in ("2026-10-13", "2026-10-14", "2026-10-17", "2026-10-19", "2026-10-24", "2026-10-31", "2026-11-07", "2026-11-14", "2026-11-21", "2026-11-28", "2026-12-05"):
    print(d, datetime.date.fromisoformat(d).strftime("%A"))
# 4. daily tables: the audit's shares on 6,332 series (d3_report.md line 148) against 3 raised
print("daily tables: 3 raised against 4.2, 27.5, 33.8 by the audit's shares; 0.0007 * 6332 =", round(0.0007 * 6332, 1))
# 5. the regenerated reading list: notes
lines = io.open(W + "reading_list.csv", encoding="utf-8", newline="").read().splitlines()
k = 0
while lines[k].startswith("#"):
    k += 1
rows = list(csv.DictReader(lines[k:]))
print("listed", len(rows), "| note short:", sum(1 for r in rows if "short" in r.get("notes", "").split(";")), "| note one_a_year:", sum(1 for r in rows if "one_a_year" in r.get("notes", "").split(";")),
      "| family events:", [r["order"] for r in rows if r["family"] == "events"], "| EIA region keys with midw or cent:", [(r["order"], r["region"]) for r in rows if "midw" in r["region"] or "cent" in r["region"]])
# 6. Florida's gas heat rate (the draft's csv values, printed by d10_nine.out)
print("Florida: 2001 to 2005", round(7.981012 - 9.387254, 3), "; 2005 to 2024", round(7.479120 - 7.981012, 3), "; share of the change after 2005:", round((7.479120 - 7.981012) / (7.479120 - 9.387254), 3))
# 7. MidAmerican 2024 to 2025 (d10_nine.out): industrial and total
print("MidAmerican 2025 less 2024: industrial", round(19.377 - 16.993, 3), "total", round(30.811 - 27.917, 3))
# 8. hosting jobs 2022 to 2023: California (d10_nine.out) and the United States (the draft's csv)
print("hosting jobs 2023 over 2022: California", round(123859 / 104709 - 1, 4), "United States", round(629527 / 570188 - 1, 4))
