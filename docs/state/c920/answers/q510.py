"""Reprint the figures of question q510 of chain 920 from q510.csv alone.

How many of the country's power plants are cooled with water from rivers, lakes or the sea, against cooling towers?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q510.py [q510.csv]
"""
import csv, os, sys

SPEC = [["count", "systems_type_DC", "type_DC"], ["count", "systems_type_HRI", "type_HRI"], ["count", "systems_type_OC", "type_OC"], ["count", "systems_type_ON", "type_ON"], ["count", "systems_type_OT", "type_OT"], ["count", "systems_type_RC", "type_RC"], ["count", "systems_type_RF", "type_RF"], ["count", "systems_type_RI", "type_RI"], ["count", "systems_type_RN", "type_RN"], ["count", "systems_water_BE", "water_BE"], ["count", "systems_water_BR", "water_BR"], ["count", "systems_water_FR", "water_FR"], ["count", "systems_water_OT", "water_OT"], ["count", "systems_water_SA", "water_SA"], ["count", "systems_water_blank", "water_blank"], ["count", "plants", "plant"], ["count", "plants_once_through", "plant_once"]]
EXPECTED = {"systems_type_DC": 99.0, "systems_type_HRI": 7.0, "systems_type_OC": 47.0, "systems_type_ON": 322.0, "systems_type_OT": 1.0, "systems_type_RC": 68.0, "systems_type_RF": 9.0, "systems_type_RI": 631.0, "systems_type_RN": 74.0, "systems_water_BE": 94.0, "systems_water_BR": 63.0, "systems_water_FR": 917.0, "systems_water_OT": 29.0, "systems_water_SA": 63.0, "systems_water_blank": 92.0, "plants": 754.0, "plants_once_through": 205.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q510.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
