"""Reprint the figures of question q509 of chain 920 from q509.csv alone.

How much of the Netherlands' electricity comes from wind and sun now, against five years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q509.py [q509.csv]
"""
import csv, os, sys

SPEC = [["sum", "wind_2026_jj", "wind_2026_jj"], ["sum", "solar_2026_jj", "solar_2026_jj"], ["sum", "tot_2026_jj", "tot_2026_jj"], ["sum", "gas_2026_jj", "gas_2026_jj"], ["count", "months_2026_jj", "tot_2026_jj"], ["share", "wind_share_pct_2026_jj", "wind_2026_jj", "tot_2026_jj"], ["share", "solar_share_pct_2026_jj", "solar_2026_jj", "tot_2026_jj"], ["share", "gas_share_pct_2026_jj", "gas_2026_jj", "tot_2026_jj"], ["sum", "wind_2021_jj", "wind_2021_jj"], ["sum", "solar_2021_jj", "solar_2021_jj"], ["sum", "tot_2021_jj", "tot_2021_jj"], ["sum", "gas_2021_jj", "gas_2021_jj"], ["count", "months_2021_jj", "tot_2021_jj"], ["share", "wind_share_pct_2021_jj", "wind_2021_jj", "tot_2021_jj"], ["share", "solar_share_pct_2021_jj", "solar_2021_jj", "tot_2021_jj"], ["share", "gas_share_pct_2021_jj", "gas_2021_jj", "tot_2021_jj"], ["sum", "wind_2025_year", "wind_2025_year"], ["sum", "solar_2025_year", "solar_2025_year"], ["sum", "tot_2025_year", "tot_2025_year"], ["sum", "gas_2025_year", "gas_2025_year"], ["count", "months_2025_year", "tot_2025_year"], ["share", "wind_share_pct_2025_year", "wind_2025_year", "tot_2025_year"], ["share", "solar_share_pct_2025_year", "solar_2025_year", "tot_2025_year"], ["share", "gas_share_pct_2025_year", "gas_2025_year", "tot_2025_year"], ["sum", "wind_2020_year", "wind_2020_year"], ["sum", "solar_2020_year", "solar_2020_year"], ["sum", "tot_2020_year", "tot_2020_year"], ["sum", "gas_2020_year", "gas_2020_year"], ["count", "months_2020_year", "tot_2020_year"], ["share", "wind_share_pct_2020_year", "wind_2020_year", "tot_2020_year"], ["share", "solar_share_pct_2020_year", "solar_2020_year", "tot_2020_year"], ["share", "gas_share_pct_2020_year", "gas_2020_year", "tot_2020_year"]]
EXPECTED = {"wind_2026_jj": 18048000.0, "solar_2026_jj": 18772000.0, "tot_2026_jj": 79491000.0, "gas_2026_jj": 27422000.0, "months_2026_jj": 7.0, "wind_share_pct_2026_jj": 22.70445710835189, "solar_share_pct_2026_jj": 23.615252041111574, "gas_share_pct_2026_jj": 34.496987080298396, "wind_2021_jj": 9550000.0, "solar_2021_jj": 7669000.0, "tot_2021_jj": 69780000.0, "gas_2021_jj": 35702000.0, "months_2021_jj": 7.0, "wind_share_pct_2021_jj": 13.685869876755518, "solar_share_pct_2021_jj": 10.990255087417598, "gas_share_pct_2021_jj": 51.16365720836916, "wind_2025_year": 32037000.0, "solar_2025_year": 25880000.0, "tot_2025_year": 131543000.0, "gas_2025_year": 47932000.0, "months_2025_year": 12.0, "wind_share_pct_2025_year": 24.35477372418145, "solar_share_pct_2025_year": 19.674174984605795, "gas_share_pct_2025_year": 36.43827493671271, "wind_2020_year": 15278000.0, "solar_2020_year": 8566000.0, "tot_2020_year": 119838000.0, "gas_2020_year": 71197000.0, "months_2020_year": 12.0, "wind_share_pct_2020_year": 12.748877651496187, "solar_share_pct_2020_year": 7.147983110532552, "gas_share_pct_2020_year": 59.41103823495052}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q509.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
