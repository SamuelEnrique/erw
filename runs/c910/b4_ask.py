"""Chain 910, builder 4 (session 23014): ask a list of questions through the Research engine, no model.

    python runs/c910/b4_ask.py <file of questions, one a line> <folder for the cards' files> [--no-checks]

Prints, for each question: the answer picked, the sentence or the refusal, the numbers, whether the Python file
reprinted every number, and the seconds it took. Tables are read from the chain's read-only folder of hard links.
"""
import json
import os
import sys
import time

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(WT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

IN = "C:/Users/lossa/Documents/erw/runs/c910/in"


def main():
    with open(sys.argv[1], encoding="utf-8") as f:
        qs = [ln.strip() for ln in f if ln.strip() and not ln.startswith("#")]
    out = sys.argv[2]
    checks = "--no-checks" not in sys.argv
    for i, q in enumerate(qs, 1):
        t0 = time.time()
        log = []
        card = engine.answer(q, in_dir=IN, out_dir=os.path.join(out, f"q{i:02d}"), checks=checks, log=log.append)
        print(f"Q{i}: {q}")
        for ln in log:
            print("   log:", ln)
        if card["id"] == "research_refusal":
            print("   REFUSED:", card["refusal"].split(" The questions it answers today:")[0])
        else:
            print("   id:", card["id"], "| sides:", card.get("sides"))
            print("   title:", card["title"])
            print("   answers:", card.get("answers"))
            print("   sentence:", card["subtitle"])
            print("   why:", card["why"])
            print("   numbers:", json.dumps(card["numbers"], default=str))
            rep = card.get("reproduced") or {}
            print("   reproduced:", rep.get("python_all_matched"), "| printed", len(rep.get("python") or []), "| stata:", rep.get("stata"))
            bad = [x for x in rep.get("python") or [] if not x["matched"]]
            if bad:
                print("   NOT MATCHED:", bad)
            print("   rows:", card.get("rows_count"), "| csv:", card.get("csv_name"), "| chart x:", card["chart"].get("x")[:6])
        print(f"   seconds: {time.time() - t0:.1f}")
        print()


if __name__ == "__main__":
    main()
