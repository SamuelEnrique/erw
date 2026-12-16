"""Reprint the figures of question q384 of chain 920 from q384.csv alone.

Does Britain use less electricity on Christmas Day than on an ordinary December day, and by how much?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q384.py [q384.csv]
"""
import csv, os, sys

SPEC = [["mean", "dec_1_20_2022_mean", "base2022"], ["val", "xmas_2022", "x2022"], ["pct", "xmas_vs_dec_2022", "xmas_2022", "dec_1_20_2022_mean"], ["count", "n_base_days_2022", "base2022"], ["mean", "dec_1_20_2023_mean", "base2023"], ["val", "xmas_2023", "x2023"], ["pct", "xmas_vs_dec_2023", "xmas_2023", "dec_1_20_2023_mean"], ["count", "n_base_days_2023", "base2023"], ["mean", "dec_1_20_2024_mean", "base2024"], ["val", "xmas_2024", "x2024"], ["pct", "xmas_vs_dec_2024", "xmas_2024", "dec_1_20_2024_mean"], ["count", "n_base_days_2024", "base2024"], ["mean", "dec_1_20_2025_mean", "base2025"], ["val", "xmas_2025", "x2025"], ["pct", "xmas_vs_dec_2025", "xmas_2025", "dec_1_20_2025_mean"], ["count", "n_base_days_2025", "base2025"]]
EXPECTED = {"dec_1_20_2022_mean": 804433.55, "xmas_2022": 551904.0, "xmas_vs_dec_2022": -31.39222002861517, "n_base_days_2022": 20.0, "dec_1_20_2023_mean": 763764.25, "xmas_2023": 544188.0, "xmas_vs_dec_2023": -28.749218099695028, "n_base_days_2023": 20.0, "dec_1_20_2024_mean": 749774.2, "xmas_2024": 587291.0, "xmas_vs_dec_2024": -21.6709510676681, "n_base_days_2024": 20.0, "dec_1_20_2025_mean": 738044.55, "xmas_2025": 607019.0, "xmas_vs_dec_2025": -17.75306788729759, "n_base_days_2025": 20.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q384.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
