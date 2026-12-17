"""Reprint the figures of question q569 of chain 920 from q569.csv alone.

How much of Kazakhstan's electricity comes from coal, against ten years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q569.py [q569.csv]
"""
import csv, os, sys

SPEC = [["sum", "output_mwh_2025", "out2025"], ["sum", "classes_mwh_2025", "cl2025"], ["sum", "wind_solar_mwh_2025", "ws2025"], ["sum", "hydro_mwh_2025", "hy2025"], ["sum", "output_mwh_2022", "out2022"], ["sum", "classes_mwh_2022", "cl2022"], ["sum", "wind_solar_mwh_2022", "ws2022"], ["sum", "hydro_mwh_2022", "hy2022"], ["pct", "output_change_pct", "output_mwh_2025", "output_mwh_2022"], ["ratio", "wind_solar_ratio", "wind_solar_mwh_2025", "wind_solar_mwh_2022"]]
EXPECTED = {"output_mwh_2025": 123782240.2, "classes_mwh_2025": 123782240.2, "wind_solar_mwh_2025": 7520186.7, "hydro_mwh_2025": 10402519.8, "output_mwh_2022": 113552093.4, "classes_mwh_2022": 113552093.4, "wind_solar_mwh_2022": 4218288.0, "hydro_mwh_2022": 9201246.0, "output_change_pct": 9.009210216814889, "wind_solar_ratio": 1.782758005143319}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q569.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
