#!/usr/bin/env python3
"""Chain 998: the data files of the charts that come from the ERW's own tables, read only, no model call.

    charts.py [TABLES_DIR]      writes docs/state/c998/charts/*.csv and prints each file's rows
Each file: comment lines (what it is, the table, its source line and retrieval time as the table's own header gives them), then tidy rows, one unit a file.
No figure of PJM, MISO, NYISO, ISO-NE or SPP: a plant is shown only where it stands in ERCOT, in CAISO or outside the organised grids, or in a national total."""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
T = sys.argv[1] if len(sys.argv) > 1 else "C:/Users/Shared/Documents/erw/warehouse/output"
OVER = os.environ.get("THESIS_TABLE_OVER", "C:/Users/Shared/Documents/erw-c975/runs/c975/over")  # the copies the course's tab.py reads first: the ERCOT table there runs to November


def table(name):
    head, rows = [], []
    p = os.path.join(OVER, name + ".csv")
    with open(p if os.path.exists(p) else os.path.join(T, name + ".csv"), encoding="utf-8", newline="") as f:
        pos = f.tell()
        line = f.readline()
        while line.startswith("#"):
            head.append(line.strip())
            pos = f.tell()
            line = f.readline()
        f.seek(pos)
        rows = list(csv.DictReader(f))
    return head, rows


def put(name, what, tables, columns, rows):
    os.makedirs(os.path.join(HERE, "charts"), exist_ok=True)
    p = os.path.join(HERE, "charts", name + ".csv")
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# {what}\n# written 2026-12-24 by docs/state/c998/charts.py\n")
        for t, head in tables:
            keep = [h for h in head if any(k in h.lower() for k in ("source", "retriev", "report"))][:4]
            f.write(f"# table {t}\n" + "".join(h[:400] + "\n" for h in keep))
        w = csv.writer(f, lineterminator="\n")
        w.writerow(columns)
        w.writerows(rows)
    print(name, len(rows), "rows")
    for r in rows:
        print("   ", *r)


# 1. Texas: approved to energize against what was drawn
h, r = table("ercot_large_load_status")
names = {"approved_to_energize_mw": "approved to energize", "observed_nonsimultaneous_peak_mw": "highest draw, each load's own peak added", "observed_simultaneous_peak_mw": "highest draw together"}
rows = sorted((x["ts_utc"][:10], names[x["variable"]], round(float(x["value"]))) for x in r if x["entity"] == "ercot:large_load" and x["variable"] in names)
put("aipower_2026_texas_approved", "Large load in ERCOT: megawatts approved to energize, and the most those loads were seen to draw, by report", [("ercot_large_load_status", h)], ["day", "measure", "mw"], rows)

# 2. The wait of a power plant, request to agreement and agreement to operation, US medians by year
h, r = table("interconnection_phases_annual")
names = {"request_to_agreement_median_months": "request to signed agreement", "agreement_to_operation_median_months": "agreement to operation"}
rows = sorted((names[x["variable"]], x["ts_utc"][:4], round(float(x["value"]), 1)) for x in r if x["entity"] == "queue:us:all" and x["variable"] in names)
put("aipower_2026_grid_wait", "The wait of a US power plant (not of a load) for its grid connection: median months by phase, by the year the phase ended", [("interconnection_phases_annual", h)], ["phase", "year", "median_months"], rows)

# 3. Fuel cells: megawatts by the year they began, and those planned
h1, r1 = table("eia860m_operating_generators")
h2, r2 = table("eia860m_planned_generators")
fc1 = [x for x in r1 if x["prime_mover"] == "FC"]
fc2 = [x for x in r2 if x["prime_mover"] == "FC"]
y = {}
for x in fc1:
    k = x["operating_year"][:4]
    y[k] = y.get(k, 0) + float(x["capacity_mw"])
rows = [(k, "running", "all US plants that began that year", round(v, 1)) for k, v in sorted(y.items())]
rows += [(x["planned_operation_date"][:4], "planned, " + x["eia_status_label"].lower()[:90], x["name"], float(x["capacity_mw"])) for x in fc2]
put("aipower_2026_fuel_cells", f"Fuel cells at US power plants of one megawatt or more: {sum(y.values()):.1f} MW running in {len(fc1)} units by the year they began, and those planned, as filed with EIA",
    [("eia860m_operating_generators", h1), ("eia860m_planned_generators", h2)], ["year", "state", "plant", "mw"], rows)
