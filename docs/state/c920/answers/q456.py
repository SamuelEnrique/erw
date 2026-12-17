"""Reprint the figures of question q456 of chain 920 from q456.csv alone.

How much uranium did America's mines produce this year, against last year and the most held?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q456.py [q456.csv]
"""
import csv, os, sys

SPEC = [["val", "lb_2025-04", "lb_2025-04"], ["val", "lb_2025-07", "lb_2025-07"], ["val", "lb_2025-10", "lb_2025-10"], ["val", "lb_2026-01", "lb_2026-01"], ["val", "lb_2026-04", "lb_2026-04"], ["val", "facilities_2000-01", "facilities_2000-01"], ["val", "facilities_2001-01", "facilities_2001-01"], ["val", "facilities_2002-01", "facilities_2002-01"], ["val", "facilities_2003-01", "facilities_2003-01"], ["val", "facilities_2004-01", "facilities_2004-01"], ["val", "facilities_2005-01", "facilities_2005-01"], ["val", "facilities_2006-01", "facilities_2006-01"], ["val", "facilities_2007-01", "facilities_2007-01"], ["val", "facilities_2008-01", "facilities_2008-01"], ["val", "facilities_2009-01", "facilities_2009-01"], ["val", "facilities_2010-01", "facilities_2010-01"], ["val", "facilities_2011-01", "facilities_2011-01"], ["val", "facilities_2012-01", "facilities_2012-01"], ["val", "facilities_2013-01", "facilities_2013-01"], ["val", "facilities_2014-01", "facilities_2014-01"], ["val", "facilities_2015-01", "facilities_2015-01"], ["val", "facilities_2016-01", "facilities_2016-01"], ["val", "facilities_2017-01", "facilities_2017-01"], ["val", "facilities_2018-01", "facilities_2018-01"], ["val", "facilities_2019-01", "facilities_2019-01"], ["val", "facilities_2020-01", "facilities_2020-01"], ["val", "facilities_2021-01", "facilities_2021-01"], ["val", "facilities_2022-01", "facilities_2022-01"], ["val", "facilities_2023-01", "facilities_2023-01"], ["val", "facilities_2024-01", "facilities_2024-01"], ["val", "facilities_2025-01", "facilities_2025-01"], ["val", "facilities_2026-04", "facilities_2026-04"], ["pct", "change_q2", "lb_2026-04", "lb_2025-04"]]
EXPECTED = {"lb_2025-04": 477501.0, "lb_2025-07": 329623.0, "lb_2025-10": 1043474.0, "lb_2026-01": 1039075.0, "lb_2026-04": 1087504.0, "facilities_2000-01": 6.0, "facilities_2001-01": 4.0, "facilities_2002-01": 3.0, "facilities_2003-01": 2.0, "facilities_2004-01": 3.0, "facilities_2005-01": 4.0, "facilities_2006-01": 6.0, "facilities_2007-01": 6.0, "facilities_2008-01": 7.0, "facilities_2009-01": 4.0, "facilities_2010-01": 5.0, "facilities_2011-01": 6.0, "facilities_2012-01": 6.0, "facilities_2013-01": 7.0, "facilities_2014-01": 7.0, "facilities_2015-01": 4.0, "facilities_2016-01": 7.0, "facilities_2017-01": 7.0, "facilities_2018-01": 6.0, "facilities_2019-01": 5.0, "facilities_2020-01": 6.0, "facilities_2021-01": 3.0, "facilities_2022-01": 5.0, "facilities_2023-01": 5.0, "facilities_2024-01": 7.0, "facilities_2025-01": 7.0, "facilities_2026-04": 6.0, "change_q2": 127.7490518344464}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q456.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
