"""Reprint the figures of question q610 of chain 920 from q610.csv alone.

Which part of Britain makes the most electricity from renewables?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q610.py [q610.csv]
"""
import csv, os, sys

SPEC = [["argmax", "top_region", "reg"], ["val", "top_mwh_2025", "top"], ["val", "second_mwh_2025", "second"], ["argmax", "second_region", "second"], ["val", "uk_mwh_2025", "uk"], ["share", "top_share_pct", "top_mwh_2025", "uk_mwh_2025"], ["count", "regions", "reg"], ["val", "scotland_mwh_2015", "sco15"], ["val", "scotland_onshore_wind_mwh_2025", "scow"]]
EXPECTED = {"top_region": "scotland", "top_mwh_2025": 39023152.259, "second_mwh_2025": 34840108.308, "second_region": "yorkshire_humber", "uk_mwh_2025": 152909011.524, "top_share_pct": 25.520505214223483, "regions": 12.0, "scotland_mwh_2015": 21717019.101, "scotland_onshore_wind_mwh_2025": 21979770.966}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q610.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
