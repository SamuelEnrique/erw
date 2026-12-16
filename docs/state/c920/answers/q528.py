"""Reprint the figures of question q528 of chain 920 from q528.csv alone.

How does Singapore make its electricity?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q528.py [q528.csv]
"""
import csv, os, sys

SPEC = [["val", "consumption", "cons"], ["val", "households", "households"], ["share", "share_pct_households", "households", "consumption"], ["val", "commerce_and_service_related", "commerce_and_service_related"], ["share", "share_pct_commerce_and_service_related", "commerce_and_service_related", "consumption"], ["val", "industrial_related", "industrial_related"], ["share", "share_pct_industrial_related", "industrial_related", "consumption"], ["val", "transport_related", "transport_related"], ["share", "share_pct_transport_related", "transport_related", "consumption"], ["val", "others", "others"], ["share", "share_pct_others", "others", "consumption"], ["sum", "generation_2025", "gen25"]]
EXPECTED = {"consumption": 57639700.0, "households": 8422300.0, "share_pct_households": 14.61197750855747, "commerce_and_service_related": 23195000.0, "share_pct_commerce_and_service_related": 40.24136142276938, "industrial_related": 22704000.0, "share_pct_industrial_related": 39.389517988469755, "transport_related": 3199800.0, "share_pct_transport_related": 5.551382120309439, "others": 118600.0, "share_pct_others": 0.20576095989396198, "generation_2025": 60410400.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q528.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
