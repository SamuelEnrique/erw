"""Reprint the figures of question q503 of chain 920 from q503.csv alone.

How much natural gas do America's cars, buses and trucks run on?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q503.py [q503.csv]
"""
import csv, os, sys

SPEC = [["val", "vehicle_mmcf_2024", "vehicle_2024"], ["val", "delivered_mmcf_2024", "delivered_2024"], ["share", "vehicle_share_pct_2024", "vehicle_mmcf_2024", "delivered_mmcf_2024"], ["val", "vehicle_mmcf_2014", "vehicle_2014"], ["val", "delivered_mmcf_2014", "delivered_2014"], ["share", "vehicle_share_pct_2014", "vehicle_mmcf_2014", "delivered_mmcf_2014"], ["pct", "vehicle_change", "vehicle_mmcf_2024", "vehicle_mmcf_2014"]]
EXPECTED = {"vehicle_mmcf_2024": 63626.0, "delivered_mmcf_2024": 29826721.0, "vehicle_share_pct_2024": 0.21331878888061478, "vehicle_mmcf_2014": 35282.0, "delivered_mmcf_2014": 24381082.0, "vehicle_share_pct_2014": 0.14471055878488084, "vehicle_change": 80.3355818831132}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q503.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
