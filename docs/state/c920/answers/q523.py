"""Reprint the figures of question q523 of chain 920 from q523.csv alone.

How much of the gas stored for winter sits in salt caverns, which can be drawn fastest on the coldest days?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q523.py [q523.csv]
"""
import csv, os, sys

SPEC = [["val", "salt_wg_2026-07", "salt_wg_2026-07"], ["val", "all_wg_2026-07", "all_wg_2026-07"], ["val", "salt_wg_2016-07", "salt_wg_2016-07"], ["val", "all_wg_2016-07", "all_wg_2016-07"], ["val", "salt_wd_2026-01", "salt_wd_2026-01"], ["val", "all_wd_2026-01", "all_wd_2026-01"], ["val", "salt_base_2026-07", "salt_base_2026-07"], ["val", "salt_total_2026-07", "salt_total_2026-07"], ["sum", "salt_wd_2025", "salt_wd_2025"], ["sum", "all_wd_2025", "all_wd_2025"], ["share", "salt_wg_share_pct_2026-07", "salt_wg_2026-07", "all_wg_2026-07"], ["share", "salt_wg_share_pct_2016-07", "salt_wg_2016-07", "all_wg_2016-07"], ["share", "salt_wd_share_pct_2026-01", "salt_wd_2026-01", "all_wd_2026-01"], ["share", "salt_wd_share_pct_2025", "salt_wd_2025", "all_wd_2025"]]
EXPECTED = {"salt_wg_2026-07": 295973.0, "all_wg_2026-07": 3137146.0, "salt_wg_2016-07": 318719.0, "all_wg_2016-07": 3318139.0, "salt_wd_2026-01": 195315.0, "all_wd_2026-01": 1013819.0, "salt_base_2026-07": 213067.0, "salt_total_2026-07": 509039.0, "salt_wd_2025": 972014.0, "all_wd_2025": 4127262.0, "salt_wg_share_pct_2026-07": 9.434466868931187, "salt_wg_share_pct_2016-07": 9.605354085528063, "salt_wd_share_pct_2026-01": 19.26527318979029, "salt_wd_share_pct_2025": 23.551061212009316}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q523.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
