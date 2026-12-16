"""Reprint the figures of question q683 of chain 920 from q683.csv alone.

What did Texas's grid pay for reserve power in the coldest week of last winter, against an ordinary winter week?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q683.py [q683.csv]
"""
import csv, os, sys

SPEC = [["mean", "REGUP_week_mean", "REGUP_w"], ["mean", "REGUP_rest_mean", "REGUP_r"], ["ratio", "REGUP_ratio", "REGUP_week_mean", "REGUP_rest_mean"], ["count", "REGUP_week_hours", "REGUP_w"], ["mean", "REGDN_week_mean", "REGDN_w"], ["mean", "REGDN_rest_mean", "REGDN_r"], ["ratio", "REGDN_ratio", "REGDN_week_mean", "REGDN_rest_mean"], ["count", "REGDN_week_hours", "REGDN_w"], ["mean", "RRS_week_mean", "RRS_w"], ["mean", "RRS_rest_mean", "RRS_r"], ["ratio", "RRS_ratio", "RRS_week_mean", "RRS_rest_mean"], ["count", "RRS_week_hours", "RRS_w"], ["mean", "NSPIN_week_mean", "NSPIN_w"], ["mean", "NSPIN_rest_mean", "NSPIN_r"], ["ratio", "NSPIN_ratio", "NSPIN_week_mean", "NSPIN_rest_mean"], ["count", "NSPIN_week_hours", "NSPIN_w"], ["mean", "ECRS_week_mean", "ECRS_w"], ["mean", "ECRS_rest_mean", "ECRS_r"], ["ratio", "ECRS_ratio", "ECRS_week_mean", "ECRS_rest_mean"], ["count", "ECRS_week_hours", "ECRS_w"]]
EXPECTED = {"REGUP_week_mean": 26.708511904761902, "REGUP_rest_mean": 1.8622489959839357, "REGUP_ratio": 14.342073461905787, "REGUP_week_hours": 168.0, "REGDN_week_mean": 4.447916666666667, "REGDN_rest_mean": 1.3841315261044178, "REGDN_ratio": 3.213507230187256, "REGDN_week_hours": 168.0, "RRS_week_mean": 27.542916666666667, "RRS_rest_mean": 1.450035140562249, "RRS_ratio": 18.994654609533768, "RRS_week_hours": 168.0, "NSPIN_week_mean": 32.74166666666667, "NSPIN_rest_mean": 2.9427911646586344, "NSPIN_ratio": 11.126058505230262, "NSPIN_week_hours": 168.0, "ECRS_week_mean": 30.701428571428572, "ECRS_rest_mean": 1.4503765060240965, "ECRS_ratio": 21.167902571443403, "ECRS_week_hours": 168.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q683.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
