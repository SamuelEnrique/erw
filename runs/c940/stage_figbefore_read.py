"""Chain 940 (session 26023): every row whose stage comes from the figure before it: the text from that stage word to
the figure. Reads only."""
import csv, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
S = {}
for fn in os.listdir("runs/c925/extract"):
    if fn.endswith(".jsonl"):
        for ln in open("runs/c925/extract/" + fn, encoding="utf-8"):
            r = json.loads(ln); S[hashlib.sha1(r["sentence"].encode("utf-8")).hexdigest()] = r["sentence"]
seen = {}
for r in csv.DictReader(l for l in open(sys.argv[1], encoding="utf-8") if not l.startswith("#")):
    if r["x_stage_basis"] != "the figure before it":
        continue
    s = re.sub(r"\s+", " ", S.get(r["x_sentence_sha1"], ""))
    v = r["x_value_as_written"]; sw = r["x_stage_words"]
    ms = [m for m in re.finditer(r"(?<![\d.,])" + re.escape(v) + r"(?!\d)", s)]
    win = ""
    for m in ms:
        j = s.lower().rfind(sw.lower(), 0, m.start())
        if j >= 0:
            win = s[max(0, j - 40): m.end() + 60]
            break
    k = (r["x_slug"], r["mw"], r["status"], win)
    seen.setdefault(k, []).append(r["event_date"])
for i, (k, ds) in enumerate(sorted(seen.items()), 1):
    print(f"F{i} {k[0]} {k[1]} {k[2]} dates={','.join(ds)}\n   W: {k[3][:330]}")
print("distinct", len(seen), "rows", sum(len(v) for v in seen.values()))
