"""Chain 940 (session 26023): generic rows the builder drops because chain 900's reader took the same MW from the same
document, set beside chain 900's rows of that document and MW: where do their stages differ? Reads only.
    python -I runs/c940/bespoke_stage_conflict.py TABLE_DIR"""
import csv, os, sys
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "runs/c925")
import large_load_rows as R
import build_table as B
generic, skipped, docs = R.build("runs/c925/extract")
bespoke_urls = {r["source_url"] for f in B.BESPOKE.values() for r in B.read_csv(os.path.join(B.C900, f))}
t900 = B.bespoke_mw()
table = [r for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))]
n = d = 0
for x in generic:
    if x["x_slug"] in ("exelon", "firstenergy") and x["source_url"] in bespoke_urls and x["mw"] and (x["source_url"], float(x["mw"])) in t900:
        n += 1
        kept = [r for r in table if r["source_url"] == x["source_url"] and r["mw"] and float(r["mw"]) == float(x["mw"]) and "chain 900" in r["x_reader"]]
        st = sorted({r["status"] for r in kept})
        if x["status"] not in st:
            d += 1
            print(f"S{d} {x['x_slug']} {x['event_date']} {x['mw']} generic={x['status']} [{x['x_stage_words']}] {x['x_measure_words'][:50]} | chain900={st} {[r['x_measure_words'][:50] for r in kept]}")
print("dropped for chain 900", n, "; stage differs", d)
