"""Reprint the figures of question q512 of chain 920 from q512.csv alone.

What does the power from the federal government's dams in the West sell for, against a home's price?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q512.py [q512.csv]
"""
import csv, os, sys

SPEC = [["val", "energy_sold_boulder_canyon_project_fy2008", "energy_sold_boulder_canyon_project_fy2008"], ["val", "energy_sold_boulder_canyon_project_fy2025", "energy_sold_boulder_canyon_project_fy2025"], ["val", "power_rate_boulder_canyon_project_fy2008", "power_rate_boulder_canyon_project_fy2008"], ["val", "power_rate_boulder_canyon_project_fy2025", "power_rate_boulder_canyon_project_fy2025"], ["val", "energy_sold_central_arizona_project_fy2008", "energy_sold_central_arizona_project_fy2008"], ["val", "energy_sold_central_valley_project_fy2008", "energy_sold_central_valley_project_fy2008"], ["val", "energy_sold_central_valley_project_fy2025", "energy_sold_central_valley_project_fy2025"], ["val", "power_rate_central_valley_project_fy2008", "power_rate_central_valley_project_fy2008"], ["val", "power_rate_central_valley_project_fy2025", "power_rate_central_valley_project_fy2025"], ["val", "energy_sold_falcon_amistad_project_fy2008", "energy_sold_falcon_amistad_project_fy2008"], ["val", "energy_sold_falcon_amistad_project_fy2025", "energy_sold_falcon_amistad_project_fy2025"], ["val", "energy_sold_loveland_area_projects_fy2008", "energy_sold_loveland_area_projects_fy2008"], ["val", "energy_sold_loveland_area_projects_fy2025", "energy_sold_loveland_area_projects_fy2025"], ["val", "power_rate_loveland_area_projects_fy2008", "power_rate_loveland_area_projects_fy2008"], ["val", "power_rate_loveland_area_projects_fy2025", "power_rate_loveland_area_projects_fy2025"], ["val", "energy_sold_olmsted_fy2025", "energy_sold_olmsted_fy2025"], ["val", "energy_sold_parker_davis_project_fy2008", "energy_sold_parker_davis_project_fy2008"], ["val", "energy_sold_parker_davis_project_fy2025", "energy_sold_parker_davis_project_fy2025"], ["val", "power_rate_parker_davis_project_fy2008", "power_rate_parker_davis_project_fy2008"], ["val", "power_rate_parker_davis_project_fy2025", "power_rate_parker_davis_project_fy2025"], ["val", "energy_sold_pick_sloan_missouri_basin_program_eastern_division_fy2008", "energy_sold_pick_sloan_missouri_basin_program_eastern_division_fy2008"], ["val", "energy_sold_pick_sloan_missouri_basin_program_eastern_division_fy2025", "energy_sold_pick_sloan_missouri_basin_program_eastern_division_fy2025"], ["val", "power_rate_pick_sloan_missouri_basin_program_eastern_division_fy2008", "power_rate_pick_sloan_missouri_basin_program_eastern_division_fy2008"], ["val", "power_rate_pick_sloan_missouri_basin_program_eastern_division_fy2025", "power_rate_pick_sloan_missouri_basin_program_eastern_division_fy2025"], ["val", "energy_sold_provo_river_project_fy2008", "energy_sold_provo_river_project_fy2008"], ["val", "energy_sold_provo_river_project_fy2025", "energy_sold_provo_river_project_fy2025"], ["val", "energy_sold_salt_lake_city_area_integrated_projects_fy2008", "energy_sold_salt_lake_city_area_integrated_projects_fy2008"], ["val", "energy_sold_salt_lake_city_area_integrated_projects_fy2025", "energy_sold_salt_lake_city_area_integrated_projects_fy2025"], ["val", "power_rate_salt_lake_city_area_integrated_projects_fy2008", "power_rate_salt_lake_city_area_integrated_projects_fy2008"], ["val", "power_rate_salt_lake_city_area_integrated_projects_fy2025", "power_rate_salt_lake_city_area_integrated_projects_fy2025"], ["val", "energy_sold_wapa_total_fy2008", "energy_sold_wapa_total_fy2008"], ["val", "energy_sold_wapa_total_fy2025", "energy_sold_wapa_total_fy2025"], ["val", "energy_sold_washoe_project_fy2008", "energy_sold_washoe_project_fy2008"], ["val", "energy_sold_washoe_project_fy2025", "energy_sold_washoe_project_fy2025"], ["mean", "home_price_fy2025", "home"], ["count", "home_months", "home"]]
EXPECTED = {"energy_sold_boulder_canyon_project_fy2008": 3871372.0, "energy_sold_boulder_canyon_project_fy2025": 2939453.0, "power_rate_boulder_canyon_project_fy2008": 17.64, "power_rate_boulder_canyon_project_fy2025": 24.39, "energy_sold_central_arizona_project_fy2008": 4441233.0, "energy_sold_central_valley_project_fy2008": 7006479.0, "energy_sold_central_valley_project_fy2025": 6403372.0, "power_rate_central_valley_project_fy2008": 28.5, "power_rate_central_valley_project_fy2025": 18.24, "energy_sold_falcon_amistad_project_fy2008": 200268.0, "energy_sold_falcon_amistad_project_fy2025": 41849.0, "energy_sold_loveland_area_projects_fy2008": 2657748.0, "energy_sold_loveland_area_projects_fy2025": 2178058.0, "power_rate_loveland_area_projects_fy2008": 32.42, "power_rate_loveland_area_projects_fy2025": 39.84, "energy_sold_olmsted_fy2025": 20850.0, "energy_sold_parker_davis_project_fy2008": 1343545.0, "energy_sold_parker_davis_project_fy2025": 1422239.0, "power_rate_parker_davis_project_fy2008": 9.11, "power_rate_parker_davis_project_fy2025": 30.62, "energy_sold_pick_sloan_missouri_basin_program_eastern_division_fy2008": 10684148.0, "energy_sold_pick_sloan_missouri_basin_program_eastern_division_fy2025": 10084903.0, "power_rate_pick_sloan_missouri_basin_program_eastern_division_fy2008": 24.49, "power_rate_pick_sloan_missouri_basin_program_eastern_division_fy2025": 30.0, "energy_sold_provo_river_project_fy2008": 18909.0, "energy_sold_provo_river_project_fy2025": 20911.0, "energy_sold_salt_lake_city_area_integrated_projects_fy2008": 6222445.0, "energy_sold_salt_lake_city_area_integrated_projects_fy2025": 4694297.0, "power_rate_salt_lake_city_area_integrated_projects_fy2008": 25.28, "power_rate_salt_lake_city_area_integrated_projects_fy2025": 31.38, "energy_sold_wapa_total_fy2008": 36446147.0, "energy_sold_wapa_total_fy2025": 27821288.0, "energy_sold_washoe_project_fy2008": 0.0, "energy_sold_washoe_project_fy2025": 15356.0, "home_price_fy2025": 170.45000000000002, "home_months": 12.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q512.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
