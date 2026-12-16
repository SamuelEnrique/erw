"""Reprint the figures of question q490 of chain 920 from q490.csv alone.

Which country sells Europe the most crude oil now, against 2021?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q490.py [q490.csv]
"""
import csv, os, sys

SPEC = [["sum", "total_t_2025", "total_2025"], ["sum", "ru_t_2025", "ru_2025"], ["share", "ru_share_pct_2025", "ru_t_2025", "total_t_2025"], ["sum", "us_t_2025", "us_2025"], ["share", "us_share_pct_2025", "us_t_2025", "total_t_2025"], ["sum", "no_t_2025", "no_2025"], ["share", "no_share_pct_2025", "no_t_2025", "total_t_2025"], ["sum", "top_t_2025", "top_2025"], ["share", "top_share_pct_2025", "top_t_2025", "total_t_2025"], ["argmax", "top_partner_2025", "top_2025"], ["sum", "total_t_2021", "total_2021"], ["sum", "ru_t_2021", "ru_2021"], ["share", "ru_share_pct_2021", "ru_t_2021", "total_t_2021"], ["sum", "us_t_2021", "us_2021"], ["share", "us_share_pct_2021", "us_t_2021", "total_t_2021"], ["sum", "no_t_2021", "no_2021"], ["share", "no_share_pct_2021", "no_t_2021", "total_t_2021"], ["sum", "top_t_2021", "top_2021"], ["share", "top_share_pct_2021", "top_t_2021", "total_t_2021"], ["argmax", "top_partner_2021", "top_2021"]]
EXPECTED = {"total_t_2025": 455847433.0, "ru_t_2025": 9219773.0, "ru_share_pct_2025": 2.022556744330729, "us_t_2025": 59954665.0, "us_share_pct_2025": 13.152353322564394, "no_t_2025": 63430201.0, "no_share_pct_2025": 13.914787362639377, "top_t_2025": 63430201.0, "top_share_pct_2025": 13.914787362639377, "top_partner_2025": "NO", "total_t_2021": 446380750.0, "ru_t_2021": 112454090.0, "ru_share_pct_2021": 25.192414771470318, "us_t_2021": 37453601.0, "us_share_pct_2021": 8.390505414940048, "no_t_2021": 43708108.0, "no_share_pct_2021": 9.791665075162852, "top_t_2021": 112454090.0, "top_share_pct_2021": 25.192414771470318, "top_partner_2021": "RU"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q490.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
