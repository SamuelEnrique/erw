"""Reprint the figures of question q576 of chain 920 from q576.csv alone.

Which oil field sends the most crude oil to the European Union?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q576.py [q576.csv]
"""
import csv, os, sys

SPEC = [["sum", "top_kbbl_2025", "top2025"], ["sum", "second_kbbl_2025", "sec2025"], ["sum", "total_kbbl_2025", "tot2025"], ["share", "top_share_pct_2025", "top_kbbl_2025", "total_kbbl_2025"], ["sum", "_un2025", "un2025"], ["share", "unnamed_share_pct_2025", "_un2025", "total_kbbl_2025"], ["sum", "top_kbbl_2021", "top2021"], ["sum", "second_kbbl_2021", "sec2021"], ["sum", "total_kbbl_2021", "tot2021"], ["share", "top_share_pct_2021", "top_kbbl_2021", "total_kbbl_2021"], ["sum", "_un2021", "un2021"], ["share", "unnamed_share_pct_2021", "_un2021", "total_kbbl_2021"], ["count", "months_2025", "tot2025"], ["count", "months_2021", "tot2021"], ["sum", "top_kbbl_2025_months_of_2021", "top2025m"], ["sum", "total_kbbl_2025_months_of_2021", "tot2025m"], ["share", "top_share_pct_2025_months_of_2021", "top_kbbl_2025_months_of_2021", "total_kbbl_2025_months_of_2021"]]
EXPECTED = {"top_kbbl_2025": 435433.05, "second_kbbl_2025": 386056.904, "total_kbbl_2025": 3703240.816, "top_share_pct_2025": 11.758161881309313, "_un2025": 238444.752, "unnamed_share_pct_2025": 6.4388130247914175, "top_kbbl_2021": 396161.032, "second_kbbl_2021": 219591.24599999998, "total_kbbl_2021": 2976820.202, "top_share_pct_2021": 13.30819482257733, "_un2021": 651257.769, "unnamed_share_pct_2021": 21.877631996801398, "months_2025": 12.0, "months_2021": 11.0, "top_kbbl_2025_months_of_2021": 401409.99, "total_kbbl_2025_months_of_2021": 3389933.769, "top_share_pct_2025_months_of_2021": 11.841233999046901}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q576.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
