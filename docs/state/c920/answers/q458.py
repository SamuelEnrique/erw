"""Reprint the figures of question q458 of chain 920 from q458.csv alone.

How much more electricity does the government's world outlook show the world using in 2050, against the US?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q458.py [q458.csv]
"""
import csv, os, sys

SPEC = [["val", "world_2022", "world_2022"], ["val", "world_2050", "world_2050"], ["val", "us_2022", "us_2022"], ["val", "us_2050", "us_2050"], ["pct", "world_change", "world_2050", "world_2022"], ["pct", "us_change", "us_2050", "us_2022"], ["share", "us_share_2022", "us_2022", "world_2022"], ["share", "us_share_2050", "us_2050", "world_2050"]]
EXPECTED = {"world_2022": 28238859800.0, "world_2050": 42297838000.0, "us_2022": 4320806600.0, "us_2050": 5520090400.0, "world_change": 49.785927263253036, "us_change": 27.756016665962324, "us_share_2022": 15.300924437466131, "us_share_2050": 13.050526128545862}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q458.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
