"""Reprint the figures of question q361 of chain 920 from q361.csv alone.

How much less sunlight reaches the ground in December than in June, and where is December darkest?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q361.py [q361.csv]
"""
import csv, os, sys

SPEC = [["mean", "dec_03047", "d_03047"], ["mean", "jun_03047", "j_03047"], ["pct", "dec_vs_jun_03047", "dec_03047", "jun_03047"], ["mean", "dec_03072", "d_03072"], ["mean", "jun_03072", "j_03072"], ["pct", "dec_vs_jun_03072", "dec_03072", "jun_03072"], ["mean", "dec_04222", "d_04222"], ["mean", "jun_04222", "j_04222"], ["pct", "dec_vs_jun_04222", "dec_04222", "jun_04222"], ["mean", "dec_12987", "d_12987"], ["mean", "jun_12987", "j_12987"], ["pct", "dec_vs_jun_12987", "dec_12987", "jun_12987"], ["mean", "dec_23907", "d_23907"], ["mean", "jun_23907", "j_23907"], ["pct", "dec_vs_jun_23907", "dec_23907", "jun_23907"], ["mean", "dec_53139", "d_53139"], ["mean", "jun_53139", "j_53139"], ["pct", "dec_vs_jun_53139", "dec_53139", "jun_53139"], ["mean", "dec_53151", "d_53151"], ["mean", "jun_53151", "j_53151"], ["pct", "dec_vs_jun_53151", "dec_53151", "jun_53151"], ["mean", "dec_93243", "d_93243"], ["mean", "jun_93243", "j_93243"], ["pct", "dec_vs_jun_93243", "dec_93243", "jun_93243"], ["mean", "dec", "d_all"], ["mean", "jun", "j_all"], ["pct", "dec_vs_jun", "dec", "jun"]]
EXPECTED = {"dec_03047": 10.782608695652174, "jun_03047": 25.670833333333334, "dec_vs_jun_03047": -57.99665497554744, "dec_03072": 9.61578947368421, "jun_03072": 24.35, "dec_vs_jun_03072": -60.51010483086567, "dec_04222": 5.604347826086957, "jun_04222": 27.40416666666667, "dec_vs_jun_04222": -79.54928571900761, "dec_12987": 9.476190476190476, "jun_12987": 22.686956521739127, "dec_vs_jun_12987": -58.23066673967401, "dec_23907": 9.027777777777779, "jun_23907": 22.889473684210525, "dec_vs_jun_23907": -60.559260110881176, "dec_53139": 9.054545454545455, "jun_53139": 28.317391304347826, "dec_vs_jun_53139": -68.02478958167582, "dec_53151": 9.394444444444444, "jun_53151": 25.210526315789473, "dec_vs_jun_53151": -62.7360241243331, "dec_93243": 7.1380952380952385, "jun_93243": 28.127272727272725, "dec_vs_jun_93243": -74.62215655492966, "dec": 8.723030303030303, "jun": 25.670114942528738, "dec_vs_jun": -66.01873297973239}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q361.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
