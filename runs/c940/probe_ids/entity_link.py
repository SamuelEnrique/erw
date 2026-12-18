"""Chain 940 (session 26023, C940-354): each row's company (a deck column's state or region taken off) against the
company directory's names and aliases, normalized as the directory normalizes (lower case, letters, digits and &):
how many rows one id, none or several would link. Reads warehouse/output/company_directory.csv and company_aliases.csv
of the checkout named. No request, no model, nothing written but this probe's output.
    python -I runs/c940/probe_ids/entity_link.py TABLE_DIR ERW_CHECKOUT"""
import collections, csv, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
t, erw = sys.argv[1], sys.argv[2]
def rd(p): return csv.DictReader(l for l in open(p, encoding="utf-8") if not l.startswith("#"))
def norm(s): return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9& ]", " ", s.lower())).strip()
O = os.path.join(erw, "warehouse", "output")
al = collections.defaultdict(set)
for a in rd(os.path.join(O, "company_aliases.csv")):
    al[a["normalized"]].add(a["company_id"])
for r in rd(os.path.join(O, "company_directory.csv")):
    al[norm(r["name"])].add(r["entity_id"])
rows = list(rd(os.path.join(t, "large_load_utility_filings.csv")))
parties = collections.Counter(re.sub(r" \((?:[A-Z]{2}|Mid-Atlantic)\)$", "", r["parties"]) for r in rows)
tally = collections.Counter(); names = collections.Counter()
for p, n in parties.most_common():
    ids = al.get(norm(p), set())
    tag = "one" if len(ids) == 1 else "none" if not ids else "several"
    tally[tag] += n; names[tag] += 1
    print(f"{tag:8} {n:4} {p} -> {sorted(ids)[:3]}")
print("names:", dict(names), "rows:", dict(tally))
