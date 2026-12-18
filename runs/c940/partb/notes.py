"""Chain 940, Part B (session 26016): docs/state/c940/partb_notes.csv, the note build_table.py puts beside each parent
on the coverage sheet: for a parent with no rows, what was read and what it says of data-center or large load without
a figure (the manifest's counts of sentences naming it, n_named, and of those with a MW or GW figure, n_with_figure);
for the filers that stopped filing or never filed, why. No request.
    python -I runs/c940/partb/notes.py TABLE_DIR OUT.csv
"""
import csv, os, sys
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
rd = lambda p: [r for r in csv.DictReader(l for l in open(p, encoding="utf-8") if not l.startswith("#"))]
cov = {r["slug"]: r for r in rd(os.path.join(sys.argv[1], "coverage.csv"))}
man = rd(os.path.join(ROOT, "runs", "c925", "extract", "manifest.csv"))
named, fig, docs = defaultdict(int), defaultdict(int), defaultdict(int)
for m in man:
    if m["status"] == "200" and m["kind"] != "index":
        docs[m["slug"]] += 1
        named[m["slug"]] += int(m["n_named"] or 0)
        fig[m["slug"]] += int(m["n_with_figure"] or 0)
WHY = {
    "epe": "El Paso Electric has filed nothing with the SEC since 2024 (the SEC's bulk submissions file of 26 November 2026). Its data-center load is stated in the Texas commission's dockets (Part E: Interchange 59076 and 59611).",
    "cenhud": "Central Hudson has filed nothing with the SEC since 2024; its parent Fortis Inc. (CIK 1666175) files a 40-F and quarterly 6-Ks, read for it: a figure counts only where Central Hudson is named, and none is.",
    "allete": "ALLETE filed a Form 15 on 29 December 2025; every 10-K and 10-Q before it is read.",
    "avangrid": "Avangrid filed a Form 15 on 2 January 2025; read to its 10-Q of the third quarter of 2024.",
    "algonquin": "Algonquin files a 40-F once a year; its five from 2022 are read.",  # mend 135 (C940-314): three until Part D read 2022 and 2023
    "nationalgrid": "National Grid plc files a 20-F once a year; its five from 2022 are read (its New York and Massachusetts companies' figures are in New York's commission dockets: Part E).",
}
out = []
for s, c in cov.items():
    note = WHY.get(s, "")
    if c["state"] in ("none named", "not read"):
        tail = (f"{docs[s]} documents read; {named[s]} sentences name data centers or large load, " +
                (f"{fig[s]} of them with a MW or GW figure, none of load (each figure's reason in not_taken.csv)" if fig[s] else "none with a MW or GW figure")
                ) if docs[s] else "No document read"
        note = (note + " " if note else "") + tail + "."
    if note:
        out.append(dict(slug=s, note=note))
os.makedirs(os.path.dirname(sys.argv[2]), exist_ok=True)
with open(sys.argv[2], "w", newline="", encoding="utf-8") as f:
    f.write("# Chain 940, Part B: a note for each parent of the coverage sheet that names no load, or stopped filing; written by runs/c940/partb/notes.py from the extract's manifest and the coverage sheet; read by runs/c925/build_table.py.\n")
    w = csv.DictWriter(f, fieldnames=["slug", "note"], lineterminator="\n")
    w.writeheader(); w.writerows(out)
for o in out: print(o["slug"], "|", o["note"][:230])
