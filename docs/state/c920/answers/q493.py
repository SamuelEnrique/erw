"""Reprint the figures of question q493 of chain 920 from q493.csv alone.

How much of Canada's electricity comes from dams, and did it fall this year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q493.py [q493.csv]
"""
import csv, os, sys

SPEC = [["sum", "hydro_mwh_2026", "hydro_2026"], ["sum", "total_mwh_2026", "total_2026"], ["share", "hydro_share_pct_2026", "hydro_mwh_2026", "total_mwh_2026"], ["sum", "hydro_mwh_2025", "hydro_2025"], ["sum", "total_mwh_2025", "total_2025"], ["share", "hydro_share_pct_2025", "hydro_mwh_2025", "total_mwh_2025"], ["sum", "hydro_mwh_2024", "hydro_2024"], ["sum", "total_mwh_2024", "total_2024"], ["share", "hydro_share_pct_2024", "hydro_mwh_2024", "total_mwh_2024"], ["pct", "hydro_change_26_25", "hydro_mwh_2026", "hydro_mwh_2025"]]
EXPECTED = {"hydro_mwh_2026": 217840409.0, "total_mwh_2026": 383334328.0, "hydro_share_pct_2026": 56.82778532685964, "hydro_mwh_2025": 210819116.0, "total_mwh_2025": 373934536.0, "hydro_share_pct_2025": 56.37861596180568, "hydro_mwh_2024": 202998458.0, "total_mwh_2024": 355865288.0, "hydro_share_pct_2024": 57.043624327866446, "hydro_change_26_25": 3.330482137113222}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q493.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
