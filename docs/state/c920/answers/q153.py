"""Reprint the figures of question q153 of chain 920 from q153.csv alone.

Which states make electricity from the heat of the earth, and how much?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q153.py [q153.csv]
"""
import csv, os, sys

SPEC = [["sum", "CA_g", "CA_g"], ["sum", "CA_a", "CA_a"], ["share", "CA_sh", "CA_g", "CA_a"], ["sum", "HI_g", "HI_g"], ["sum", "HI_a", "HI_a"], ["share", "HI_sh", "HI_g", "HI_a"], ["sum", "ID_g", "ID_g"], ["sum", "ID_a", "ID_a"], ["share", "ID_sh", "ID_g", "ID_a"], ["sum", "NM_g", "NM_g"], ["sum", "NM_a", "NM_a"], ["share", "NM_sh", "NM_g", "NM_a"], ["sum", "NV_g", "NV_g"], ["sum", "NV_a", "NV_a"], ["share", "NV_sh", "NV_g", "NV_a"], ["sum", "OR_g", "OR_g"], ["sum", "OR_a", "OR_a"], ["share", "OR_sh", "OR_g", "OR_a"], ["sum", "UT_g", "UT_g"], ["sum", "UT_a", "UT_a"], ["share", "UT_sh", "UT_g", "UT_a"], ["sum", "US_g", "US_g"], ["sum", "US_a", "US_a"], ["share", "US_sh", "US_g", "US_a"], ["share", "CA_of_us", "CA_g", "US_g"], ["share", "HI_of_us", "HI_g", "US_g"], ["share", "ID_of_us", "ID_g", "US_g"], ["share", "NM_of_us", "NM_g", "US_g"], ["share", "NV_of_us", "NV_g", "US_g"], ["share", "OR_of_us", "OR_g", "US_g"], ["share", "UT_of_us", "UT_g", "US_g"]]
EXPECTED = {"CA_g": 10898667.0, "CA_a": 205105814.24, "CA_sh": 5.313680180342019, "HI_g": 207927.0, "HI_a": 9323134.87, "HI_sh": 2.230226237196974, "ID_g": 88141.0, "ID_a": 20285349.3, "ID_sh": 0.4345057050607455, "NM_g": 58113.0, "NM_a": 39439512.81, "NM_sh": 0.14734715481897454, "NV_g": 3752707.0, "NV_a": 45192785.01, "NV_sh": 8.303774594041112, "OR_g": 152267.0, "OR_a": 64282545.17, "OR_sh": 0.23687145491411163, "UT_g": 469680.0, "UT_a": 38144054.78, "UT_sh": 1.2313321242561408, "US_g": 15627502.0, "US_a": 4425028525.98, "US_sh": 0.35316161033196997, "CA_of_us": 69.74030142501341, "HI_of_us": 1.3305197465340268, "ID_of_us": 0.5640120858727133, "NM_of_us": 0.3718636542167776, "NV_of_us": 24.013479569543488, "OR_of_us": 0.9743527788382302, "UT_of_us": 3.0054707399813485}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q153.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
