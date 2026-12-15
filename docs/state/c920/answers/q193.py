"""Reprint the figures of question q193 of chain 920 from q193.csv alone.

At what hour of the day do Texas's grid batteries charge, and at what hour do they give power back?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q193.py [q193.csv]
"""
import csv, os, sys

SPEC = [["mean", "m00", "h00"], ["mean", "m01", "h01"], ["mean", "m02", "h02"], ["mean", "m03", "h03"], ["mean", "m04", "h04"], ["mean", "m05", "h05"], ["mean", "m06", "h06"], ["mean", "m07", "h07"], ["mean", "m08", "h08"], ["mean", "m09", "h09"], ["mean", "m10", "h10"], ["mean", "m11", "h11"], ["mean", "m12", "h12"], ["mean", "m13", "h13"], ["mean", "m14", "h14"], ["mean", "m15", "h15"], ["mean", "m16", "h16"], ["mean", "m17", "h17"], ["mean", "m18", "h18"], ["mean", "m19", "h19"], ["mean", "m20", "h20"], ["mean", "m21", "h21"], ["mean", "m22", "h22"], ["mean", "m23", "h23"], ["count", "n00", "h00"]]
EXPECTED = {"m00": -693.6522988505748, "m01": -1114.919770773639, "m02": -1274.7723342939482, "m03": -1114.7729885057472, "m04": -604.6091954022988, "m05": 219.3764367816092, "m06": 1641.9913793103449, "m07": 1409.5229885057472, "m08": -1803.5459770114942, "m09": -4232.675287356322, "m10": -4292.091954022989, "m11": -3167.2787356321837, "m12": -2215.551724137931, "m13": -1676.91091954023, "m14": -1449.7011494252874, "m15": -1119.2183908045977, "m16": -338.14080459770116, "m17": 1067.0086206896551, "m18": 2595.080459770115, "m19": 4631.252873563219, "m20": 4679.4885057471265, "m21": 2691.609195402299, "m22": 725.3103448275862, "m23": -349.82758620689657, "n00": 348.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q193.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
