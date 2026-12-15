"""Reprint the figures of question q16 of chain 920 from q16.csv alone.

Did the US make more electricity from the sun than from coal this year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q16.py [q16.csv]
"""
import csv, os, sys

SPEC = [["sum", "US_2015_solar", "US_2015_solar"], ["sum", "US_2015_coal", "US_2015_coal"], ["sum", "US_2016_solar", "US_2016_solar"], ["sum", "US_2016_coal", "US_2016_coal"], ["sum", "US_2017_solar", "US_2017_solar"], ["sum", "US_2017_coal", "US_2017_coal"], ["sum", "US_2018_solar", "US_2018_solar"], ["sum", "US_2018_coal", "US_2018_coal"], ["sum", "US_2019_solar", "US_2019_solar"], ["sum", "US_2019_coal", "US_2019_coal"], ["sum", "US_2020_solar", "US_2020_solar"], ["sum", "US_2020_coal", "US_2020_coal"], ["sum", "US_2021_solar", "US_2021_solar"], ["sum", "US_2021_coal", "US_2021_coal"], ["sum", "US_2022_solar", "US_2022_solar"], ["sum", "US_2022_coal", "US_2022_coal"], ["sum", "US_2023_solar", "US_2023_solar"], ["sum", "US_2023_coal", "US_2023_coal"], ["sum", "US_2024_solar", "US_2024_solar"], ["sum", "US_2024_coal", "US_2024_coal"], ["sum", "US_2025_solar", "US_2025_solar"], ["sum", "US_2025_coal", "US_2025_coal"], ["sum", "US_2026_solar", "US_2026_solar"], ["sum", "US_2026_coal", "US_2026_coal"], ["ratio", "US_2026_solar_over_coal", "US_2026_solar", "US_2026_coal"], ["sum", "TX_2015_solar", "TX_2015_solar"], ["sum", "TX_2015_coal", "TX_2015_coal"], ["sum", "TX_2016_solar", "TX_2016_solar"], ["sum", "TX_2016_coal", "TX_2016_coal"], ["sum", "TX_2017_solar", "TX_2017_solar"], ["sum", "TX_2017_coal", "TX_2017_coal"], ["sum", "TX_2018_solar", "TX_2018_solar"], ["sum", "TX_2018_coal", "TX_2018_coal"], ["sum", "TX_2019_solar", "TX_2019_solar"], ["sum", "TX_2019_coal", "TX_2019_coal"], ["sum", "TX_2020_solar", "TX_2020_solar"], ["sum", "TX_2020_coal", "TX_2020_coal"], ["sum", "TX_2021_solar", "TX_2021_solar"], ["sum", "TX_2021_coal", "TX_2021_coal"], ["sum", "TX_2022_solar", "TX_2022_solar"], ["sum", "TX_2022_coal", "TX_2022_coal"], ["sum", "TX_2023_solar", "TX_2023_solar"], ["sum", "TX_2023_coal", "TX_2023_coal"], ["sum", "TX_2024_solar", "TX_2024_solar"], ["sum", "TX_2024_coal", "TX_2024_coal"], ["sum", "TX_2025_solar", "TX_2025_solar"], ["sum", "TX_2025_coal", "TX_2025_coal"], ["sum", "TX_2026_solar", "TX_2026_solar"], ["sum", "TX_2026_coal", "TX_2026_coal"], ["ratio", "TX_2026_solar_over_coal", "TX_2026_solar", "TX_2026_coal"]]
EXPECTED = {"US_2015_solar": 19683767.53, "US_2015_coal": 1078917483.69, "US_2016_solar": 27672229.05, "US_2016_coal": 934267406.35, "US_2017_solar": 42393438.5, "US_2017_coal": 918528046.39, "US_2018_solar": 52003218.88, "US_2018_coal": 869086517.38, "US_2019_solar": 58026287.6, "US_2019_coal": 750049505.94, "US_2020_solar": 71255588.31, "US_2020_coal": 573818493.01, "US_2021_solar": 92104243.54, "US_2021_coal": 717975674.1, "US_2022_solar": 116670737.87, "US_2022_coal": 647525299.63, "US_2023_solar": 131851018.89999999, "US_2023_coal": 516608354.82, "US_2024_solar": 173563914.78, "US_2024_coal": 497541616.26, "US_2025_solar": 241315773.67, "US_2025_coal": 560330386.3199999, "US_2026_solar": 288377155.65999997, "US_2026_coal": 522893728.67, "US_2026_solar_over_coal": 0.5515024178880442, "TX_2015_solar": 296925.77999999997, "TX_2015_coal": 96297720.68, "TX_2016_solar": 522106.80000000005, "TX_2016_coal": 87461971.15, "TX_2017_solar": 1689222.98, "TX_2017_coal": 101714294.17, "TX_2018_solar": 2562099.69, "TX_2018_coal": 83676410.81, "TX_2019_solar": 3421519.46, "TX_2019_coal": 71750403.52, "TX_2020_solar": 6629911.33, "TX_2020_coal": 57848055.76, "TX_2021_solar": 11290053.85, "TX_2021_coal": 69340353.57000001, "TX_2022_solar": 18170585.62, "TX_2022_coal": 66411298.55, "TX_2023_solar": 22205846.69, "TX_2023_coal": 55005676.01, "TX_2024_solar": 30858404.13, "TX_2024_coal": 48838131.72, "TX_2025_solar": 51385738.78, "TX_2025_coal": 52513570.07, "TX_2026_solar": 64844653.83, "TX_2026_coal": 50219721.67, "TX_2026_solar_over_coal": 1.2912189011341448}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q16.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
