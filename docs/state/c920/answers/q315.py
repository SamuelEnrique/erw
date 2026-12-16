"""Reprint the figures of question q315 of chain 920 from q315.csv alone.

Does the US produce more natural gas than any other country, and how much more than Russia?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q315.py [q315.csv]
"""
import csv, os, sys

SPEC = [["val", "usa_2024", "g_USA_2024"], ["val", "rus_2024", "g_RUS_2024"], ["val", "world_2024", "w_2024"], ["ratio", "usa_over_rus_2024", "usa_2024", "rus_2024"], ["share", "usa_share_2024", "usa_2024", "world_2024"], ["share", "rus_share_2024", "rus_2024", "world_2024"], ["val", "usa_2005", "g_USA_2005"], ["val", "rus_2005", "g_RUS_2005"], ["val", "world_2005", "w_2005"], ["ratio", "usa_over_rus_2005", "usa_2005", "rus_2005"], ["share", "usa_share_2005", "usa_2005", "world_2005"], ["share", "rus_share_2005", "rus_2005", "world_2005"]]
EXPECTED = {"usa_2024": 37766.605374, "rus_2024": 22673.46303, "world_2024": 148969.595737064, "usa_over_rus_2024": 1.6656743314433164, "usa_share_2024": 25.351888207214607, "rus_share_2024": 15.22019504571884, "usa_2005": 18050.597772, "rus_2005": 21224.315, "world_2005": 98597.53985191938, "usa_over_rus_2005": 0.8504678606588718, "usa_share_2005": 18.307351074996028, "rus_share_2005": 21.526211538214994}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q315.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
