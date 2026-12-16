"""Reprint the figures of question q462 of chain 920 from q462.csv alone.

How much oil do power plants burn in the coldest month, against summer?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q462.py [q462.csv]
"""
import csv, os, sys

SPEC = [["sum", "tbtu_us_01", "tbtu_us_01"], ["sum", "mwh_us_01", "mwh_us_01"], ["sum", "tbtu_us_02", "tbtu_us_02"], ["sum", "mwh_us_02", "mwh_us_02"], ["sum", "tbtu_us_03", "tbtu_us_03"], ["sum", "mwh_us_03", "mwh_us_03"], ["sum", "tbtu_us_04", "tbtu_us_04"], ["sum", "mwh_us_04", "mwh_us_04"], ["sum", "tbtu_us_05", "tbtu_us_05"], ["sum", "mwh_us_05", "mwh_us_05"], ["sum", "tbtu_us_06", "tbtu_us_06"], ["sum", "mwh_us_06", "mwh_us_06"], ["sum", "tbtu_us_07", "tbtu_us_07"], ["sum", "mwh_us_07", "mwh_us_07"], ["sum", "tbtu_us_08", "tbtu_us_08"], ["sum", "mwh_us_08", "mwh_us_08"], ["sum", "tbtu_us_09", "tbtu_us_09"], ["sum", "mwh_us_09", "mwh_us_09"], ["sum", "tbtu_us_10", "tbtu_us_10"], ["sum", "mwh_us_10", "mwh_us_10"], ["sum", "tbtu_us_11", "tbtu_us_11"], ["sum", "mwh_us_11", "mwh_us_11"], ["sum", "tbtu_us_12", "tbtu_us_12"], ["sum", "mwh_us_12", "mwh_us_12"], ["sum", "tbtu_isne_01", "tbtu_isne_01"], ["sum", "mwh_isne_01", "mwh_isne_01"], ["sum", "tbtu_isne_02", "tbtu_isne_02"], ["sum", "mwh_isne_02", "mwh_isne_02"], ["sum", "tbtu_isne_03", "tbtu_isne_03"], ["sum", "mwh_isne_03", "mwh_isne_03"], ["sum", "tbtu_isne_04", "tbtu_isne_04"], ["sum", "mwh_isne_04", "mwh_isne_04"], ["sum", "tbtu_isne_05", "tbtu_isne_05"], ["sum", "mwh_isne_05", "mwh_isne_05"], ["sum", "tbtu_isne_06", "tbtu_isne_06"], ["sum", "mwh_isne_06", "mwh_isne_06"], ["sum", "tbtu_isne_07", "tbtu_isne_07"], ["sum", "mwh_isne_07", "mwh_isne_07"], ["sum", "tbtu_isne_08", "tbtu_isne_08"], ["sum", "mwh_isne_08", "mwh_isne_08"], ["sum", "tbtu_isne_09", "tbtu_isne_09"], ["sum", "mwh_isne_09", "mwh_isne_09"], ["sum", "tbtu_isne_10", "tbtu_isne_10"], ["sum", "mwh_isne_10", "mwh_isne_10"], ["sum", "tbtu_isne_11", "tbtu_isne_11"], ["sum", "mwh_isne_11", "mwh_isne_11"], ["sum", "tbtu_isne_12", "tbtu_isne_12"], ["sum", "mwh_isne_12", "mwh_isne_12"]]
EXPECTED = {"tbtu_us_01": 33.27405199999997, "mwh_us_01": 3171569.276, "tbtu_us_02": 18.246891999999974, "mwh_us_02": 1726788.885, "tbtu_us_03": 13.81320899999998, "mwh_us_03": 1287580.563, "tbtu_us_04": 13.63124999999998, "mwh_us_04": 1282512.017, "tbtu_us_05": 13.277869999999977, "mwh_us_05": 1203567.345, "tbtu_us_06": 18.449619999999975, "mwh_us_06": 1662827.19, "tbtu_us_07": 19.772186999999978, "mwh_us_07": 1766826.067, "tbtu_us_08": 16.40995899999998, "mwh_us_08": 1474646.636, "tbtu_us_09": 14.214660999999978, "mwh_us_09": 1314341.901, "tbtu_us_10": 17.50889499999998, "mwh_us_10": 1626949.2989999999, "tbtu_us_11": 16.166827999999974, "mwh_us_11": 1477954.103, "tbtu_us_12": 25.466560999999974, "mwh_us_12": 2374601.561, "tbtu_isne_01": 4.672849999999997, "mwh_isne_01": 476157.093, "tbtu_isne_02": 1.1045569999999976, "mwh_isne_02": 106965.592, "tbtu_isne_03": 0.0597049999999986, "mwh_isne_03": 5047.62, "tbtu_isne_04": 0.0522809999999979, "mwh_isne_04": 4050.239, "tbtu_isne_05": 0.2175119999999986, "mwh_isne_05": 4476.264, "tbtu_isne_06": 0.7407019999999976, "mwh_isne_06": 61882.317, "tbtu_isne_07": 0.9927559999999982, "mwh_isne_07": 82161.262, "tbtu_isne_08": 0.7309899999999973, "mwh_isne_08": 59266.705, "tbtu_isne_09": 0.0549989999999986, "mwh_isne_09": 4924.8640000000005, "tbtu_isne_10": 0.099876999999998, "mwh_isne_10": 10131.642, "tbtu_isne_11": 0.1564629999999969, "mwh_isne_11": 15594.696, "tbtu_isne_12": 3.5787589999999976, "mwh_isne_12": 352976.987}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q462.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
