"""Reprint the figures of question q448 of chain 920 from q448.csv alone.

How much spare power does the Texas grid expect to have in the summers ahead, in its newest report against the one before?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q448.py [q448.csv]
"""
import csv, os, sys

SPEC = [["val", "rm_summer_2026_peak_load", "rm_summer_2026_peak_load"], ["val", "rm_summer_2026_peak_net_load", "rm_summer_2026_peak_net_load"], ["val", "rm_summer_2027_peak_load", "rm_summer_2027_peak_load"], ["val", "rm_summer_2027_peak_net_load", "rm_summer_2027_peak_net_load"], ["val", "rm_summer_2028_peak_load", "rm_summer_2028_peak_load"], ["val", "rm_summer_2028_peak_net_load", "rm_summer_2028_peak_net_load"], ["val", "rm_summer_2029_peak_load", "rm_summer_2029_peak_load"], ["val", "rm_summer_2029_peak_net_load", "rm_summer_2029_peak_net_load"], ["val", "rm_summer_2030_peak_load", "rm_summer_2030_peak_load"], ["val", "rm_summer_2030_peak_net_load", "rm_summer_2030_peak_net_load"], ["val", "rm_winter_2026_peak_load", "rm_winter_2026_peak_load"], ["val", "rm_winter_2026_peak_net_load", "rm_winter_2026_peak_net_load"], ["val", "rm_winter_2027_peak_load", "rm_winter_2027_peak_load"], ["val", "rm_winter_2027_peak_net_load", "rm_winter_2027_peak_net_load"], ["val", "rm_winter_2028_peak_load", "rm_winter_2028_peak_load"], ["val", "rm_winter_2028_peak_net_load", "rm_winter_2028_peak_net_load"], ["val", "rm_winter_2029_peak_load", "rm_winter_2029_peak_load"], ["val", "rm_winter_2029_peak_net_load", "rm_winter_2029_peak_net_load"], ["val", "rm_winter_2030_peak_load", "rm_winter_2030_peak_load"], ["val", "rm_winter_2030_peak_net_load", "rm_winter_2030_peak_net_load"], ["val", "rm_spring_2026_peak_load", "rm_spring_2026_peak_load"], ["val", "rm_spring_2026_peak_net_load", "rm_spring_2026_peak_net_load"], ["val", "rm_spring_2027_peak_load", "rm_spring_2027_peak_load"], ["val", "rm_spring_2027_peak_net_load", "rm_spring_2027_peak_net_load"], ["val", "rm_spring_2028_peak_load", "rm_spring_2028_peak_load"], ["val", "rm_spring_2028_peak_net_load", "rm_spring_2028_peak_net_load"], ["val", "rm_spring_2029_peak_load", "rm_spring_2029_peak_load"], ["val", "rm_spring_2029_peak_net_load", "rm_spring_2029_peak_net_load"], ["val", "rm_spring_2030_peak_load", "rm_spring_2030_peak_load"], ["val", "rm_spring_2030_peak_net_load", "rm_spring_2030_peak_net_load"], ["val", "rm_fall_2026_peak_load", "rm_fall_2026_peak_load"], ["val", "rm_fall_2026_peak_net_load", "rm_fall_2026_peak_net_load"], ["val", "rm_fall_2027_peak_load", "rm_fall_2027_peak_load"], ["val", "rm_fall_2027_peak_net_load", "rm_fall_2027_peak_net_load"], ["val", "rm_fall_2028_peak_load", "rm_fall_2028_peak_load"], ["val", "rm_fall_2028_peak_net_load", "rm_fall_2028_peak_net_load"], ["val", "rm_fall_2029_peak_load", "rm_fall_2029_peak_load"], ["val", "rm_fall_2029_peak_net_load", "rm_fall_2029_peak_net_load"], ["val", "rm_fall_2030_peak_load", "rm_fall_2030_peak_load"], ["val", "rm_fall_2030_peak_net_load", "rm_fall_2030_peak_net_load"], ["val", "firm_peak_load_summer_2026", "firm_peak_load_summer_2026"], ["val", "operational_storage_summer_2026", "operational_storage_summer_2026"], ["val", "planned_storage_summer_2026", "planned_storage_summer_2026"], ["val", "firm_peak_load_summer_2027", "firm_peak_load_summer_2027"], ["val", "operational_storage_summer_2027", "operational_storage_summer_2027"], ["val", "planned_storage_summer_2027", "planned_storage_summer_2027"], ["val", "firm_peak_load_summer_2028", "firm_peak_load_summer_2028"], ["val", "operational_storage_summer_2028", "operational_storage_summer_2028"], ["val", "planned_storage_summer_2028", "planned_storage_summer_2028"], ["val", "firm_peak_load_summer_2029", "firm_peak_load_summer_2029"], ["val", "operational_storage_summer_2029", "operational_storage_summer_2029"], ["val", "planned_storage_summer_2029", "planned_storage_summer_2029"], ["val", "firm_peak_load_summer_2030", "firm_peak_load_summer_2030"], ["val", "operational_storage_summer_2030", "operational_storage_summer_2030"], ["val", "planned_storage_summer_2030", "planned_storage_summer_2030"]]
EXPECTED = {"rm_summer_2026_peak_load": 18.28869653827623, "rm_summer_2026_peak_net_load": 20.932982562076024, "rm_summer_2027_peak_load": 11.428383413467309, "rm_summer_2027_peak_net_load": 10.514758022458572, "rm_summer_2028_peak_load": -1.3295260590007842, "rm_summer_2028_peak_net_load": -6.225586862941015, "rm_summer_2029_peak_load": -5.823226713455495, "rm_summer_2029_peak_net_load": -11.705036443778445, "rm_summer_2030_peak_load": -12.658104301401892, "rm_summer_2030_peak_net_load": -19.15174499732177, "rm_winter_2026_peak_load": 22.0994339366493, "rm_winter_2026_peak_net_load": 28.69580091868, "rm_winter_2027_peak_load": 4.3134377183519, "rm_winter_2027_peak_net_load": 8.712767937969684, "rm_winter_2028_peak_load": -8.254790235412997, "rm_winter_2028_peak_net_load": -4.836627391798331, "rm_winter_2029_peak_load": -17.27336735978266, "rm_winter_2029_peak_net_load": -14.36106480399796, "rm_winter_2030_peak_load": -21.390549012668902, "rm_winter_2030_peak_net_load": -18.63184869139708, "rm_spring_2026_peak_load": 17.933313859868612, "rm_spring_2026_peak_net_load": 46.92728184739655, "rm_spring_2027_peak_load": 7.1216481538000185, "rm_spring_2027_peak_net_load": 29.425559956632, "rm_spring_2028_peak_load": -4.941338038987773, "rm_spring_2028_peak_net_load": 10.92402352277992, "rm_spring_2029_peak_load": -15.78924424401374, "rm_spring_2029_peak_net_load": -4.244052028487611, "rm_spring_2030_peak_load": -22.801277667633, "rm_spring_2030_peak_net_load": -13.593192264951025, "rm_fall_2026_peak_load": 43.58462263385245, "rm_fall_2026_peak_net_load": 53.66539917825139, "rm_fall_2027_peak_load": 32.65158145734481, "rm_fall_2027_peak_net_load": 40.251996919037865, "rm_fall_2028_peak_load": 12.803251192894738, "rm_fall_2028_peak_net_load": 17.831619164757637, "rm_fall_2029_peak_load": 5.748835317952139, "rm_fall_2029_peak_net_load": 9.538764293395085, "rm_fall_2030_peak_load": -3.4376006489411157, "rm_fall_2030_peak_net_load": -0.8661682543090651, "firm_peak_load_summer_2026": 88639.05715657717, "operational_storage_summer_2026": 9262.486033820642, "planned_storage_summer_2026": 3045.344848319396, "firm_peak_load_summer_2027": 98134.644984216, "operational_storage_summer_2027": 8312.490739573968, "planned_storage_summer_2027": 7129.457234185639, "firm_peak_load_summer_2028": 115225.1452527718, "operational_storage_summer_2028": 7589.992909413324, "planned_storage_summer_2028": 9793.603490027655, "firm_peak_load_summer_2029": 122195.3032797216, "operational_storage_summer_2029": 7076.467107188715, "planned_storage_summer_2029": 10506.097531472478, "firm_peak_load_summer_2030": 132240.4599315101, "operational_storage_summer_2030": 7076.467107188715, "planned_storage_summer_2030": 10506.097531472478}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q448.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
