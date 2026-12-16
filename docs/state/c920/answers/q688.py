"""Reprint the figures of question q688 of chain 920 from q688.csv alone.

In which month of 2026 did a Texas battery earn the most, and from what?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q688.py [q688.csv]
"""
import csv, os, sys

SPEC = [["argmax", "dayahead_top_month", "dayahead_t"], ["max", "dayahead_top_usd_per_mw", "dayahead_t"], ["sum", "dayahead_year_usd_per_mw", "dayahead_t"], ["argmax", "foresight_top_month", "foresight_t"], ["max", "foresight_top_usd_per_mw", "foresight_t"], ["sum", "foresight_year_usd_per_mw", "foresight_t"], ["sum", "dayahead_janoct_2018", "jo2018"], ["count", "dayahead_janoct_months_2018", "jo2018"], ["sum", "dayahead_janoct_2019", "jo2019"], ["count", "dayahead_janoct_months_2019", "jo2019"], ["sum", "dayahead_janoct_2020", "jo2020"], ["count", "dayahead_janoct_months_2020", "jo2020"], ["sum", "dayahead_janoct_2021", "jo2021"], ["count", "dayahead_janoct_months_2021", "jo2021"], ["sum", "dayahead_janoct_2022", "jo2022"], ["count", "dayahead_janoct_months_2022", "jo2022"], ["sum", "dayahead_janoct_2023", "jo2023"], ["count", "dayahead_janoct_months_2023", "jo2023"], ["sum", "dayahead_janoct_2024", "jo2024"], ["count", "dayahead_janoct_months_2024", "jo2024"], ["sum", "dayahead_janoct_2025", "jo2025"], ["count", "dayahead_janoct_months_2025", "jo2025"], ["sum", "dayahead_janoct_2026", "jo2026"], ["count", "dayahead_janoct_months_2026", "jo2026"]]
EXPECTED = {"dayahead_top_month": "2026-01", "dayahead_top_usd_per_mw": 11329.8106, "dayahead_year_usd_per_mw": 41330.2082, "foresight_top_month": "2026-01", "foresight_top_usd_per_mw": 11334.0013, "foresight_year_usd_per_mw": 47702.807, "dayahead_janoct_2018": 180917.8975, "dayahead_janoct_months_2018": 10.0, "dayahead_janoct_2019": 292018.9326, "dayahead_janoct_months_2019": 10.0, "dayahead_janoct_2020": 133577.2988, "dayahead_janoct_months_2020": 10.0, "dayahead_janoct_2021": 3344423.5531, "dayahead_janoct_months_2021": 10.0, "dayahead_janoct_2022": 255778.2866, "dayahead_janoct_months_2022": 10.0, "dayahead_janoct_2023": 403871.0164, "dayahead_janoct_months_2023": 10.0, "dayahead_janoct_2024": 98015.17109999999, "dayahead_janoct_months_2024": 10.0, "dayahead_janoct_2025": 46886.6098, "dayahead_janoct_months_2025": 10.0, "dayahead_janoct_2026": 41330.2082, "dayahead_janoct_months_2026": 10.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q688.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
