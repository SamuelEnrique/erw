"""Reprint the figures of question q207 of chain 920 from q207.csv alone.

Does the US send more propane abroad than it burns at home?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q207.py [q207.csv]
"""
import csv, os, sys

SPEC = [["sum", "exp_2017", "x2017"], ["sum", "use_2017", "u2017"], ["ratio", "ratio_2017", "exp_2017", "use_2017"], ["sum", "exp_2018", "x2018"], ["sum", "use_2018", "u2018"], ["ratio", "ratio_2018", "exp_2018", "use_2018"], ["sum", "exp_2019", "x2019"], ["sum", "use_2019", "u2019"], ["ratio", "ratio_2019", "exp_2019", "use_2019"], ["sum", "exp_2020", "x2020"], ["sum", "use_2020", "u2020"], ["ratio", "ratio_2020", "exp_2020", "use_2020"], ["sum", "exp_2021", "x2021"], ["sum", "use_2021", "u2021"], ["ratio", "ratio_2021", "exp_2021", "use_2021"], ["sum", "exp_2022", "x2022"], ["sum", "use_2022", "u2022"], ["ratio", "ratio_2022", "exp_2022", "use_2022"], ["sum", "exp_2023", "x2023"], ["sum", "use_2023", "u2023"], ["ratio", "ratio_2023", "exp_2023", "use_2023"], ["sum", "exp_2024", "x2024"], ["sum", "use_2024", "u2024"], ["ratio", "ratio_2024", "exp_2024", "use_2024"], ["sum", "exp_2025", "x2025"], ["sum", "use_2025", "u2025"], ["ratio", "ratio_2025", "exp_2025", "use_2025"], ["sum", "exp_2026", "x2026"], ["sum", "use_2026", "u2026"], ["ratio", "ratio_2026", "exp_2026", "use_2026"], ["pct", "exp_pct", "exp_2026", "exp_2017"], ["pct", "use_pct", "use_2026", "use_2017"]]
EXPECTED = {"exp_2017": 192159.0, "use_2017": 169937.0, "ratio_2017": 1.1307661074398159, "exp_2018": 193806.0, "use_2018": 188936.0, "ratio_2018": 1.0257759241224542, "exp_2019": 225579.0, "use_2019": 178112.0, "ratio_2019": 1.2665008533956161, "exp_2020": 258182.0, "use_2020": 171058.0, "ratio_2020": 1.5093243227443323, "exp_2021": 275630.0, "use_2021": 175345.0, "ratio_2021": 1.5719296244546466, "exp_2022": 296331.0, "use_2022": 177127.0, "ratio_2022": 1.672986049557662, "exp_2023": 332501.0, "use_2023": 157492.0, "ratio_2023": 2.111224697127473, "exp_2024": 363688.0, "use_2024": 163291.0, "ratio_2024": 2.227238488342897, "exp_2025": 375594.0, "use_2025": 188958.0, "ratio_2025": 1.9877115549487188, "exp_2026": 410790.0, "use_2026": 170117.0, "ratio_2026": 2.4147498486335874, "exp_pct": 113.77609167408238, "use_pct": 0.10592160624232072}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q207.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
