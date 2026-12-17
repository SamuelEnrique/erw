"""Chain 940 (session 26023, from C940-356): close an eye read after its blind first pass, and print the counts an item
quotes, so that no count is typed by hand.
    python -I runs/c940/close_eye.py EYE_DIR [N=NOTE ...]
Each N=NOTE sets kept row N, and each DN=NOTE dropped sentence N, to its settled verdict with NOTE (the first pass's own verdict is kept in
kept_60_firstpass.csv). The dropped side is dropped_60_blind.csv when the read wrote one, else each sentence's settled
verdict. Reads docs/state/c940/settled_verdicts.csv and settled_dropped.csv; writes EYE_DIR/kept_60.csv and
dropped_60.csv. Prints: the first pass against settled (kept and, when blind, dropped), the kept counts after the full
read with the questions of the not-sure rows, and the dropped counts. No request, no model."""
import collections, csv, os, re, shutil, sys
sys.stdout.reconfigure(encoding="utf-8")
eye = sys.argv[1]
pairs = [a.split("=", 1) for a in sys.argv[2:]]
fix = {k: v for k, v in pairs if not k.startswith("D")}
dfix = {k[1:]: v for k, v in pairs if k.startswith("D")}  # DN=NOTE: dropped sentence N to its settled verdict
S = {r["event_id"]: r for r in csv.DictReader(open("docs/state/c940/settled_verdicts.csv", encoding="utf-8"))}
H = {r["sha1"]: r for r in csv.DictReader(open("docs/state/c940/settled_dropped.csv", encoding="utf-8"))}
K = list(csv.DictReader(open(os.path.join(eye, "kept_60_sample.csv"), encoding="utf-8")))
F = list(csv.DictReader(open(os.path.join(eye, "kept_60_firstpass.csv"), encoding="utf-8")))
same = sum(1 for k, f in zip(K, F) if S[k["event_id"]]["verdict"] == f["verdict"])
out = []
for k, f in zip(K, F):
    r = dict(f)
    if r["n"] in fix:
        r["verdict"], r["note"] = S[k["event_id"]]["verdict"], fix[r["n"]] + f" (first pass: {f['verdict']})"
    elif r["verdict"] != S[k["event_id"]]["verdict"]:
        sys.exit(f"K{r['n']} differs from settled and has no N=NOTE: settled {S[k['event_id']]['verdict']}, first pass {r['verdict']}")
    out.append(r)
with open(os.path.join(eye, "kept_60.csv"), "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["n", "verdict", "note"]); w.writeheader(); w.writerows(out)
D = list(csv.DictReader(open(os.path.join(eye, "dropped_60_sample.csv"), encoding="utf-8")))
new = [i for i, d in enumerate(D, 1) if d["sha1"] not in H]
blind = os.path.join(eye, "dropped_60_blind.csv")
if os.path.exists(blind):
    B = list(csv.DictReader(open(blind, encoding="utf-8")))
    dsame = sum(1 for d, b in zip(D, B) if d["sha1"] in H and H[d["sha1"]]["verdict"] == b["verdict"])
    final = []
    for i, (d, b) in enumerate(zip(D, B), 1):
        r = dict(b)
        if str(i) in dfix:
            r["verdict"], r["note"] = H[d["sha1"]]["verdict"], dfix[str(i)] + f" (blind: {b['verdict']})"
        elif d["sha1"] in H and H[d["sha1"]]["verdict"] != b["verdict"]:
            sys.exit(f"D{i} differs from settled and has no DN=NOTE: settled {H[d['sha1']]['verdict']}, blind {b['verdict']}")
        final.append(r)
    with open(os.path.join(eye, "dropped_60.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["n", "verdict", "note"]); w.writeheader(); w.writerows(final)
    dv = collections.Counter(r["verdict"] for r in final)
else:
    dsame = None
    with open(os.path.join(eye, "dropped_60.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh); w.writerow(["n", "verdict", "note"])
        for i, d in enumerate(D, 1):
            w.writerow([i, H[d["sha1"]]["verdict"] if d["sha1"] in H else "", ""])
    dv = collections.Counter(H[d["sha1"]]["verdict"] for d in D if d["sha1"] in H)
kv = collections.Counter(r["verdict"] for r in out)
q = collections.Counter((re.findall(r"Q\d", r["note"]) or ["no question in the note"])[0] for r in out if r["verdict"] == "not sure")
print(f"kept first pass as settled: {same} of 60; differences: {sorted(fix, key=int)}")
print(f"kept after the full read: right {kv['right']}, known limits {kv['known limits']}, not sure {kv['not sure']} {dict(q)}")
print(f"dropped: new {new}; " + (f"blind as settled {dsame} of 60, differences {sorted(dfix, key=int)}; after the full read " if dsame is not None else "settled verdicts copied; ") + f"{dict(dv)}")
