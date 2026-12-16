"""Reprint the figures of question q590 of chain 920 from q590.csv alone.

How much of southeast Europe's electricity comes from the sun in December, against June?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q590.py [q590.csv]
"""
import csv, os, sys

SPEC = [["sum", "hu_sol_mwh_2025_12", "hu_sol_2025_12"], ["sum", "hu_load_mwh_2025_12", "hu_load_2025_12"], ["share", "hu_share_pct_2025_12", "hu_sol_mwh_2025_12", "hu_load_mwh_2025_12"], ["count", "hu_days_2025_12", "hu_sol_2025_12"], ["sum", "ro_sol_mwh_2025_12", "ro_sol_2025_12"], ["sum", "ro_load_mwh_2025_12", "ro_load_2025_12"], ["share", "ro_share_pct_2025_12", "ro_sol_mwh_2025_12", "ro_load_mwh_2025_12"], ["count", "ro_days_2025_12", "ro_sol_2025_12"], ["sum", "gr_sol_mwh_2025_12", "gr_sol_2025_12"], ["sum", "gr_load_mwh_2025_12", "gr_load_2025_12"], ["share", "gr_share_pct_2025_12", "gr_sol_mwh_2025_12", "gr_load_mwh_2025_12"], ["count", "gr_days_2025_12", "gr_sol_2025_12"], ["sum", "bg_sol_mwh_2025_12", "bg_sol_2025_12"], ["sum", "bg_load_mwh_2025_12", "bg_load_2025_12"], ["share", "bg_share_pct_2025_12", "bg_sol_mwh_2025_12", "bg_load_mwh_2025_12"], ["count", "bg_days_2025_12", "bg_sol_2025_12"], ["sum", "four_sol_mwh_2025_12", "all_sol_2025_12"], ["sum", "four_load_mwh_2025_12", "all_load_2025_12"], ["share", "four_share_pct_2025_12", "four_sol_mwh_2025_12", "four_load_mwh_2025_12"], ["sum", "hu_sol_mwh_2025_06", "hu_sol_2025_06"], ["sum", "hu_load_mwh_2025_06", "hu_load_2025_06"], ["share", "hu_share_pct_2025_06", "hu_sol_mwh_2025_06", "hu_load_mwh_2025_06"], ["count", "hu_days_2025_06", "hu_sol_2025_06"], ["sum", "ro_sol_mwh_2025_06", "ro_sol_2025_06"], ["sum", "ro_load_mwh_2025_06", "ro_load_2025_06"], ["share", "ro_share_pct_2025_06", "ro_sol_mwh_2025_06", "ro_load_mwh_2025_06"], ["count", "ro_days_2025_06", "ro_sol_2025_06"], ["sum", "gr_sol_mwh_2025_06", "gr_sol_2025_06"], ["sum", "gr_load_mwh_2025_06", "gr_load_2025_06"], ["share", "gr_share_pct_2025_06", "gr_sol_mwh_2025_06", "gr_load_mwh_2025_06"], ["count", "gr_days_2025_06", "gr_sol_2025_06"], ["sum", "bg_sol_mwh_2025_06", "bg_sol_2025_06"], ["sum", "bg_load_mwh_2025_06", "bg_load_2025_06"], ["share", "bg_share_pct_2025_06", "bg_sol_mwh_2025_06", "bg_load_mwh_2025_06"], ["count", "bg_days_2025_06", "bg_sol_2025_06"], ["sum", "four_sol_mwh_2025_06", "all_sol_2025_06"], ["sum", "four_load_mwh_2025_06", "all_load_2025_06"], ["share", "four_share_pct_2025_06", "four_sol_mwh_2025_06", "four_load_mwh_2025_06"]]
EXPECTED = {"hu_sol_mwh_2025_12": 140619.85, "hu_load_mwh_2025_12": 4124744.075, "hu_share_pct_2025_12": 3.40917757424744, "hu_days_2025_12": 31.0, "ro_sol_mwh_2025_12": 87080.75, "ro_load_mwh_2025_12": 4983898.5, "ro_share_pct_2025_12": 1.7472416422605719, "ro_days_2025_12": 31.0, "gr_sol_mwh_2025_12": 580787.0, "gr_load_mwh_2025_12": 4237755.0, "gr_share_pct_2025_12": 13.705063176139253, "gr_days_2025_12": 31.0, "bg_sol_mwh_2025_12": 316175.6, "bg_load_mwh_2025_12": 3896207.9, "bg_share_pct_2025_12": 8.114957109963255, "bg_days_2025_12": 31.0, "four_sol_mwh_2025_12": 1124663.2, "four_load_mwh_2025_12": 17242605.475, "four_share_pct_2025_12": 6.522582689899421, "hu_sol_mwh_2025_06": 983926.125, "hu_load_mwh_2025_06": 3188761.825, "hu_share_pct_2025_06": 30.856055704317143, "hu_days_2025_06": 30.0, "ro_sol_mwh_2025_06": 394190.75, "ro_load_mwh_2025_06": 4036653.2, "ro_share_pct_2025_06": 9.765286500212602, "ro_days_2025_06": 30.0, "gr_sol_mwh_2025_06": 1242219.0, "gr_load_mwh_2025_06": 4469183.0, "gr_share_pct_2025_06": 27.79521447208584, "gr_days_2025_06": 30.0, "bg_sol_mwh_2025_06": 799448.4, "bg_load_mwh_2025_06": 2609803.3, "bg_share_pct_2025_06": 30.632515484979272, "bg_days_2025_06": 30.0, "four_sol_mwh_2025_06": 3419784.275, "four_load_mwh_2025_06": 14304401.325, "four_share_pct_2025_06": 23.907217067681092}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q590.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
