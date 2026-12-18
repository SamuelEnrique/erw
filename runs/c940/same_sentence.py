"""Chain 940 (session 26023): the same sentence (by its sha1) read in more than one filing, the same figure as written,
and its row differing in a field other than the date: status, kind (up to its first parenthesis), state, grid, whose,
or service date words. Each such group is printed with its filings. No request, no model.
    python -I runs/c940/same_sentence.py TABLE_DIR"""
import collections, csv, os, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
t = sys.argv[1]
g = collections.defaultdict(list)
for r in csv.DictReader(ln for ln in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#")):
    if r["mw"] and r["x_sentence_sha1"]:  # chain 900's readers' rows carry no sentence
        g[(r["x_slug"], r["x_sentence_sha1"], r["x_value_as_written"], r["x_unit_as_written"])].append(r)
F = [("status", lambda r: r["status"]), ("kind", lambda r: r["x_load_kind"].split(" (")[0].split(";")[0]), ("state", lambda r: r["x_state"]),
     ("grid", lambda r: r["x_grid"]), ("whose", lambda r: r["x_whose"].split(",")[0]), ("date", lambda r: r["x_service_date_words"])]
n = 0
for k, rs in sorted(g.items(), key=lambda kv: (kv[0][0], kv[1][0]["event_date"])):
    if len({r["event_date"] + r["source_url"] for r in rs}) < 2:
        continue
    diff = [name for name, f in F if len({f(r) for r in rs}) > 1]
    if diff:
        n += 1
        print(f"G{n} {k[0]} {k[2]} {k[3]} differs in {','.join(diff)}")
        for r in sorted(rs, key=lambda r: r["event_date"]):
            print("   ", r["event_date"], r["x_form"], "|", " | ".join(f"{name}={f(r)}" for name, f in F if name in diff), "|", r["x_stage_basis"], "|", r["x_state_basis"][:40])
print("groups", n)
