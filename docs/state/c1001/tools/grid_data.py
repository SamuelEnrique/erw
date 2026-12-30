"""Energy Research Warehouse (ERW), chain 1001 (session 43500): the grid page's figures, from main's page files.

    bash docs/state/c1001/tools/from_main.sh          (copies main's files to runs/c1001/main/)
    <repo python> docs/state/c1001/tools/grid_data.py

Reads runs/c1001/main/ (mix, demand and trade of EIA's thirteen regions, the trade matrix, the index), the front page's week
(site/data/design1001/week.json, so that the two pages speak of the same seven days) and, for the Lower 48 by source, the live set
(eia930_all_generation, read with the public key). Writes site/data/design1001/grid.json. Reads only; nothing is filled: an hour a file does not
hold is null, and a figure that needs it is left out by the page.

    week     each region's 168 Eastern hours: use, and power made by source, in units of 10 MW, 16 bits, base64 (null is -32768)
    years    each region's energy by source for each year, GWh, with the months held; and for the months held in both 2019 and the newest year
    day      the average day of the newest month that 2019 holds too, by local hour, for both years, MW
    heavy    the week's average use, MW, and that of the same seven weekdays 52 weeks before, by local days; none where an hour is missing
    peaks    each year's highest hour of use, MW, with its hour (UTC)
    pairs    each pair's average flow for each year, MW from a to b, the mean of the two sides' reports over the hours both hold
"""
import base64
import csv
import json
import pathlib
import struct
import subprocess
import urllib.parse
import urllib.request
from calendar import monthrange
from datetime import datetime, timedelta

ROOT = pathlib.Path(__file__).resolve().parents[4]
M = ROOT / "runs/c1001/main"
MAIN = ROOT.parent / "erw"     # the main checkout, which holds the tables; read only
D = ROOT / "site/data/design1001"
CODES = "CAL CAR CENT FLA MIDA MIDW NE NW NY SE SW TEN TEX".split()
SRC = ["nuclear", "wind", "hydro", "coal", "natural_gas", "solar", "storage", "other"]


def read(p):
    return json.loads(pathlib.Path(p).read_text(encoding="utf-8"))


def pack(v):
    q = [-32768 if x is None else round(x / 10) for x in v]
    if any(x is not None and abs(round(x / 10)) > 32767 for x in v):   # the Lower 48's use is past 327.67 GW: it was once cut there without a word
        raise SystemExit(f"a value of {max(abs(x) for x in v if x is not None):,.0f} MW does not fit sixteen bits: keep that series out of the packing")
    return base64.b64encode(struct.pack(f"<{len(q)}h", *q)).decode()


def lower48(first, last):
    """The Lower 48's power made by source, hour by hour, from the live set (public rows, public key)."""
    env = dict(line.split("=", 1) for line in (ROOT / "site/.env.local").read_text(encoding="utf-8").splitlines() if "=" in line and not line.startswith("#"))
    base, key = env["SUPABASE_URL"].strip().strip('"').rstrip("/").removesuffix("/rest/v1"), env["SUPABASE_ANON_KEY"].strip().strip('"')
    out, at = [], 0
    while True:
        q = urllib.parse.urlencode([("select", "variable,ts_utc,value"), ("table_name", "eq.eia930_all_generation"), ("entity", "eq.eia930:US48"), ("ts_utc", f"gte.{first}"), ("ts_utc", f"lte.{last}"), ("order", "ts_utc,variable"), ("limit", "1000"), ("offset", str(at))])
        r = urllib.request.Request(f"{base}/rest/v1/series?{q}", headers={"apikey": key, "Authorization": f"Bearer {key}"})
        with urllib.request.urlopen(r, timeout=30) as f:
            page = json.load(f)
        out += page
        at += 1000
        if len(page) < 1000:
            return out


def rated():
    """What the Southwest's nuclear plants can make: the one plant, Palo Verde, as EIA-860M rates its units in winter. The operators' reports have given it more than that."""
    rows = csv.DictReader(line for line in (MAIN / "warehouse/output/eia860m_operating_generators.csv").open(encoding="utf-8") if not line.startswith("#"))
    units = [r for r in rows if r["technology_group"] == "nuclear" and r["state"] in ("AZ", "NM", "NV")]
    if {r["name"] for r in units} != {"Palo Verde"}:
        raise SystemExit(f"the Southwest's nuclear plants are no longer Palo Verde alone: {sorted({r['name'] for r in units})}")
    return {"plant": "Palo Verde", "mw": round(sum(float(r["net_winter_mw"]) for r in units)), "vintage": units[0]["vintage"], "source": "eia860m_operating_generators"}


def year_ago(region_of, first):
    """Each pair of regions in the same seven days a year before, MW from a to b: [a's report, b's report], where both sides hold every day."""
    days = {(datetime.fromisoformat(first) + timedelta(days=i)).replace(year=int(first[:4]) - 1).strftime("%Y-%m-%d") for i in range(7)}
    got, months = {}, tuple({f",{d[:8]}" for d in days})
    with (MAIN / "warehouse/output/eia930_daily_interchange.csv").open(encoding="utf-8") as f:
        for line in f:
            if not any(m in line[:80] for m in months) or line.startswith("#"):
                continue
            who, _, t, v = line.split(",", 4)[:4]
            if t[:10] in days:
                got.setdefault(tuple(who.split(":")[1].split("-")), {})[t[:10]] = float(v)
    side = {}
    for (a, b), v in got.items():
        x, y = region_of.get(a), region_of.get(b)
        if x and y and x != y:
            side[x, y] = side.get((x, y), 0) + sum(v.values()) / 168
    return {f"{x}-{y}": [round(v), round(-side[y, x])] for (x, y), v in side.items() if x < y and (y, x) in side}


def closed(region_of):
    """The nuclear plants closed since 2019, by region, as EIA-860M's list of retired generators gives them."""
    rows, out = csv.DictReader(line for line in (MAIN / "warehouse/output/eia860m_retired_generators_all.csv").open(encoding="utf-8") if not line.startswith("#")), {}
    for r in rows:
        if r["technology_group"] == "nuclear" and r["retirement_date"] >= "2019" and region_of.get(r["balancing_authority"]):
            p = out.setdefault(region_of[r["balancing_authority"]], {}).setdefault(r["name"].rstrip(" 0123456789"), {"mw": 0, "years": []})
            p["mw"] += round(float(r["net_summer_mw"]))
            p["years"] = sorted({*p["years"], r["retirement_date"][:4]})
    return out


def main():
    week, index = read(D / "week.json"), read(M / "index.json")
    H = week["hours"]
    old = read(ROOT / "site/data/design985/home.json")
    names = {r["id"]: r["name"] for r in old["regions"]}
    out = {"_about": f"Written by docs/state/c1001/tools/grid_data.py from site/data/regions/ of main at {(M / 'commit').read_text().strip()} and eia930_all_generation in the live set.",
           "days": week["days"], "sources": SRC, "regions": {}}
    for c in CODES:
        mix, dem = read(M / f"mix/{c.lower()}.json"), read(M / f"demand/{c.lower()}.json")
        h = mix["hourly"]
        t0 = datetime.fromisoformat(h["hours"]["start"].replace("Z", "+00:00"))
        at = {(t0 + timedelta(hours=i)).strftime("%Y-%m-%dT%H:00:00Z"): i for i in range(h["hours"]["n"])}
        I = [at.get(t) for t in H]
        blank = set(mix["sources_not_printed"])
        r = {"name": names[c], "tz": mix["tz"], "blank": sorted(blank), "week": {"use": pack([None if i is None else h["demand"][i] for i in I]),
             **{s: pack([None if i is None else h[s][i] for i in I]) for s in SRC if s not in blank}}}
        # each year's energy by source; the newest year against 2019 over the months both hold
        def total(months):
            e = {s: round(sum(mix["months"][k].get(f"{s}_mwh") or 0 for k in months) / 1000) for s in SRC if s not in blank}
            return {"months": len(months), "gwh": e}
        ys = sorted({k[:4] for k in mix["months"]})
        # a year in which the reports give the one nuclear plant more than it can make is not compared with anything
        cap = rated() if c == "SW" else None
        hrs = lambda y: 24 * sum(monthrange(int(k[:4]), int(k[5:]))[1] for k in mix["months"] if k[:4] == y)
        bad = [y for y in ys if cap and y >= "2019" and total([k for k in mix["months"] if k[:4] == y])["gwh"]["nuclear"] * 1000 > cap["mw"] * hrs(y)]
        base = next(y for y in ys if y >= "2019" and y not in bad)
        if cap:
            nuc = [None if i is None else h["nuclear"][i] for i in I]
            r["over"] = {**cap, "years": bad, "hours": sum(v is not None and v > cap["mw"] for v in nuc), "most": round(max(v for v in nuc if v is not None)), "gwh": {y: total([k for k in mix["months"] if k[:4] == y])["gwh"]["nuclear"] for y in bad}}
        r["years"] = {y: total([k for k in mix["months"] if k[:4] == y]) for y in ys if y >= "2019" and y not in bad}
        new = ys[-1]
        both = sorted(k[5:] for k in mix["months"] if k[:4] == new and f"{base}-{k[5:]}" in mix["months"])
        r["same"] = {"months": both, "then": total([f"{base}-{m}" for m in both])["gwh"], "now": total([f"{new}-{m}" for m in both])["gwh"], "year": new, "base": base}
        last = both[-1]
        r["day"] = {"month": f"{new}-{last}", **{k: {s: [None if v is None else round(v) for v in mix["months"][f"{y}-{last}"]["avg"][s]] for s in SRC + ["demand"] if s not in blank and mix["months"][f"{y}-{last}"]["avg"].get(s)} for k, y in (("then", base), ("now", new))}}
        peaks = {}
        for d, p, t in zip(dem["daily"]["days"], dem["daily"]["peak_mw"], dem["daily"]["peak_at"]):
            if p is not None and p > peaks.get(d[:4], [0])[0]:
                peaks[d[:4]] = [round(p), t, d]
        r["peaks"], r["held_to"] = peaks, max(d for d, p in zip(dem["daily"]["days"], dem["daily"]["peak_mw"]) if p is not None)
        # the week's average use against the same seven weekdays 52 weeks before, both by the region's own days and only where every hour is held
        day = {d: (m, n) for d, m, n in zip(dem["daily"]["days"], dem["daily"]["demand_mwh"], dem["daily"]["hours"])}
        seven = lambda back: [day.get((datetime.fromisoformat(week["days"]["from"]) + timedelta(days=i - back)).strftime("%Y-%m-%d"), (None, 0)) for i in range(7)]
        r["heavy"] = [round(sum(m for m, _ in q) / 168) if all(m is not None and n == 24 for m, n in q) else None for q in (seven(0), seven(364))]
        g = dem["growth"]
        r["growth"] = {"since": g["base"], "through": g["ytd_through"], "pct": g["years"].get(new, {}).get(f"ytd_avg_demand_growth_since_{g['base']}_pct"), "gw": g["years"].get(new, {}).get("ytd_avg_demand_mw")}
        r["use"] = {y: round(v["ytd_avg_demand_mw"]) for y, v in g["years"].items() if v.get("ytd_avg_demand_mw")}   # each year's average use, January to the month the newest year holds
        # the power its batteries took to charge, a year's average over the months of `use`: what storage and other fall below zero in each month's average day, so a floor
        # session 43509: where a month's "other" falls below zero, batteries are filed there beside other plants. Those plants are taken as level at the band's
        # average over the day, as the page takes them over the week (the batteries then give back all they took), and charging is what the band falls below that
        def low(k):
            a = mix["months"][k]["avg"]
            ot = a.get("other") or [0] * 24
            band = [(x or 0) + (y or 0) for x, y in zip(a.get("storage") or [0] * 24, ot)]
            level = sum(band) / 24 if min(v or 0 for v in ot) < 0 else 0
            return monthrange(int(k[:4]), int(k[5:]))[1] * sum(max(0, level - v) for v in band) / 24
        r["charged"] = {y: round(sum(map(low, ks)) / sum(monthrange(int(k[:4]), int(k[5:]))[1] for k in ks)) for y in r["use"] if (ks := [k for k in mix["months"] if k[:4] == y and k <= f"{y}-{g['ytd_through'][5:]}"])}
        r["bas"] = [[b["code"], b["name"]] for b in index["bas"] if b["region"] == c and b.get("active") and not b.get("generation_only")]
        out["regions"][c] = r
    # the Lower 48, by the front page's own groups of EIA's sources
    group = {"nuclear": ["nuclear"], "wind": ["wind", "wind_with_battery"], "hydro": ["hydro"], "coal": ["coal"], "natural_gas": ["natural_gas"], "solar": ["solar", "solar_with_battery"], "storage": ["battery", "pumped_storage", "other_storage", "unknown_storage"]}
    raw = lower48(H[0], H[-1])
    hour = {}
    for x in raw:
        name = x["variable"].removeprefix("net_generation_").removesuffix("_mw")     # the total is net_generation_mw, so "mw"
        hour.setdefault(x["ts_utc"][:13].replace(" ", "T") + ":00:00Z", {})["total" if name == "mw" else name] = x["value"]
    keys, tot = {k for v in hour.values() for k in v}, "total"
    short = [k for ks in group.values() for k in ks if k not in keys]
    if tot not in keys or short or len(hour) != len(H):
        raise SystemExit(f"the Lower 48 is not whole: sources missing {short}, hours {len(hour)} of {len(H)}")
    us = {s: [sum(hour[t].get(k) or 0 for k in ks) if t in hour else None for t in H] for s, ks in group.items()}
    us["other"] = [None if t not in hour or hour[t].get(tot) is None else hour[t][tot] - sum(us[s][i] for s in group) for i, t in enumerate(H)]
    # the Lower 48's use on the same seven weekdays 52 weeks before, MW, from the main copy's eia930_daily_demand (reads only)
    main = pathlib.Path(subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()).parent
    ago = {(datetime.fromisoformat(week["days"]["from"]) + timedelta(days=i - 364)).strftime("%Y-%m-%dT00:00:00Z") for i in range(7)}
    with open(main / "warehouse/output/eia930_daily_demand.csv", encoding="utf-8") as f:
        then = {q[2]: float(q[3]) for q in (x.split(",", 4) for x in f if x.startswith("eia930:US48,demand_mwh,")) if q[2] in ago}
    if len(then) != 7:
        raise SystemExit(f"the Lower 48 a year before: {len(then)} of 7 days held")
    out["us_ago"] = round(sum(then.values()) / 168)
    out["us"] = {s: pack(us[s]) for s in SRC}   # its use is the map's own line, in week.json
    tm = read(M / "trade_matrix.json")
    pairs = {}
    for x in tm["region_pairs"]:
        if x["year"] < 2019 or x["mean_mwh"] is None:
            continue
        a, b = (x["a_report_mwh"], x["hours_a"]), (x["b_report_mwh"], x["hours_b"])
        side = [v / n for v, n in (a, b) if v is not None and n]     # each side's own average over the hours it holds
        pairs.setdefault(f"{x['a']}-{x['b']}", {})[str(x["year"])] = [round(sum(side) / len(side)), x["months_held"], max(x["hours_a"] or 0, x["hours_b"] or 0), int(len(side) == 2 and abs(side[0] - side[1]) > max(300, max(abs(side[0]), abs(side[1])) / 3))]   # 1: the two sides' reports are more than a third apart
    out["ago"] = year_ago({b["code"]: b["region"] for b in index["bas"]}, out["days"]["from"])
    # EIA-860M writes some operators' codes its own way
    out["closed"] = closed({**{b["code"]: b["region"] for b in index["bas"]}, "NYIS": "NY", "ISNE": "NE", "MISO": "MIDW", "PJM": "MIDA", "CISO": "CAL"})
    print("nuclear closed since 2019:", out["closed"])
    out["pairs"], out["pairs_to"] = pairs, tm["upto"]
    p = D / "grid.json"
    p.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    print("Lower 48 mean GW:", {s: round(sum(v or 0 for v in us[s]) / len(H) / 1000, 1) for s in SRC})
    print("wrote", p.stat().st_size, "bytes;", len(pairs), "pairs")


main()
