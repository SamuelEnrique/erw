"""Reprint the figures of question q615 of chain 920 from q615.csv alone.

Which region of Czechia makes the most electricity?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q615.py [q615.csv]
"""
import csv, os, sys

SPEC = [["count", "regions", "reg"], ["val", "cz_mwh_2024", "cz"], ["val", "top_steam_mwh", "steam"], ["argmax", "rank1_region", "r1"], ["val", "rank1_mwh", "r1"], ["argmax", "rank2_region", "r2"], ["val", "rank2_mwh", "r2"], ["argmax", "rank3_region", "r3"], ["val", "rank3_mwh", "r3"], ["share", "top_share_pct", "rank1_mwh", "cz_mwh_2024"]]
EXPECTED = {"regions": 14.0, "cz_mwh_2024": 73881775.218, "top_steam_mwh": 17547108.824, "rank1_region": "Ústecký", "rank1_mwh": 20104249.693, "rank2_region": "Jihočeský", "rank2_mwh": 16373620.421, "rank3_region": "Vysočina", "rank3_mwh": 15970110.527, "top_share_pct": 27.211378765167993}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q615.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
