"""Reprint the figures of question q399 of chain 920 from q399.csv alone.

How much of Ontario's electricity came from nuclear plants this year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q399.py [q399.csv]
"""
import csv, os, sys

SPEC = [["sum", "total_2020", "all2020"], ["sum", "nuclear_2020", "nuc2020"], ["share", "nuclear_share_2020", "nuclear_2020", "total_2020"], ["sum", "gas_2020", "gas2020"], ["share", "gas_share_2020", "gas_2020", "total_2020"], ["sum", "total_2021", "all2021"], ["sum", "nuclear_2021", "nuc2021"], ["share", "nuclear_share_2021", "nuclear_2021", "total_2021"], ["sum", "gas_2021", "gas2021"], ["share", "gas_share_2021", "gas_2021", "total_2021"], ["sum", "total_2022", "all2022"], ["sum", "nuclear_2022", "nuc2022"], ["share", "nuclear_share_2022", "nuclear_2022", "total_2022"], ["sum", "gas_2022", "gas2022"], ["share", "gas_share_2022", "gas_2022", "total_2022"], ["sum", "total_2023", "all2023"], ["sum", "nuclear_2023", "nuc2023"], ["share", "nuclear_share_2023", "nuclear_2023", "total_2023"], ["sum", "gas_2023", "gas2023"], ["share", "gas_share_2023", "gas_2023", "total_2023"], ["sum", "total_2024", "all2024"], ["sum", "nuclear_2024", "nuc2024"], ["share", "nuclear_share_2024", "nuclear_2024", "total_2024"], ["sum", "gas_2024", "gas2024"], ["share", "gas_share_2024", "gas_2024", "total_2024"], ["sum", "total_2025", "all2025"], ["sum", "nuclear_2025", "nuc2025"], ["share", "nuclear_share_2025", "nuclear_2025", "total_2025"], ["sum", "gas_2025", "gas2025"], ["share", "gas_share_2025", "gas_2025", "total_2025"]]
EXPECTED = {"total_2020": 146685819.0, "nuclear_2020": 87445535.0, "nuclear_share_2020": 59.6141710194903, "gas_2020": 10047508.0, "gas_share_2020": 6.8496791772352585, "total_2021": 141874868.0, "nuclear_2021": 82445031.0, "nuclear_share_2021": 58.11108913243183, "gas_2021": 12578989.0, "gas_share_2021": 8.866256002437304, "total_2022": 146351795.0, "nuclear_2022": 78256351.0, "nuclear_share_2022": 53.471398147183635, "gas_2022": 15758906.0, "gas_share_2022": 10.767825567154814, "total_2023": 148639143.0, "nuclear_2023": 78767713.0, "nuclear_share_2023": 52.99257746662332, "gas_2023": 19809859.0, "gas_share_2023": 13.32748467205573, "total_2024": 156596631.0, "nuclear_2024": 79439896.0, "nuclear_share_2024": 50.7289942910713, "gas_2024": 25465152.0, "gas_share_2024": 16.26162187358935, "total_2025": 162411979.0, "nuclear_2025": 77919664.0, "nuclear_share_2025": 47.97654980855815, "gas_2025": 32175001.0, "gas_share_2025": 19.81073144857129}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q399.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
