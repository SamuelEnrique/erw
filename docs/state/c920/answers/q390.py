"""Reprint the figures of question q390 of chain 920 from q390.csv alone.

Does a shop use more electricity for each square foot than an office does?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q390.py [q390.csv]
"""
import csv, os, sys

SPEC = [["val", "tbtu_mall", "e_mall"], ["val", "buildings_mall", "b_mall"], ["ratio", "tbtu_per_building_mall", "tbtu_mall", "buildings_mall"], ["scale", "mwh_per_building_mall", "tbtu_per_building_mall", 293071.2104427134], ["val", "tbtu_office", "e_office"], ["val", "buildings_office", "b_office"], ["ratio", "tbtu_per_building_office", "tbtu_office", "buildings_office"], ["scale", "mwh_per_building_office", "tbtu_per_building_office", 293071.2104427134], ["val", "tbtu_retail", "e_retail"], ["val", "buildings_retail", "b_retail"], ["ratio", "tbtu_per_building_retail", "tbtu_retail", "buildings_retail"], ["scale", "mwh_per_building_retail", "tbtu_per_building_retail", 293071.2104427134], ["val", "tbtu_all", "e_all"], ["val", "buildings_all", "b_all"], ["ratio", "tbtu_per_building_all", "tbtu_all", "buildings_all"], ["scale", "mwh_per_building_all", "tbtu_per_building_all", 293071.2104427134], ["val", "tbtu_food_sales", "e_food_sales"], ["val", "buildings_food_sales", "b_food_sales"], ["ratio", "tbtu_per_building_food_sales", "tbtu_food_sales", "buildings_food_sales"], ["scale", "mwh_per_building_food_sales", "tbtu_per_building_food_sales", 293071.2104427134], ["val", "tbtu_inpatient", "e_inpatient"], ["val", "buildings_inpatient", "b_inpatient"], ["ratio", "tbtu_per_building_inpatient", "tbtu_inpatient", "buildings_inpatient"], ["scale", "mwh_per_building_inpatient", "tbtu_per_building_inpatient", 293071.2104427134], ["val", "tbtu_warehouse", "e_warehouse"], ["val", "buildings_warehouse", "b_warehouse"], ["ratio", "tbtu_per_building_warehouse", "tbtu_warehouse", "buildings_warehouse"], ["scale", "mwh_per_building_warehouse", "tbtu_per_building_warehouse", 293071.2104427134], ["val", "tbtu_education", "e_education"], ["val", "buildings_education", "b_education"], ["ratio", "tbtu_per_building_education", "tbtu_education", "buildings_education"], ["scale", "mwh_per_building_education", "tbtu_per_building_education", 293071.2104427134], ["sum", "home_mwh_2018", "hs"], ["mean", "homes_2018", "hc"], ["ratio", "mwh_per_home_2018", "home_mwh_2018", "homes_2018"], ["ratio", "mall_over_office", "mwh_per_building_mall", "mwh_per_building_office"], ["ratio", "mall_over_home", "mwh_per_building_mall", "mwh_per_home_2018"], ["ratio", "office_over_home", "mwh_per_building_office", "mwh_per_home_2018"]]
EXPECTED = {"tbtu_mall": 373.0, "buildings_mall": 167000.0, "tbtu_per_building_mall": 0.0022335329341317367, "mwh_per_building_mall": 654.5842005696534, "tbtu_office": 775.0, "buildings_office": 970000.0, "tbtu_per_building_office": 0.0007989690721649485, "mwh_per_building_office": 234.1548330856731, "tbtu_retail": 242.0, "buildings_retail": 350000.0, "tbtu_per_building_retail": 0.0006914285714285715, "mwh_per_building_retail": 202.63780836324756, "tbtu_all": 4081.0, "buildings_all": 5918000.0, "tbtu_per_building_all": 0.0006895910780669145, "mwh_per_building_all": 202.0992919595663, "tbtu_food_sales": 183.0, "buildings_food_sales": 163000.0, "tbtu_per_building_food_sales": 0.0011226993865030674, "mwh_per_building_food_sales": 329.0308681657457, "tbtu_inpatient": 222.0, "buildings_inpatient": 9000.0, "tbtu_per_building_inpatient": 0.024666666666666667, "mwh_per_building_inpatient": 7229.0898575869305, "tbtu_warehouse": 325.0, "buildings_warehouse": 1004000.0, "tbtu_per_building_warehouse": 0.00032370517928286853, "mwh_per_building_warehouse": 94.86866871900584, "tbtu_education": 437.0, "buildings_education": 437000.0, "tbtu_per_building_education": 0.001, "mwh_per_building_education": 293.07121044271344, "home_mwh_2018": 1469093058.95, "homes_2018": 133893219.5, "mwh_per_home_2018": 10.972124387150165, "mall_over_office": 2.795518640139077, "mall_over_home": 59.658838842208134, "office_over_home": 21.340883936742454}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q390.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
