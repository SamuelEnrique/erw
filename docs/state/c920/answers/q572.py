"""Reprint the figures of question q572 of chain 920 from q572.csv alone.

How much of Belgium's electricity came from its nuclear plants this year, against five years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q572.py [q572.csv]
"""
import csv, os, sys

SPEC = [["sum", "nuclear_mwh_q1_2026", "n2026"], ["sum", "load_mwh_q1_2026", "l2026"], ["share", "nuclear_share_q1_pct_2026", "nuclear_mwh_q1_2026", "load_mwh_q1_2026"], ["count", "nuclear_hours_q1_2026", "n2026"], ["count", "load_hours_q1_2026", "l2026"], ["sum", "nuclear_mwh_q1_2021", "n2021"], ["sum", "load_mwh_q1_2021", "l2021"], ["share", "nuclear_share_q1_pct_2021", "nuclear_mwh_q1_2021", "load_mwh_q1_2021"], ["count", "nuclear_hours_q1_2021", "n2021"], ["count", "load_hours_q1_2021", "l2021"], ["sum", "nuclear_mwh_year_2025", "N2025"], ["sum", "_load_year_2025", "L2025"], ["share", "nuclear_share_year_pct_2025", "nuclear_mwh_year_2025", "_load_year_2025"], ["sum", "nuclear_mwh_year_2021", "N2021"], ["sum", "_load_year_2021", "L2021"], ["share", "nuclear_share_year_pct_2021", "nuclear_mwh_year_2021", "_load_year_2021"], ["pct", "q1_change_pct", "nuclear_mwh_q1_2026", "nuclear_mwh_q1_2021"]]
EXPECTED = {"nuclear_mwh_q1_2026": 4470420.4, "load_mwh_q1_2026": 22087657.3, "nuclear_share_q1_pct_2026": 20.239450201900773, "nuclear_hours_q1_2026": 2160.0, "load_hours_q1_2026": 2160.0, "nuclear_mwh_q1_2021": 12305475.4, "load_mwh_q1_2021": 22439532.1, "nuclear_share_q1_pct_2021": 54.83837784656838, "nuclear_hours_q1_2021": 2160.0, "load_hours_q1_2021": 2160.0, "nuclear_mwh_year_2025": 22627171.9, "_load_year_2025": 80232663.3, "nuclear_share_year_pct_2025": 28.20194540394872, "nuclear_mwh_year_2021": 47963440.6, "_load_year_2021": 84499090.1, "nuclear_share_year_pct_2021": 56.76207938243824, "q1_change_pct": -63.67129058662779}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q572.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
