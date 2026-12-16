"""Reprint the figures of question q335 of chain 920 from q335.csv alone.

Does the US burn more oil than any other country, and how close is China?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q335.py [q335.csv]
"""
import csv, os, sys

SPEC = [["val", "USA_2005", "USA_2005"], ["val", "USA_2015", "USA_2015"], ["val", "USA_2024", "USA_2024"], ["val", "CHN_2005", "CHN_2005"], ["val", "CHN_2015", "CHN_2015"], ["val", "CHN_2024", "CHN_2024"], ["ratio", "usa_over_chn_2005", "USA_2005", "CHN_2005"], ["ratio", "usa_over_chn_2015", "USA_2015", "CHN_2015"], ["ratio", "usa_over_chn_2024", "USA_2024", "CHN_2024"], ["max", "top", "all"], ["argmax", "top_at", "all"], ["sum", "world_countries", "all"], ["share", "usa_share", "USA_2024", "world_countries"]]
EXPECTED = {"USA_2005": 20802.16112328767, "USA_2015": 19531.631558904108, "USA_2024": 20463.72024590164, "CHN_2005": 6970.258, "CHN_2015": 11958.034531013698, "CHN_2024": 16370.53619973, "usa_over_chn_2005": 2.9844176676512792, "usa_over_chn_2015": 1.633347981078993, "usa_over_chn_2024": 1.2500335967150025, "top": 20463.72024590164, "top_at": "USA", "world_countries": 103063.87758496134, "usa_share": 19.855375836245095}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q335.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
