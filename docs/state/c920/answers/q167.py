"""Reprint the figures of question q167 of chain 920 from q167.csv alone.

How many days of the country's oil use would the emergency reserve cover now, against its fullest?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q167.py [q167.csv]
"""
import csv, os, sys

SPEC = [["val", "now", "now"], ["mean", "use12", "use12"], ["ratio", "days_now", "now", "use12"], ["val", "end20", "end20"], ["mean", "use20", "use20"], ["ratio", "days_20", "end20", "use20"], ["val", "peak", "peak"], ["ratio", "days_peak_at_today_use", "peak", "use12"], ["mean", "net_all26", "net_all26"], ["count", "net_all26_weeks", "net_all26"], ["max", "net_all26_max", "net_all26"], ["mean", "net_crude26", "net_crude26"], ["ratio", "days_net_crude", "now", "net_crude26"]]
EXPECTED = {"now": 267072.0, "use12": 20734.583333333332, "days_now": 12.88050961557784, "end20": 638085.0, "use20": 18187.166666666668, "days_20": 35.084354352427994, "peak": 726617.0, "days_peak_at_today_use": 35.04372324819645, "net_all26": -4047.0208333333335, "net_all26_weeks": 48.0, "net_all26_max": -2241.0, "net_crude26": 1964.2083333333333, "days_net_crude": 135.96928363844637}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q167.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
