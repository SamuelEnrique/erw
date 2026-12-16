"""Reprint the figures of question q420 of chain 920 from q420.csv alone.

Do Americans put out more CO2 for each person than people in Europe, China and India?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q420.py [q420.csv]
"""
import csv, os, sys

SPEC = [["val", "t_USA_2024", "USA2024"], ["val", "t_USA_2005", "USA2005"], ["pct", "change_USA_2005_2024", "t_USA_2024", "t_USA_2005"], ["val", "t_CHN_2024", "CHN2024"], ["val", "t_CHN_2005", "CHN2005"], ["pct", "change_CHN_2005_2024", "t_CHN_2024", "t_CHN_2005"], ["val", "t_IND_2024", "IND2024"], ["val", "t_IND_2005", "IND2005"], ["pct", "change_IND_2005_2024", "t_IND_2024", "t_IND_2005"], ["val", "t_EU27_2024", "EU272024"], ["val", "t_EU27_2005", "EU272005"], ["pct", "change_EU27_2005_2024", "t_EU27_2024", "t_EU27_2005"], ["val", "t_WORL_2024", "WORL2024"], ["val", "t_WORL_2005", "WORL2005"], ["pct", "change_WORL_2005_2024", "t_WORL_2024", "t_WORL_2005"], ["share", "us_share_2024", "t_USA_2024", "t_WORL_2024"], ["ratio", "china_over_us_2024", "t_CHN_2024", "t_USA_2024"]]
EXPECTED = {"t_USA_2024": 4782270920.0, "t_USA_2005": 6007148548.0, "change_USA_2005_2024": -20.390333586936293, "t_CHN_2024": 12715943177.949, "t_CHN_2005": 6120077564.125999, "change_CHN_2005_2024": 107.77421600807679, "t_IND_2024": 2871775026.006, "t_IND_2005": 1118583113.079, "change_IND_2005_2024": 156.73327197843912, "t_EU27_2024": 2567724066.943, "t_EU27_2005": 3718708981.045, "change_EU27_2005_2024": -30.951196234198463, "t_WORL_2024": 37928008921.28, "t_WORL_2005": 28700966697.098, "change_WORL_2005_2024": 32.14889004109733, "us_share_2024": 12.608810892039326, "china_over_us_2024": 2.6589759113749665}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q420.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
