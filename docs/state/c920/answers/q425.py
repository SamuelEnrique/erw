"""Reprint the figures of question q425 of chain 920 from q425.csv alone.

How much solar and wind power did California throw away this year, against last year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q425.py [q425.csv]
"""
import csv, os, sys

SPEC = [["sum", "mwh_2015", "c2015"], ["sum", "mwh_2016", "c2016"], ["sum", "mwh_2017", "c2017"], ["sum", "mwh_2018", "c2018"], ["sum", "mwh_2019", "c2019"], ["sum", "mwh_2020", "c2020"], ["sum", "mwh_2021", "c2021"], ["sum", "mwh_2022", "c2022"], ["sum", "mwh_2023", "c2023"], ["sum", "mwh_2024", "c2024"], ["sum", "mwh_2025", "c2025"], ["sum", "mwh_2026_ytd", "c2026_ytd"], ["sum", "mwh_2025_ytd", "c2025_ytd"], ["pct", "change_ytd", "mwh_2026_ytd", "mwh_2025_ytd"], ["sum", "solar_2025", "s2025"], ["share", "solar_share_2025", "solar_2025", "mwh_2025"], ["sum", "gen_2025", "g2025"], ["sum", "local_2026", "loc2026"], ["sum", "system_2026", "sys2026"], ["sum", "mwh_2025_04", "m2025_04"], ["sum", "mwh_2025_05", "m2025_05"], ["sum", "mwh_2026_04", "m2026_04"], ["sum", "mwh_2026_05", "m2026_05"]]
EXPECTED = {"mwh_2015": 187769.977, "mwh_2016": 302162.475, "mwh_2017": 379417.723, "mwh_2018": 461042.682, "mwh_2019": 965241.412, "mwh_2020": 1587495.954, "mwh_2021": 1504802.592, "mwh_2022": 2449248.155, "mwh_2023": 2659525.801, "mwh_2024": 3423376.593, "mwh_2025": 3765627.878, "mwh_2026_ytd": 5663404.437, "mwh_2025_ytd": 3745477.443, "change_ytd": 51.206475627945736, "solar_2025": 3482322.883, "solar_share_2025": 92.47655360065825, "gen_2025": 79321347.508, "local_2026": 4667286.605, "system_2026": 996117.83, "mwh_2025_04": 738184.8, "mwh_2025_05": 451682.969, "mwh_2026_04": 1459998.034, "mwh_2026_05": 1448984.51}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q425.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
