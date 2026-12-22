#!/usr/bin/env python3
"""Chain 995, part A: count the tallies of chain 975's verdicts (docs/state/c995/tally/*.json).

Each tally was written by an agent that read one niche's verdicts under docs/state/c995/tally_brief.md. This prints
the counts the judgment page quotes. Usage: python docs/state/c995/tally_count.py   (standard library only)"""
import collections
import glob
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
CLASSES = {"A": "wrong fact", "B": "left on a cited page", "C": "missing from outside", "D": "chart", "E": "misread",
           "F": "contradiction", "G": "repetition", "H": "prose", "I": "no synthesis", "J": "structure",
           "K": "forbidden", "L": "scope", "M": "generic questions", "N": "other"}
# what kind of work would have prevented the fault: the store (a fact absent or wrong in it), the page's composition
# (how facts are chosen, framed, joined and worded), or neither
ROOT = {"A": "store", "B": "store", "C": "store", "D": "composition", "E": "composition", "F": "composition",
        "G": "composition", "H": "composition", "I": "composition", "J": "composition", "K": "other", "L": "composition",
        "M": "composition", "N": "other"}


def main():
    vs = []
    for p in sorted(glob.glob(os.path.join(HERE, "tally", "*.json"))):
        with open(p, encoding="utf-8") as f:
            d = json.load(f)
        for v in d["verdicts"]:
            v["niche"] = d["niche"]
            vs.append(v)
    print(f"verdicts: {len(vs)} in {len({v['niche'] for v in vs})} niches")
    sc = [float(v["score"]) for v in vs]
    print("scores: min", min(sc), "max", max(sc), "mean", round(sum(sc) / len(sc), 2), "| 8 or more:", sum(s >= 8 for s in sc),
          "| 7 or more:", sum(s >= 7 for s in sc), "| SHOW:", sum(v["decision"] == "SHOW" for v in vs))
    print("\nby try: readings, mean score, faults a reading, share of faults that repeat an earlier try")
    by = collections.defaultdict(list)
    for v in vs:
        by[int(v["try"])].append(v)
    for t in sorted(by):
        fs = [f for v in by[t] for f in v["faults"]]
        rep = sum(bool(f.get("repeat_of_earlier_try")) for f in fs)
        print(f"  try {t}: {len(by[t]):3d} readings, mean {sum(float(v['score']) for v in by[t]) / len(by[t]):.2f}, "
              f"{len(fs) / len(by[t]):.1f} faults a reading, {100 * rep / max(1, len(fs)):.0f}% repeats")
    print("\nbar lines failed (of all readings):")
    for k in "1234567":
        n = sum(v["bar"].get(k) == "fail" for v in vs)
        last = [v for v in vs if int(v["try"]) >= 5]
        print(f"  line {k}: {n} of {len(vs)}; in tries 5 and 6: {sum(v['bar'].get(k) == 'fail' for v in last)} of {len(last)}")

    def table(sel, label):
        fs = [f for v in sel for f in v["faults"]]
        c = collections.Counter(f["class"] for f in fs)
        print(f"\nfault classes, {label}: {len(fs)} faults in {len(sel)} readings")
        for k, n in c.most_common():
            print(f"  {k} {CLASSES.get(k, '?'):24s} {n:4d}  {100 * n / len(fs):4.0f}%")
        r = collections.Counter(ROOT.get(f["class"], "other") for f in fs)
        print("  by root:", {k: f"{n} ({100 * n / len(fs):.0f}%)" for k, n in r.most_common()})
        s = collections.Counter(f["serious"] for f in fs)
        print("  by seriousness:", dict(s.most_common()))
        b = [f for f in fs if f["serious"] == "blocks"]
        print("  blocking faults by root:", dict(collections.Counter(ROOT.get(f["class"], "other") for f in b).most_common()),
              "| by class:", dict(collections.Counter(f["class"] for f in b).most_common()))
        print("  by part blamed:", dict(collections.Counter(f["part"] for f in fs).most_common()))
        return fs

    table(vs, "all tries")
    table([v for v in vs if int(v["try"]) <= 3], "tries 1 to 3")
    last = [v for v in vs if int(v["try"]) >= 5]
    table(last, "tries 5 and 6")
    final = {}
    for v in vs:
        k = (v["niche"], v["reader"])
        if k not in final or int(v["try"]) > int(final[k]["try"]):
            final[k] = v
    fin = list(final.values())
    fs = table(fin, "each niche's last try")
    new = [f for f in fs if not f.get("repeat_of_earlier_try")]
    print(f"  new in the last try (named in no earlier try): {len(new)} of {len(fs)} ({100 * len(new) / len(fs):.0f}%)")
    print("  new ones by root:", dict(collections.Counter(ROOT.get(f["class"], "other") for f in new).most_common()))

    print("\nrows in each niche's last try (company and capital rows the readers marked):")
    tot = collections.Counter()
    for v in fin:
        for k, n in (v.get("rows") or {}).items():
            if isinstance(n, (int, float)):
                tot[k] += n
    print(" ", dict(tot))
    right = tot["company_right"] + tot["capital_right"]
    wrong = tot["company_wrong"] + tot["capital_wrong"]
    unv = tot["company_unverified"] + tot["capital_unverified"]
    print(f"  right {right}, wrong {wrong}, could not verify {unv}: {100 * wrong / max(1, right + wrong + unv):.1f}% wrong")

    for sel, label in ((vs, "all readings"), (fin, "each niche's last try")):
        w = collections.Counter(x["kind"] for v in sel for x in v.get("wants", []))
        n = sum(w.values())
        print(f"\nwhat a principal would still want, {label}: {n} wants")
        for k, c in w.most_common():
            print(f"  {k:12s} {c:4d}  {100 * c / n:4.0f}%")

    print("\nlast try of each niche: score, faults, and how many are of the store")
    for nk in sorted({v["niche"] for v in fin}):
        for v in sorted((x for x in fin if x["niche"] == nk), key=lambda x: x["reader"]):
            c = collections.Counter(ROOT.get(f["class"], "other") for f in v["faults"])
            print(f"  {nk:10s} t{v['try']}{v['reader']}  {v['score']:>4}  {v['decision']:8s} faults {len(v['faults']):2d}  store {c['store']:2d}  composition {c['composition']:2d}  other {c['other']:2d}")


if __name__ == "__main__":
    main()
