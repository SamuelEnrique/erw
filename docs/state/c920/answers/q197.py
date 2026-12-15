"""Reprint the figures of question q197 of chain 920 from q197.csv alone.

When the clocks went back on 1 November, did the country's evening peak come an hour earlier?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q197.py [q197.csv]
"""
import csv, os, sys

SPEC = [["mean", "B00", "b00"], ["mean", "B01", "b01"], ["mean", "B02", "b02"], ["mean", "B03", "b03"], ["mean", "B04", "b04"], ["mean", "B05", "b05"], ["mean", "B06", "b06"], ["mean", "B07", "b07"], ["mean", "B08", "b08"], ["mean", "B09", "b09"], ["mean", "B10", "b10"], ["mean", "B11", "b11"], ["mean", "B12", "b12"], ["mean", "B13", "b13"], ["mean", "B14", "b14"], ["mean", "B15", "b15"], ["mean", "B16", "b16"], ["mean", "B17", "b17"], ["mean", "B18", "b18"], ["mean", "B19", "b19"], ["mean", "B20", "b20"], ["mean", "B21", "b21"], ["mean", "B22", "b22"], ["mean", "B23", "b23"], ["mean", "A00", "a00"], ["mean", "A01", "a01"], ["mean", "A02", "a02"], ["mean", "A03", "a03"], ["mean", "A04", "a04"], ["mean", "A05", "a05"], ["mean", "A06", "a06"], ["mean", "A07", "a07"], ["mean", "A08", "a08"], ["mean", "A09", "a09"], ["mean", "A10", "a10"], ["mean", "A11", "a11"], ["mean", "A12", "a12"], ["mean", "A13", "a13"], ["mean", "A14", "a14"], ["mean", "A15", "a15"], ["mean", "A16", "a16"], ["mean", "A17", "a17"], ["mean", "A18", "a18"], ["mean", "A19", "a19"], ["mean", "A20", "a20"], ["mean", "A21", "a21"], ["mean", "A22", "a22"], ["mean", "A23", "a23"], ["count", "nb17", "b17"], ["count", "na17", "a17"]]
EXPECTED = {"B00": 408750.0, "B01": 394854.45454545453, "B02": 384276.0, "B03": 378857.9090909091, "B04": 377986.9090909091, "B05": 384709.0909090909, "B06": 402122.45454545453, "B07": 420375.9090909091, "B08": 430916.0909090909, "B09": 435599.36363636365, "B10": 438009.0909090909, "B11": 438966.8181818182, "B12": 440230.0, "B13": 440897.2, "B14": 444924.3, "B15": 451428.8, "B16": 459895.1, "B17": 468224.2, "B18": 474775.2, "B19": 475195.1, "B20": 473584.7, "B21": 463759.3, "B22": 446729.6, "B23": 427096.5, "A00": 417437.7, "A01": 405461.5, "A02": 396915.6, "A03": 393067.2, "A04": 392889.8, "A05": 398741.1, "A06": 414642.6, "A07": 431494.7, "A08": 442979.4, "A09": 448456.9, "A10": 448811.7, "A11": 448468.5, "A12": 448567.9, "A13": 449099.1, "A14": 450543.9, "A15": 451298.8888888889, "A16": 458983.3, "A17": 468567.3, "A18": 476924.3, "A19": 478606.5, "A20": 473784.3, "A21": 463258.9, "A22": 449183.0, "A23": 433360.2, "nb17": 10.0, "na17": 10.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q197.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
