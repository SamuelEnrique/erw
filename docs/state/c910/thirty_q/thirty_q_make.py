"""Chain 910 (session 23191): the seventeenth thirty's file from its checked draft, with its _about. Refuses if the file exists.

    <python> runs/c910/thirty_q_make.py <draft.json> <out.json> <HH:MM written>
"""
import json
import os
import sys

draft, out, hhmm = sys.argv[1:4]
if os.path.exists(out):
    sys.exit(f"{out} exists; not overwritten")
d = json.load(open(draft, encoding="utf-8"))
about = (
    f"Chain 910 (session 23191, written {hhmm} UTC 16 December 2026): a seventeenth thirty of decision questions for Research, in the words "
    "of the same six people who decide (the owner's word of 15 December): a battery operator with sites of about 10 MW in Texas (sa), a "
    "private credit lender (sb), a growth investor (sc), an early-stage venture investor (sd), a power trader at a bank (se) and a data "
    "center developer (sf), five each. Where a question asks dollars on a grid whose CO2 rate the warehouse holds, it asks the tons beside "
    "them (sb04, sf01); sf04 asks the CO2 rate itself. No person or firm is named. Nothing is built for it: no answer was written, mended or "
    "planned from these questions, and none will be before its first asking is read and scored. Written after the sixteenth thirty's mends "
    "(sessions 23175 to 23190). Checked against the 1,960 earlier questions of every stored set (warehouse/analysis/research/*.json and "
    "docs/state/c910/*.json on wip/c910-notes) by word overlap before it was committed (docs/state/c910/thirty_q/): sa03 (0.69), sb02 "
    "(0.67), sd01 (0.67), sd03 (0.69), se01 (0.62), se02 (0.67) and se03 (0.60) were replaced, and se05 (0.55, the same forward question "
    "as qe05 in other words); se02's replacement was the sixty's s10 in other words (0.50) and was replaced again. None is at 0.60 or "
    "more; seven are between 0.50 and 0.59, each on another hub, year, measure or period than its neighbour. expect: answer (a written "
    "answer should give the figure asked), refuse (no table held answers it, or it asks for a forecast, advice, a judgment, or a held "
    "publisher's rows), unsure (the writer did not know).")
d = {"_about": about, "questions": d["questions"]}
assert chr(0x2014) not in json.dumps(d, ensure_ascii=False)
assert len(d["questions"]) == 30 and len({q["id"] for q in d["questions"]}) == 30
with open(out, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("wrote", out, len(d["questions"]), "questions")
