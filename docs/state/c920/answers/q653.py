"""Reprint the figures of question q653 of chain 920 from q653.csv alone.

Does Austria bring in more electricity than it sends out, and how has that changed in twenty years?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q653.py [q653.csv]
"""
import csv, os, sys

SPEC = [["val", "ex2004", "ex2004"], ["val", "im2004", "im2004"], ["diff", "net_exports_mwh_2004", "ex2004", "im2004"], ["val", "ex2023", "ex2023"], ["val", "im2023", "im2023"], ["diff", "net_exports_mwh_2023", "ex2023", "im2023"], ["val", "ex2024", "ex2024"], ["val", "im2024", "im2024"], ["diff", "net_exports_mwh_2024", "ex2024", "im2024"], ["scale", "imports_mwh_2024", "im2024", 1], ["scale", "exports_mwh_2024", "ex2024", 1]]
EXPECTED = {"ex2004": 13548269.552, "im2004": 16628570.049, "net_exports_mwh_2004": -3080300.4970000014, "ex2023": 21621980.325, "im2023": 21550340.514, "net_exports_mwh_2023": 71639.81100000069, "ex2024": 25702784.297, "im2024": 18922952.203, "net_exports_mwh_2024": 6779832.093999997, "imports_mwh_2024": 18922952.203, "exports_mwh_2024": 25702784.297}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q653.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
