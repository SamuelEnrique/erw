"""Reprint the figures of question q251 of chain 920 from q251.csv alone.

How much of Hawaii's electricity is still made by burning oil, and how much less than ten years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q251.py [q251.csv]
"""
import csv, os, sys

SPEC = [["sum", "HI_ALL_2016", "HI_ALL_2016"], ["sum", "HI_PET_2016", "HI_PET_2016"], ["sum", "HI_COW_2016", "HI_COW_2016"], ["sum", "HI_SUN_2016", "HI_SUN_2016"], ["sum", "HI_DPV_2016", "HI_DPV_2016"], ["sum", "HI_WND_2016", "HI_WND_2016"], ["sum", "US_ALL_2016", "US_ALL_2016"], ["sum", "US_PET_2016", "US_PET_2016"], ["share", "US_PET_pct_2016", "US_PET_2016", "US_ALL_2016"], ["share", "HI_PET_pct_2016", "HI_PET_2016", "HI_ALL_2016"], ["sum", "HI_ALL_2026", "HI_ALL_2026"], ["sum", "HI_PET_2026", "HI_PET_2026"], ["sum", "HI_SUN_2026", "HI_SUN_2026"], ["sum", "HI_DPV_2026", "HI_DPV_2026"], ["sum", "HI_WND_2026", "HI_WND_2026"], ["sum", "US_ALL_2026", "US_ALL_2026"], ["sum", "US_PET_2026", "US_PET_2026"], ["share", "US_PET_pct_2026", "US_PET_2026", "US_ALL_2026"], ["share", "HI_PET_pct_2026", "HI_PET_2026", "HI_ALL_2026"]]
EXPECTED = {"HI_ALL_2016": 7442891.72, "HI_PET_2016": 5013511.08, "HI_COW_2016": 1118133.83, "HI_SUN_2016": 67544.06, "HI_DPV_2016": 588105.92, "HI_WND_2016": 459501.3, "US_ALL_2016": 3122179468.35, "US_PET_2016": 18728950.16, "US_PET_pct_2016": 0.5998678279022128, "HI_PET_pct_2016": 67.35972077261391, "HI_ALL_2026": 7042865.79, "HI_PET_2026": 5339048.15, "HI_SUN_2026": 706004.3, "HI_DPV_2026": 1362926.49, "HI_WND_2026": 400292.12, "US_ALL_2026": 3468022969.23, "US_PET_2026": 19328239.330000002, "US_PET_pct_2026": 0.5573273159229225, "HI_PET_pct_2026": 75.80789282653646}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q251.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
