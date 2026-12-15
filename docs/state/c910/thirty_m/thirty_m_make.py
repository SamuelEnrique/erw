"""Chain 910 (session 23119): the thirteenth thirty's file from its checked draft, with its _about. Refuses if the file exists.

    <python> runs/c910/thirty_m_make.py <draft.json> <out.json> <HH:MM written>
"""
import json
import os
import sys

draft, out, hhmm = sys.argv[1:4]
if os.path.exists(out):
    sys.exit(f"{out} exists; not overwritten")
d = json.load(open(draft, encoding="utf-8"))
d["_about"] = (
    f"Chain 910 (session 23119, written {hhmm} UTC 15 December 2026): a thirteenth thirty of decision questions for Research, in the words of "
    "the same six people who decide (the owner's word of 15 December): a battery operator with sites of about 10 MW in Texas (oa), a private "
    "credit lender (ob), a growth investor (oc), an early-stage venture investor (od), a power trader at a bank (oe) and a data center "
    "developer (of), five each. Where a question asks dollars on a grid whose CO2 rate the warehouse holds, it asks the tons beside them. No "
    "person or firm is named. Nothing is built for it: no answer was written, mended or planned from these questions, and none will be before "
    "its first asking is read and scored. Written after the twelfth thirty's mends (sessions 23103 to 23118). Checked against the 1,840 "
    "earlier questions of every stored set (warehouse/analysis/research/*.json and docs/state/c910/*.json on wip/c910-notes) by word overlap "
    "before it was committed (docs/state/c910/thirty_m/): od03 (0.82, the eleventh-thirty-era CO2 rate against a year) and oc01 (0.64) were "
    "replaced, and of03, of04 and of05 because each asked an earlier question in other words; two of the replacements did the same and were "
    "replaced again (oc01, of03). None is at 0.60 or more; seven are between 0.50 and 0.58, each on another grid, period or measure than its "
    "neighbour. of02 asks a data center of N MW with no word for its draw (the owner's ruling (2) of 15 December: answered as flat, saying so). "
    "expect: answer (a written answer should give the figure asked), refuse (no table held answers it, or it asks for a forecast, advice, or "
    "a held publisher's rows), unsure (the writer did not know).")
d = {"_about": d["_about"], "questions": d["questions"]}
assert chr(0x2014) not in json.dumps(d, ensure_ascii=False)
assert len(d["questions"]) == 30 and len({q["id"] for q in d["questions"]}) == 30
with open(out, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("wrote", out, len(d["questions"]), "questions")
