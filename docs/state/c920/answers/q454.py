"""Reprint the figures of question q454 of chain 920 from q454.csv alone.

Which companies own the most grid batteries in the US?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q454.py [q454.csv]
"""
import csv, os, sys

SPEC = [["val", "us_top5_share_pct", "us_top5_share_pct"], ["val", "us_top10_share_pct", "us_top10_share_pct"], ["val", "us_owners_operating", "us_owners_operating"], ["val", "us_owners_planned", "us_owners_planned"], ["count", "owners_counted", "own"], ["sum", "mw_all", "own"], ["max", "mw_rank1", "own"], ["argmax", "owner_rank1", "own"], ["share", "top1_share", "mw_rank1", "mw_all"]]
EXPECTED = {"us_top5_share_pct": 11.85, "us_top10_share_pct": 17.94, "us_owners_operating": 669.0, "us_owners_planned": 323.0, "owners_counted": 669.0, "mw_all": 56772.2, "mw_rank1": 1988.5, "owner_rank1": "Engie North America", "top1_share": 3.5025945797414937}


def rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        lines = [l for l in f if not l.startswith("#")]
    return list(csv.DictReader(lines))


def compute(rows, spec):
    by = {}
    for r in rows:
        by.setdefault(r["role"], []).append(r)
    f = {}
    for s in spec:
        op, name = s[0], s[1]
        if op in ("sum", "mean", "val", "max", "min", "count", "argmax", "argmin"):
            vals = [float(r["value"]) for r in by[s[2]]]
            if op == "sum": f[name] = sum(vals)
            elif op == "mean": f[name] = sum(vals) / len(vals)
            elif op == "val":
                assert len(vals) == 1, (name, len(vals)); f[name] = vals[0]
            elif op == "max": f[name] = max(vals)
            elif op == "min": f[name] = min(vals)
            elif op == "count": f[name] = len(vals)
            elif op == "argmax":
                f[name] = max(by[s[2]], key=lambda r: float(r["value"]))["label"]
            elif op == "argmin":
                f[name] = min(by[s[2]], key=lambda r: float(r["value"]))["label"]
        elif op == "pct": f[name] = (f[s[2]] / f[s[3]] - 1) * 100
        elif op == "share": f[name] = f[s[2]] / f[s[3]] * 100
        elif op == "diff": f[name] = f[s[2]] - f[s[3]]
        elif op == "ratio": f[name] = f[s[2]] / f[s[3]]
        elif op == "scale": f[name] = f[s[2]] * s[3]
        elif op == "rank":
            key = [float(r["value"]) for r in by[s[2]] if r["label"] == s[3]]
            assert len(key) == 1, (name, s[3])
            f[name] = 1 + sum(1 for r in by[s[2]] if float(r["value"]) < key[0])
        else:
            raise ValueError(op)
    return f


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q454.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
