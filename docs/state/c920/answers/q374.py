"""Reprint the figures of question q374 of chain 920 from q374.csv alone.

What does a home solar system cost a watt now, against 2010?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q374.py [q374.csv]
"""
import csv, os, sys

SPEC = [["val", "usd_kw_2010_AZ", "p2010_AZ"], ["val", "usd_kw_2023_AZ", "p2023_AZ"], ["pct", "chg_AZ", "usd_kw_2023_AZ", "usd_kw_2010_AZ"], ["val", "usd_kw_2010_CA", "p2010_CA"], ["val", "usd_kw_2023_CA", "p2023_CA"], ["pct", "chg_CA", "usd_kw_2023_CA", "usd_kw_2010_CA"], ["val", "usd_kw_2010_CO", "p2010_CO"], ["val", "usd_kw_2023_CO", "p2023_CO"], ["pct", "chg_CO", "usd_kw_2023_CO", "usd_kw_2010_CO"], ["val", "usd_kw_2010_DE", "p2010_DE"], ["val", "usd_kw_2023_DE", "p2023_DE"], ["pct", "chg_DE", "usd_kw_2023_DE", "usd_kw_2010_DE"], ["val", "usd_kw_2010_FL", "p2010_FL"], ["val", "usd_kw_2023_FL", "p2023_FL"], ["pct", "chg_FL", "usd_kw_2023_FL", "usd_kw_2010_FL"], ["val", "usd_kw_2010_MA", "p2010_MA"], ["val", "usd_kw_2023_MA", "p2023_MA"], ["pct", "chg_MA", "usd_kw_2023_MA", "usd_kw_2010_MA"], ["val", "usd_kw_2010_MN", "p2010_MN"], ["val", "usd_kw_2023_MN", "p2023_MN"], ["pct", "chg_MN", "usd_kw_2023_MN", "usd_kw_2010_MN"], ["val", "usd_kw_2010_NH", "p2010_NH"], ["val", "usd_kw_2023_NH", "p2023_NH"], ["pct", "chg_NH", "usd_kw_2023_NH", "usd_kw_2010_NH"], ["val", "usd_kw_2010_NY", "p2010_NY"], ["val", "usd_kw_2023_NY", "p2023_NY"], ["pct", "chg_NY", "usd_kw_2023_NY", "usd_kw_2010_NY"], ["val", "usd_kw_2010_OR", "p2010_OR"], ["val", "usd_kw_2023_OR", "p2023_OR"], ["pct", "chg_OR", "usd_kw_2023_OR", "usd_kw_2010_OR"], ["val", "usd_kw_2010_TX", "p2010_TX"], ["val", "usd_kw_2023_TX", "p2023_TX"], ["pct", "chg_TX", "usd_kw_2023_TX", "usd_kw_2010_TX"]]
EXPECTED = {"usd_kw_2010_AZ": 5600.0, "usd_kw_2023_AZ": 4088.525731, "chg_AZ": -26.990611946428565, "usd_kw_2010_CA": 6723.677249, "usd_kw_2023_CA": 4150.0, "chg_CA": -38.27782259154064, "usd_kw_2010_CO": 5789.306294, "usd_kw_2023_CO": 4410.795455, "chg_CO": -23.81133021807258, "usd_kw_2010_DE": 7849.206349, "usd_kw_2023_DE": 4214.837398, "chg_DE": -46.302374907789556, "usd_kw_2010_FL": 7142.857143, "usd_kw_2023_FL": 4389.02439, "chg_FL": -38.55365854122893, "usd_kw_2010_MA": 6789.601449, "usd_kw_2023_MA": 3916.317332, "chg_MA": -42.31889218509561, "usd_kw_2010_MN": 7333.333333, "usd_kw_2023_MN": 4142.1875, "chg_MN": -43.515624997432525, "usd_kw_2010_NH": 6056.708295, "usd_kw_2023_NH": 3519.179894, "chg_NH": -41.8961633515487, "usd_kw_2010_NY": 7000.0, "usd_kw_2023_NY": 4120.0, "chg_NY": -41.142857142857146, "usd_kw_2010_OR": 6761.160714, "usd_kw_2023_OR": 3891.818182, "chg_OR": -42.43860859657713, "usd_kw_2010_TX": 5783.783784, "usd_kw_2023_TX": 4063.360882, "chg_TX": -29.74562961290671}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q374.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
