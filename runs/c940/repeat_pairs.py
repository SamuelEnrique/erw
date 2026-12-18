"""Chain 940 (session 26023): every figure the repeat rule leaves out, beside the row it repeats (same key), to see
whether two different figures were joined. Runs build_table's main with drop_repeats recording pairs; writes nothing
but its own out dir. Usage: repeat_pairs.py OUTDIR PGE_CSV"""
import importlib.util, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
C925 = os.path.join(HERE, "..", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("bt_pairs", os.path.join(C925, "build_table.py"))
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
orig = B.drop_repeats
pairs = []
def rec(rows, skipped):
    first = {}
    kept = orig(rows, skipped)
    keptids = {id(x) for x in kept}
    for x in rows:
        k = (x["source_url"], x["mw"], x["status"], x.get("x_state", ""), x.get("x_service_date_words", ""), x.get("x_period", ""), x.get("x_reader", "")[:40])
        if id(x) in keptids:
            first.setdefault(k, x)
        elif k in first:
            pairs.append((first[k], x))
    return kept
B.drop_repeats = rec
sys.argv = ["build_table.py", "--out", sys.argv[1], "--pge", sys.argv[2]]
B.main()
sys.stdout.reconfigure(encoding="utf-8")
n = 0
for a, b in pairs:
    wa = set(re.findall(r"[a-z]{3,}", a["x_measure_words"].lower())); wb = set(re.findall(r"[a-z]{3,}", b["x_measure_words"].lower()))
    same = a["x_sentence_sha1"] == b["x_sentence_sha1"]
    if a["x_measure_words"] != b["x_measure_words"]:
        n += 1
        print(f"{a['x_slug']} {a['event_date']} {a['mw']} {a['status']} | same sentence: {same} | kept: {a['x_measure_words'][:60]} [{a['x_load_kind'][:30]}] | left: {b['x_measure_words'][:60]} [{b['x_load_kind'][:30]}]")
print("pairs", len(pairs), "with other measure words", n)
