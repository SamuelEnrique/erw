"""Reprint the figures of question q377 of chain 920 from q377.csv alone.

How many Americans claimed an energy tax credit on their tax return, and for how much?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q377.py [q377.csv]
"""
import csv, os, sys

SPEC = [["val", "energy_efficient_home_improvement_credit_amount_2023", "energy_efficient_home_improvement_credit_amount_2023"], ["val", "energy_efficient_home_improvement_credit_returns_2023", "energy_efficient_home_improvement_credit_returns_2023"], ["val", "residential_clean_energy_credit_amount_2023", "residential_clean_energy_credit_amount_2023"], ["val", "residential_clean_energy_credit_returns_2023", "residential_clean_energy_credit_returns_2023"], ["val", "residential_energy_credit_amount_2015", "residential_energy_credit_amount_2015"], ["val", "residential_energy_credit_amount_2016", "residential_energy_credit_amount_2016"], ["val", "residential_energy_credit_amount_2017", "residential_energy_credit_amount_2017"], ["val", "residential_energy_credit_amount_2018", "residential_energy_credit_amount_2018"], ["val", "residential_energy_credit_amount_2019", "residential_energy_credit_amount_2019"], ["val", "residential_energy_credit_amount_2020", "residential_energy_credit_amount_2020"], ["val", "residential_energy_credit_amount_2021", "residential_energy_credit_amount_2021"], ["val", "residential_energy_credit_amount_2022", "residential_energy_credit_amount_2022"], ["val", "residential_energy_credit_returns_2015", "residential_energy_credit_returns_2015"], ["val", "residential_energy_credit_returns_2016", "residential_energy_credit_returns_2016"], ["val", "residential_energy_credit_returns_2017", "residential_energy_credit_returns_2017"], ["val", "residential_energy_credit_returns_2018", "residential_energy_credit_returns_2018"], ["val", "residential_energy_credit_returns_2019", "residential_energy_credit_returns_2019"], ["val", "residential_energy_credit_returns_2020", "residential_energy_credit_returns_2020"], ["val", "residential_energy_credit_returns_2021", "residential_energy_credit_returns_2021"], ["val", "residential_energy_credit_returns_2022", "residential_energy_credit_returns_2022"], ["ratio", "usd_per_return_hi_2023", "energy_efficient_home_improvement_credit_amount_2023", "energy_efficient_home_improvement_credit_returns_2023"], ["ratio", "usd_per_return_ce_2023", "residential_clean_energy_credit_amount_2023", "residential_clean_energy_credit_returns_2023"], ["ratio", "usd_per_return_2022", "residential_energy_credit_amount_2022", "residential_energy_credit_returns_2022"]]
EXPECTED = {"energy_efficient_home_improvement_credit_amount_2023": 2324249000.0, "energy_efficient_home_improvement_credit_returns_2023": 2612610.0, "residential_clean_energy_credit_amount_2023": 7791024000.0, "residential_clean_energy_credit_returns_2023": 1518210.0, "residential_energy_credit_amount_2015": 2169448000.0, "residential_energy_credit_amount_2016": 2411733000.0, "residential_energy_credit_amount_2017": 2189071000.0, "residential_energy_credit_amount_2018": 2396771000.0, "residential_energy_credit_amount_2019": 3443881000.0, "residential_energy_credit_amount_2020": 3572223000.0, "residential_energy_credit_amount_2021": 5029606000.0, "residential_energy_credit_amount_2022": 7983695000.0, "residential_energy_credit_returns_2015": 2605570.0, "residential_energy_credit_returns_2016": 2722810.0, "residential_energy_credit_returns_2017": 1593770.0, "residential_energy_credit_returns_2018": 726440.0, "residential_energy_credit_returns_2019": 1938410.0, "residential_energy_credit_returns_2020": 2270260.0, "residential_energy_credit_returns_2021": 2625570.0, "residential_energy_credit_returns_2022": 3220260.0, "usd_per_return_hi_2023": 889.6272310065414, "usd_per_return_ce_2023": 5131.716956152311, "usd_per_return_2022": 2479.2082005800776}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q377.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
