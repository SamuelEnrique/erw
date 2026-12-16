"""Reprint the figures of question q578 of chain 920 from q578.csv alone.

How much of the energy Canada produces does it send abroad?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q578.py [q578.csv]
"""
import csv, os, sys

SPEC = [["val", "production_mwh_2024", "production2024"], ["val", "exports_mwh_2024", "exports2024"], ["val", "imports_mwh_2024", "imports2024"], ["share", "export_share_pct_2024", "exports_mwh_2024", "production_mwh_2024"], ["val", "production_mwh_2014", "production2014"], ["val", "exports_mwh_2014", "exports2014"], ["val", "imports_mwh_2014", "imports2014"], ["share", "export_share_pct_2014", "exports_mwh_2014", "production_mwh_2014"]]
EXPECTED = {"production_mwh_2024": 6851210277.778, "exports_mwh_2024": 4020753888.889, "imports_mwh_2024": 918282777.778, "export_share_pct_2024": 58.686768116435914, "production_mwh_2014": 5256997500.0, "exports_mwh_2014": 3000301944.444, "imports_mwh_2014": 769136666.667, "export_share_pct_2014": 57.072538924433566}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q578.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
