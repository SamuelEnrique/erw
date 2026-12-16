"""Reprint the figures of question q250 of chain 920 from q250.csv alone.

What does a kilowatt-hour cost in Puerto Rico, and how much of its power comes from oil?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q250.py [q250.csv]
"""
import csv, os, sys

SPEC = [["sum", "pr_usd", "pr_usd"], ["sum", "pr_mwh", "pr_mwh"], ["sum", "pr_cus", "pr_cus"], ["ratio", "pr_usd_mwh", "pr_usd", "pr_mwh"], ["sum", "us_mwh", "us_mwh"], ["sum", "PR_ALL", "PR_ALL"], ["sum", "PR_PET", "PR_PET"], ["sum", "PR_NG", "PR_NG"], ["sum", "PR_COW", "PR_COW"], ["sum", "PR_SUN", "PR_SUN"], ["sum", "PR_WND", "PR_WND"], ["share", "PR_PET_pct", "PR_PET", "PR_ALL"], ["share", "PR_NG_pct", "PR_NG", "PR_ALL"], ["share", "PR_COW_pct", "PR_COW", "PR_ALL"], ["share", "PR_SUN_pct", "PR_SUN", "PR_ALL"], ["sum", "US_ALL", "US_ALL"], ["sum", "US_PET", "US_PET"], ["sum", "US_NG", "US_NG"], ["sum", "US_COW", "US_COW"], ["sum", "US_SUN", "US_SUN"], ["sum", "US_WND", "US_WND"], ["share", "US_PET_pct", "US_PET", "US_ALL"], ["share", "US_NG_pct", "US_NG", "US_ALL"], ["share", "US_COW_pct", "US_COW", "US_ALL"], ["share", "US_SUN_pct", "US_SUN", "US_ALL"], ["sum", "HI_ALL", "HI_ALL"], ["sum", "HI_PET", "HI_PET"], ["sum", "HI_SUN", "HI_SUN"], ["sum", "HI_WND", "HI_WND"], ["share", "HI_PET_pct", "HI_PET", "HI_ALL"], ["share", "HI_SUN_pct", "HI_SUN", "HI_ALL"]]
EXPECTED = {"pr_usd": 1641443000.0, "pr_mwh": 6871934.0, "pr_cus": 1387840.0, "pr_usd_mwh": 238.86186916230568, "us_mwh": 1519150969.1, "PR_ALL": 12536998.66, "PR_PET": 3938962.41, "PR_NG": 5863305.6, "PR_COW": 2401660.0, "PR_SUN": 155500.66, "PR_WND": 177967.0, "PR_PET_pct": 31.418703286357374, "PR_NG_pct": 46.76801648473654, "PR_COW_pct": 19.156578580985506, "PR_SUN_pct": 1.2403340242520215, "US_ALL": 3468022969.23, "US_PET": 19328239.330000002, "US_NG": 1428130927.08, "US_COW": 522893728.67, "US_SUN": 288377155.65999997, "US_WND": 367014437.03, "US_PET_pct": 0.5573273159229225, "US_NG_pct": 41.17997313602238, "US_COW_pct": 15.077573975413932, "US_SUN_pct": 8.315318503326635, "HI_ALL": 7042865.79, "HI_PET": 5339048.15, "HI_SUN": 706004.3, "HI_WND": 400292.12, "HI_PET_pct": 75.80789282653646, "HI_SUN_pct": 10.024389517722161}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q250.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
