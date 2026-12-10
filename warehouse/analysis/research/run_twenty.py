"""Chain 840 (part D2): the twenty more test questions (oil and power, the sixty's two weakest subjects) asked through
Research with no model call.

Energy Research Warehouse (ERW).

    python warehouse/analysis/research/run_twenty.py [--in-dir ...] [--out warehouse/analysis/research/twenty_c840_results.json]

The general path is switched off (RESEARCH_GENERAL=off) before the engine is imported: the chain's model budget was spent
in part B, and a question no written answer takes is recorded as "for the planner", not asked. Each question's outcome
(answered, refused, for the planner), the answer that took it, the card's first sentence and its numbers are written.
The figures were checked by hand against the tables (the commits of part D2 name each).
"""

import argparse
import json
import os
import sys
import tempfile
import time

os.environ["RESEARCH_GENERAL"] = "off"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--questions", default=os.path.join(HERE, "twenty_c840.json"))
    ap.add_argument("--in-dir", default=None)
    ap.add_argument("--out", default=os.path.join(HERE, "twenty_c840_results.json"))
    ap.add_argument("--site", default=os.path.join(HERE, "..", "..", "..", "site", "data", "research", "twenty_c840.json"),
                    help="the internal page's copy; an empty value writes none")
    a = ap.parse_args(argv)
    import engine
    with open(a.questions, encoding="utf-8") as f:
        qs = json.load(f)["questions"]
    out = []
    for q in qs:
        t0 = time.time()
        m, why = engine.pick(q["question"])
        planner = m is None and (why[0] in ("place", "measure", "period") or (why[0] == "none" and not why[1]))
        if planner:
            row = {"outcome": "for the planner", "answer": None, "sentence": None, "numbers": {}, "why": why[0]}
        else:
            with tempfile.TemporaryDirectory() as tmp:      # the files are written so that the Python check runs
                c = engine.answer(q["question"], in_dir=a.in_dir, out_dir=tmp, checks=True, log=lambda *x: None)
            ok = c["id"] != "research_refusal"
            row = {"outcome": "answered" if ok else "refused", "answer": c["id"] if ok else None,
                   "sentence": c.get("subtitle") if ok else c.get("refusal", "").split(" The questions it answers today:")[0],
                   "numbers": c.get("numbers", {}), "reproduced": (c.get("reproduced") or {}).get("python_all_matched")}
        row.update({"id": q["id"], "subject": q.get("subject"), "expect": q.get("expect"), "question": q["question"],
                    "seconds": round(time.time() - t0, 1)})
        out.append(row)
        print(f"{q['id']} {row['outcome']} {row.get('answer') or ''}")
    summary = {k: sum(1 for r in out if r["outcome"] == k) for k in ("answered", "refused", "for the planner")}
    summary["right_refusals"] = sum(1 for r in out if r["expect"] == "refuse" and r["outcome"] == "refused")
    summary["usd"] = 0.0
    summary["questions"] = len(out)
    summary["reproduced"] = sum(1 for r in out if r.get("reproduced") is True)
    doc = {"asked_on": time.strftime("%d %B %Y", time.gmtime()).lstrip("0"), "summary": summary, "rows": out}
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, indent=1, ensure_ascii=False, default=lambda x: round(float(x), 6))
        f.write("\n")
    if a.site:      # the internal page's copy (site/app/internal/research/Twenty.tsx): the rows without their numbers
        rows = [{k: r.get(k) for k in ("id", "subject", "expect", "question", "outcome", "answer", "sentence", "reproduced")} for r in out]
        with open(a.site, "w", encoding="utf-8", newline="\n") as f:
            json.dump({**doc, "rows": rows}, f, indent=1, ensure_ascii=False)
            f.write("\n")
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
