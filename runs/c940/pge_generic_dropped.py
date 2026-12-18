"""Chain 940 (session 26023): the rows the generic reader takes from PG&E's slides, which build_table.py drops for
chain 900's PG&E table, set beside that table's rows of the same deck. Reads only.
    python -I runs/c940/pge_generic_dropped.py TABLE_DIR"""
import csv, os, re, sys, tempfile, shutil
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "runs/c925")
import large_load_rows as R
tmp = tempfile.mkdtemp()
shutil.copy("runs/c925/extract/pge.jsonl", tmp)
for fn in os.listdir("runs/c925/extract"):
    if not fn.endswith(".jsonl"):
        shutil.copy(os.path.join("runs/c925/extract", fn), tmp) if os.path.isfile(os.path.join("runs/c925/extract", fn)) else None
generic, skipped, docs = R.build(tmp)
shutil.rmtree(tmp)
table = [r for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")) if r["x_slug"] == "pge"]
n = 0
for x in generic:
    if x["x_slug"] == "pge" and re.search(r"presentation", x["source_url"], re.I) and x["status"] != "none named":
        same = [r for r in table if r["event_date"] == x["event_date"] and r["mw"] and float(r["mw"]) == float(x["mw"])]
        n += 1
        print(f"G{n} {x['event_date']} {x['mw']} {x['status']} [{x['x_stage_words']}] {x['x_measure_words'][:60]} | table rows of that date and MW: {len(same)}")
print("generic rows from PG&E slides", n)
