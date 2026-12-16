"""Reprint the figures of question q373 of chain 920 from q373.csv alone.

How much taller is a wind turbine built in 2025 than one built in 2005?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q373.py [q373.csv]
"""
import csv, os, sys

SPEC = [["mean", "height_2005", "h2005"], ["mean", "rotor_2005", "r2005"], ["count", "n_2005", "h2005"], ["mean", "height_2015", "h2015"], ["mean", "rotor_2015", "r2015"], ["count", "n_2015", "h2015"], ["mean", "height_2025", "h2025"], ["mean", "rotor_2025", "r2025"], ["count", "n_2025", "h2025"], ["mean", "height_2026", "h2026"], ["mean", "rotor_2026", "r2026"], ["count", "n_2026", "h2026"], ["pct", "height_2025_vs_2005", "height_2025", "height_2005"], ["diff", "height_gain_m", "height_2025", "height_2005"]]
EXPECTED = {"height_2005": 114.72518050541517, "rotor_2005": 80.61823104693141, "n_2005": 1108.0, "height_2015": 133.55528341497552, "rotor_2015": 102.2922323303009, "n_2015": 4287.0, "height_2025": 173.73528645833335, "rotor_2025": 144.40755208333334, "n_2025": 1536.0, "height_2026": 180.0, "rotor_2026": 150.0, "n_2026": 1.0, "height_2025_vs_2005": 51.436054136461195, "height_gain_m": 59.01010595291818}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q373.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
