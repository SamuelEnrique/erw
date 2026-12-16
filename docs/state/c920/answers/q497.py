"""Reprint the figures of question q497 of chain 920 from q497.csv alone.

How many American homes buy their electricity from a company other than their utility?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q497.py [q497.csv]
"""
import csv, os, sys

SPEC = [["sum", "part_A_2025", "part_A_2025"], ["sum", "part_B_2025", "part_B_2025"], ["sum", "part_C_2025", "part_C_2025"], ["sum", "part_D_2025", "part_D_2025"], ["sum", "sup_homes_2025", "sup_2025"], ["sum", "all_homes_2025", "homes_2025"], ["share", "supplier_share_pct_2025", "sup_homes_2025", "all_homes_2025"], ["sum", "part_A_2015", "part_A_2015"], ["sum", "part_B_2015", "part_B_2015"], ["sum", "part_C_2015", "part_C_2015"], ["sum", "part_D_2015", "part_D_2015"], ["sum", "sup_homes_2015", "sup_2015"], ["sum", "all_homes_2015", "homes_2015"], ["share", "supplier_share_pct_2015", "sup_homes_2015", "all_homes_2015"]]
EXPECTED = {"part_A_2025": 121962043.0, "part_B_2025": 13927016.0, "part_C_2025": 14644612.0, "part_D_2025": 7085894.0, "sup_homes_2025": 21012910.0, "all_homes_2025": 142974953.0, "supplier_share_pct_2025": 14.696916878860595, "part_A_2015": 114087916.0, "part_B_2015": 10692533.0, "part_C_2015": 10333769.0, "part_D_2015": 5871121.0, "sup_homes_2015": 16563654.0, "all_homes_2015": 130651570.0, "supplier_share_pct_2015": 12.677730546980797}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q497.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
