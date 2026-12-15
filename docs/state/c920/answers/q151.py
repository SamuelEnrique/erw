"""Reprint the figures of question q151 of chain 920 from q151.csv alone.

Did Virginia's businesses (data centers among them) buy more electricity this year than last, against the country's?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q151.py [q151.csv]
"""
import csv, os, sys

SPEC = [["sum", "va26", "va2026"], ["sum", "va25", "va2025"], ["pct", "va_pct", "va26", "va25"], ["sum", "us26", "us2026"], ["sum", "us25", "us2025"], ["pct", "us_pct", "us26", "us25"], ["sum", "vr26", "vr2026"], ["sum", "vr25", "vr2025"], ["pct", "vr_pct", "vr26", "vr25"], ["sum", "vall26", "vall2026"], ["sum", "vall25", "vall2025"], ["pct", "vall_pct", "vall26", "vall25"], ["share", "va_share_us", "va26", "us26"], ["share", "com_share_va", "va26", "vall26"], ["diff", "va_add", "va26", "va25"], ["diff", "us_add", "us26", "us25"], ["share", "va_of_us_add", "va_add", "us_add"]]
EXPECTED = {"va26": 67870712.75999999, "va25": 65441740.03, "va_pct": 3.7116567024142233, "us26": 1184249966.17, "us25": 1138238511.93, "us_pct": 4.0423385571432435, "vr26": 36987917.48, "vr25": 36057042.410000004, "vr_pct": 2.5816733924405977, "vall26": 115115315.53999999, "vall25": 111943551.5, "vall_pct": 2.8333602047635464, "va_share_us": 5.731113759665254, "com_share_va": 58.95889043227827, "va_add": 2428972.7299999893, "us_add": 46011454.24000001, "va_of_us_add": 5.2790609862714675}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q151.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
