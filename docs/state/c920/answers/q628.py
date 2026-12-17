"""Reprint the figures of question q628 of chain 920 from q628.csv alone.

Which state holds the most crude oil in its tanks?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q628.py [q628.csv]
"""
import csv, os, sys

SPEC = [["argmax", "top_state_2025-12", "st2025-12"], ["max", "top_kbbl_2025-12", "st2025-12"], ["val", "us_kbbl_2025-12", "us2025-12"], ["share", "top_share_pct_2025-12", "top_kbbl_2025-12", "us_kbbl_2025-12"], ["argmax", "top_state_2026-07", "st2026-07"], ["max", "top_kbbl_2026-07", "st2026-07"], ["val", "us_kbbl_2026-07", "us2026-07"], ["share", "top_share_pct_2026-07", "top_kbbl_2026-07", "us_kbbl_2026-07"]]
EXPECTED = {"top_state_2025-12": "STX", "top_kbbl_2025-12": 29003.0, "us_kbbl_2025-12": 100195.0, "top_share_pct_2025-12": 28.946554219272418, "top_state_2026-07": "STX", "top_kbbl_2026-07": 22802.0, "us_kbbl_2026-07": 83315.0, "top_share_pct_2026-07": 27.368421052631582}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q628.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
