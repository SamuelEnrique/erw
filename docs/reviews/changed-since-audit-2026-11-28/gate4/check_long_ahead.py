"""Session 11419 (chain 770, part E, gate 4): does replication/predict/figures_long_ahead.csv's "file" column equal
site/data/predict/long_ahead.json on main, key by key, and what do the JSON's counts say? Read only."""
import ast
import csv
import json
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
doc = json.load(open(os.path.join(ROOT, "site", "data", "predict", "long_ahead.json"), encoding="utf-8"))
rows = list(csv.DictReader(open(os.path.join(ROOT, "replication", "predict", "figures_long_ahead.csv"), encoding="utf-8")))
want = {}
n_ph, every, years_max = 0, 0, {}
for p in doc["places"]:
    name = p["place"]
    for row in p["horizons"]:
        n_ph += 1
        key = f"{name}.h{row['horizon_days']}"
        want[key + ".method"] = str(row["method"])
        a = row["all"]
        want[key + ".years_beating"] = str(row["years_beating_week_ago"])
        nyears = len([y for y in row["by_year"] if y])
        if row["years_beating_week_ago"] == nyears:
            every += 1
        for y in row["by_year"]:
            want[f"{key}.{y['year']}.beats"] = str(y.get("beats_week_ago"))
checked, bad = 0, []
for r in rows:
    k = r["key"]
    if k in want:
        checked += 1
        if r["file"] != want[k]:
            bad.append((k, r["file"], want[k]))
print("places", len(doc["places"]), "place-horizons", n_ph, "beating week-ago every year shown", every)
print("csv rows", len(rows), "equal True", sum(r["equal"] == "True" for r in rows))
print("scalar keys checked against the json", checked, "differing", len(bad))
for b in bad[:10]:
    print("  ", b)
# the .all and .<year> tuples: n, MAE dict, MAPE dict, compared with the json's numbers
nt, badt = 0, 0
for p in doc["places"]:
    for row in p["horizons"]:
        key = f"{p['place']}.h{row['horizon_days']}"
        for r in rows:
            pass
        break
    break
idx = {r["key"]: r for r in rows}
for p in doc["places"]:
    for row in p["horizons"]:
        key = f"{p['place']}.h{row['horizon_days']}"
        items = [(key + ".all", row["all"])] + [(f"{key}.{y['year']}", y) for y in row["by_year"]]
        for k, obj in items:
            if k not in idx:
                continue
            nt += 1
            t = ast.literal_eval(idx[k]["file"])
            mine = (obj["hours"], {m: v for m, v in obj["mae"].items() if m in t[1]},
                    {m: v for m, v in obj["mape"].items() if m in t[2]})
            if t[0] != mine[0] or t[1] != mine[1] or t[2] != mine[2]:
                badt += 1
                if badt < 4:
                    print("  differs", k, t, mine)
print("tuple keys (hours, MAE, MAPE) equal to the json to the digit", nt - badt, "of", nt)
