"""Reprint the figures of question q175 of chain 920 from q175.csv alone.

Did nuclear power make more electricity than coal this year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q175.py [q175.csv]
"""
import csv, os, sys

SPEC = [["sum", "NUC25", "NUC25"], ["sum", "COW25", "COW25"], ["sum", "WND25", "WND25"], ["sum", "SUN25", "SUN25"], ["sum", "DPV25", "DPV25"], ["sum", "ALL25", "ALL25"], ["pct", "nuc_over_coal25", "NUC25", "COW25"], ["sum", "NUC26", "NUC26"], ["sum", "COW26", "COW26"], ["sum", "WND26", "WND26"], ["sum", "SUN26", "SUN26"], ["sum", "DPV26", "DPV26"], ["sum", "ALL26", "ALL26"], ["pct", "nuc_over_coal26", "NUC26", "COW26"], ["val", "NUC_2026-01", "NUC_2026-01"], ["val", "COW_2026-01", "COW_2026-01"], ["val", "NUC_2026-02", "NUC_2026-02"], ["val", "COW_2026-02", "COW_2026-02"], ["val", "NUC_2026-03", "NUC_2026-03"], ["val", "COW_2026-03", "COW_2026-03"], ["val", "NUC_2026-04", "NUC_2026-04"], ["val", "COW_2026-04", "COW_2026-04"], ["val", "NUC_2026-05", "NUC_2026-05"], ["val", "COW_2026-05", "COW_2026-05"], ["val", "NUC_2026-06", "NUC_2026-06"], ["val", "COW_2026-06", "COW_2026-06"], ["val", "NUC_2026-07", "NUC_2026-07"], ["val", "COW_2026-07", "COW_2026-07"], ["val", "NUC_2026-08", "NUC_2026-08"], ["val", "COW_2026-08", "COW_2026-08"], ["val", "NUC_2026-09", "NUC_2026-09"], ["val", "COW_2026-09", "COW_2026-09"]]
EXPECTED = {"NUC25": 589437167.0, "COW25": 560330386.3199999, "WND25": 335423644.5, "SUN25": 241315773.67, "DPV25": 74002943.62, "ALL25": 3370880290.5299997, "nuc_over_coal25": 5.19457473494529, "NUC26": 595750466.0, "COW26": 522893728.67, "WND26": 367014437.03, "SUN26": 288377155.65999997, "DPV26": 83051073.52, "ALL26": 3468022969.23, "nuc_over_coal26": 13.933373711578811, "NUC_2026-01": 73356381.0, "COW_2026-01": 72396076.47, "NUC_2026-02": 62422722.0, "COW_2026-02": 55695753.63, "NUC_2026-03": 62124180.0, "COW_2026-03": 43696277.72, "NUC_2026-04": 57373010.0, "COW_2026-04": 39660558.15, "NUC_2026-05": 65135591.0, "COW_2026-05": 45048751.59, "NUC_2026-06": 68786110.0, "COW_2026-06": 55534434.6, "NUC_2026-07": 71171673.0, "COW_2026-07": 75639316.79, "NUC_2026-08": 70661112.0, "COW_2026-08": 70937356.58, "NUC_2026-09": 64719687.0, "COW_2026-09": 64285203.14}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q175.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
