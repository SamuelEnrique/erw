"""Chain 940 (session 26023, C940-437): every settled dropped sentence from Fortis's reports, by the company it names.

Q7 settles Fortis's reports of sister companies that file their own reports as Known limits (TEP, ITC), with one
exception, Fortis's reports of TEP's ~300 MW agreement, right because TEP's own filings give the row. Two blind reads
mistook whose an ITC figure is (C940-361: ITC's 1,600 MW as Alliant's; C940-436: ITC's substation of 300 MW as TEP's
agreement). This prints each settled
dropped sentence of the cenhud slug (Fortis's 6-Ks) with the sister company and the MW figures it names, and the
settled verdict, so the rule can be checked sentence by sentence: right only where the sentence is TEP's ~300 MW
agreement. No request, no model.
    python -I runs/c940/probe_ids/fortis_reports.py > runs/c940/probe_ids/fortis_reports138.out
"""
import collections, csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sent = {}
for f in glob.glob(os.path.join(HERE, "..", "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        sent.setdefault(hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest(), rec["sentence"])
D = [d for d in csv.DictReader(open("docs/state/c940/settled_dropped.csv", encoding="utf-8")) if d["slug"] == "cenhud"]
names = ["TEP", "Tucson", "ITC", "Central Hudson", "UNS", "FortisBC", "FortisAlberta", "Big Cedar", "Alliant", "ACC"]
fig = re.compile(r"\d[\d,.]*\s*(?:MW|megawatts?|GW|gigawatts?)", re.I)
tally = collections.Counter()
for d in sorted(D, key=lambda x: (x["filed"], x["sha1"])):
    s = sent.get(d["sha1"])
    if s is None:
        print(f"{d['sha1'][:16]} {d['filed']} {d['verdict']}: sentence not in the extract")
        continue
    who = [n for n in names if n in s]
    figs = fig.findall(s)
    key = "TEP ~300 MW" if ("TEP" in who or "Tucson" in who) and any(re.match(r"300\s*(MW|megawatt)", x, re.I) for x in figs) and "ITC" not in who else ",".join(who) or "none named"
    tally[(key, d["verdict"])] += 1
    print(f"{d['sha1'][:16]} {d['filed']} {d['verdict']:12s} names={who} figs={figs}")
    print(f"      S: {re.sub(chr(10), ' ', s)[:420]}")
print()
print(f"{len(D)} settled dropped sentences of Fortis's reports")
for (k, v), n in sorted(tally.items()):
    print(f"   {k:30s} {v:12s} {n}")
