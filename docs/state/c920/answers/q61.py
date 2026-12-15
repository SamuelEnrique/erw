"""Reprint the figures of question q61 of chain 920 from q61.csv alone.

Does the country use less electricity on New Year's Day than on an ordinary winter day?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q61.py [q61.csv]
"""
import csv, os, sys

SPEC = [["val", "nyd26_mwh", "nyd26"], ["mean", "thu26_mean_mwh", "thu26"], ["pct", "nyd26_vs_thu_pct", "nyd26_mwh", "thu26_mean_mwh"], ["rank", "nyd26_rank_in_jan", "jan26", "2026-01-01"], ["count", "jan26_days", "jan26"], ["argmin", "jan26_lowest_day", "jan26"], ["val", "nyd25_mwh", "nyd25"], ["mean", "wed25_mean_mwh", "wed25"], ["pct", "nyd25_vs_wed_pct", "nyd25_mwh", "wed25_mean_mwh"]]
EXPECTED = {"nyd26_mwh": 11459648.0, "thu26_mean_mwh": 12456470.5, "nyd26_vs_thu_pct": -8.0024474027374, "nyd26_rank_in_jan": 9.0, "jan26_days": 31.0, "jan26_lowest_day": "2026-01-10", "nyd25_mwh": 10627495.0, "wed25_mean_mwh": 13265874.5, "nyd25_vs_wed_pct": -19.888470224861543}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q61.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
