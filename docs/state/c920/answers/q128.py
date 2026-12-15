"""Reprint the figures of question q128 of chain 920 from q128.csv alone.

Does the average home use more electricity in December or in July?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q128.py [q128.csv]
"""
import csv, os, sys

SPEC = [["val", "kwh01", "kwh01"], ["val", "cust01", "cust01"], ["ratio", "per01", "kwh01", "cust01"], ["val", "kwh02", "kwh02"], ["val", "cust02", "cust02"], ["ratio", "per02", "kwh02", "cust02"], ["val", "kwh03", "kwh03"], ["val", "cust03", "cust03"], ["ratio", "per03", "kwh03", "cust03"], ["val", "kwh04", "kwh04"], ["val", "cust04", "cust04"], ["ratio", "per04", "kwh04", "cust04"], ["val", "kwh05", "kwh05"], ["val", "cust05", "cust05"], ["ratio", "per05", "kwh05", "cust05"], ["val", "kwh06", "kwh06"], ["val", "cust06", "cust06"], ["ratio", "per06", "kwh06", "cust06"], ["val", "kwh07", "kwh07"], ["val", "cust07", "cust07"], ["ratio", "per07", "kwh07", "cust07"], ["val", "kwh08", "kwh08"], ["val", "cust08", "cust08"], ["ratio", "per08", "kwh08", "cust08"], ["val", "kwh09", "kwh09"], ["val", "cust09", "cust09"], ["ratio", "per09", "kwh09", "cust09"], ["val", "kwh10", "kwh10"], ["val", "cust10", "cust10"], ["ratio", "per10", "kwh10", "cust10"], ["val", "kwh11", "kwh11"], ["val", "cust11", "cust11"], ["ratio", "per11", "kwh11", "cust11"], ["val", "kwh12", "kwh12"], ["val", "cust12", "cust12"], ["ratio", "per12", "kwh12", "cust12"], ["ratio", "jul_over_dec", "per07", "per12"]]
EXPECTED = {"kwh01": 152572719070.0, "cust01": 144155681.0, "per01": 1058.388528371629, "kwh02": 127739130630.0, "cust02": 143388959.0, "per02": 890.8575075853644, "kwh03": 109366793080.0, "cust03": 144154376.0, "per03": 758.6782733532834, "kwh04": 97750707010.0, "cust04": 144508406.0, "per04": 676.4361307120085, "kwh05": 105340693310.0, "cust05": 144335376.0, "per05": 729.8328118118458, "kwh06": 136083821110.00002, "cust06": 144324652.0, "per06": 942.9007395770476, "kwh07": 168524834540.0, "cust07": 145008963.0, "per07": 1162.168400169857, "kwh08": 155417636670.0, "cust08": 144959597.0, "per08": 1072.144513964122, "kwh09": 126878471730.0, "cust09": 145593076.0, "per09": 871.459517278143, "kwh10": 107376388090.0, "cust10": 146117297.0, "per10": 734.8643199305828, "kwh11": 101311097360.0, "cust11": 144618739.0, "per11": 700.5392113120279, "kwh12": 130788676500.0, "cust12": 146445222.0, "per12": 893.089407177791, "jul_over_dec": 1.3012900957389806}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q128.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
