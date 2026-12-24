#!/usr/bin/env python3
"""site/data/labs.json, for the preview page /design/labs, from the round files and the ten chosen questions. No figure is typed here: page_data.py [--check]"""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import run
OUT = os.path.join(H, "..", "..", "..", "site", "data", "labs.json")
ARMS = [("Claude alone, no tools", ["a1x+b1x", "a1y+b1y"], ["c1x"], []), ("Claude with web search", ["a2x+b2x"], [], []), ("Claude with web search and its own code", ["a4x"], ["c4x", "c4y"], ["d4x", "d4y"]), ("Claude with the ERW's tools only", ["a3x+b3x", "a3y+b3y"], ["c3x", "c3y"], ["d3x", "d3y"])]
TEN = ["r35", "j34", "v35", "v37", "v49", "r50", "j08", "j45", "r26", "r42"]
WORDING = ["j28", "j29", "j30", "j38"]  # web and code missed these on what is counted, which the question did not say (RULE.md)
def row(arm, k, n, c):
    g = lambda x: c.get(x, 0)
    return {"arm": arm, "run": f"run {k + 1}" if n > 1 else "", "of": g("of"), "right": g("right"), "sure": g("wrong with confidence"), "unsure": g("wrong without confidence"), "declined": g("declined")}
def said(x): return {"mark": "right" if x["mark"] == "right" else "declined" if x["mark"] == "declined" else "wrong", "value": x["value"] if x["mark"] != "declined" else None, "chance": x["chance"]}
def build():
    a, b, e = run.R(f"{H}/round2.json"), run.R(f"{H}/fresh.json"), run.R(f"{H}/outside2.json"); K, Q = run.R(run.KEYF)["keys"], {q["id"]: q["q"] for q in run.bench()[1]}
    rows = lambda f, j: [row(x[0], k, len(x[j]), f["runs"][r]["counts"]["all"]) for x in ARMS for k, r in enumerate(x[j])]
    ten = [{"id": i, "question": Q[i], "key": K[i]["key"], "unit": K[i]["unit"], "before": K[i].get("before_revision"), **{n: said(a["answers"][r][i]) for n, r in (("alone", "a1x+b1x"), ("web", "a2x+b2x"), ("code", "a4x"), ("erw", "a3x+b3x"))}} for i in TEN]
    return {"made_from": "docs/benchmark/run/round2.json, fresh.json and outside2.json", "day": "2026-12-24", "web_and_code_if_wording_allowed": sum(x["mark"] == "right" or i in WORDING for i, x in a["answers"]["a4x"].items()), "ours": rows(a, 1), "outside": rows(e, 3), "seen": rows(b, 2), "ten": ten}
if __name__ == "__main__":
    s = json.dumps(build(), ensure_ascii=False, indent=1) + "\n"
    if "--check" in sys.argv: ok = open(OUT, encoding="utf-8").read() == s; print("labs.json", "stands" if ok else "is stale"); sys.exit(not ok)
    with open(OUT, "w", encoding="utf-8", newline="\n") as h: h.write(s)
    print(len(s), "characters")
