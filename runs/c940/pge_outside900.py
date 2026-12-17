"""Chain 940 (session 26023): PG&E's slide decks whose generic rows build_table.py drops because chain 900's PG&E table
does not hold the deck at all (pge_generic_kept is False for any URL outside it). Lists each such deck's generic rows.
Reads only.   python -I runs/c940/pge_outside900.py PGE_900_CSV"""
import collections, os, re, shutil, sys, tempfile
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "runs/c925")
import large_load_rows as R
import build_table as B
pge900 = B.pge900_of(sys.argv[1])
tmp = tempfile.mkdtemp()
for fn in os.listdir("runs/c925/extract"):
    p = os.path.join("runs/c925/extract", fn)
    if os.path.isfile(p):
        shutil.copy(p, tmp)
generic, skipped, docs = R.build(tmp)
shutil.rmtree(tmp)
by = collections.defaultdict(list)
for x in generic:
    if x["x_slug"] == "pge" and re.search(r"presentation", x["source_url"], re.I) and x["source_url"] not in pge900:
        by[(x["event_date"], x["source_url"])].append(x)
print("chain 900's PG&E decks:", len(pge900), "| decks outside it with generic rows:", len(by))
for (d, u), xs in sorted(by.items()):
    print(d, u)
    for x in xs:
        print("   ", x["mw"], x["status"], "[" + x["x_stage_words"] + "]", x["x_measure_words"][:70])
