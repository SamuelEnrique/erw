"""Reprint the figures of question q558 of chain 920 from q558.csv alone.

How many renewable fuel credits were made last year, and for which fuels?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q558.py [q558.csv]
"""
import csv, os, sys

SPEC = [["sum", "rins_2025", "r2025"], ["sum", "rins_d3_2025", "d3_2025"], ["share", "share_d3_2025", "rins_d3_2025", "rins_2025"], ["sum", "rins_d4_2025", "d4_2025"], ["share", "share_d4_2025", "rins_d4_2025", "rins_2025"], ["sum", "rins_d5_2025", "d5_2025"], ["share", "share_d5_2025", "rins_d5_2025", "rins_2025"], ["sum", "rins_d6_2025", "d6_2025"], ["share", "share_d6_2025", "rins_d6_2025", "rins_2025"], ["sum", "rins_d7_2025", "d7_2025"], ["share", "share_d7_2025", "rins_d7_2025", "rins_2025"], ["sum", "rins_2020", "r2020"], ["sum", "rins_d3_2020", "d3_2020"], ["share", "share_d3_2020", "rins_d3_2020", "rins_2020"], ["sum", "rins_d4_2020", "d4_2020"], ["share", "share_d4_2020", "rins_d4_2020", "rins_2020"], ["sum", "rins_d5_2020", "d5_2020"], ["share", "share_d5_2020", "rins_d5_2020", "rins_2020"], ["sum", "rins_d6_2020", "d6_2020"], ["share", "share_d6_2020", "rins_d6_2020", "rins_2020"], ["sum", "rins_d7_2020", "d7_2020"], ["share", "share_d7_2020", "rins_d7_2020", "rins_2020"], ["pct", "change_pct", "rins_2025", "rins_2020"]]
EXPECTED = {"rins_2025": 23371569525.0, "rins_d3_2025": 1290976604.0, "share_d3_2025": 5.523705212091442, "rins_d4_2025": 7134715314.0, "share_d4_2025": 30.52732640128498, "rins_d5_2025": 279164572.0, "share_d5_2025": 1.1944622362712287, "rins_d6_2025": 14666476245.0, "share_d6_2025": 62.753492996316005, "rins_d7_2025": 236790.0, "share_d7_2025": 0.0010131540363462175, "rins_2020": 18318285501.0, "rins_d3_2020": 505872211.0, "share_d3_2020": 2.761569640195772, "rins_d4_2020": 4490241528.0, "share_d4_2020": 24.51234602580507, "rins_d5_2020": 335236581.0, "share_d5_2020": 1.830065269927687, "rins_d6_2020": 12986879289.0, "share_d6_2020": 70.8957139481806, "rins_d7_2020": 55892.0, "share_d7_2020": 0.0003051158908782639, "change_pct": 27.586009748151042}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q558.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
