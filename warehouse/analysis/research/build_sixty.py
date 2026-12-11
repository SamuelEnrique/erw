"""Chain 840 (part B6): the sixty test questions' outcomes for /internal/research (site/data/research/sixty_c840.json).

Energy Research Warehouse (ERW).

    python warehouse/analysis/research/build_sixty.py --run C:/Users/Shared/Documents/erw/runs/c840/sixty

Reads the questions (sixty_c840.json), each asked question's record that run_sixty.py wrote, and the hand checks
(sixty_c840_checks.json), and writes one line a question: answered or refused, how, the card's number and sentence or its
refusal, what it cost and how long it took, and the hand check. Nothing is asked here; no model is called.
"""

import argparse
import json
import os
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = os.path.join(ROOT, "site", "data", "research", "sixty_c840.json")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--out", default=OUT)
    a = ap.parse_args(argv)
    qs = json.load(open(os.path.join(HERE, "sixty_c840.json"), encoding="utf-8"))["questions"]
    checks = json.load(open(os.path.join(HERE, "sixty_c840_checks.json"), encoding="utf-8"))["checks"]
    rows = []
    for q in qs:
        p = os.path.join(a.run, q["id"] + ".json")
        r = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None
        c = checks.get(q["id"], {})
        rows.append({"id": q["id"], "persona": q["persona"], "subject": q["subject"], "expect": q["expect"], "question": q["question"],
                     "asked": r is not None, "outcome": r["outcome"] if r else "not asked", "how": (r.get("kind") or r.get("path")) if r else "",
                     "number": r.get("headline") if r else "", "sentence": (r.get("sentence") or "") if r else "", "refusal": (r.get("refusal") or "") if r else "",
                     "usd": r.get("usd") if r else None, "seconds": r.get("seconds_total") if r else None,
                     "check": c.get("verdict", ""), "by_hand": c.get("by_hand", "")})
    asked = [x for x in rows if x["asked"]]
    paid = [x for x in asked if (x["usd"] or 0) > 0]
    count = lambda f: sum(1 for x in rows if f(x))  # noqa: E731
    summary = {
        "questions": len(rows), "asked": len(asked), "not_asked": [x["id"] for x in rows if not x["asked"]],
        "unanswerable": count(lambda x: x["expect"] == "refuse"), "unanswerable_refused": count(lambda x: x["expect"] == "refuse" and x["outcome"] == "refused"),
        "answerable_asked": count(lambda x: x["expect"] == "answer" and x["asked"]), "answered": count(lambda x: x["outcome"] == "answered"),
        "answered_right": count(lambda x: x["check"] == "right"), "answered_another_question": count(lambda x: x["check"] == "another question"),
        "answered_wrong_number": count(lambda x: x["check"] == "wrong"), "refused_answerable": count(lambda x: x["expect"] == "answer" and x["outcome"] == "refused"),
        "usd": round(sum(x["usd"] or 0 for x in asked), 4), "planner_questions": len(paid),
        "usd_mean": round(sum(x["usd"] for x in paid) / len(paid), 4) if paid else None,
        "usd_median": round(statistics.median([x["usd"] for x in paid]), 4) if paid else None,
        "usd_max": round(max(x["usd"] for x in paid), 4) if paid else None, "over_usd_005": sum(1 for x in paid if x["usd"] > 0.05),
        "seconds_median": statistics.median([x["seconds"] for x in paid]) if paid else None, "seconds_max": max(x["seconds"] for x in paid) if paid else None,
        "over_60_seconds": sum(1 for x in paid if x["seconds"] > 60),
        "by_subject": {s: {"answerable_asked": count(lambda x: x["subject"] == s and x["expect"] == "answer" and x["asked"]),
                           "answered": count(lambda x: x["subject"] == s and x["expect"] == "answer" and x["outcome"] == "answered")}
                       for s in sorted({x["subject"] for x in rows if x["subject"] != "none"})},
    }
    doc = {"built_by": "warehouse/analysis/research/build_sixty.py (chain 840)", "asked_on": "2026-12-10", "summary": summary, "rows": rows}
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(json.dumps(summary, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
