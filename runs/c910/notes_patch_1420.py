"""Chain 910, 14:20 UTC: the thirty's review, its count table and closing lines brought to 24 of 24; two rows of its
side-by-side table marked as answered later; the counts file's two headers put back; one bullet of the review page tidied.

    .venv\\Scripts\\python.exe runs\\c910\\notes_patch_1420.py

Each old text must be there exactly once; nothing is written otherwise.
"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
THIRTY = "docs/reviews/research-thirty-2026-12-14.md"
PAGE = "docs/reviews/review-2026-12-14-oldlaptop.md"
COUNTS = "docs/accelerator/evidence_2026-12-14_counts.txt"
EDITS = {
    THIRTY: [
        ("| The same 24 after \"side by side\" (13:00 UTC, below) | 22 answered (17 by an answer alone, 5 side by side); 2 refused (b04, i03) |\n",
         "| The same 24 after \"side by side\" (13:00 UTC, below) | 22 answered (17 by an answer alone, 5 side by side); 2 refused (b04, i03) |\n"
         "| The same 24 after the last two (14:05 UTC, below) | 24 answered (18 by an answer alone, 6 side by side); none refused |\n"),
        ("| b04 | Refused, by name | \"over the last twelve months\": the retail power answer reads a year or a month. Asked \"in 2025\" the three states are "
         "answered: Texas 6.35, Arizona 8.05, Ohio 8.39 cents per kWh | |",
         "| b04 | Refused, by name | \"over the last twelve months\": the retail power answer reads a year or a month. Asked \"in 2025\" the three states are "
         "answered: Texas 6.35, Arizona 8.05, Ohio 8.39 cents per kWh | Answered at 14:05 UTC: \"The last two\", below |"),
        ("| i03 | Refused | Two grids, three fuels and a share: not a pattern the mend reads | |",
         "| i03 | Refused | Two grids, three fuels and a share: not a pattern the mend reads | Answered at 13:50 UTC by a new answer: \"The last two\", below |"),
        ("With today's answers it answers 22 of the 24 with no model (17 by an answer alone, 5 side by side), each reproduced by its own Python file and "
         "checked by hand.\n- What it refused of the 24 was comparison, a fault of form that one mend reached for five of seven.",
         "With today's answers it answers 24 of the 24 with no model (18 by an answer alone, 6 side by side), each reproduced by its own Python file and "
         "checked by hand. The answers were written and mended for these thirty; asked twenty near neighbours, twice, the same answers gave four of "
         "twenty an answer to a question that was not asked, before their mends.\n- What it refused of the 24 at first was comparison, a fault of form "
         "that one mend reached for five of seven; the other two each took an answer of its own (a share of a queue by fuel; a span of months)."),
    ],
    PAGE: [
        ("- **Eleven new written answers on `wip/c910-research`** (ten, then `queue_fuel_shares`)**,**",
         "- **Eleven new written answers on `wip/c910-research`** (ten, then `queue_fuel_shares`),"),
    ],
}
out = {}
for rel, pairs in EDITS.items():
    p = os.path.join(ROOT, rel)
    raw = open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    for old, new in pairs:
        if s.count(old) != 1 or chr(0x2014) in new:
            raise SystemExit(f"{rel}: old text is there {s.count(old)} times: nothing written: {old[:90]}")
        s = s.replace(old, new)
    out[p] = s.replace("\n", nl)
# the counts file: the two scripts' outputs, each under the header the file had
p = os.path.join(ROOT, COUNTS)
raw = open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
H1 = "== docs/architecture/three_phases_count.py, run 14 December 2026\n"
H2 = "== docs/accelerator/evidence_2026-12-14_counts.py, run 14 December 2026\n"
mark = "counted on 2026-12-14 | HEAD "
if H1 in s or H2 in s or s.count(mark) != 1:
    raise SystemExit("the counts file is not the plain output of the two scripts: nothing written")
a, b = s.split(mark)
out[p] = (H1 + a.rstrip("\n") + "\n\n" + H2 + mark + b).replace("\n", nl)
for p, s in out.items():
    open(p, "w", encoding="utf-8", newline="").write(s)
    print("written:", os.path.relpath(p, ROOT))
