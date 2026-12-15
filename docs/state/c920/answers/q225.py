"""Reprint the figures of question q225 of chain 920 from q225.csv alone.

Of what a Texan household pays for a kilowatt-hour, how much is the wholesale power itself?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q225.py [q225.csv]
"""
import csv, os, sys

SPEC = [["mean", "whole_plain_2024", "w2024"], ["mean", "home_plain_2024", "p2024"], ["share", "share_plain_2024", "whole_plain_2024", "home_plain_2024"], ["mean", "whole_plain_2025", "w2025"], ["mean", "home_plain_2025", "p2025"], ["share", "share_plain_2025", "whole_plain_2025", "home_plain_2025"], ["mean", "whole_plain_2026", "w2026"], ["mean", "home_plain_2026", "p2026"], ["share", "share_plain_2026", "whole_plain_2026", "home_plain_2026"]]
EXPECTED = {"whole_plain_2024": 26.466721532846716, "home_plain_2024": 147.77777777777777, "share_plain_2024": 17.909811563580487, "whole_plain_2025": 31.791118315018316, "home_plain_2025": 152.42222222222222, "share_plain_2025": 20.857272549581925, "whole_plain_2026": 31.937443589743587, "home_plain_2026": 160.6222222222222, "share_plain_2026": 19.883577221063387}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q225.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
