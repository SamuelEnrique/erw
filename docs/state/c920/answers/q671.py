"""Reprint the figures of question q671 of chain 920 from q671.csv alone.

How much of California's electricity came from out of state in the newest year held, against ten years earlier?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q671.py [q671.csv]
"""
import csv, os, sys

SPEC = [["sum", "imports_mwh_2015", "imports_2015"], ["sum", "total_mwh_2015", "total_system_power_2015"], ["share", "imports_share_pct_2015", "imports_mwh_2015", "total_mwh_2015"], ["sum", "nw_mwh_2015", "nw_2015"], ["sum", "sw_mwh_2015", "sw_2015"], ["sum", "imports_mwh_2025", "imports_2025"], ["sum", "total_mwh_2025", "total_system_power_2025"], ["share", "imports_share_pct_2025", "imports_mwh_2025", "total_mwh_2025"], ["sum", "nw_mwh_2025", "nw_2025"], ["sum", "sw_mwh_2025", "sw_2025"]]
EXPECTED = {"imports_mwh_2015": 99212000.0, "total_mwh_2015": 295407000.0, "imports_share_pct_2015": 33.584850731363844, "nw_mwh_2015": 35800000.0, "sw_mwh_2015": 63412000.0, "imports_mwh_2025": 61963000.0, "total_mwh_2025": 267660000.0, "imports_share_pct_2025": 23.149891653590377, "nw_mwh_2025": 19957000.0, "sw_mwh_2025": 42006000.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q671.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
