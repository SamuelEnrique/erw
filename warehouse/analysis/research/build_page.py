"""ERW Research, chain 825 (part B): the stored answers /internal/research shows before a question is typed.

Asks each of the five questions through the engine (warehouse/analysis/research/engine.py), with its CSV, Python and
Stata files rerun, and the two refusals (a question naming a held grid, and one the warehouse holds nothing for), and
writes them to site/data/research/answers.json. A card whose Python file does not reprint every number is not written,
and the script exits 1. Read only on the warehouse; no model is called.

    python warehouse/analysis/research/build_page.py --in-dir <warehouse/output> [--out site/data/research/answers.json]
"""
import argparse
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, HERE)
import engine  # noqa: E402

QUESTIONS = [
    "How far has the evening price premium in Texas fallen as batteries were added, year by year?",
    "In which hours of the year does a 2 hour battery in Texas earn half of its revenue?",
    "Where did curtailment of wind and solar rise fastest in the last two years, among the grids held?",
    "How much of the large load ERCOT has approved to energize was drawing power at its joint peak?",
    "For the same flat load, how far apart are the cheapest and the dearest public grid, in USD per MWh, this year?",
    # chain 825, part D: five more, across the system, none reading a table the first five read
    "How much working gas is in US storage in the latest week, against a year before and the five-year average?",
    "Which state's crude oil production grew most over the last year?",
    "How much US nuclear capacity was out of service this year, on average and on the worst day?",
    "How did the price of a California carbon allowance move at auction over the last year?",
    "How fast is US private spending on data center construction growing?",
]
REFUSALS = [
    "How long did large loads in New York wait to connect, against the time the rules state?",
    "What will hydrogen cost in Europe in 2030?",
]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--in-dir", required=True)
    ap.add_argument("--out", default=os.path.join(ROOT, "site", "data", "research", "answers.json"))
    a = ap.parse_args(argv)
    cards, bad = [], []
    with tempfile.TemporaryDirectory() as tmp:
        for n, q in enumerate(QUESTIONS, 1):
            c = engine.answer(q, a.in_dir, os.path.join(tmp, f"q{n}"))
            if not (c.get("reproduced") or {}).get("python_all_matched"):
                bad.append(f"question {n} ({c.get('id')}): its Python file did not reprint every number")
                continue
            cards.append(c)
    for q in REFUSALS:
        cards.append(engine.answer(q, a.in_dir, None, log=lambda *_: None))
    if bad:
        print("not written:\n  " + "\n  ".join(bad), file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"built_by": "warehouse/analysis/research/build_page.py", "computed_at": engine.common.now_iso(), "questions": QUESTIONS,
                   "refusals": REFUSALS, "cards": cards}, f, indent=1, ensure_ascii=False, default=lambda x: round(float(x), 6))
        f.write("\n")
    print(f"wrote {a.out}: {len(cards)} cards ({len(QUESTIONS)} answers, {len(REFUSALS)} refusals)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
