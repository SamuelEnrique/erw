"""Reprint the figures of question q428 of chain 920 from q428.csv alone.

In how many hours of this year did Denmark's wind make more electricity than all of Denmark used?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q428.py [q428.csv]
"""
import csv, os, sys

SPEC = [["sum", "wsum_2025", "w2025"], ["sum", "csum_2025", "c2025"], ["share", "wind_share_2025", "wsum_2025", "csum_2025"], ["count", "hours_2025", "ok2025"], ["sum", "wsum_2026", "w2026"], ["sum", "csum_2026", "c2026"], ["share", "wind_share_2026", "wsum_2026", "csum_2026"], ["count", "hours_2026", "ok2026"], ["count", "hours_2025_same", "oks2025"]]
EXPECTED = {"wsum_2025": 19088515.917944, "csum_2025": 40513062.54402, "wind_share_2025": 47.11694134997354, "hours_2025": 588.0, "wsum_2026": 16391256.074127, "csum_2026": 33535250.172303002, "wind_share_2026": 48.87769135434884, "hours_2026": 575.0, "hours_2025_same": 429.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q428.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
