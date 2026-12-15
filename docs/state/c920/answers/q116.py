"""Reprint the figures of question q116 of chain 920 from q116.csv alone.

Does the United States make more electricity than China?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q116.py [q116.csv]
"""
import csv, os, sys

SPEC = [["val", "us24", "us24"], ["val", "cn24", "cn24"], ["val", "in24", "in24"], ["ratio", "cn_over_us", "cn24", "us24"], ["ratio", "us_over_in", "us24", "in24"], ["val", "us00", "us00"], ["val", "cn00", "cn00"], ["ratio", "cn_over_us00", "cn00", "us00"], ["val", "us10", "us10"], ["val", "cn10", "cn10"], ["val", "world24", "world24"], ["share", "us_share", "us24", "world24"], ["share", "cn_share", "cn24", "world24"]]
EXPECTED = {"us24": 4392552346.23, "cn24": 10161504461.0, "in24": 2051784852.148, "cn_over_us": 2.313348518139192, "us_over_in": 2.140844514780127, "us00": 3802209346.436, "cn00": 1352562000.0, "cn_over_us00": 0.35573054420788897, "us10": 4127339831.7, "cn10": 4186849000.0, "world24": 30664339571.261, "us_share": 14.324627262955156, "cn_share": 33.137855251653576}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q116.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
