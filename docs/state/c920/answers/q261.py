"""Reprint the figures of question q261 of chain 920 from q261.csv alone.

Is the week between Christmas and New Year the quietest week of the year on the grid?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q261.py [q261.csv]
"""
import csv, os, sys

SPEC = [["mean", "year_2019", "all2019"], ["mean", "xmas_week_2019", "xw2019"], ["mean", "quiet_week_2019", "qw2019"], ["pct", "xmas_vs_year_2019", "xmas_week_2019", "year_2019"], ["pct", "xmas_vs_quiet_2019", "xmas_week_2019", "quiet_week_2019"], ["mean", "year_2020", "all2020"], ["mean", "xmas_week_2020", "xw2020"], ["mean", "quiet_week_2020", "qw2020"], ["pct", "xmas_vs_year_2020", "xmas_week_2020", "year_2020"], ["pct", "xmas_vs_quiet_2020", "xmas_week_2020", "quiet_week_2020"], ["mean", "year_2021", "all2021"], ["mean", "xmas_week_2021", "xw2021"], ["mean", "quiet_week_2021", "qw2021"], ["pct", "xmas_vs_year_2021", "xmas_week_2021", "year_2021"], ["pct", "xmas_vs_quiet_2021", "xmas_week_2021", "quiet_week_2021"], ["mean", "year_2022", "all2022"], ["mean", "xmas_week_2022", "xw2022"], ["mean", "quiet_week_2022", "qw2022"], ["pct", "xmas_vs_year_2022", "xmas_week_2022", "year_2022"], ["pct", "xmas_vs_quiet_2022", "xmas_week_2022", "quiet_week_2022"], ["mean", "year_2023", "all2023"], ["mean", "xmas_week_2023", "xw2023"], ["mean", "quiet_week_2023", "qw2023"], ["pct", "xmas_vs_year_2023", "xmas_week_2023", "year_2023"], ["pct", "xmas_vs_quiet_2023", "xmas_week_2023", "quiet_week_2023"], ["mean", "year_2024", "all2024"], ["mean", "xmas_week_2024", "xw2024"], ["mean", "quiet_week_2024", "qw2024"], ["pct", "xmas_vs_year_2024", "xmas_week_2024", "year_2024"], ["pct", "xmas_vs_quiet_2024", "xmas_week_2024", "quiet_week_2024"], ["mean", "year_2025", "all2025"], ["mean", "xmas_week_2025", "xw2025"], ["mean", "quiet_week_2025", "qw2025"], ["pct", "xmas_vs_year_2025", "xmas_week_2025", "year_2025"], ["pct", "xmas_vs_quiet_2025", "xmas_week_2025", "quiet_week_2025"]]
EXPECTED = {"year_2019": 11004934.268493151, "xmas_week_2019": 9882467.857142856, "quiet_week_2019": 9315106.42857143, "xmas_vs_year_2019": -10.199664840924017, "xmas_vs_quiet_2019": 6.090767002202013, "year_2020": 10643290.56830601, "xmas_week_2020": 10736253.714285715, "quiet_week_2020": 8957828.142857144, "xmas_vs_year_2020": 0.8734436533804013, "xmas_vs_quiet_2020": 19.85331202013141, "year_2021": 10989988.416438356, "xmas_week_2021": 10081083.714285715, "quiet_week_2021": 9413604.285714285, "xmas_vs_year_2021": -8.27029718059703, "xmas_vs_quiet_2021": 7.090583036131748, "year_2022": 11347937.54520548, "xmas_week_2022": 11400818.142857144, "quiet_week_2022": 9671155.42857143, "xmas_vs_year_2022": 0.4659930268474666, "xmas_vs_quiet_2022": 17.88475769064557, "year_2023": 11174236.02739726, "xmas_week_2023": 10570254.0, "quiet_week_2023": 9681068.42857143, "xmas_vs_year_2023": -5.405130390269209, "xmas_vs_quiet_2023": 9.184787588158617, "year_2024": 11464529.959016394, "xmas_week_2024": 10509480.0, "quiet_week_2024": 9716739.857142856, "xmas_vs_year_2024": -8.330476368682572, "xmas_vs_quiet_2024": 8.158499193269986, "year_2025": 11776186.320547946, "xmas_week_2025": 11235290.0, "quiet_week_2025": 10166276.142857144, "xmas_vs_year_2025": -4.593136570913037, "xmas_vs_quiet_2025": 10.515294313483192}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q261.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
