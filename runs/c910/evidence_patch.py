"""Chain 910: bring docs/accelerator/evidence_2026-12-14.md to the register as merged from origin/main 861a10f0f.

Each pair is (old text, new text); every old text must be in the file exactly the stated number of times, or nothing
is written. Run once:  .venv\\Scripts\\python.exe runs\\c910\\evidence_patch.py
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
P = os.path.join(ROOT, "docs", "accelerator", "evidence_2026-12-14.md")
with open(P, encoding="utf-8", newline="") as f:
    s = f.read()
nl = "\r\n" if "\r\n" in s else "\n"
s = s.replace("\r\n", "\n")

PAIRS = [
    ("from the repository at `origin/main` `1337b9875` (the commit of 14 December 2026, 05:56 UTC).",
     "from the branch `wip/c910-notes` with `origin/main` `861a10f0f` merged into it (the commit of 14 December 2026, 11:18 UTC: chain 900's mend of the daily run, after its replay of the data machine's records of 12 December, `c6e712047`).", 1),
    ("- **The register is three days old.** `warehouse/metadata/coverage.csv` was last written by the daily run of 11 December 2026 (commit `864637d5c`, 17:17 UTC). No daily run has committed since [R2]. Every table count, row count and newest day below is the register's as of that run.",
     "- **The register is not today's.** GitHub's daily run last committed `warehouse/metadata/coverage.csv` on 11 December 2026 (`864637d5c`, 17:17 UTC) and has not committed since [R2]. At 10:58 UTC today chain 900 replayed the data machine's records of 12 December onto main (`c6e712047`), which moved 55 of the register's lines; the newest run the register now holds is of 13 December, 02:51 UTC [C7]. Every table count, row count and newest day below is the register's as of that commit. The same counts on the register of 11 December are in this file's first commit (`88abd536d`).", 1),
    ("not of today's 176,574,211.", "not of today's 177,000,924.", 1),
    ("| Rows | 200,926,010: 176,574,211 public, 24,351,799 internal | `coverage.csv` [C12] |",
     "| Rows | 201,347,059: 177,000,924 public, 24,346,135 internal | `coverage.csv` [C12] |", 1),
    ("| Being current | of 159 public tables of daily or finer data, 44 have a newest observation within 7 days of today and 12 within 2 days | `coverage.csv` [C1] [C2] |",
     "| Being current | of 159 public tables of daily or finer data, 70 have a newest observation within 7 days of today and 30 within 2 days | `coverage.csv` [C1] [C2] |", 1),
    ("| Tests | 1,823 files with 13,245 test functions in `tests/`;", "| Tests | 1,825 files with 13,252 test functions in `tests/`;", 1),
    ("- The register lists 718 tables holding 200,926,010 rows [C0] [C12].", "- The register lists 718 tables holding 201,347,059 rows [C0] [C12].", 1),
    ("- 601 tables (83.7 percent) holding 176,574,211 rows (87.9 percent) are flagged public. 117 tables holding 24,351,799 rows are internal [T].",
     "- 601 tables (83.7 percent) holding 177,000,924 rows (87.9 percent) are flagged public. 117 tables holding 24,346,135 rows are internal [T].", 1),
    ("| Of the 159 public tables of daily or finer data [C1] | Counted to 14 December (today) [C2] | Counted to 11 December (the register's own day) [C3] |",
     "| Of the 159 public tables of daily or finer data [C1] | Counted to 14 December (today) [C2] | Counted to 13 December (the day of the register's newest run) [C3] |", 1),
    ("| Newest observation no older than 7 days | 44 | 68 |", "| Newest observation no older than 7 days | 70 | 75 |", 1),
    ("| Of those, no older than 2 days | 12 | 39 |", "| Of those, no older than 2 days | 30 | 48 |", 1),
    ("| 8 to 330 days old | 83 | 59 |", "| 8 to 330 days old | 57 | 52 |", 1),
    ("- The difference between the two columns is the three days without a committed run. The daily workflow's commits",
     "- On the register as it stood until 10:58 UTC today (GitHub's run of 11 December), the first column read 44, 12, 83 and 32: chain 900's replay of the data machine's run of 12 December brought 26 tables back within the week. The daily workflow's commits", 1),
    ("- 18 of the 159 end on 21 to 23 October 2026:", "- 17 of the 159 end on 21 to 23 October 2026:", 1),
    ("- 76 public tables were last run on 11 December 2026 and 82 on or after 7 December. The most common days of a table's last run are 23 October (137 tables), 24 October (123) and 11 December (82) [C6] [C8].",
     "- 129 public tables were last run on or after 7 December 2026. The most common days of a table's last run are 23 October (137 tables), 24 October (123) and 11 December (80) [C6] [C8].", 1),
    ("601 tables and 176.6 million rows are flagged public;", "601 tables and 177.0 million rows are flagged public;", 1),
    ("As of today 44 of the 159 public tables of daily or finer data are within a week, and the register has not been written since 11 December [C2] [R2].",
     "As of today 70 of the 159 public tables of daily or finer data are within a week and 30 within two days; GitHub's daily run has not committed since 11 December [C2] [R2].", 1),
    ("The ERW holds 718 tables and 200.9 million rows (section 1.1).", "The ERW holds 718 tables and 201.3 million rows (section 1.1).", 1),
    ("- Tests in `tests/`: 1,823 files with 13,245 test functions [T].", "- Tests in `tests/`: 1,825 files with 13,252 test functions [T].", 1),
]
bad = [(o[:60], s.count(o), n) for o, _, n in PAIRS if s.count(o) != n]
if bad:
    print("NOT WRITTEN; counts differ:", bad)
    sys.exit(1)
for o, new, _ in PAIRS:
    s = s.replace(o, new)
m = re.search(r"Of the ERW's 159 public tables of daily or finer data, 44 [^\n]*", s)
print("the line of section 1.3 that still says 44:", m.group(0)[:200] if m else "none")
with open(P, "w", encoding="utf-8", newline="") as f:
    f.write(s.replace("\n", nl))
print("written:", len(PAIRS), "replacements")
