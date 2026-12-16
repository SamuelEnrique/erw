"""Reprint the figures of question q636 of chain 920 from q636.csv alone.

How much of Poland's electricity came from coal this year, against five years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q636.py [q636.csv]
"""
import csv, os, sys

SPEC = [["sum", "c2023", "coal2023"], ["sum", "a2023", "all2023"], ["share", "cz_coal_share_pct_2023", "c2023", "a2023"], ["scale", "cz_coal_twh_2023", "c2023", 1e-06], ["scale", "cz_all_twh_2023", "a2023", 1e-06], ["sum", "c2025", "coal2025"], ["sum", "a2025", "all2025"], ["share", "cz_coal_share_pct_2025", "c2025", "a2025"], ["scale", "cz_coal_twh_2025", "c2025", 1e-06], ["scale", "cz_all_twh_2025", "a2025", 1e-06], ["val", "n2025", "nuc2025"], ["share", "cz_nuclear_share_pct_2025", "n2025", "a2025"]]
EXPECTED = {"c2023": 26907933.7, "a2023": 71553970.6, "cz_coal_share_pct_2023": 37.60508812350939, "cz_coal_twh_2023": 26.907933699999997, "cz_all_twh_2023": 71.55397059999999, "c2025": 23720295.650000002, "a2025": 71424463.675, "cz_coal_share_pct_2025": 33.21032378756606, "cz_coal_twh_2025": 23.72029565, "cz_all_twh_2025": 71.424463675, "n2025": 30285957.975, "cz_nuclear_share_pct_2025": 42.4027796873758}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q636.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
