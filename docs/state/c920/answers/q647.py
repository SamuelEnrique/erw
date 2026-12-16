"""Reprint the figures of question q647 of chain 920 from q647.csv alone.

How far off is California's next-day forecast of its solar power in winter, against summer?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q647.py [q647.csv]
"""
import csv, os, sys

SPEC = [["val", "ab_w2023", "ab_w2023"], ["val", "ac_w2023", "ac_w2023"], ["share", "error_pct_w2023", "ab_w2023", "ac_w2023"], ["val", "ab_w2024", "ab_w2024"], ["val", "ac_w2024", "ac_w2024"], ["share", "error_pct_w2024", "ab_w2024", "ac_w2024"], ["val", "ab_w2025", "ab_w2025"], ["val", "ac_w2025", "ac_w2025"], ["share", "error_pct_w2025", "ab_w2025", "ac_w2025"], ["val", "ab_s2024", "ab_s2024"], ["val", "ac_s2024", "ac_s2024"], ["share", "error_pct_s2024", "ab_s2024", "ac_s2024"], ["val", "ab_s2025", "ab_s2025"], ["val", "ac_s2025", "ac_s2025"], ["share", "error_pct_s2025", "ab_s2025", "ac_s2025"], ["val", "ab_s2026", "ab_s2026"], ["val", "ac_s2026", "ac_s2026"], ["share", "error_pct_s2026", "ab_s2026", "ac_s2026"]]
EXPECTED = {"ab_w2023": 1005800.38402, "ac_w2023": 6065000.72834, "error_pct_w2023": 16.58368117451635, "ab_w2024": 1278151.21343, "ac_w2024": 7752759.71507, "error_pct_w2024": 16.486403041042262, "ab_w2025": 1070687.27019, "ac_w2025": 7944425.34733, "error_pct_w2025": 13.477214818940197, "ab_s2024": 1144871.03181, "ac_s2024": 14586580.359269999, "error_pct_s2024": 7.848796658377964, "ab_s2025": 1413317.47375, "ac_s2025": 16541183.11735, "error_pct_s2025": 8.544234494735598, "ab_s2026": 1801895.61316, "ac_s2026": 16998551.26964, "error_pct_s2026": 10.600289310408751}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q647.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
