"""Reprint the figures of question q133 of chain 920 from q133.csv alone.

Did the country's dams make less electricity than usual this year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q133.py [q133.csv]
"""
import csv, os, sys

SPEC = [["sum", "h2001", "h2001"], ["sum", "h2002", "h2002"], ["sum", "h2003", "h2003"], ["sum", "h2004", "h2004"], ["sum", "h2005", "h2005"], ["sum", "h2006", "h2006"], ["sum", "h2007", "h2007"], ["sum", "h2008", "h2008"], ["sum", "h2009", "h2009"], ["sum", "h2010", "h2010"], ["sum", "h2011", "h2011"], ["sum", "h2012", "h2012"], ["sum", "h2013", "h2013"], ["sum", "h2014", "h2014"], ["sum", "h2015", "h2015"], ["sum", "h2016", "h2016"], ["sum", "h2017", "h2017"], ["sum", "h2018", "h2018"], ["sum", "h2019", "h2019"], ["sum", "h2020", "h2020"], ["sum", "h2021", "h2021"], ["sum", "h2022", "h2022"], ["sum", "h2023", "h2023"], ["sum", "h2024", "h2024"], ["sum", "h2025", "h2025"], ["sum", "h2026", "h2026"], ["sum", "ten_sum", "ten"], ["scale", "ten_avg", "ten_sum", 0.1], ["pct", "h26_vs_avg", "h2026", "ten_avg"], ["pct", "h26_vs_25", "h2026", "h2025"]]
EXPECTED = {"h2001": 166967299.0, "h2002": 205758928.0, "h2003": 213618310.0, "h2004": 202406750.1, "h2005": 210821070.15, "h2006": 230323564.89, "h2007": 198689813.04, "h2008": 202832018.02, "h2009": 208016516.69, "h2010": 199789471.56, "h2011": 255155042.7, "h2012": 218020851.24, "h2013": 212561655.57, "h2014": 201253698.04, "h2015": 189946290.45000002, "h2016": 209137266.71, "h2017": 240498574.55, "h2018": 228265920.17, "h2019": 227872138.91, "h2020": 224062982.38, "h2021": 191516780.9, "h2022": 202093560.13, "h2023": 193276446.95, "h2024": 191287279.26, "h2025": 188615185.4, "h2026": 196414790.6, "ten_sum": 2096626135.36, "ten_avg": 209662613.536, "h26_vs_avg": -6.31863865119916, "h26_vs_25": 4.135194726479319}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q133.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
