"""Reprint the figures of question q632 of chain 920 from q632.csv alone.

How much of the UK's power plant capacity is connected to local networks rather than the national grid?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q632.py [q632.csv]
"""
import csv, os, sys

SPEC = [["val", "dist_mw_2011", "dist2011"], ["val", "all_mw_2011", "all2011"], ["val", "trans_mw_2011", "trans2011"], ["share", "dist_share_pct_2011", "dist_mw_2011", "all_mw_2011"], ["val", "dist_mw_2025", "dist2025"], ["val", "all_mw_2025", "all2025"], ["val", "trans_mw_2025", "trans2025"], ["share", "dist_share_pct_2025", "dist_mw_2025", "all_mw_2025"], ["val", "dist_solar_mw_2025", "dsol"], ["share", "dist_solar_share_pct_2025", "dist_solar_mw_2025", "dist_mw_2025"]]
EXPECTED = {"dist_mw_2011": 15040.9721, "all_mw_2011": 95931.0218, "trans_mw_2011": 80890.0497, "dist_share_pct_2011": 15.678944952090564, "dist_mw_2025": 42436.5755, "all_mw_2025": 111103.434, "trans_mw_2025": 68666.8586, "dist_share_pct_2025": 38.19555703381769, "dist_solar_mw_2025": 21331.4937, "dist_solar_share_pct_2025": 50.266765045638515}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q632.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
