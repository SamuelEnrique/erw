"""Chain 940 (session 26023, after C940-336): the figures the generic reader leaves out of sentences that DO give it a
row. The eye reads drew kept rows and sentences that give no row; a figure such a sentence drops was read only beside its
row. This runs the reader (runs/c925/large_load_rows.py, rows_of) on every kept sentence of runs/c925/extract that gives a
row on the table named, lists each figure it skips with its reason, and draws up to 60 with a fixed seed, printed with
the words around the figure, to be read by eye. No request, no model.
    python -I runs/c940/sample_partial.py TABLE_DIR EYE_DIR SEED [--exclude EYE1,EYE2]
writes EYE_DIR/partial_60_sample.csv and EYE_DIR/partial_print.txt, and prints the counts by reason.
"""
import collections, csv, glob, hashlib, importlib.util, json, os, random, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
C925 = os.path.join(HERE, "..", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("c925_rows_partial", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
OPS, UL, PAR = R.companies()

t, eye, seed = sys.argv[1], sys.argv[2], int(sys.argv[3])
done = set()  # --exclude EYE1,EYE2: leave out the figures earlier draws took (by sentence sha1 and the figure's place k)
if "--exclude" in sys.argv:
    for d in sys.argv[sys.argv.index("--exclude") + 1].split(","):
        done |= {(r["sha1"], r["k"]) for r in csv.DictReader(open(os.path.join(d, "partial_60_sample.csv"), encoding="utf-8"))}
rows = [r for r in csv.DictReader(l for l in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))]
used = {r["x_sentence_sha1"] for r in rows if r["x_reader"].startswith("runs/c925/large_load_rows.py") and r["x_sentence_sha1"]}
seen = set()
items = []
for f in sorted(glob.glob(os.path.join(C925, "extract", "*.jsonl"))):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        h = hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest()
        if h not in used or h in seen:  # one record a sentence: a sentence repeated in several filings is read once
            continue
        seen.add(h)
        out, skipped = R.rows_of(rec, OPS, UL, PAR)
        taken = collections.Counter(f"{r['x_value_as_written']} {r['x_unit_as_written']}" for r in out)
        for k, s in enumerate(skipped):
            items.append(dict(sha1=h, k=k, slug=rec.get("slug", os.path.basename(f)[:-6]), filed=rec["filed"], doc_url=rec["doc_url"],
                              figure=s["figure"], why=s["why"], rows=", ".join(sorted(taken)), sentence=rec["sentence"]))
by = collections.Counter(re.sub(r"\s*\(.*", "", i["why"])[:60] for i in items)
print(f"sentences that give a row: {len(seen)}; figures they leave out: {len(items)}")
for k, n in by.most_common():
    print(f"{n:5d} {k}")
left = [i for i in items if (i["sha1"], str(i["k"])) not in done]
print(f"left after the draws excluded: {len(left)}")
pick = random.Random(seed).sample(left, min(60, len(left)))
os.makedirs(eye, exist_ok=True)
with open(os.path.join(eye, "partial_60_sample.csv"), "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["n", "sha1", "k", "slug", "filed", "doc_url", "figure", "why", "rows"])
    for n, i in enumerate(pick, 1):
        w.writerow([n, i["sha1"], i["k"], i["slug"], i["filed"], i["doc_url"], i["figure"], i["why"], i["rows"]])
with open(os.path.join(eye, "partial_print.txt"), "w", encoding="utf-8") as fh:
    for n, i in enumerate(pick, 1):
        s = i["sentence"]
        m = re.search(r"(?<![\d.,])" + re.escape(i["figure"]).replace(r"\ ", r"\s*"), s)
        a = m.start() if m else 0
        fh.write(f"P{n} {i['slug']} {i['filed']} figure=[{i['figure']}] why=[{i['why']}] rows of the sentence=[{i['rows']}]\n")
        fh.write(f"   W: ...{s[max(0, a - 260):a + 200]}\n")
print(f"drawn {len(pick)} -> {eye}/partial_60_sample.csv, partial_print.txt")
