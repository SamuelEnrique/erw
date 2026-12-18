"""Chain 940 (session 26023): an eye-read draw of the rows chain 900's readers gave (Exelon's, FirstEnergy's and PG&E's
decks, NorthWestern's request sentences). Each row is printed with its reader's measure words and the places in the
kept raw text of its document where its figure as written appears, so it can be read by eye.
    python -I runs/c940/eye_c900.py TABLE_DIR OUT_DIR [--seed N] [--n 60] [--cells-only] [--never-drawn [--readers A,B]]
No request, no model."""
import csv, glob, gzip, html, os, random, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
t, out = sys.argv[1], sys.argv[2]
a = sys.argv[3:]
seed = int(a[a.index("--seed") + 1]) if "--seed" in a else 94017
n = int(a[a.index("--n") + 1]) if "--n" in a else 60
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "c925", "raw")
os.makedirs(out, exist_ok=True)
rows = [r for r in csv.DictReader(ln for ln in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#"))
        if r["mw"] and not r["x_reader"].startswith("runs/c925/large_load_rows.py")]
if "--cells-only" in a:  # C940-304: only FirstEnergy's and PG&E's rows that eye read 17 did not draw, checked until now against their cells alone
    seen = {r["event_id"] for r in csv.DictReader(open(os.path.join(HERE, "eye17", "kept_c900.csv"), encoding="utf-8"))}
    rows = [r for r in rows if r["x_reader"].startswith(("runs/c900/sec_pipe/fe_pipeline.py", "runs/c900/pge_slides.py")) and r["event_id"] not in seen]
    print(f"rows checked only against their cells: {len(rows)}")
if "--never-drawn" in a:  # C940-312: the rows no eye read has drawn (no kept_c900.csv or kept_60_sample.csv names them)
    seen = set()
    for p in glob.glob(os.path.join(HERE, "eye*", "kept_c900.csv")) + glob.glob(os.path.join(HERE, "eye*", "kept_60_sample.csv")):
        seen |= {r.get("event_id") for r in csv.DictReader(open(p, encoding="utf-8"))}  # an early draw named rows otherwise
    rows = [r for r in rows if r["event_id"] not in seen]
    if "--readers" in a:  # comma-separated starts of x_reader, e.g. runs/c900/sec_pipe/exelon_pipeline.py
        keep = tuple(a[a.index("--readers") + 1].split(","))
        rows = [r for r in rows if r["x_reader"].startswith(keep)]
    print(f"rows no eye read has drawn: {len(rows)}")
draw = random.Random(seed).sample(rows, min(n, len(rows)))
cache = {}
def text(url):
    if url in cache:
        return cache[url]
    m = re.search(r"/data/(\d+)/(\d+)/([^/]+)$", url)
    got = ""
    if m:
        pat = os.path.join(RAW, "*", f"*_{m.group(2)}_{m.group(3).replace('-', '_')}.txt*")
        fs = glob.glob(pat) or glob.glob(os.path.join(RAW, "*", f"*_{m.group(2)}_*"))
        fs = [f for f in fs if m.group(3).replace("-", "_").split(".")[0] in os.path.basename(f)] or fs[:0]
        if fs:
            b = gzip.open(fs[0]).read() if fs[0].endswith(".gz") else open(fs[0], "rb").read()
            got = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", b.decode("utf-8", "replace"))))
    cache[url] = got
    return got
with open(os.path.join(out, "kept_c900.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["n", "event_id", "slug", "filed", "mw", "status", "period", "parties", "state", "measure", "reader", "verdict", "note"])
    for i, r in enumerate(draw, 1):
        w.writerow([i, r["event_id"], r["x_slug"], r["event_date"], r["mw"], r["status"], r["x_period"], r["parties"], r["x_state"], r["x_measure_words"][:80], r["x_reader"][:50], "", ""])
        print(f"C{i} {r['x_slug']} {r['event_date']} mw={r['mw']} [{r['x_qualifier']} {r['x_value_as_written']} {r['x_unit_as_written']}] status={r['status']} period={r['x_period']} who={r['parties']} st={r['x_state']} meas=<{r['x_measure_words']}> reader={r['x_reader'][:40]}")
        s = text(r["source_url"])
        vw = r["x_value_as_written"]
        v = re.escape(vw).replace(r"\.", r"\.?")
        if re.fullmatch(r"\d{4,}", vw):  # "2115" as the reader wrote it, "2,115" in the deck
            v = "(?:" + v + "|" + re.escape(f"{int(vw):,}") + ")"
        hits = [m.start() for m in re.finditer(r"(?<![\d.,])" + v + r"(?![\d])", s)] if s else []
        if not s:
            print("   (raw text not kept)")
        for h in hits[:3]:
            print("   ..." + s[max(0, h - 220):h + 120] + "...")
        if len(hits) > 3:
            print(f"   (+{len(hits) - 3} more places)")
