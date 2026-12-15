"""Reprint the figures of question q119 of chain 920 from q119.csv alone.

At what hour of the day was the US grid cleanest, on average, in 2026?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q119.py [q119.csv]
"""
import csv, os, sys

SPEC = [["mean", "h00", "h00"], ["mean", "h01", "h01"], ["mean", "h02", "h02"], ["mean", "h03", "h03"], ["mean", "h04", "h04"], ["mean", "h05", "h05"], ["mean", "h06", "h06"], ["mean", "h07", "h07"], ["mean", "h08", "h08"], ["mean", "h09", "h09"], ["mean", "h10", "h10"], ["mean", "h11", "h11"], ["mean", "h12", "h12"], ["mean", "h13", "h13"], ["mean", "h14", "h14"], ["mean", "h15", "h15"], ["mean", "h16", "h16"], ["mean", "h17", "h17"], ["mean", "h18", "h18"], ["mean", "h19", "h19"], ["mean", "h20", "h20"], ["mean", "h21", "h21"], ["mean", "h22", "h22"], ["mean", "h23", "h23"], ["count", "hours", "h00"]]
EXPECTED = {"h00": 342.62995135135134, "h01": 343.4077646706587, "h02": 343.3114213855422, "h03": 343.34287327327326, "h04": 344.54206696696696, "h05": 346.6916846846847, "h06": 349.5790915915916, "h07": 349.3559966966967, "h08": 338.9333993993994, "h09": 320.76151831831834, "h10": 307.7070828828829, "h11": 301.7260183183183, "h12": 300.37599609609606, "h13": 301.2669246246246, "h14": 302.64647897897896, "h15": 304.3492369369369, "h16": 308.50084654654654, "h17": 316.18146786786787, "h18": 326.6599396396397, "h19": 337.4334313253012, "h20": 345.21083102409636, "h21": 348.97549427710845, "h22": 349.4523771084337, "h23": 347.2780978915663, "hours": 333.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q119.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
