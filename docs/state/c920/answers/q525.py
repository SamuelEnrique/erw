"""Reprint the figures of question q525 of chain 920 from q525.csv alone.

Does Switzerland make enough electricity in winter, or does it buy from its neighbours?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q525.py [q525.csv]
"""
import csv, os, sys

SPEC = [["sum", "national_generation_w2425", "national_generation_w2425"], ["sum", "national_consumption_w2425", "national_consumption_w2425"], ["sum", "imports_w2425", "imports_w2425"], ["sum", "exports_w2425", "exports_w2425"], ["share", "gen_over_cons_pct_w2425", "national_generation_w2425", "national_consumption_w2425"], ["diff", "net_imports_w2425", "imports_w2425", "exports_w2425"], ["sum", "national_generation_w2526", "national_generation_w2526"], ["sum", "national_consumption_w2526", "national_consumption_w2526"], ["sum", "imports_w2526", "imports_w2526"], ["sum", "exports_w2526", "exports_w2526"], ["share", "gen_over_cons_pct_w2526", "national_generation_w2526", "national_consumption_w2526"], ["diff", "net_imports_w2526", "imports_w2526", "exports_w2526"], ["sum", "national_generation_s2025", "national_generation_s2025"], ["sum", "national_consumption_s2025", "national_consumption_s2025"], ["sum", "imports_s2025", "imports_s2025"], ["sum", "exports_s2025", "exports_s2025"], ["share", "gen_over_cons_pct_s2025", "national_generation_s2025", "national_consumption_s2025"], ["diff", "net_imports_s2025", "imports_s2025", "exports_s2025"]]
EXPECTED = {"national_generation_w2425": 34798000.0, "national_consumption_w2425": 33607000.0, "imports_w2425": 17029000.0, "exports_w2425": 16300000.0, "gen_over_cons_pct_w2425": 103.54390454369626, "net_imports_w2425": 729000.0, "national_generation_w2526": 29099000.0, "national_consumption_w2526": 34162000.0, "imports_w2526": 19285000.0, "exports_w2526": 12525000.0, "gen_over_cons_pct_w2526": 85.17943914290733, "net_imports_w2526": 6760000.0, "national_generation_s2025": 36575000.0, "national_consumption_s2025": 28503000.0, "imports_s2025": 12518000.0, "exports_s2025": 17127000.0, "gen_over_cons_pct_s2025": 128.31982598322983, "net_imports_s2025": -4609000.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q525.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
