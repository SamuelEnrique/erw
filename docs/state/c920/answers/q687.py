"""Reprint the figures of question q687 of chain 920 from q687.csv alone.

At what price do Texas's batteries offer their power a day ahead in winter, against summer?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q687.py [q687.csv]
"""
import csv, os, sys

SPEC = [["sum", "offer_mwh_winter", "winter_energy_offer_mwh"], ["sum", "sold_mwh_winter", "winter_energy_sold_mwh"], ["sum", "days_winter", "winter_days_held"], ["sum", "o_le_0_winter", "winter_energy_offer_mwh_le_0"], ["ratio", "share_le_0_winter", "o_le_0_winter", "offer_mwh_winter"], ["sum", "o_le_25_winter", "winter_energy_offer_mwh_le_25"], ["ratio", "share_le_25_winter", "o_le_25_winter", "offer_mwh_winter"], ["sum", "o_le_50_winter", "winter_energy_offer_mwh_le_50"], ["ratio", "share_le_50_winter", "o_le_50_winter", "offer_mwh_winter"], ["sum", "o_le_100_winter", "winter_energy_offer_mwh_le_100"], ["ratio", "share_le_100_winter", "o_le_100_winter", "offer_mwh_winter"], ["sum", "o_le_250_winter", "winter_energy_offer_mwh_le_250"], ["ratio", "share_le_250_winter", "o_le_250_winter", "offer_mwh_winter"], ["sum", "o_le_1000_winter", "winter_energy_offer_mwh_le_1000"], ["ratio", "share_le_1000_winter", "o_le_1000_winter", "offer_mwh_winter"], ["sum", "offer_mwh_summer", "summer_energy_offer_mwh"], ["sum", "sold_mwh_summer", "summer_energy_sold_mwh"], ["sum", "days_summer", "summer_days_held"], ["sum", "o_le_0_summer", "summer_energy_offer_mwh_le_0"], ["ratio", "share_le_0_summer", "o_le_0_summer", "offer_mwh_summer"], ["sum", "o_le_25_summer", "summer_energy_offer_mwh_le_25"], ["ratio", "share_le_25_summer", "o_le_25_summer", "offer_mwh_summer"], ["sum", "o_le_50_summer", "summer_energy_offer_mwh_le_50"], ["ratio", "share_le_50_summer", "o_le_50_summer", "offer_mwh_summer"], ["sum", "o_le_100_summer", "summer_energy_offer_mwh_le_100"], ["ratio", "share_le_100_summer", "o_le_100_summer", "offer_mwh_summer"], ["sum", "o_le_250_summer", "summer_energy_offer_mwh_le_250"], ["ratio", "share_le_250_summer", "o_le_250_summer", "offer_mwh_summer"], ["sum", "o_le_1000_summer", "summer_energy_offer_mwh_le_1000"], ["ratio", "share_le_1000_summer", "o_le_1000_summer", "offer_mwh_summer"]]
EXPECTED = {"offer_mwh_winter": 16964818.3, "sold_mwh_winter": 499989.19999999995, "days_winter": 85.0, "o_le_0_winter": 56316.801, "share_le_0_winter": 0.003319622998850509, "o_le_25_winter": 394108.0012, "share_le_25_winter": 0.023230900221312713, "o_le_50_winter": 848889.5658, "share_le_50_winter": 0.0500382350573127, "o_le_100_winter": 1225936.821, "share_le_100_winter": 0.07226348077067232, "o_le_250_winter": 1430731.2149, "share_le_250_winter": 0.08433519237279423, "o_le_1000_winter": 1885811.514, "share_le_1000_winter": 0.11116013626859769, "offer_mwh_summer": 21546280.0, "sold_mwh_summer": 849005.7, "days_summer": 92.0, "o_le_0_summer": 64557.0117, "share_le_0_summer": 0.002996202207527239, "o_le_25_summer": 497720.56889999995, "share_le_25_summer": 0.023100069659356508, "o_le_50_summer": 1178694.137, "share_le_50_summer": 0.054705226934765545, "o_le_100_summer": 1771502.6289, "share_le_100_summer": 0.08221849102954198, "o_le_250_summer": 2078454.8212000001, "share_le_250_summer": 0.096464671451406, "o_le_1000_summer": 2516707.3215, "share_le_1000_summer": 0.1168047255257056}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q687.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
