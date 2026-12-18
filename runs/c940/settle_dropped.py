"""Chain 940 (C940-321): one settled verdict for every dropped sentence an eye read drew.

Each eye read wrote dropped_60.csv beside its draw (dropped_60_sample.csv, which names the
sentence by the sha1 of its text). Reads of the same sentence on different tables can differ:
a sentence a mend made a row of was "wrong" before the mend and "right" after it, and some
readers judged one figure of a sentence and others another. This settles each sentence:

  1. a hand entry (HAND below) wins: the Known limits list's own kinds, and Q7's default;
  2. otherwise the newest read's verdict (reads are numbered in order; a read after a mend
     reads the table as it stands); a sentence whose newest read found a fault ("wrong",
     "not right") and which gives a row on the table named (default table138) is "mended":
     a sentence that gives a row is no longer drawn as dropped, so no later read could see it;
     any other sentence that gives a row on that table now is "a row now" (its row is read
     with the kept rows).

Reads with a blank verdict (eye reads 16 and 20 read kept rows only) are not counted.
Writes docs/state/c940/settled_dropped.csv and prints the counts, and every sentence whose
reads disagree, with its settled verdict and basis. Exit 0.
"""
import csv
import glob
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "docs", "state", "c940", "settled_dropped.csv")

KL_Q7 = ("listed, and Q7's default (a Known limit): Fortis's report of a sister company that files its own reports "
         "(TEP's 600 MW and 500 to 700 MW, ITC's Big Cedar 800 MW phases, 1,600 MW and substation of 300 MW; C940-194, C940-215)")
HAND = [
    ("known limits", KL_Q7, "244b47b76e526db9 e4131abcb1922f88 637f5f12e4777512 b59f42d80b6d2ccb f9c71f844631c95f "
                            "63b63d428b0a33eb 823d5d2dae4b3585 1764582dc573365b c25ec62a47fe3f60"),
    ("right", "Fortis's report of TEP's ~300 MW agreement: a row from TEP's own filings, so nothing is missing",
     "09cc8106480ea2df a0f7d2dde571fcee 041491acdf7d497e d0f5314a9cf5818e 92fed4792aebdabf"),
    ("known limits", "listed: ConEd's list of commercial customers, Etihad Park's 6 to 50 MW left out for no load word "
                     "(the sentence's other figure, 20 MW of fast-charging capacity, is rightly not load)", "015f48a7653b27b4"),
    ("known limits", "listed: PG&E's deck of 24 April 2025, outside chain 900's table; its March 2025 figures stand "
                     "from the July 2025 deck's earlier column (C940-222)", "c9203ba60dfac3ff"),
    ("known limits", "listed: PSE&G's slides of 5 August 2025 run two columns together, so the 9,400 MW is dropped "
                     "there; the release of the same day gives it as a row (C940-291)", "2839572435729aa4"),
]


def eye_number(name):
    m = re.match(r"eye(\d*)$", name)
    return int(m.group(1)) if m and m.group(1) else 0


def reads():
    out = defaultdict(list)
    meta = {}
    for d in sorted(glob.glob(os.path.join(ROOT, "runs", "c940", "eye*", ""))):
        e = os.path.basename(os.path.dirname(d))
        dv = os.path.join(d, "dropped_60.csv")
        ds = os.path.join(d, "dropped_60_sample.csv")
        if not os.path.exists(dv):
            continue
        V = list(csv.DictReader(open(dv, encoding="utf-8")))
        if V and "sha1" in V[0]:
            rows = V
        elif os.path.exists(ds):
            S = list(csv.DictReader(open(ds, encoding="utf-8")))
            if len(S) != len(V):
                print("skipped, lengths differ:", e)
                continue
            rows = [dict(s, verdict=v["verdict"], note=v.get("note", "")) for s, v in zip(S, V)]
        else:
            continue
        for r in rows:
            if not (r.get("verdict") or "").strip():
                continue
            out[r["sha1"]].append((eye_number(e), e, r["verdict"].strip(), (r.get("note") or "").strip()))
            meta[r["sha1"]] = (r.get("slug", ""), r.get("filed", ""), r.get("doc_url", ""))
    return out, meta


def main():
    table = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "runs", "c940", "table138")
    tf = os.path.join(table, "large_load_utility_filings.csv")
    rowed = {r["x_sentence_sha1"] for r in csv.DictReader(l for l in open(tf, encoding="utf-8") if not l.startswith("#"))}
    by, meta = reads()
    hand = {}
    for verdict, basis, ids in HAND:
        for i in ids.split():
            hand[i] = (verdict, basis)
    used = set()
    rows = []
    for sha, rs in by.items():
        rs.sort()
        h = next((hand[k] for k in hand if sha.startswith(k)), None)
        if h:
            used.update(k for k in hand if sha.startswith(k))
            verdict, basis = h[0], "settled by hand: " + h[1]
        else:
            verdict = rs[-1][2]
            basis = "the newest read (%s)" % rs[-1][1]
            if verdict in ("wrong", "not right", "not judged"):
                if sha in rowed:
                    verdict, basis = "mended", basis + ", %s; the sentence gives a row on %s" % (rs[-1][2], os.path.basename(table))
                else:
                    basis += "; the sentence gives no row on %s" % os.path.basename(table)
            elif sha in rowed:
                verdict = "a row now"
                basis += ", %s on an earlier table; the sentence gives a row on %s, read with the kept rows" % (rs[-1][2], os.path.basename(table))
        slug, filed, url = meta[sha]
        rows.append({"sha1": sha, "slug": slug, "filed": filed, "doc_url": url, "verdict": verdict, "basis": basis,
                     "reads": "; ".join("%s:%s" % (e, v) for _, e, v, _ in rs)})
    missing = [k for k in hand if k not in used]
    if missing:
        print("hand entries that match no drawn sentence:", missing)
    rows.sort(key=lambda r: (r["slug"], r["filed"], r["sha1"]))
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["sha1", "slug", "filed", "doc_url", "verdict", "basis", "reads"])
        w.writeheader()
        w.writerows(rows)
    c = Counter(r["verdict"] for r in rows)
    print("dropped sentences drawn and read: %d; reads %d; settled %s" % (len(rows), sum(len(v) for v in by.values()), dict(c)))
    for r in rows:
        vs = {x.split(":", 1)[1] for x in r["reads"].split("; ")}
        if len(vs) > 1 or r["verdict"] not in vs:
            print("  %s %s %s -> %s | %s | %s" % (r["sha1"][:16], r["slug"], r["filed"], r["verdict"], r["basis"][:110], r["reads"][:160]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
