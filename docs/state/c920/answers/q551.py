"""Reprint the figures of question q551 of chain 920 from q551.csv alone.

How many hours can America's big batteries run at full power?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q551.py [q551.csv]
"""
import csv, os, sys

SPEC = [["sum", "mwh_all", "e_all"], ["sum", "mw_all", "p_all"], ["ratio", "hours_all", "mwh_all", "mw_all"], ["count", "n_all", "e_all"], ["sum", "mwh_2025", "e_2025"], ["sum", "mw_2025", "p_2025"], ["ratio", "hours_2025", "mwh_2025", "mw_2025"], ["count", "n_2025", "e_2025"], ["sum", "mwh_2020", "e_2020"], ["sum", "mw_2020", "p_2020"], ["ratio", "hours_2020", "mwh_2020", "mw_2020"], ["count", "n_2020", "e_2020"]]
EXPECTED = {"mwh_all": 121044.9, "mw_all": 41634.3, "hours_all": 2.907336018619263, "n_all": 1003.0, "mwh_2025": 46789.2, "mw_2025": 15549.1, "hours_2025": 3.0091259301181417, "n_2025": 201.0, "mwh_2020": 1442.0, "mw_2020": 570.8, "hours_2020": 2.5262789067974776, "n_2020": 65.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q551.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
