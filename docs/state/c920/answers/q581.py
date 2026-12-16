"""Reprint the figures of question q581 of chain 920 from q581.csv alone.

How much more gas does Britain use in the winter quarter than in the summer quarter?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q581.py [q581.csv]
"""
import csv, os, sys

SPEC = [["val", "d_q1_2017", "q1_2017"], ["val", "d_q3_2016", "q3_2016"], ["ratio", "ratio_q1_2017_q3_2016", "d_q1_2017", "d_q3_2016"], ["val", "d_q1_2018", "q1_2018"], ["val", "d_q3_2017", "q3_2017"], ["ratio", "ratio_q1_2018_q3_2017", "d_q1_2018", "d_q3_2017"], ["val", "d_q1_2019", "q1_2019"], ["val", "d_q3_2018", "q3_2018"], ["ratio", "ratio_q1_2019_q3_2018", "d_q1_2019", "d_q3_2018"], ["val", "d_q1_2020", "q1_2020"], ["val", "d_q3_2019", "q3_2019"], ["ratio", "ratio_q1_2020_q3_2019", "d_q1_2020", "d_q3_2019"], ["val", "d_q1_2021", "q1_2021"], ["val", "d_q3_2020", "q3_2020"], ["ratio", "ratio_q1_2021_q3_2020", "d_q1_2021", "d_q3_2020"], ["val", "d_q1_2022", "q1_2022"], ["val", "d_q3_2021", "q3_2021"], ["ratio", "ratio_q1_2022_q3_2021", "d_q1_2022", "d_q3_2021"], ["val", "d_q1_2023", "q1_2023"], ["val", "d_q3_2022", "q3_2022"], ["ratio", "ratio_q1_2023_q3_2022", "d_q1_2023", "d_q3_2022"], ["val", "d_q1_2024", "q1_2024"], ["val", "d_q3_2023", "q3_2023"], ["ratio", "ratio_q1_2024_q3_2023", "d_q1_2024", "d_q3_2023"], ["val", "d_q1_2025", "q1_2025"], ["val", "d_q3_2024", "q3_2024"], ["ratio", "ratio_q1_2025_q3_2024", "d_q1_2025", "d_q3_2024"], ["val", "d_q1_2026", "q1_2026"], ["val", "d_q3_2025", "q3_2025"], ["ratio", "ratio_q1_2026_q3_2025", "d_q1_2026", "d_q3_2025"], ["val", "demand_mwh_2026q1", "q1_2026"], ["val", "demand_mwh_2025q3", "q3_2025"], ["val", "domestic_mwh_2026q1", "dom_q1_2026"], ["val", "domestic_mwh_2025q3", "dom_q3_2025"], ["ratio", "domestic_ratio_2026q1_2025q3", "domestic_mwh_2026q1", "domestic_mwh_2025q3"]]
EXPECTED = {"d_q1_2017": 290287910.0, "d_q3_2016": 139763840.0, "ratio_q1_2017_q3_2016": 2.0769886545761764, "d_q1_2018": 314115410.0, "d_q3_2017": 143061480.0, "ratio_q1_2018_q3_2017": 2.195667275356022, "d_q1_2019": 281865800.0, "d_q3_2018": 140026910.0, "ratio_q1_2019_q3_2018": 2.0129402269892265, "d_q1_2020": 267299480.0, "d_q3_2019": 131631410.0, "ratio_q1_2020_q3_2019": 2.0306663888201153, "d_q1_2021": 289709680.0, "d_q3_2020": 141413030.0, "ratio_q1_2021_q3_2020": 2.048677409712528, "d_q1_2022": 262086710.0, "d_q3_2021": 131539630.0, "ratio_q1_2022_q3_2021": 1.9924543652737963, "d_q1_2023": 241420420.0, "d_q3_2022": 139298940.0, "ratio_q1_2023_q3_2022": 1.7331102447728604, "d_q1_2024": 236915230.0, "d_q3_2023": 116240500.0, "ratio_q1_2024_q3_2023": 2.0381470313703054, "d_q1_2025": 252444350.0, "d_q3_2024": 105358430.0, "ratio_q1_2025_q3_2024": 2.39605269364777, "d_q1_2026": 235879070.0, "d_q3_2025": 104316510.0, "ratio_q1_2026_q3_2025": 2.2611863644594705, "demand_mwh_2026q1": 235879070.0, "demand_mwh_2025q3": 104316510.0, "domestic_mwh_2026q1": 109125810.0, "domestic_mwh_2025q3": 19636300.0, "domestic_ratio_2026q1_2025q3": 5.5573509266002254}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q581.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
