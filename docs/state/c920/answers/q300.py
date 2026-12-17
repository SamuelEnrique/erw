"""Reprint the figures of question q300 of chain 920 from q300.csv alone.

How much more electricity does the country use on the first working day after New Year than on New Year's Day itself?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q300.py [q300.csv]
"""
import csv, os, sys

SPEC = [["val", "nyd_2019", "nyd2019"], ["val", "fw_2019", "fw2019"], ["mean", "ow_2019", "ow2019"], ["pct", "fw_vs_nyd_2019", "fw_2019", "nyd_2019"], ["pct", "fw_vs_ow_2019", "fw_2019", "ow_2019"], ["val", "nyd_2020", "nyd2020"], ["val", "fw_2020", "fw2020"], ["mean", "ow_2020", "ow2020"], ["pct", "fw_vs_nyd_2020", "fw_2020", "nyd_2020"], ["pct", "fw_vs_ow_2020", "fw_2020", "ow_2020"], ["val", "nyd_2021", "nyd2021"], ["val", "fw_2021", "fw2021"], ["mean", "ow_2021", "ow2021"], ["pct", "fw_vs_nyd_2021", "fw_2021", "nyd_2021"], ["pct", "fw_vs_ow_2021", "fw_2021", "ow_2021"], ["val", "nyd_2022", "nyd2022"], ["val", "fw_2022", "fw2022"], ["mean", "ow_2022", "ow2022"], ["pct", "fw_vs_nyd_2022", "fw_2022", "nyd_2022"], ["pct", "fw_vs_ow_2022", "fw_2022", "ow_2022"], ["val", "nyd_2023", "nyd2023"], ["val", "fw_2023", "fw2023"], ["mean", "ow_2023", "ow2023"], ["pct", "fw_vs_nyd_2023", "fw_2023", "nyd_2023"], ["pct", "fw_vs_ow_2023", "fw_2023", "ow_2023"], ["val", "nyd_2024", "nyd2024"], ["val", "fw_2024", "fw2024"], ["mean", "ow_2024", "ow2024"], ["pct", "fw_vs_nyd_2024", "fw_2024", "nyd_2024"], ["pct", "fw_vs_ow_2024", "fw_2024", "ow_2024"], ["val", "nyd_2025", "nyd2025"], ["val", "fw_2025", "fw2025"], ["mean", "ow_2025", "ow2025"], ["pct", "fw_vs_nyd_2025", "fw_2025", "nyd_2025"], ["pct", "fw_vs_ow_2025", "fw_2025", "ow_2025"], ["val", "nyd_2026", "nyd2026"], ["val", "fw_2026", "fw2026"], ["mean", "ow_2026", "ow2026"], ["pct", "fw_vs_nyd_2026", "fw_2026", "nyd_2026"], ["pct", "fw_vs_ow_2026", "fw_2026", "ow_2026"]]
EXPECTED = {"nyd_2019": 9890602.0, "fw_2019": 11035534.0, "ow_2019": 11664281.705882354, "fw_vs_nyd_2019": 11.57595867268746, "fw_vs_ow_2019": -5.390367977526411, "nyd_2020": 9889047.0, "fw_2020": 10339231.0, "ow_2020": 10949359.88235294, "fw_vs_nyd_2020": 4.55234968546514, "fw_vs_ow_2020": -5.572279009079651, "nyd_2021": 10216795.0, "fw_2021": 10873366.0, "ow_2021": 11258983.8, "fw_vs_nyd_2021": 6.4263890975594595, "fw_vs_ow_2021": -3.4249787267657372, "nyd_2022": 9946170.0, "fw_2022": 11821511.0, "ow_2022": 11953245.133333333, "fw_vs_nyd_2022": 18.8549059587761, "fw_vs_ow_2022": -1.102078405185325, "nyd_2023": 9389054.0, "fw_2023": 9984103.0, "ow_2023": 11297421.5625, "fw_vs_nyd_2023": 6.337688546684261, "fw_vs_ow_2023": -11.624940746296952, "nyd_2024": 10655169.0, "fw_2024": 11691464.0, "ow_2024": 12029093.529411765, "fw_vs_nyd_2024": 9.725749070709245, "fw_vs_ow_2024": -2.8067744970661557, "nyd_2025": 10627495.0, "fw_2025": 11713634.0, "ow_2025": 12966017.235294119, "fw_vs_nyd_2025": 10.220084789501204, "fw_vs_ow_2025": -9.658966300654537, "nyd_2026": 11459648.0, "fw_2026": 11571294.0, "ow_2026": 12823432.9375, "fw_vs_nyd_2026": 0.9742533103983542, "fw_vs_ow_2026": -9.764459670064852}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q300.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
