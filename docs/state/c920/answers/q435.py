"""Reprint the figures of question q435 of chain 920 from q435.csv alone.

Are the money managers betting on the price of oil to rise or to fall, and how does that compare with a year ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q435.py [q435.csv]
"""
import csv, os, sys

SPEC = [["val", "wti_net_newest", "wtin"], ["val", "wti_net_year_before", "wtiy"], ["val", "wti_long_newest", "wtilong"], ["val", "wti_short_newest", "wtishort"], ["count", "wti_weeks", "wtiall"], ["max", "wti_net_max", "wtiall"], ["min", "wti_net_min", "wtiall"], ["val", "brent_net_newest", "brentn"], ["val", "brent_net_year_before", "brenty"], ["val", "brent_long_newest", "brentlong"], ["val", "brent_short_newest", "brentshort"], ["count", "brent_weeks", "brentall"], ["max", "brent_net_max", "brentall"], ["min", "brent_net_min", "brentall"]]
EXPECTED = {"wti_net_newest": 11962.0, "wti_net_year_before": -34768.0, "wti_long_newest": 143915.0, "wti_short_newest": 131953.0, "wti_weeks": 622.0, "wti_net_max": 483829.0, "wti_net_min": -38154.0, "brent_net_newest": 3475.0, "brent_net_year_before": 15434.0, "brent_long_newest": 3858.0, "brent_short_newest": 383.0, "brent_weeks": 622.0, "brent_net_max": 28410.0, "brent_net_min": -32415.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q435.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
