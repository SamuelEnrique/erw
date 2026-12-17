"""Reprint the figures of question q316 of chain 920 from q316.csv alone.

Does China make more electricity from the sun than the US, and by how much?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q316.py [q316.csv]
"""
import csv, os, sys

SPEC = [["val", "sun_CHN_2015", "sun_CHN_2015"], ["val", "all_CHN_2015", "all_CHN_2015"], ["share", "sun_share_CHN_2015", "sun_CHN_2015", "all_CHN_2015"], ["val", "sun_USA_2015", "sun_USA_2015"], ["val", "all_USA_2015", "all_USA_2015"], ["share", "sun_share_USA_2015", "sun_USA_2015", "all_USA_2015"], ["ratio", "chn_over_usa_2015", "sun_CHN_2015", "sun_USA_2015"], ["val", "sun_CHN_2024", "sun_CHN_2024"], ["val", "all_CHN_2024", "all_CHN_2024"], ["share", "sun_share_CHN_2024", "sun_CHN_2024", "all_CHN_2024"], ["val", "sun_USA_2024", "sun_USA_2024"], ["val", "all_USA_2024", "all_USA_2024"], ["share", "sun_share_USA_2024", "sun_USA_2024", "all_USA_2024"], ["ratio", "chn_over_usa_2024", "sun_CHN_2024", "sun_USA_2024"]]
EXPECTED = {"sun_CHN_2015": 38343100.0, "all_CHN_2015": 5820769800.0, "sun_share_CHN_2015": 0.6587290224052496, "sun_USA_2015": 39032170.93, "all_USA_2015": 4092853040.19, "sun_share_USA_2015": 0.9536665633171142, "chn_over_usa_2015": 0.9823460772593005, "sun_CHN_2024": 839040000.0, "all_CHN_2024": 10161504461.0, "sun_share_CHN_2024": 8.257045039149936, "sun_USA_2024": 303751961.68, "all_USA_2024": 4392552346.23, "sun_share_USA_2024": 6.915158607972003, "chn_over_usa_2024": 2.7622537657350876}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q316.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
