"""Reprint the figures of question q104 of chain 920 from q104.csv alone.

How many public chargers for electric cars does each state have, and which added the most this year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q104.py [q104.csv]
"""
import csv, os, sys

SPEC = [["sum", "ports25", "p25"], ["sum", "ports24", "p24"], ["diff", "added", "ports25", "ports24"], ["pct", "ports_pct", "ports25", "ports24"], ["count", "places", "p25"], ["sum", "CA_25", "CA_p25"], ["sum", "CA_24", "CA_p24"], ["diff", "CA_added", "CA_25", "CA_24"], ["share", "CA_share25_pct", "CA_25", "ports25"], ["sum", "FL_25", "FL_p25"], ["sum", "FL_24", "FL_p24"], ["diff", "FL_added", "FL_25", "FL_24"], ["share", "FL_share25_pct", "FL_25", "ports25"], ["sum", "TX_25", "TX_p25"], ["sum", "TX_24", "TX_p24"], ["diff", "TX_added", "TX_25", "TX_24"], ["share", "TX_share25_pct", "TX_25", "ports25"], ["sum", "NY_25", "NY_p25"], ["sum", "NY_24", "NY_p24"], ["diff", "NY_added", "NY_25", "NY_24"], ["share", "NY_share25_pct", "NY_25", "ports25"], ["max", "most25", "p25"], ["argmax", "most25_state", "p25"]]
EXPECTED = {"ports25": 271488.0, "ports24": 229320.0, "added": 42168.0, "ports_pct": 18.38827838827839, "places": 51.0, "CA_25": 74599.0, "CA_24": 62740.0, "CA_added": 11859.0, "CA_share25_pct": 27.47782590759076, "FL_25": 15377.0, "FL_24": 12822.0, "FL_added": 2555.0, "FL_share25_pct": 5.663970414898633, "TX_25": 13539.0, "TX_24": 11926.0, "TX_added": 1613.0, "TX_share25_pct": 4.986960749646393, "NY_25": 20363.0, "NY_24": 17716.0, "NY_added": 2647.0, "NY_share25_pct": 7.500515676567657, "most25": 74599.0, "most25_state": "CA"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q104.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
