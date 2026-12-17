"""Reprint the figures of question q487 of chain 920 from q487.csv alone.

Which state digs the most coal, and what share of the country's coal is it?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q487.py [q487.csv]
"""
import csv, os, sys

SPEC = [["sum", "us_tons_2024", "st_2024"], ["val", "wy_tons_2024", "wy_2024"], ["val", "wv_tons_2024", "wv_2024"], ["val", "ky_tons_2024", "ky_2024"], ["share", "wy_share_pct_2024", "wy_tons_2024", "us_tons_2024"], ["argmax", "top_2024", "st_2024"], ["val", "us_row_tons_2024", "usrow_2024"], ["sum", "us_tons_2001", "st_2001"], ["val", "wy_tons_2001", "wy_2001"], ["val", "wv_tons_2001", "wv_2001"], ["val", "ky_tons_2001", "ky_2001"], ["share", "wy_share_pct_2001", "wy_tons_2001", "us_tons_2001"], ["argmax", "top_2001", "st_2001"], ["val", "us_row_tons_2001", "usrow_2001"]]
EXPECTED = {"us_tons_2024": 511955947.0, "wy_tons_2024": 190730914.0, "wv_tons_2024": 79532981.0, "ky_tons_2024": 24308599.0, "wy_share_pct_2024": 37.255337127668916, "top_2024": "WY", "us_row_tons_2024": 512540324.0, "us_tons_2001": 1125934920.0, "wy_tons_2001": 368749172.0, "wv_tons_2001": 162415815.0, "ky_tons_2001": 133834374.0, "wy_share_pct_2001": 32.75048721288438, "top_2001": "WY", "us_row_tons_2001": 1127688806.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q487.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
