"""Reprint the figures of question q660 of chain 920 from q660.csv alone.

On Åland, the Finnish islands, how much of the electricity sold goes to homes, against ten years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q660.py [q660.csv]
"""
import csv, os, sys

SPEC = [["val", "hh2005", "hh2005"], ["val", "tot2005", "tot2005"], ["share", "households_share_pct_2005", "hh2005", "tot2005"], ["val", "hh2015", "hh2015"], ["val", "tot2015", "tot2015"], ["share", "households_share_pct_2015", "hh2015", "tot2015"], ["val", "hh2025", "hh2025"], ["val", "tot2025", "tot2025"], ["share", "households_share_pct_2025", "hh2025", "tot2025"], ["scale", "total_mwh_2025", "tot2025", 1], ["scale", "households_mwh_2025", "hh2025", 1], ["val", "exports_mwh_2018", "ex2018"], ["val", "exports_mwh_2019", "ex2019"], ["val", "exports_mwh_2020", "ex2020"], ["val", "exports_mwh_2021", "ex2021"], ["val", "exports_mwh_2022", "ex2022"], ["val", "exports_mwh_2023", "ex2023"], ["val", "exports_mwh_2024", "ex2024"], ["val", "exports_mwh_2025", "ex2025"]]
EXPECTED = {"hh2005": 105000.0, "tot2005": 241000.0, "households_share_pct_2005": 43.56846473029046, "hh2015": 118000.0, "tot2015": 264000.0, "households_share_pct_2015": 44.696969696969695, "hh2025": 121000.0, "tot2025": 276000.0, "households_share_pct_2025": 43.84057971014493, "total_mwh_2025": 276000.0, "households_mwh_2025": 121000.0, "exports_mwh_2018": 0.0, "exports_mwh_2019": 0.0, "exports_mwh_2020": 0.0, "exports_mwh_2021": 0.0, "exports_mwh_2022": 22000.0, "exports_mwh_2023": 38000.0, "exports_mwh_2024": 44000.0, "exports_mwh_2025": 47000.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q660.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
