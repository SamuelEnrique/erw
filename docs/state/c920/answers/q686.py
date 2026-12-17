"""Reprint the figures of question q686 of chain 920 from q686.csv alone.

How much energy did Texas's batteries sell a day ahead in 2026, against 2025?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q686.py [q686.csv]
"""
import csv, os, sys

SPEC = [["val", "sold_mwh_2025-12", "s2025-12"], ["val", "sold_mwh_2026-01", "s2026-01"], ["val", "sold_mwh_2026-02", "s2026-02"], ["val", "sold_mwh_2026-03", "s2026-03"], ["val", "sold_mwh_2026-04", "s2026-04"], ["val", "sold_mwh_2026-05", "s2026-05"], ["val", "sold_mwh_2026-06", "s2026-06"], ["val", "sold_mwh_2026-07", "s2026-07"], ["val", "sold_mwh_2026-08", "s2026-08"], ["val", "sold_mwh_2026-09", "s2026-09"], ["val", "bought_mwh_2025-12", "b2025-12"], ["val", "bought_mwh_2026-01", "b2026-01"], ["val", "bought_mwh_2026-02", "b2026-02"], ["val", "bought_mwh_2026-03", "b2026-03"], ["val", "bought_mwh_2026-04", "b2026-04"], ["val", "bought_mwh_2026-05", "b2026-05"], ["val", "bought_mwh_2026-06", "b2026-06"], ["val", "bought_mwh_2026-07", "b2026-07"], ["val", "bought_mwh_2026-08", "b2026-08"], ["val", "bought_mwh_2026-09", "b2026-09"], ["argmax", "top_sold_month", "sw"], ["sum", "sold_mwh_jan_aug_2026", "sw"]]
EXPECTED = {"sold_mwh_2025-12": 126494.5, "sold_mwh_2026-01": 181770.8, "sold_mwh_2026-02": 191723.9, "sold_mwh_2026-03": 262066.0, "sold_mwh_2026-04": 234785.7, "sold_mwh_2026-05": 233871.1, "sold_mwh_2026-06": 228516.7, "sold_mwh_2026-07": 280537.3, "sold_mwh_2026-08": 339951.7, "sold_mwh_2026-09": 19782.4, "bought_mwh_2025-12": 107656.7, "bought_mwh_2026-01": 137881.8, "bought_mwh_2026-02": 118648.2, "bought_mwh_2026-03": 133581.3, "bought_mwh_2026-04": 144036.9, "bought_mwh_2026-05": 196592.9, "bought_mwh_2026-06": 178252.2, "bought_mwh_2026-07": 242249.5, "bought_mwh_2026-08": 237543.9, "bought_mwh_2026-09": 15083.2, "top_sold_month": "2026-08", "sold_mwh_jan_aug_2026": 1953223.2}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q686.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
