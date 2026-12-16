"""Reprint the figures of question q356 of chain 920 from q356.csv alone.

How much of Ireland's electricity do data centres use, against its homes?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q356.py [q356.csv]
"""
import csv, os, sys

SPEC = [["val", "dc_2020", "dc2020"], ["val", "homes_2020", "ho2020"], ["val", "all_2020", "fi2020"], ["share", "dc_share_2020", "dc_2020", "all_2020"], ["share", "dc_vs_homes_2020", "dc_2020", "homes_2020"], ["val", "dc_2021", "dc2021"], ["val", "homes_2021", "ho2021"], ["val", "all_2021", "fi2021"], ["share", "dc_share_2021", "dc_2021", "all_2021"], ["share", "dc_vs_homes_2021", "dc_2021", "homes_2021"], ["val", "dc_2022", "dc2022"], ["val", "homes_2022", "ho2022"], ["val", "all_2022", "fi2022"], ["share", "dc_share_2022", "dc_2022", "all_2022"], ["share", "dc_vs_homes_2022", "dc_2022", "homes_2022"], ["val", "dc_2023", "dc2023"], ["val", "homes_2023", "ho2023"], ["val", "all_2023", "fi2023"], ["share", "dc_share_2023", "dc_2023", "all_2023"], ["share", "dc_vs_homes_2023", "dc_2023", "homes_2023"], ["val", "dc_2024", "dc2024"], ["val", "homes_2024", "ho2024"], ["val", "all_2024", "fi2024"], ["share", "dc_share_2024", "dc_2024", "all_2024"], ["share", "dc_vs_homes_2024", "dc_2024", "homes_2024"], ["pct", "dc_growth", "dc_2024", "dc_2020"]]
EXPECTED = {"dc_2020": 3027000.0, "homes_2020": 8682858.0, "all_2020": 28759051.0, "dc_share_2020": 10.525382078845368, "dc_vs_homes_2020": 34.86179320219218, "dc_2021": 4010000.0, "homes_2021": 8741723.0, "all_2021": 30025818.0, "dc_share_2021": 13.355173204606782, "dc_vs_homes_2021": 45.87196368496234, "dc_2022": 5271000.0, "homes_2022": 8207373.0, "all_2022": 30405404.0, "dc_share_2022": 17.335734134629487, "dc_vs_homes_2022": 64.22274216122503, "dc_2023": 6336000.0, "homes_2023": 8103767.0, "all_2023": 31642640.0, "dc_share_2023": 20.023613706062452, "dc_vs_homes_2023": 78.18586097058319, "dc_2024": 6969000.0, "homes_2024": 8370999.0, "all_2024": 32917009.0, "dc_share_2024": 21.17142538679623, "dc_vs_homes_2024": 83.25171225083172, "dc_growth": 130.22794846382558}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q356.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
