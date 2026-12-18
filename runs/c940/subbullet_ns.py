"""Chain 940 (session 26023): rows read from a sentence that begins as a sub-bullet, with no stage. Reads only."""
import csv, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
T = sys.argv[1]
S = {}
for fn in os.listdir("runs/c925/extract"):
    if fn.endswith(".jsonl"):
        for ln in open("runs/c925/extract/" + fn, encoding="utf-8"):
            r = json.loads(ln); S[hashlib.sha1(r["sentence"].encode("utf-8")).hexdigest()] = r
n = 0
for r in csv.DictReader(l for l in open(T, encoding="utf-8") if not l.startswith("#")):
    e = S.get(r["x_sentence_sha1"])
    if not e or r["status"] != "not stated":
        continue
    if re.match(r"\s*[\u25e6\u2022\u25aa\u2013-]\s", e["sentence"]) or e["sentence"].lstrip().startswith("\u25e6"):
        n += 1
        print(r["x_slug"], r["event_date"], e["form"], r["mw"], "| ctx:", (e["context"] or "")[-120:], "| S:", e["sentence"][:150])
print("rows", n)
