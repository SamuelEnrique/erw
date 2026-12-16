"""Reprint the figures of question q352 of chain 920 from q352.csv alone.

Are fewer drilling rigs at work than a year ago, while the oil keeps coming?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q352.py [q352.csv]
"""
import csv, os, sys

SPEC = [["val", "rigs_2014", "rig2014"], ["val", "oil_2014", "oil2014"], ["val", "rigs_2015", "rig2015"], ["val", "oil_2015", "oil2015"], ["val", "rigs_2016", "rig2016"], ["val", "oil_2016", "oil2016"], ["val", "rigs_2017", "rig2017"], ["val", "oil_2017", "oil2017"], ["val", "rigs_2018", "rig2018"], ["val", "oil_2018", "oil2018"], ["val", "rigs_2019", "rig2019"], ["val", "oil_2019", "oil2019"], ["val", "rigs_2020", "rig2020"], ["val", "oil_2020", "oil2020"], ["val", "rigs_2021", "rig2021"], ["val", "oil_2021", "oil2021"], ["val", "rigs_2022", "rig2022"], ["val", "oil_2022", "oil2022"], ["val", "rigs_2023", "rig2023"], ["val", "oil_2023", "oil2023"], ["val", "rigs_2024", "rig2024"], ["val", "oil_2024", "oil2024"], ["val", "rigs_2025", "rig2025"], ["val", "oil_2025", "oil2025"], ["val", "rigs_2026", "rig2026"], ["val", "oil_2026", "oil2026"], ["pct", "rigs_vs_last", "rigs_2026", "rigs_2025"], ["pct", "oil_vs_last", "oil_2026", "oil_2025"], ["val", "rig_peak", "rig_peak"], ["pct", "rigs_vs_2014", "rigs_2026", "rigs_2014"], ["pct", "oil_vs_2014", "oil_2026", "oil_2014"]]
EXPECTED = {"rigs_2014": 1769.0, "oil_2014": 228166.0, "rigs_2015": 1348.0, "oil_2015": 265570.0, "rigs_2016": 532.0, "oil_2016": 263112.0, "rigs_2017": 744.0, "oil_2017": 255371.0, "rigs_2018": 969.0, "oil_2018": 288314.0, "rigs_2019": 1048.0, "oil_2019": 327388.0, "rigs_2020": 790.0, "oil_2020": 373519.0, "rigs_2021": 397.0, "oil_2021": 278682.0, "rigs_2022": 636.0, "oil_2022": 322491.0, "rigs_2023": 758.0, "oil_2023": 354071.0, "rigs_2024": 622.0, "oil_2024": 381808.0, "rigs_2025": 590.0, "oil_2025": 371533.0, "rigs_2026": 551.0, "oil_2026": 383894.0, "rigs_vs_last": -6.610169491525419, "oil_vs_last": 3.327026132268207, "rig_peak": 1930.0, "rigs_vs_2014": -68.85245901639344, "oil_vs_2014": 68.25206209514126}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q352.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
