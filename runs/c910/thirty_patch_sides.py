"""Chain 910: the thirty's review after the side-by-side build (each old text must be in the file exactly once).

    .venv\\Scripts\\python.exe runs\\c910\\thirty_patch_sides.py
"""
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
P = os.path.join(ROOT, "docs", "reviews", "research-thirty-2026-12-14.md")
with open(P, encoding="utf-8", newline="") as f:
    s = f.read()
nl = "\r\n" if "\r\n" in s else "\n"
s = s.replace("\r\n", "\n")
PAIRS = [
    ("- **The seven refused are one fault, not seven.** A decision question is usually a comparison: this hub against that one, Texas against California, batteries against solar. Six existing answers read one side at a time and refuse a second. A general mend, the same answer asked once a side and the sides set in one card, is being built on the branch (`docs/state/progress_c910.md`); the developer's low count is that fault.",
     "- **The seven refused were one fault, not seven.** A decision question is usually a comparison: this hub against that one, Texas against California, batteries against solar. Six existing answers read one side at a time and refused a second; the developer's low count is that fault. It was then mended in general (\"Side by side\", below): with it, 22 of the 24 are answered."),
    ("## The new cards, read by the editor's standard",
     "## Side by side: the seven comparison questions (session 23014, 13:00 UTC)\n\n"
     "The mend is in the engine, not in each answer: a question that sets one hub, grid, state or fuel against another (\"against\", \"versus\", \"vs\", \"compared with\", \"compared to\"; two or three sides, exactly one of them before the comparison word) is asked once a side of the same written answer and given one card, with one CSV, one Python file that reprints every side's numbers, and one do-file. A side that is refused refuses the whole, by name; no card is shown with a side missing. Six answers that existed declare their sides (`docs/state/c910/modules/sides.md` on the research branch).\n\n"
     "| # | Now | The sides, on the one number compared | Apart |\n|---|---|---|---|\n"
     "| v02 | Answered (`queue_mw`) | MW active in ERCOT's queue, in its report read 7 December 2026: battery storage 152,389; solar 140,923; gas 88,178 | 64,211 MW |\n"
     "| v04 | Answered (`ercot_hub_price`) | Clock hours of 2025 whose mean real-time price was below zero: West 638; North 224 (hours with any 15-minute interval below zero: 782 and 296, in each side's paragraph) | 414 hours |\n"
     "| v05 | Answered (`curtailment_year`) | Wind and solar curtailed in 2025: SPP 13,497,280 MWh; CAISO 3,765,628 MWh. The two operators do not count curtailment the same way (`docs/methods/curtailment.md`) | 9,731,652 MWh |\n"
     "| v06 | Answered (`battery_capacity`) | Battery MW that began operating in 2025 and were still operating in October 2026: Texas 5,815.5; California 3,406.5 | 2,409.0 MW |\n"
     "| v07 | Answered (`spp_hub_year`) | Mean day-ahead price over 2025: South hub USD 29.34 per MWh; North hub USD 28.09 | USD 1.25 |\n"
     "| b04 | Refused, by name | \"over the last twelve months\": the retail power answer reads a year or a month. Asked \"in 2025\" the three states are answered: Texas 6.35, Arizona 8.05, Ohio 8.39 cents per kWh | |\n"
     "| i03 | Refused | Two grids, three fuels and a share: not a pattern the mend reads | |\n\n"
     "- Each answered card's Python file reprinted every number; each side's figures and the difference were recomputed by hand with the `csv` module (`runs/c910/handcheck_sides_*.py`, five scripts, all match).\n"
     "- The thirty, asked again: 22 answered, 8 refused (`docs/state/c910/thirty_after_sides.json` on the research branch). The 17 answered before keep the same answer and the same numbers.\n"
     "- **Found on the way and mended:** \"over the last twelve months\" had been answered by the retail power answer with the latest month alone (September 2026). It now refuses a span of months ending now.\n"
     "- **Found on the way and not mended** (answers that existed before today): `queue_mw` answers a question that asks for a share with projects and MW; `retail_power` gives the latest month to \"last year\"; it reads \"West Texas\" as Texas.\n"
     "- **For your read, a choice the builder made:** hours below zero at a hub are differenced on the hour's mean (638 and 224), not on hours with any interval below zero (782 and 296). Both counts are on the card.\n"
     "- **Ten near neighbours, written before the build's result was seen** (`docs/state/c910/ten_sides_c910.json`; outcomes in `ten_sides_results.txt`): 4 answered, each the question asked (three hubs side by side; two states; two grids; and solar against wind inside one CAISO card); 6 refused (two years of one hub; four states; four fuels; a comparison with no comparison word; PJM by name; two operators' queues). None was given a neighbouring answer.\n"
     "- **Limits the builder states:** a card is as slow and as large as its sides together (two ERCOT hubs over a year: 27 seconds, an 8.9 MB CSV); one number is differenced; the sides are not cut to the same hours; the do-file's export and import round trip has never been run.\n\n"
     "## The new cards, read by the editor's standard"),
    ("- The warehouse could answer 24 of these 30 and had to refuse 6. With today's answers it answers 17 of the 24 with no model, each reproduced by its own Python file and checked by hand.\n- What it refuses of the 24 is comparison, a fault of form that one mend reaches.",
     "- The warehouse could answer 24 of these 30 and had to refuse 6. With today's answers it answers 22 of the 24 with no model (17 by an answer alone, 5 side by side), each reproduced by its own Python file and checked by hand.\n- What it refused of the 24 was comparison, a fault of form that one mend reached for five of seven."),
]
bad = [(o[:60], s.count(o)) for o, _ in PAIRS if s.count(o) != 1]
if bad:
    print("NOT WRITTEN:", bad)
    sys.exit(1)
for o, n in PAIRS:
    s = s.replace(o, n)
with open(P, "w", encoding="utf-8", newline="") as f:
    f.write(s.replace("\n", nl))
print("written", len(PAIRS), "| em dashes:", s.count(chr(0x2014)))
