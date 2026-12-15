"""Reprint the figures of question q96 of chain 920 from q96.csv alone.

On how many days of 2026 did California's batteries give more power than its gas plants at the evening peak?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q96.py [q96.csv]
"""
import csv, os, sys

SPEC = [["count", "days26", "bat26"], ["count", "days25", "bat25"], ["count", "win26", "win26"], ["count", "win25", "win25"], ["mean", "bat26_mw", "bat26"], ["mean", "gas26_mw", "gas26"], ["mean", "bat25_mw", "bat25"], ["mean", "gas25_mw", "gas25"], ["max", "bat26_max_mw", "bat26"], ["argmax", "bat26_max_day", "bat26"]]
EXPECTED = {"days26": 343.0, "days25": 345.0, "win26": 198.0, "win25": 130.0, "bat26_mw": 7720.416181341108, "gas26_mw": 7233.973514868804, "bat25_mw": 6345.541304347826, "gas25_mw": 8033.807244347826, "bat26_max_mw": 12680.5, "bat26_max_day": "2026-08-19"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q96.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
