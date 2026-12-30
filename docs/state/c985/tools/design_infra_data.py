"""Energy Research Warehouse (ERW), chain 985 (sessions 33009 to 33011): the figures of the Storage, Curtailment and Queues directions.

    python docs/state/c985/tools/design_infra_data.py <folder of the warehouse's tables>

Writes site/data/design985/infra.json:
  fleet     battery MW and MWh operating at each month's end, by grid (storage_buildout_monthly, from EIA-860M)
  day       the average MW of each hour of the day, month by month, what the batteries gave (+) and took (-): Texas from EIA-930
            (eia930_all_storage), California from CAISO (caiso_battery_storage). Standard time. A month is kept when 95 percent of its hours are held
            and the batteries took in at least what they gave back
  waste     California's wind and solar curtailed by hour of the day, each year (site/data/curtailment_profile.json), and the share
            curtailed each month, California and SPP (site/data/curtailment/shares.json)
  queue     what became of the requests that entered each year, by grid and technology (site/data/queues.json, from Berkeley Lab)
Nothing is typed and nothing is filled.
"""
import calendar
import collections
import csv
import datetime as dt
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "site", "data"))
T = sys.argv[1]
GRIDS = [("iso:caiso", "California"), ("iso:ercot", "Texas"), ("us:outside_isos", "Outside the grid operators"), ("iso:pjm", "PJM"), ("iso:miso", "MISO"), ("iso:isone", "New England"), ("iso:nyiso", "New York"), ("iso:spp", "SPP"), ("us:total", "US")]


def rows(name):
    with open(os.path.join(T, name + ".csv"), encoding="utf-8", newline="") as f:
        yield from csv.DictReader(x for x in f if not x.startswith("#"))


def site(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def fleet():
    d = collections.defaultdict(dict)
    want = {"battery_operating_mw", "battery_operating_mwh"}
    for r in rows("storage_buildout_monthly"):
        if r["variable"] in want:
            d[(r["entity"], r["variable"])][r["ts_utc"][:7]] = float(r["value"])
    months = sorted(d[("us:total", "battery_operating_mw")])
    print("entities", sorted({k[0] for k in d}))
    out = {"months": months, "grids": [{"id": e.split(":")[1], "name": n, "mw": [d[(e, "battery_operating_mw")].get(m) for m in months], "mwh": [d[(e, "battery_operating_mwh")].get(m) for m in months]} for e, n in GRIDS if (e, "battery_operating_mw") in d]}
    for g in out["grids"]:
        print("fleet", g["name"], months[0], g["mw"][0], months[-1], g["mw"][-1], g["mwh"][-1])
    print("sum of parts", round(sum(g["mw"][-1] for g in out["grids"] if g["id"] != "total"), 1))
    return out


def day(name, entity, variables, off):
    s = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in rows(name):
        if r["entity"] == entity and r["variable"] in variables:
            t = dt.datetime.fromisoformat(r["ts_utc"].replace("Z", "+00:00")) - dt.timedelta(hours=off)
            s[t.strftime("%Y-%m")][(t.day, t.hour)].append(float(r["value"]))
    out = {}
    for m, h in sorted(s.items()):
        n = calendar.monthrange(int(m[:4]), int(m[5:]))[1] * 24
        if len(h) < 0.95 * n:
            print("  left out", entity, m, len(h), "of", n)
            continue
        by = collections.defaultdict(list)
        for (_, k), v in h.items():
            by[k].append(sum(v) / len(v))
        v = [round(sum(by[k]) / len(by[k]), 1) for k in range(24)]
        # a battery takes in more than it gives back: a month that shows less has no charging in it (EIA-930 for Texas before
        # 15 December 2025, docs/methods/eia930_all_storage.md), and its zero hours are not idle batteries
        if sum(v) > 0:
            print("  left out", entity, m, "no charging in the series")
            continue
        out[m] = v
    a = list(out)
    print("day", entity, a[0], a[-1], len(a), [round(x) for x in out[a[-1]]])
    return out


def waste():
    p, sh = site("curtailment_profile.json"), site("curtailment/shares.json")["grids"]
    years = {}
    for y, v in p["years"].items():
        years[y] = {"months": v["months"], "days": v["days_held"], "solar": [v.get(f"curtailed_solar_mwh_h{h:02d}", 0) for h in range(24)], "wind": [v.get(f"curtailed_wind_mwh_h{h:02d}", 0) for h in range(24)]}
        print("waste", y, v["months"], v["days_held"], round(sum(years[y]["solar"]) + sum(years[y]["wind"])))
    return {"years": years, "share": {g: {m: [x["share_pct"], x["curtailed_mwh"], x["output_mwh"]] for m, x in sh[g]["months"].items()} for g in sh}}


def queue():
    q = site("queues.json")
    out = {}
    for k, v in q["views"].items():
        ys = {y: [x["requests_entered"], x["requests_operating"], x["requests_withdrawn"], x["requests_active"], x["requests_suspended"]] for y, x in v["years"].items() if int(y) >= 2000}
        w = v["whole"]
        out[k] = {"years": ys, "on": {y: [x["on_median_years_to_operation"], x["on_requests_dated"]] for y, x in v["on"].items()}, "past": {a: b for a, b in w.items() if a.startswith("past_")}}
    print("queue", len(out), out["us|all"]["past"], out["us|all"]["on"].get("2008"), out["us|all"]["on"].get("2025"))
    return {"vintage": q["vintage"], "past": q["past"], "min": [q["min_share"], q["min_median"]], "techs": q["techs"], "not_comparable": q["not_comparable"], "views": out}


def main():
    names = collections.Counter((r["entity"], r["variable"]) for r in rows("caiso_battery_storage"))
    print("caiso", names.most_common(8))
    ca = [v for (e, v), _ in names.most_common() if v == "batteries_mw"]
    doc = {"_about": "Written by docs/state/c985/tools/design_infra_data.py for the design directions of chain 985.", "fleet": fleet(), "day": {"ercot": day("eia930_all_storage", "eia930:ERCO", {"net_generation_battery_mw"}, 6)}, "waste": waste(), "queue": queue()}
    if ca:
        e = next(e for (e, v) in names if v == ca[0])
        doc["day"]["caiso"] = day("caiso_battery_storage", e, {ca[0]}, 8)
    with open(os.path.join(DATA, "design985", "infra.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, ensure_ascii=False)
        f.write("\n")


main()
