"""Reprint the figures of question q177 of chain 920 from q177.csv alone.

If you could run a dishwasher at any hour in Texas, when is power cheapest in December?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q177.py [q177.csv]
"""
import csv, os, sys

SPEC = [["mean", "m25_00", "d25_00"], ["mean", "m25_01", "d25_01"], ["mean", "m25_02", "d25_02"], ["mean", "m25_03", "d25_03"], ["mean", "m25_04", "d25_04"], ["mean", "m25_05", "d25_05"], ["mean", "m25_06", "d25_06"], ["mean", "m25_07", "d25_07"], ["mean", "m25_08", "d25_08"], ["mean", "m25_09", "d25_09"], ["mean", "m25_10", "d25_10"], ["mean", "m25_11", "d25_11"], ["mean", "m25_12", "d25_12"], ["mean", "m25_13", "d25_13"], ["mean", "m25_14", "d25_14"], ["mean", "m25_15", "d25_15"], ["mean", "m25_16", "d25_16"], ["mean", "m25_17", "d25_17"], ["mean", "m25_18", "d25_18"], ["mean", "m25_19", "d25_19"], ["mean", "m25_20", "d25_20"], ["mean", "m25_21", "d25_21"], ["mean", "m25_22", "d25_22"], ["mean", "m25_23", "d25_23"], ["count", "n25_00", "d25_00"], ["mean", "m26_00", "d26_00"], ["mean", "m26_01", "d26_01"], ["mean", "m26_02", "d26_02"], ["mean", "m26_03", "d26_03"], ["mean", "m26_04", "d26_04"], ["mean", "m26_05", "d26_05"], ["mean", "m26_06", "d26_06"], ["mean", "m26_07", "d26_07"], ["mean", "m26_08", "d26_08"], ["mean", "m26_09", "d26_09"], ["mean", "m26_10", "d26_10"], ["mean", "m26_11", "d26_11"], ["mean", "m26_12", "d26_12"], ["mean", "m26_13", "d26_13"], ["mean", "m26_14", "d26_14"], ["mean", "m26_15", "d26_15"], ["mean", "m26_16", "d26_16"], ["mean", "m26_17", "d26_17"], ["mean", "m26_18", "d26_18"], ["mean", "m26_19", "d26_19"], ["mean", "m26_20", "d26_20"], ["mean", "m26_21", "d26_21"], ["mean", "m26_22", "d26_22"], ["mean", "m26_23", "d26_23"], ["count", "n26_00", "d26_00"]]
EXPECTED = {"m25_00": 32.31903225806452, "m25_01": 31.90838709677419, "m25_02": 31.426451612903225, "m25_03": 31.727096774193548, "m25_04": 33.836774193548386, "m25_05": 40.402580645161294, "m25_06": 45.91935483870968, "m25_07": 46.61258064516129, "m25_08": 33.99677419354839, "m25_09": 26.556451612903224, "m25_10": 24.04741935483871, "m25_11": 21.909032258064514, "m25_12": 20.208709677419357, "m25_13": 19.111612903225808, "m25_14": 18.446129032258067, "m25_15": 20.365483870967743, "m25_16": 34.75741935483871, "m25_17": 50.51516129032258, "m25_18": 48.11666666666667, "m25_19": 44.31666666666667, "m25_20": 41.061, "m25_21": 37.747, "m25_22": 35.516, "m25_23": 31.545666666666666, "n25_00": 31.0, "m26_00": 23.146428571428572, "m26_01": 23.037857142857142, "m26_02": 22.54642857142857, "m26_03": 22.632857142857144, "m26_04": 23.49785714285714, "m26_05": 26.860714285714288, "m26_06": 30.599285714285713, "m26_07": 30.118571428571432, "m26_08": 21.62, "m26_09": 17.53142857142857, "m26_10": 16.362142857142857, "m26_11": 15.278571428571428, "m26_12": 14.868571428571428, "m26_13": 14.882142857142856, "m26_14": 15.00357142857143, "m26_15": 16.24142857142857, "m26_16": 28.457857142857144, "m26_17": 36.18214285714286, "m26_18": 34.462666666666664, "m26_19": 33.925333333333334, "m26_20": 32.296, "m26_21": 29.922666666666665, "m26_22": 28.828666666666667, "m26_23": 26.65266666666667, "n26_00": 14.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q177.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
