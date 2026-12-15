"""Chain 910 (session 23158): the fifteenth thirty's file from its checked draft, with its _about. Refuses if the file exists.

    <python> runs/c910/thirty_o_make.py <draft.json> <out.json> <HH:MM written>
"""
import json
import os
import sys

draft, out, hhmm = sys.argv[1:4]
if os.path.exists(out):
    sys.exit(f"{out} exists; not overwritten")
d = json.load(open(draft, encoding="utf-8"))
about = (
    f"Chain 910 (session 23158, written {hhmm} UTC 15 December 2026): a fifteenth thirty of decision questions for Research, in the words "
    "of the same six people who decide (the owner's word of 15 December): a battery operator with sites of about 10 MW in Texas (qa), a "
    "private credit lender (qb), a growth investor (qc), an early-stage venture investor (qd), a power trader at a bank (qe) and a data "
    "center developer (qf), five each. Where a question asks dollars on a grid whose CO2 rate the warehouse holds, it asks the tons beside "
    "them (qb04, qf01); qa04 and qf03 ask the CO2 rate itself. No person or firm is named. Nothing is built for it: no answer was written, "
    "mended or planned from these questions, and none will be before its first asking is read and scored. Written after the fourteenth "
    "thirty's mends (sessions 23140 to 23157). Checked against the 1,900 earlier questions of every stored set "
    "(warehouse/analysis/research/*.json and docs/state/c910/*.json on wip/c910-notes) by word overlap before it was committed "
    "(docs/state/c910/thirty_o/): qa01 (0.67), qb05 (0.64), qd01 (0.60), qd02 (0.86), qe01 (0.62), qf01 (0.67) and qf02 (0.90) were replaced, "
    "and qb03 and qc01 because each asked an earlier question with a year added; qd02's replacement was at 0.67 and was replaced again. None "
    "is at 0.60 or more; thirteen are between 0.50 and 0.57, each on another grid, period or measure than its neighbour. qf01 names its "
    "load's hours and qb04 says flat. expect: answer (a written answer should give the figure asked), refuse (no table held answers it, or it "
    "asks for a forecast, advice, or a held publisher's rows), unsure (the writer did not know).")
d = {"_about": about, "questions": d["questions"]}
assert chr(0x2014) not in json.dumps(d, ensure_ascii=False)
assert len(d["questions"]) == 30 and len({q["id"] for q in d["questions"]}) == 30
with open(out, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("wrote", out, len(d["questions"]), "questions")
