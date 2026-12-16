"""Reprint the figures of question q624 of chain 920 from q624.csv alone.

Which state's industry uses the most energy, and how much of it is natural gas?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q624.py [q624.csv]
"""
import csv, os, sys

SPEC = [["argmax", "top_state", "st24"], ["val", "top_tbtu_2024", "t24"], ["val", "us_tbtu_2024", "us24"], ["share", "top_share_of_us_pct", "top_tbtu_2024", "us_tbtu_2024"], ["val", "top_tbtu_2014", "t14"], ["val", "second_tbtu_2024", "s24"], ["argmax", "second_state", "s24"], ["val", "tng", "tng"], ["val", "tall", "tall"], ["share", "top_gas_spend_share_pct_2024", "tng", "tall"], ["val", "ung", "ung"], ["val", "uall", "uall"], ["share", "us_gas_spend_share_pct_2024", "ung", "uall"]]
EXPECTED = {"top_state": "US-TX", "top_tbtu_2024": 8113.456, "us_tbtu_2024": 31356.63, "top_share_of_us_pct": 25.8747703436243, "top_tbtu_2014": 6254.663, "second_tbtu_2024": 2997.206, "second_state": "US-LA", "tng": 4062000000.0, "tall": 51475400000.0, "top_gas_spend_share_pct_2024": 7.891148004677963, "ung": 39680300000.0, "uall": 230504400000.0, "us_gas_spend_share_pct_2024": 17.214552086641298}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q624.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
