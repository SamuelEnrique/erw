"""Reprint the figures of question q654 of chain 920 from q654.csv alone.

Did Germany's industry use less electricity after the gas crisis, and has it come back?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q654.py [q654.csv]
"""
import csv, os, sys

SPEC = [["val", "total_mwh_2021", "TOTAL_2021"], ["val", "total_mwh_2022", "TOTAL_2022"], ["val", "total_mwh_2023", "TOTAL_2023"], ["val", "total_mwh_2024", "TOTAL_2024"], ["pct", "pct_2024_on_2021", "total_mwh_2024", "total_mwh_2021"], ["pct", "pct_2024_on_2023", "total_mwh_2024", "total_mwh_2023"], ["val", "c20_2021", "C20_2021"], ["val", "c20_2024", "C20_2024"], ["pct", "chem_pct_2024_on_2021", "c20_2024", "c20_2021"], ["val", "alu_2021", "C2442_2021"], ["val", "alu_2024", "C2442_2024"], ["pct", "alu_pct_2024_on_2021", "alu_2024", "alu_2021"]]
EXPECTED = {"total_mwh_2021": 219328000.0, "total_mwh_2022": 206135000.0, "total_mwh_2023": 190458000.0, "total_mwh_2024": 190603000.0, "pct_2024_on_2021": -13.09682302305223, "pct_2024_on_2023": 0.07613227063183459, "c20_2021": 50462000.0, "c20_2024": 43345000.0, "chem_pct_2024_on_2021": -14.10368197851849, "alu_2021": 9989000.0, "alu_2024": 5140000.0, "alu_pct_2024_on_2021": -48.54339773751126}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q654.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
