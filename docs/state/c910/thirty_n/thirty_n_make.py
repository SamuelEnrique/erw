"""Chain 910 (session 23139): the fourteenth thirty's file from its checked draft, with its _about. Refuses if the file exists.

    <python> runs/c910/thirty_n_make.py <draft.json> <out.json> <HH:MM written>
"""
import json
import os
import sys

draft, out, hhmm = sys.argv[1:4]
if os.path.exists(out):
    sys.exit(f"{out} exists; not overwritten")
d = json.load(open(draft, encoding="utf-8"))
about = (
    f"Chain 910 (session 23139, written {hhmm} UTC 15 December 2026): a fourteenth thirty of decision questions for Research, in the words "
    "of the same six people who decide (the owner's word of 15 December): a battery operator with sites of about 10 MW in Texas (pa), a "
    "private credit lender (pb), a growth investor (pc), an early-stage venture investor (pd), a power trader at a bank (pe) and a data "
    "center developer (pf), five each. Where a question asks dollars on a grid whose CO2 rate the warehouse holds, it asks the tons beside "
    "them (pa03, pb04, pf01, pf03). No person or firm is named. Nothing is built for it: no answer was written, mended or planned from these "
    "questions, and none will be before its first asking is read and scored. Written after the thirteenth thirty's mends (sessions 23120 to "
    "23138). Checked against the 1,870 earlier questions of every stored set (warehouse/analysis/research/*.json and docs/state/c910/*.json "
    "on wip/c910-notes) by word overlap before it was committed (docs/state/c910/thirty_n/): pa02 (0.75), pa04 (0.80), pb03 (0.69), pf02 "
    "(0.67), pf04 (0.62) and pd01 (0.60) were replaced, and pd04 because it asked the twelfth thirty's data center spending question for "
    "another year; pd01's replacement did the same (0.78) and was replaced again. None is at 0.60 or more; seven are between 0.50 and 0.59, "
    "each on another grid, period or measure than its neighbour. pf01 names its load's hours and pf03 says flat; pa04 asks a size. expect: "
    "answer (a written answer should give the figure asked), refuse (no table held answers it, or it asks for a forecast, advice, or a held "
    "publisher's rows), unsure (the writer did not know).")
d = {"_about": about, "questions": d["questions"]}
assert chr(0x2014) not in json.dumps(d, ensure_ascii=False)
assert len(d["questions"]) == 30 and len({q["id"] for q in d["questions"]}) == 30
with open(out, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("wrote", out, len(d["questions"]), "questions")
