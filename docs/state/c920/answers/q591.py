"""Reprint the figures of question q591 of chain 920 from q591.csv alone.

Is the electricity Brazil's homes use growing faster than its industry's?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q591.py [q591.csv]
"""
import csv, os, sys

SPEC = [["sum", "residencial_mwh_2025", "residencial_2025"], ["sum", "residencial_mwh_2015", "residencial_2015"], ["sum", "residencial_mwh_2011", "residencial_2011"], ["pct", "residencial_growth_pct_2015_2025", "residencial_mwh_2025", "residencial_mwh_2015"], ["pct", "residencial_growth_pct_2011_2025", "residencial_mwh_2025", "residencial_mwh_2011"], ["sum", "industrial_mwh_2025", "industrial_2025"], ["sum", "industrial_mwh_2015", "industrial_2015"], ["sum", "industrial_mwh_2011", "industrial_2011"], ["pct", "industrial_growth_pct_2015_2025", "industrial_mwh_2025", "industrial_mwh_2015"], ["pct", "industrial_growth_pct_2011_2025", "industrial_mwh_2025", "industrial_mwh_2011"]]
EXPECTED = {"residencial_mwh_2025": 179648306.343, "residencial_mwh_2015": 131189768.07, "residencial_mwh_2011": 111970666.0, "residencial_growth_pct_2015_2025": 36.937742162287826, "residencial_growth_pct_2011_2025": 60.442295076640875, "industrial_mwh_2025": 199340898.985, "industrial_mwh_2015": 169720724.382, "industrial_mwh_2011": 183575548.0, "industrial_growth_pct_2015_2025": 17.452302723108936, "industrial_growth_pct_2011_2025": 8.587936223946357}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q591.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
