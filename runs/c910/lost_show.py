"""Chain 910: for each question a chain 840 results file records as answered and today's asking refused: the refusal's words.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\lost_show.py
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
WT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
for q in ("twenty_c840", "twenty_c840b", "twenty_c840c", "twenty_c840d", "twenty_c840e"):
    a = {r["id"]: r for r in json.load(open(os.path.join(WT, "warehouse", "analysis", "research", q + "_results.json"), encoding="utf-8"))["rows"]}
    b = {r["id"]: r for r in json.load(open(os.path.join(WT, "docs", "state", "c910", q + "_today.json"), encoding="utf-8"))["rows"]}
    for k, x in a.items():
        y = b[k]
        if x["outcome"] == "answered" and y["outcome"] != "answered":
            words = ""
            for key in ("refusal", "sentence", "subtitle", "says", "text"):
                if y.get(key):
                    words = str(y[key])
                    break
            if not words:
                words = json.dumps({kk: vv for kk, vv in y.items() if kk not in ("question", "numbers")})[:500]
            print(f"{q} {k} (was {x.get('answer')}) -> {y['outcome']}\n   Q: {x['question']}\n   {words.split(' The questions it answers today:')[0][:600]}")
