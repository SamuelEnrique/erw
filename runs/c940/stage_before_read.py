"""Chain 940 (session 26023): every row whose stage comes from the sentence before, with that text and its own. Reads only."""
import csv, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
S = {}
for fn in os.listdir("runs/c925/extract"):
    if fn.endswith(".jsonl"):
        for ln in open("runs/c925/extract/" + fn, encoding="utf-8"):
            r = json.loads(ln); S[hashlib.sha1(r["sentence"].encode("utf-8")).hexdigest()] = r
seen = {}
for r in csv.DictReader(l for l in open(sys.argv[1], encoding="utf-8") if not l.startswith("#")):
    if r["x_stage_basis"] != "the sentence before":
        continue
    e = S.get(r["x_sentence_sha1"], {})
    k = (r["x_slug"], r["mw"], r["status"], r["x_stage_words"], (e.get("sentence") or "")[:80])
    seen.setdefault(k, []).append(r["event_date"])
for i, (k, ds) in enumerate(sorted(seen.items()), 1):
    slug, mw, st, sw, _ = k
    e = [S[h] for h in S if S[h].get("slug") == slug and S[h]["sentence"][:80] == k[4]][0]
    ctx = re.sub(r"\s+", " ", e.get("context") or "")
    j = ctx.lower().rfind(sw.lower())
    print(f"B{i} {slug} {mw} {st} [{sw}] dates={','.join(ds)}")
    print("   CTX:", ctx[max(0, j - 150): j + len(sw) + 80] if j >= 0 else ctx[-200:])
    print("   S:", re.sub(r"\s+", " ", e["sentence"])[:230])
print("distinct", len(seen), "rows", sum(len(v) for v in seen.values()))
