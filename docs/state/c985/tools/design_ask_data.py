"""Energy Research Warehouse (ERW), chain 985 (session 33003): the figures of the two design directions for Ask.

    python docs/state/c985/tools/design_ask_data.py <the folder of the warehouse's tables>

Writes site/data/design985/ask.json, with no model and no request:
  - five questions this box answered on record (site/data/grid_ask_examples.json, a recorded evaluation graded right), each
    with the twelve monthly rows its answer came from, read from the table today. The run stops if the rows no longer give
    the figure of the stored answer;
  - three questions it turned down, word for word;
  - for nine subjects, the table that answers them and the first and last time it holds (warehouse/metadata/coverage.csv).
"""
import csv
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
CI, CU = "carbon_intensity_monthly", "iso_curtailment_monthly"
# question, table, entity, variable, year, how the twelve rows become the answer, the figure as the stored answer writes it
ASKED = [
    ("s267:q13", CU, "caiso:ISO", "curtailed_solar_mwh", 2024, "sum", 3192599.949),
    ("s302:q11", CU, "caiso:ISO", "curtailed_wind_mwh", 2024, "sum", 230776.644),
    ("s267:q21", CU, "spp:SPP", "curtailed_wind_mwh", 2023, "sum", 11423441),
    ("s302:q19", CI, "eia930:US48", "intensity_generation", 2024, "mean", 337.48),
    ("s267:q27", CI, "eia930:US48", "intensity_generation", 2025, "mean", 344.75),
]
REFUSED = ["s302:q27", "s302:q30", "s302:q26"]
SUBJECTS = [
    ("Oil and gas prices", "eia_fuel_spot_prices"), ("Time to power", "interconnection_durations_summary"),
    ("Who made the power", "state_generation_mix_monthly"), ("Curtailment", CU), ("Texas power prices", "ercot_hub_prices_daily"),
    ("What a load pays", "cost_of_power_monthly"), ("Emissions", CI), ("Large loads", "ercot_large_load_status"), ("Hourly demand", "eia930_ba_demand_hourly"),
]


def table(folder, name):
    with open(os.path.join(folder, name + ".csv"), encoding="utf-8", newline="") as f:
        lines = f.readlines()
    i = 0
    while lines[i].startswith("#"):
        i += 1
    return [x.strip() for x in lines[:i]], list(csv.DictReader(io.StringIO("".join(lines[i:]))))


def stored():
    out = {}

    def walk(o):
        if isinstance(o, dict) and "question" in o:
            out[o.get("id") or o.get("question_id")] = o
            return
        for v in (o.values() if isinstance(o, dict) else o if isinstance(o, list) else []):
            walk(v)
    with open(os.path.join(ROOT, "site", "data", "grid_ask_examples.json"), encoding="utf-8") as f:
        walk(json.load(f))
    return out


def main(folder):
    held, E, asked = {t: table(folder, t) for t in (CI, CU)}, stored(), []
    for q, t, ent, var, year, how, said in ASKED:
        head, rows = held[t]
        mine = sorted((r["ts_utc"][:7], float(r["value"]), r["unit"]) for r in rows if r["entity"] == ent and r["variable"] == var and r["ts_utc"][:4] == str(year))
        total = sum(v for _, v, _ in mine) / (1 if how == "sum" else len(mine))
        if len(mine) != 12 or abs(total - said) > (0.5 if said > 1e6 and said == int(said) else 0.0051):
            raise SystemExit(f"{q}: {len(mine)} rows give {total}, the stored answer says {said}")
        asked.append({"id": q, "question": E[q]["question"], "answer": E[q]["answer"], "asked": E[q].get("asked_at_utc", "")[:10], "table": t, "entity": ent,
                      "variable": var, "year": year, "how": how, "total": round(total, 4), "unit": mine[0][2],
                      "retrieved": next(x.split("Retrieved: ")[1][:8] for x in head if "Retrieved: " in x), "months": [m for m, _, _ in mine], "values": [v for _, v, _ in mine]})
    with open(os.path.join(ROOT, "warehouse", "metadata", "coverage.csv"), encoding="utf-8", newline="") as f:
        cov = {r["table"]: r for r in csv.DictReader(f)}
    subjects = []
    for name, t in SUBJECTS:
        c = cov[t]
        if c["license"] != "public":
            raise SystemExit(f"{t} is not public")
        subjects.append({"name": name, "table": t, "from": c["ts_min"][:10], "to": c["ts_max"][:10], "rows": int(c["n_rows"])})
    subjects.sort(key=lambda s: s["from"])
    doc = {"_about": "Written by docs/state/c985/tools/design_ask_data.py for the design directions of chain 985.", "asked": asked,
           "refused": [{"id": q, "question": E[q]["question"], "answer": E[q]["answer"]} for q in REFUSED], "subjects": subjects}
    p = os.path.join(ROOT, "site", "data", "design985", "ask.json")
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
        f.write("\n")
    for a in asked:
        print(a["id"], a["asked"], a["retrieved"], a["total"], a["unit"])
    for s in subjects:
        print(s)


if __name__ == "__main__":
    main(sys.argv[1])
