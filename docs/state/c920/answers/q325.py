"""Reprint the figures of question q325 of chain 920 from q325.csv alone.

Does road work stop in winter: how much less asphalt does the country use in December than in summer?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q325.py [q325.csv]
"""
import csv, os, sys

SPEC = [["sum", "kbbl_m01", "m01"], ["sum", "kbbl_m02", "m02"], ["sum", "kbbl_m03", "m03"], ["sum", "kbbl_m04", "m04"], ["sum", "kbbl_m05", "m05"], ["sum", "kbbl_m06", "m06"], ["sum", "kbbl_m07", "m07"], ["sum", "kbbl_m08", "m08"], ["sum", "kbbl_m09", "m09"], ["sum", "kbbl_m10", "m10"], ["sum", "kbbl_m11", "m11"], ["sum", "kbbl_m12", "m12"]]
EXPECTED = {"kbbl_m01": 58784.0, "kbbl_m02": 56828.0, "kbbl_m03": 71147.0, "kbbl_m04": 83635.0, "kbbl_m05": 107996.0, "kbbl_m06": 128963.0, "kbbl_m07": 131844.0, "kbbl_m08": 141231.0, "kbbl_m09": 122808.0, "kbbl_m10": 121734.0, "kbbl_m11": 88361.0, "kbbl_m12": 62417.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q325.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
