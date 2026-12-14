"""Chain 910, builder 4 (session 23014): the six comparison questions of the thirty, and i03, asked as typed after side by side.

    python runs/c910/b4_prove.py

Each question goes through engine.answer with its checks on (no model: RESEARCH_GENERAL=off; tables from the chain's
read-only folder). The card's files are written under runs/c910/b4_out/final/<id>/ (not in git). Kept for the report,
under docs/state/c910/modules/sides/: <id>_card.json (the card without its rows' text: sentence, paragraph, numbers,
whether the Python file reprinted them, the CSV's size and hash), <id>/ with the Python file and the do-file (and the CSV
when it is under 600 KB), and cards.txt, every card or refusal in words.
"""
import hashlib
import json
import os
import shutil
import sys
import time

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(WT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

IN = "C:/Users/lossa/Documents/erw/runs/c910/in"
OUT = os.path.join(WT, "docs", "state", "c910", "modules", "sides")
IDS = ("v02", "v04", "v05", "v06", "v07", "b04", "i03")


def main():
    with open(os.path.join(WT, "warehouse", "analysis", "research", "thirty_c910.json"), encoding="utf-8") as f:
        qs = {q["id"]: q["question"] for q in json.load(f)["questions"]}
    os.makedirs(OUT, exist_ok=True)
    lines = []
    for k in IDS:
        q = qs[k]
        folder = os.path.join(HERE, "b4_out", "final", k)
        log = []
        t0 = time.time()
        card = engine.answer(q, in_dir=IN, out_dir=folder, checks=True, log=log.append)
        secs = round(time.time() - t0, 1)
        lines += [f"{k}: {q}"] + ["   log: " + x for x in log]
        if card["id"] == "research_refusal":
            said = card["refusal"].split(" The questions it answers today:")[0]
            lines += ["   REFUSED: " + said, f"   seconds: {secs}", ""]
            keep = {"id": k, "question": q, "outcome": "refused", "refusal": said, "seconds": secs}
        else:
            rep = card["reproduced"]
            text = card["csv_text"]
            keep = {"id": k, "question": q, "outcome": "answered", "answer": card["id"], "sides": card["sides"], "side_number": card["side_number"],
                    "title": card["title"], "answers": card["answers"], "subtitle": card["subtitle"], "why": card["why"], "numbers": card["numbers"],
                    "chart": card["chart"], "callouts": card["callouts"], "source_line": card["source_line"], "footnote": card["footnote"],
                    "csv_header": card["csv_header"], "csv_name": card["csv_name"], "csv_bytes": len(text.encode("utf-8")), "csv_sha256": card["csv_sha256"],
                    "rows_count": card["rows_count"], "first_rows": card["rows"][:2], "table_lines": card["table_lines"],
                    "reproduced": rep, "seconds": secs}
            assert hashlib.sha256(text.encode("utf-8")).hexdigest() == card["csv_sha256"]
            os.makedirs(os.path.join(OUT, k), exist_ok=True)
            for name in (card["id"] + ".py", card["id"] + ".do"):
                shutil.copyfile(os.path.join(folder, name), os.path.join(OUT, k, name))
            if keep["csv_bytes"] < 600_000:
                shutil.copyfile(os.path.join(folder, card["csv_name"]), os.path.join(OUT, k, card["csv_name"]))
            lines += [f"   ANSWERED by {card['id']}, side by side: {' | '.join(card['sides'])}", f"   title: {card['title']}", f"   answers: {card['answers']}",
                      f"   sentence ({len(card['subtitle'])} characters): {card['subtitle']}"]
            lines += ["   paragraph: " + x for x in card["why"].split("\n\n")]
            lines += [f"   compared on: {card['side_number']}", "   numbers: " + json.dumps(card["numbers"], default=str),
                      f"   chart: {card['chart']['kind']}, x {card['chart']['x']}, values {card['chart']['series'][0]['values']}",
                      f"   Python file: printed {len(rep['python'])} numbers, all matched: {rep['python_all_matched']}"
                      + "".join(f"\n      NOT MATCHED {x}" for x in rep["python"] if not x["matched"]),
                      f"   Stata: {rep['stata']}",
                      f"   CSV: {card['csv_name']}, {card['rows_count']} rows, {keep['csv_bytes']:,} bytes, sha256 {card['csv_sha256'][:16]}",
                      "   CSV header: " + " || ".join(card["csv_header"][-2:]), f"   seconds: {secs}", ""]
        with open(os.path.join(OUT, k + "_card.json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(keep, f, indent=1, ensure_ascii=False, default=lambda x: round(float(x), 6))
            f.write("\n")
        print(k, keep["outcome"], secs)
    with open(os.path.join(OUT, "cards.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
