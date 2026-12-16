"""Reprint the figures of question q614 of chain 920 from q614.csv alone.

How much of the Åland Islands' electricity comes from their own wind?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q614.py [q614.csv]
"""
import csv, os, sys

SPEC = [["val", "wind_mwh_2005", "w_2005"], ["val", "supply_mwh_2005", "t_2005"], ["share", "wind_share_pct_2005", "wind_mwh_2005", "supply_mwh_2005"], ["val", "wind_mwh_2015", "w_2015"], ["val", "supply_mwh_2015", "t_2015"], ["share", "wind_share_pct_2015", "wind_mwh_2015", "supply_mwh_2015"], ["val", "wind_mwh_2025", "w_2025"], ["val", "supply_mwh_2025", "t_2025"], ["share", "wind_share_pct_2025", "wind_mwh_2025", "supply_mwh_2025"], ["val", "import_sweden_mwh_2025", "se"]]
EXPECTED = {"wind_mwh_2005": 18700.0, "supply_mwh_2005": 266600.0, "wind_share_pct_2005": 7.014253563390847, "wind_mwh_2015": 64600.0, "supply_mwh_2015": 287500.0, "wind_share_pct_2015": 22.469565217391306, "wind_mwh_2025": 202400.0, "supply_mwh_2025": 350600.0, "wind_share_pct_2025": 57.72960638904735, "import_sweden_mwh_2025": 127400.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q614.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
