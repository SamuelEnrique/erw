"""Reprint the figures of question q640 of chain 920 from q640.csv alone.

How much of Suriname's electricity comes from its dam?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q640.py [q640.csv]
"""
import csv, os, sys

SPEC = [["val", "a2019", "afo2019"], ["val", "e2019", "ebs2019"], ["share", "sh2019", "a2019", "e2019"], ["val", "a2020", "afo2020"], ["val", "e2020", "ebs2020"], ["share", "sh2020", "a2020", "e2020"], ["val", "a2021", "afo2021"], ["val", "e2021", "ebs2021"], ["share", "sh2021", "a2021", "e2021"], ["val", "a2022", "afo2022"], ["val", "e2022", "ebs2022"], ["share", "sh2022", "a2022", "e2022"], ["val", "a2023", "afo2023"], ["val", "e2023", "ebs2023"], ["share", "sh2023", "a2023", "e2023"], ["scale", "afobaka_mwh_2023", "a2023", 1], ["scale", "ebs_net_mwh_2023", "e2023", 1], ["scale", "afobaka_share_pct_2023", "sh2023", 1], ["scale", "afobaka_share_pct_2019", "sh2019", 1], ["val", "thermal_mwh_2023", "th2023"]]
EXPECTED = {"a2019": 663000.0, "e2019": 1366000.0, "sh2019": 48.535871156661784, "a2020": 676000.0, "e2020": 1379000.0, "sh2020": 49.02102973168963, "a2021": 850000.0, "e2021": 1348000.0, "sh2021": 63.05637982195845, "a2022": 960000.0, "e2022": 1377000.0, "sh2022": 69.71677559912854, "a2023": 937000.0, "e2023": 1470000.0, "sh2023": 63.74149659863946, "afobaka_mwh_2023": 937000.0, "ebs_net_mwh_2023": 1470000.0, "afobaka_share_pct_2023": 63.74149659863946, "afobaka_share_pct_2019": 48.535871156661784, "thermal_mwh_2023": 327000.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q640.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
