"""Reprint the figures of question q336 of chain 920 from q336.csv alone.

Whose electricity use has grown most since 2015: the US, China or India?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q336.py [q336.csv]
"""
import csv, os, sys

SPEC = [["val", "USA_2015", "USA_2015"], ["val", "USA_2024", "USA_2024"], ["diff", "grow_USA", "USA_2024", "USA_2015"], ["pct", "pct_USA", "USA_2024", "USA_2015"], ["val", "CHN_2015", "CHN_2015"], ["val", "CHN_2024", "CHN_2024"], ["diff", "grow_CHN", "CHN_2024", "CHN_2015"], ["pct", "pct_CHN", "CHN_2024", "CHN_2015"], ["val", "IND_2015", "IND_2015"], ["val", "IND_2024", "IND_2024"], ["diff", "grow_IND", "IND_2024", "IND_2015"], ["pct", "pct_IND", "IND_2024", "IND_2015"], ["ratio", "chn_grow_over_usa", "grow_CHN", "grow_USA"], ["ratio", "ind_grow_over_usa", "grow_IND", "grow_USA"]]
EXPECTED = {"USA_2015": 3914299175.67, "USA_2024": 4194340401.23, "grow_USA": 280041225.55999994, "pct_USA": 7.1543132753021155, "CHN_2015": 5509539800.0, "CHN_2024": 9793703016.900002, "grow_CHN": 4284163216.9000015, "pct_CHN": 77.75900297335181, "IND_2015": 1111964200.0, "IND_2024": 1757566374.7819998, "grow_IND": 645602174.7819998, "pct_IND": 58.05961871632197, "chn_grow_over_usa": 15.298330480924504, "ind_grow_over_usa": 2.3053826217585844}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q336.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
