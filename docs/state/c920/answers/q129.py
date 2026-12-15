"""Reprint the figures of question q129 of chain 920 from q129.csv alone.

What does the average household spend on heating, against air conditioning?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q129.py [q129.csv]
"""
import csv, os, sys

SPEC = [["sum", "heat_usd", "heat"], ["val", "ac_usd", "ac"], ["val", "tot_usd", "tot"], ["val", "homes", "hu"], ["ratio", "heat_over_ac", "heat_usd", "ac_usd"], ["ratio", "heat_per_home", "heat_usd", "homes"], ["ratio", "ac_per_home", "ac_usd", "homes"], ["share", "heat_share", "heat_usd", "tot_usd"], ["share", "ac_share", "ac_usd", "tot_usd"], ["count", "heat_fuels", "heat"]]
EXPECTED = {"heat_usd": 60780000000.0, "ac_usd": 32770000000.000004, "tot_usd": 232760000000.0, "homes": 123530000.0, "heat_over_ac": 1.8547451937747939, "heat_per_home": 492.0262284465312, "ac_per_home": 265.27968914433745, "heat_share": 26.112734146760612, "ac_share": 14.078879532565736, "heat_fuels": 4.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q129.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
