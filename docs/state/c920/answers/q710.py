"""Reprint the figures of question q710 of chain 920 from q710.csv alone.

At what price do Texas's batteries offer their power in real time, against a day ahead, in winter?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q710.py [q710.csv]
"""
import csv, os, sys

SPEC = [["count", "dam_days_feb", "da_energy_offer_mwh"], ["sum", "da_all", "da_energy_offer_mwh"], ["val", "rt_share_le_0_feb", "rt_offered_sell_le_0_share_pct"], ["sum", "da_le_0", "da_energy_offer_mwh_le_0"], ["share", "dam_share_le_0_feb", "da_le_0", "da_all"], ["val", "rt_share_le_25_feb", "rt_offered_sell_le_25_share_pct"], ["sum", "da_le_25", "da_energy_offer_mwh_le_25"], ["share", "dam_share_le_25_feb", "da_le_25", "da_all"], ["val", "rt_share_le_50_feb", "rt_offered_sell_le_50_share_pct"], ["sum", "da_le_50", "da_energy_offer_mwh_le_50"], ["share", "dam_share_le_50_feb", "da_le_50", "da_all"], ["val", "rt_share_le_100_feb", "rt_offered_sell_le_100_share_pct"], ["sum", "da_le_100", "da_energy_offer_mwh_le_100"], ["share", "dam_share_le_100_feb", "da_le_100", "da_all"], ["val", "rt_share_le_250_feb", "rt_offered_sell_le_250_share_pct"], ["sum", "da_le_250", "da_energy_offer_mwh_le_250"], ["share", "dam_share_le_250_feb", "da_le_250", "da_all"], ["val", "rt_share_le_1000_feb", "rt_offered_sell_le_1000_share_pct"], ["sum", "da_le_1000", "da_energy_offer_mwh_le_1000"], ["share", "dam_share_le_1000_feb", "da_le_1000", "da_all"]]
EXPECTED = {"dam_days_feb": 28.0, "da_all": 5329781.5, "rt_share_le_0_feb": 0.4713, "da_le_0": 27055.7889, "dam_share_le_0_feb": 0.5076341103289131, "rt_share_le_25_feb": 8.2823, "da_le_25": 187480.6977, "dam_share_le_25_feb": 3.517605697344253, "rt_share_le_50_feb": 27.0733, "da_le_50": 375319.4224, "dam_share_le_50_feb": 7.041928874570186, "rt_share_le_100_feb": 40.7167, "da_le_100": 464268.9465, "dam_share_le_100_feb": 8.710843896696328, "rt_share_le_250_feb": 48.165, "da_le_250": 519293.8699, "dam_share_le_250_feb": 9.743248759822517, "rt_share_le_1000_feb": 52.172, "da_le_1000": 672019.7566, "dam_share_le_1000_feb": 12.608767481368607}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q710.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
