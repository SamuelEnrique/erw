"""Reprint the figures of question q667 of chain 920 from q667.csv alone.

Which part of Texas paid the most for its power in 2026, and by how much more than Houston?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q667.py [q667.csv]
"""
import csv, os, sys

SPEC = [["val", "spp_dam_LZ_AEN_2025", "spp_dam_LZ_AEN_2025"], ["val", "spp_dam_LZ_CPS_2025", "spp_dam_LZ_CPS_2025"], ["val", "spp_dam_LZ_HOUSTON_2025", "spp_dam_LZ_HOUSTON_2025"], ["val", "spp_rtm_LZ_HOUSTON_2025", "spp_rtm_LZ_HOUSTON_2025"], ["val", "spp_dam_LZ_LCRA_2025", "spp_dam_LZ_LCRA_2025"], ["val", "spp_dam_LZ_NORTH_2025", "spp_dam_LZ_NORTH_2025"], ["val", "spp_rtm_LZ_NORTH_2025", "spp_rtm_LZ_NORTH_2025"], ["val", "spp_dam_LZ_RAYBN_2025", "spp_dam_LZ_RAYBN_2025"], ["val", "spp_dam_LZ_SOUTH_2025", "spp_dam_LZ_SOUTH_2025"], ["val", "spp_rtm_LZ_SOUTH_2025", "spp_rtm_LZ_SOUTH_2025"], ["val", "spp_dam_LZ_WEST_2025", "spp_dam_LZ_WEST_2025"], ["val", "spp_rtm_LZ_WEST_2025", "spp_rtm_LZ_WEST_2025"], ["val", "spp_dam_LZ_AEN_2026", "spp_dam_LZ_AEN_2026"], ["val", "spp_dam_LZ_CPS_2026", "spp_dam_LZ_CPS_2026"], ["val", "spp_dam_LZ_HOUSTON_2026", "spp_dam_LZ_HOUSTON_2026"], ["val", "spp_rtm_LZ_HOUSTON_2026", "spp_rtm_LZ_HOUSTON_2026"], ["val", "spp_dam_LZ_LCRA_2026", "spp_dam_LZ_LCRA_2026"], ["val", "spp_dam_LZ_NORTH_2026", "spp_dam_LZ_NORTH_2026"], ["val", "spp_rtm_LZ_NORTH_2026", "spp_rtm_LZ_NORTH_2026"], ["val", "spp_dam_LZ_RAYBN_2026", "spp_dam_LZ_RAYBN_2026"], ["val", "spp_dam_LZ_SOUTH_2026", "spp_dam_LZ_SOUTH_2026"], ["val", "spp_rtm_LZ_SOUTH_2026", "spp_rtm_LZ_SOUTH_2026"], ["val", "spp_dam_LZ_WEST_2026", "spp_dam_LZ_WEST_2026"], ["val", "spp_rtm_LZ_WEST_2026", "spp_rtm_LZ_WEST_2026"], ["val", "rtm_year_LZ_HOUSTON_2015", "rtm_year_LZ_HOUSTON_2015"], ["val", "rtm_year_LZ_WEST_2015", "rtm_year_LZ_WEST_2015"], ["val", "rtm_year_LZ_HOUSTON_2016", "rtm_year_LZ_HOUSTON_2016"], ["val", "rtm_year_LZ_WEST_2016", "rtm_year_LZ_WEST_2016"], ["val", "rtm_year_LZ_HOUSTON_2017", "rtm_year_LZ_HOUSTON_2017"], ["val", "rtm_year_LZ_WEST_2017", "rtm_year_LZ_WEST_2017"], ["val", "rtm_year_LZ_HOUSTON_2018", "rtm_year_LZ_HOUSTON_2018"], ["val", "rtm_year_LZ_WEST_2018", "rtm_year_LZ_WEST_2018"], ["val", "rtm_year_LZ_HOUSTON_2019", "rtm_year_LZ_HOUSTON_2019"], ["val", "rtm_year_LZ_WEST_2019", "rtm_year_LZ_WEST_2019"], ["val", "rtm_year_LZ_HOUSTON_2020", "rtm_year_LZ_HOUSTON_2020"], ["val", "rtm_year_LZ_WEST_2020", "rtm_year_LZ_WEST_2020"], ["val", "rtm_year_LZ_HOUSTON_2021", "rtm_year_LZ_HOUSTON_2021"], ["val", "rtm_year_LZ_WEST_2021", "rtm_year_LZ_WEST_2021"], ["val", "rtm_year_LZ_HOUSTON_2022", "rtm_year_LZ_HOUSTON_2022"], ["val", "rtm_year_LZ_WEST_2022", "rtm_year_LZ_WEST_2022"], ["val", "rtm_year_LZ_HOUSTON_2023", "rtm_year_LZ_HOUSTON_2023"], ["val", "rtm_year_LZ_WEST_2023", "rtm_year_LZ_WEST_2023"], ["val", "rtm_year_LZ_HOUSTON_2024", "rtm_year_LZ_HOUSTON_2024"], ["val", "rtm_year_LZ_WEST_2024", "rtm_year_LZ_WEST_2024"], ["val", "rtm_year_LZ_HOUSTON_2025", "rtm_year_LZ_HOUSTON_2025"], ["val", "rtm_year_LZ_WEST_2025", "rtm_year_LZ_WEST_2025"], ["val", "rtm_year_LZ_HOUSTON_2026", "rtm_year_LZ_HOUSTON_2026"], ["val", "rtm_year_LZ_WEST_2026", "rtm_year_LZ_WEST_2026"]]
EXPECTED = {"spp_dam_LZ_AEN_2025": 37.3900746628131, "spp_dam_LZ_CPS_2025": 37.428388728323704, "spp_dam_LZ_HOUSTON_2025": 35.061448699421966, "spp_rtm_LZ_HOUSTON_2025": 33.65715528660886, "spp_dam_LZ_LCRA_2025": 38.6850228805395, "spp_dam_LZ_NORTH_2025": 33.73376083815029, "spp_rtm_LZ_NORTH_2025": 32.885282092967245, "spp_dam_LZ_RAYBN_2025": 33.9639619460501, "spp_dam_LZ_SOUTH_2025": 33.66911247591522, "spp_rtm_LZ_SOUTH_2025": 33.774356635356455, "spp_dam_LZ_WEST_2025": 43.126150048169556, "spp_rtm_LZ_WEST_2025": 42.15647850433526, "spp_dam_LZ_AEN_2026": 38.27481334296724, "spp_dam_LZ_CPS_2026": 37.918464595375724, "spp_dam_LZ_HOUSTON_2026": 36.03931117533719, "spp_rtm_LZ_HOUSTON_2026": 34.15286277697495, "spp_dam_LZ_LCRA_2026": 37.92198458574181, "spp_dam_LZ_NORTH_2026": 35.295651493256265, "spp_rtm_LZ_NORTH_2026": 33.43581737716763, "spp_dam_LZ_RAYBN_2026": 35.50173289980732, "spp_dam_LZ_SOUTH_2026": 34.55437981695569, "spp_rtm_LZ_SOUTH_2026": 33.64924042630057, "spp_dam_LZ_WEST_2026": 36.43564065510597, "spp_rtm_LZ_WEST_2026": 34.141297567437384, "rtm_year_LZ_HOUSTON_2015": 24.980367294520548, "rtm_year_LZ_WEST_2015": 25.398306221461187, "rtm_year_LZ_HOUSTON_2016": 23.653759392076502, "rtm_year_LZ_WEST_2016": 21.07354365892532, "rtm_year_LZ_HOUSTON_2017": 29.099077910958904, "rtm_year_LZ_WEST_2017": 23.661359589041098, "rtm_year_LZ_HOUSTON_2018": 31.06884617579909, "rtm_year_LZ_WEST_2018": 37.53591723744292, "rtm_year_LZ_HOUSTON_2019": 36.833759988584475, "rtm_year_LZ_WEST_2019": 46.56001084474886, "rtm_year_LZ_HOUSTON_2020": 22.45958390255009, "rtm_year_LZ_WEST_2020": 30.795749943078324, "rtm_year_LZ_HOUSTON_2021": 151.7610031392694, "rtm_year_LZ_WEST_2021": 147.97396974885845, "rtm_year_LZ_HOUSTON_2022": 70.05109046803653, "rtm_year_LZ_WEST_2022": 62.352066210045656, "rtm_year_LZ_HOUSTON_2023": 49.75227597031964, "rtm_year_LZ_WEST_2023": 59.422867579908676, "rtm_year_LZ_HOUSTON_2024": 27.1974743852459, "rtm_year_LZ_WEST_2024": 35.711317452185796, "rtm_year_LZ_HOUSTON_2025": 33.19358105022831, "rtm_year_LZ_WEST_2025": 42.17506592465754, "rtm_year_LZ_HOUSTON_2026": 34.15286277697495, "rtm_year_LZ_WEST_2026": 34.141297567437384}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q667.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
