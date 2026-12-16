"""Reprint the figures of question q555 of chain 920 from q555.csv alone.

Which state processes the most natural gas, and how has it changed?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q555.py [q555.csv]
"""
import csv, os, sys

SPEC = [["argmax", "top_state_2024", "p2024"], ["max", "top_mmcf_2024", "p2024"], ["sum", "states_sum_mmcf_2024", "p2024"], ["val", "_tx2024", "tx2024"], ["share", "tx_share_pct_2024", "_tx2024", "states_sum_mmcf_2024"], ["argmax", "top_state_2014", "p2014"], ["max", "top_mmcf_2014", "p2014"], ["sum", "states_sum_mmcf_2014", "p2014"], ["val", "_tx2014", "tx2014"], ["share", "tx_share_pct_2014", "_tx2014", "states_sum_mmcf_2014"]]
EXPECTED = {"top_state_2024": "TX", "top_mmcf_2024": 11125620.0, "states_sum_mmcf_2024": 26545637.0, "_tx2024": 11125620.0, "tx_share_pct_2024": 41.91129412339964, "top_state_2014": "TX", "top_mmcf_2014": 6834017.0, "states_sum_mmcf_2014": 18753838.0, "_tx2014": 6834017.0, "tx_share_pct_2014": 36.44063151233364}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q555.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
