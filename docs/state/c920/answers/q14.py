"""Reprint the figures of question q14 of chain 920 from q14.csv alone.

How much more does a household pay for a kilowatt-hour than a year ago, nationally?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q14.py [q14.csv]
"""
import csv, os, sys

SPEC = [["sum", "US_pq25", "US_pq25"], ["sum", "US_q25", "US_q25"], ["sum", "US_pq26", "US_pq26"], ["sum", "US_q26", "US_q26"], ["ratio", "US_p25", "US_pq25", "US_q25"], ["ratio", "US_p26", "US_pq26", "US_q26"], ["pct", "US_pct", "US_p26", "US_p25"], ["scale", "US_c25", "US_p25", 0.1], ["scale", "US_c26", "US_p26", 0.1], ["diff", "US_cents_more", "US_c26", "US_c25"]]
EXPECTED = {"US_pq25": 202180552955.405, "US_q25": 1179674807.15, "US_pq26": 219115898423.23398, "US_q26": 1204880777.0, "US_p25": 171.38668362669966, "US_p26": 181.85691282153635, "US_pct": 6.109126434607992, "US_c25": 17.138668362669968, "US_c26": 18.185691282153638, "US_cents_more": 1.0470229194836698}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q14.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
