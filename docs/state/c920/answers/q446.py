"""Reprint the figures of question q446 of chain 920 from q446.csv alone.

What does Texas pay to keep power in reserve now, against the years before the batteries came?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q446.py [q446.csv]
"""
import csv, os, sys

SPEC = [["mean", "plain_REGUP_2018", "REGUP_2018"], ["mean", "plain_REGUP_2019", "REGUP_2019"], ["mean", "plain_REGUP_2020", "REGUP_2020"], ["mean", "plain_REGUP_2021", "REGUP_2021"], ["mean", "plain_REGUP_2022", "REGUP_2022"], ["mean", "plain_REGUP_2023", "REGUP_2023"], ["mean", "plain_REGUP_2024", "REGUP_2024"], ["mean", "plain_REGUP_2025", "REGUP_2025"], ["mean", "plain_REGUP_2026", "REGUP_2026"], ["mean", "plain_REGDN_2018", "REGDN_2018"], ["mean", "plain_REGDN_2019", "REGDN_2019"], ["mean", "plain_REGDN_2020", "REGDN_2020"], ["mean", "plain_REGDN_2021", "REGDN_2021"], ["mean", "plain_REGDN_2022", "REGDN_2022"], ["mean", "plain_REGDN_2023", "REGDN_2023"], ["mean", "plain_REGDN_2024", "REGDN_2024"], ["mean", "plain_REGDN_2025", "REGDN_2025"], ["mean", "plain_REGDN_2026", "REGDN_2026"], ["mean", "plain_RRS_2018", "RRS_2018"], ["mean", "plain_RRS_2019", "RRS_2019"], ["mean", "plain_RRS_2020", "RRS_2020"], ["mean", "plain_RRS_2021", "RRS_2021"], ["mean", "plain_RRS_2022", "RRS_2022"], ["mean", "plain_RRS_2023", "RRS_2023"], ["mean", "plain_RRS_2024", "RRS_2024"], ["mean", "plain_RRS_2025", "RRS_2025"], ["mean", "plain_RRS_2026", "RRS_2026"], ["mean", "plain_NSPIN_2018", "NSPIN_2018"], ["mean", "plain_NSPIN_2019", "NSPIN_2019"], ["mean", "plain_NSPIN_2020", "NSPIN_2020"], ["mean", "plain_NSPIN_2021", "NSPIN_2021"], ["mean", "plain_NSPIN_2022", "NSPIN_2022"], ["mean", "plain_NSPIN_2023", "NSPIN_2023"], ["mean", "plain_NSPIN_2024", "NSPIN_2024"], ["mean", "plain_NSPIN_2025", "NSPIN_2025"], ["mean", "plain_NSPIN_2026", "NSPIN_2026"], ["mean", "plain_ECRS_2024", "ECRS_2024"], ["mean", "plain_ECRS_2025", "ECRS_2025"], ["mean", "plain_ECRS_2026", "ECRS_2026"]]
EXPECTED = {"plain_REGUP_2018": 14.51781, "plain_REGUP_2019": 25.929250000000003, "plain_REGUP_2020": 10.41732, "plain_REGUP_2021": 313.59573, "plain_REGUP_2022": 21.4994, "plain_REGUP_2023": 30.75102, "plain_REGUP_2024": 6.63681, "plain_REGUP_2025": 2.96127, "plain_REGUP_2026": 2.05852, "plain_REGDN_2018": 4.35359, "plain_REGDN_2019": 8.218720000000001, "plain_REGDN_2020": 7.07643, "plain_REGDN_2021": 120.99098, "plain_REGDN_2022": 9.03203, "plain_REGDN_2023": 15.74717, "plain_REGDN_2024": 3.82641, "plain_REGDN_2025": 1.5766399999999998, "plain_REGDN_2026": 1.3320500000000002, "plain_RRS_2018": 18.87975, "plain_RRS_2019": 31.49499, "plain_RRS_2020": 11.27673, "plain_RRS_2021": 401.47940000000006, "plain_RRS_2022": 19.749299999999998, "plain_RRS_2023": 24.29839, "plain_RRS_2024": 6.351249999999999, "plain_RRS_2025": 2.78718, "plain_RRS_2026": 1.57418, "plain_NSPIN_2018": 8.81822, "plain_NSPIN_2019": 17.43272, "plain_NSPIN_2020": 4.58419, "plain_NSPIN_2021": 171.26650999999998, "plain_NSPIN_2022": 22.15138, "plain_NSPIN_2023": 21.659, "plain_NSPIN_2024": 6.99221, "plain_NSPIN_2025": 2.84394, "plain_NSPIN_2026": 4.21014, "plain_ECRS_2024": 9.41733, "plain_ECRS_2025": 2.51206, "plain_ECRS_2026": 1.9464200000000003}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q446.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
