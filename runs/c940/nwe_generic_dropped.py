"""Chain 940 (session 26023): the generic reader's rows from NorthWestern's releases that chain 900 read, which
build_table.py drops (nwe_rows reads chain 900's kept sentences instead): is each figure in a table row of that
release? Reads only.    python -I runs/c940/nwe_generic_dropped.py TABLE_DIR"""
import csv, os, sys
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "runs/c925")
import large_load_rows as R
import build_table as B
generic, skipped, docs = R.build("runs/c925/extract")
bespoke_urls = {r["source_url"] for f in B.BESPOKE.values() for r in B.read_csv(os.path.join(B.C900, f))}
table = [r for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))]
have = {(r["source_url"], float(r["mw"])) for r in table if r["mw"]}
n = lost = 0
for x in generic:
    if x["x_slug"] in B.BESPOKE and x["source_url"] in bespoke_urls and x["status"] != "none named":
        dropped = x["x_slug"] == "northwestern" or (x["source_url"], float(x["mw"])) in B.bespoke_mw()
        if not dropped:
            continue
        n += 1
        if (x["source_url"], float(x["mw"])) not in have:
            lost += 1
            print(f"L{lost} {x['x_slug']} {x['event_date']} {x['mw']} {x['status']} [{x['x_stage_words']}] {x['x_measure_words'][:70]} | {x['source_url'][-40:]}")
print("generic rows dropped for chain 900's readers", n, "; with no table row of that document and MW", lost)
