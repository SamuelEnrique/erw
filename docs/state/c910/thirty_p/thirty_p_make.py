"""Chain 910 (session 23174): the sixteenth thirty's file from its checked draft, with its _about. Refuses if the file exists.

    <python> runs/c910/thirty_p_make.py <draft.json> <out.json> <HH:MM written>
"""
import json
import os
import sys

draft, out, hhmm = sys.argv[1:4]
if os.path.exists(out):
    sys.exit(f"{out} exists; not overwritten")
d = json.load(open(draft, encoding="utf-8"))
about = (
    f"Chain 910 (session 23174, written {hhmm} UTC 15 December 2026): a sixteenth thirty of decision questions for Research, in the words "
    "of the same six people who decide (the owner's word of 15 December): a battery operator with sites of about 10 MW in Texas (ra), a "
    "private credit lender (rb), a growth investor (rc), an early-stage venture investor (rd), a power trader at a bank (re) and a data "
    "center developer (rf), five each. Where a question asks dollars on a grid whose CO2 rate the warehouse holds, it asks the tons beside "
    "them (rb04); ra04 and rf04 ask the CO2 rate itself, and rf01 asks dollars alone on SPP. No person or firm is named. Nothing is built "
    "for it: no answer was written, mended or planned from these questions, and none will be before its first asking is read and scored. "
    "Written after the fifteenth thirty's mends (sessions 23159 to 23173). Checked against the 1,930 earlier questions of every stored set "
    "(warehouse/analysis/research/*.json and docs/state/c910/*.json on wip/c910-notes) by word overlap before it was committed "
    "(docs/state/c910/thirty_p/): rb03 (0.67), rb04 (0.67), rc03 (0.62), rd01 (0.73), rd03 (0.83), rd04 (0.77), re01 (0.69), re03 (0.72), "
    "re04 (0.86) and rf01 (0.62) were replaced; re04's replacement was at 0.67 (an earlier question with other words) and was replaced "
    "again. None is at 0.60 or more; eleven are between 0.50 and 0.59, each on another hub, period or measure than its neighbour. rf01 "
    "names its load's hours and rb04 says around the clock. expect: answer (a written answer should give the figure asked), refuse (no "
    "table held answers it, or it asks for a forecast, advice, or a held publisher's rows), unsure (the writer did not know).")
d = {"_about": about, "questions": d["questions"]}
assert chr(0x2014) not in json.dumps(d, ensure_ascii=False)
assert len(d["questions"]) == 30 and len({q["id"] for q in d["questions"]}) == 30
with open(out, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("wrote", out, len(d["questions"]), "questions")
