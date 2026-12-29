#!/usr/bin/env python3
"""The held-out set's counts, for the Ask page (chain 1010, AIE-15).

Energy Research Warehouse (ERW). On 14 November 2026 (session 6192, chain 283) the site's own Ask loop was asked a set
written after its fixes and never asked before (questions_heldout.yaml, 35 questions, keys committed before the first
asking). The owner's API key reached its usage limit during the run: 25 were asked, one of them ended in the API's
error with no answer, and 10 were never asked. The grades are in eval_s6192_site_heldout_grades.json, graded with no
model on the committed keys.

This script counts that file and writes site/data/ask_heldout.json, which the Ask page prints its sentence from, so
the page's numbers are counted from the run and not typed. No model, no network, no table read, no data lock (the
file it writes is outside warehouse/output).

    python warehouse/chat/eval/heldout_summary.py            # write site/data/ask_heldout.json
    python warehouse/chat/eval/heldout_summary.py --check    # exit 1 if the file does not match the grades
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
GRADES = "warehouse/chat/eval/eval_s6192_site_heldout_grades.json"
RUN = "warehouse/chat/eval/eval_s6192_site_heldout_run.json"
SET = "warehouse/chat/eval/questions_heldout.yaml"
OUT = os.path.join(ROOT, "site", "data", "ask_heldout.json")


def _questions(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        q = json.load(f)["questions"]
    return list(q.values()) if isinstance(q, dict) else q


def summary():
    grades, run = _questions(GRADES), _questions(RUN)
    with open(os.path.join(ROOT, SET), encoding="utf-8") as f:
        in_set = sum(1 for line in f if line.startswith("- id:"))
    answered = [g for g in grades if g["status"] != "error"]
    days = sorted({r["asked_at_utc"][:10] for r in run})
    if len(days) != 1:
        raise SystemExit(f"the run was asked on {len(days)} days, not one: {days}")
    return {
        "_about": "Chain 1010 (AIE-15): counts of the held-out set asked through the site's Ask loop, written by "
                  "warehouse/chat/eval/heldout_summary.py from the grades file. Not typed.",
        "day": days[0],
        "in_set": in_set,
        "asked": len(grades),
        "answered": len(answered),
        "right": sum(1 for g in answered if g["ok"]),
        "wrong": sum(1 for g in answered if not g["ok"]),
        "no_answer": len(grades) - len(answered),
        "not_asked": in_set - len(grades),
        "source": [GRADES, RUN, SET],
    }


def text():
    return json.dumps(summary(), indent=1, ensure_ascii=False) + "\n"


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if "--check" in argv:
        try:
            with open(OUT, encoding="utf-8") as f:
                same = f.read() == text()
        except OSError:
            same = False
        print("site/data/ask_heldout.json " + ("matches the grades" if same else "does not match the grades"))
        return 0 if same else 1
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text())
    print("wrote site/data/ask_heldout.json:", {k: v for k, v in summary().items() if k not in ("_about", "source")})
    return 0


if __name__ == "__main__":
    sys.exit(main())
