"""Chain 985 (sessions 33056 to 33060): the figures of the last pages' directions, from the site's own page files and, for the Flex Alert
scorecard, the two derived tables the page itself reads (flex_alert_effects and flex_alert_model, the live set, the anon key). No figure is typed.
  python docs/state/c985/tools/design_rest_data.py [output folder]     default site/data/design985; ERW_ENV names the .env.local to read
Writes flex.json, cond.json, places.json and storms.json."""
import datetime as dt, json, os, sys, urllib.request
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "..")); D = os.path.join(ROOT, "site", "data"); OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(D, "design985")
def read(p): return json.load(open(os.path.join(D, p), encoding="utf-8"))
def write(n, x):
    s = json.dumps(x, separators=(",", ":"), ensure_ascii=False); open(os.path.join(OUT, n), "w", encoding="utf-8", newline="\n").write(s + "\n"); print(n, len(s))
now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# 1. the Flex Alert scorecard
env = dict(l.strip().split("=", 1) for l in open(os.environ.get("ERW_ENV", os.path.join(ROOT, "site", ".env.local")), encoding="utf-8") if "=" in l and not l.startswith("#"))
def get(q):
    out = []; k = env["SUPABASE_ANON_KEY"].strip('"')
    while True:
        r = urllib.request.Request(env["SUPABASE_URL"].strip('"').rstrip("/").removesuffix("/rest/v1") + "/rest/v1/series?" + q + f"&limit=1000&offset={len(out)}", headers={"apikey": k, "Authorization": "Bearer " + k})
        b = json.load(urllib.request.urlopen(r, timeout=40)); out += b
        if len(b) < 1000: return out
eff = get("table_name=eq.flex_alert_effects&select=variable,ts_utc,value,freq&order=ts_utc,variable"); mod = get("table_name=eq.flex_alert_model&variable=not.like.coef_*&select=variable,ts_utc,value&order=ts_utc,variable")
pac = lambda t: dt.datetime.fromisoformat(t.replace("Z", "+00:00")) - dt.timedelta(hours=7)
days, hrs = {}, {}
for r in eff:
    if r["freq"] == "P1D": days.setdefault(r["ts_utc"][:10], {})[r["variable"]] = r["value"]
    elif r["freq"] == "PT1H": p = pac(r["ts_utc"]); hrs.setdefault(p.strftime("%Y-%m-%d"), {}).setdefault(p.hour, {})[r["variable"]] = r["value"]
pool = {r["variable"]: r["value"] for r in mod if r["ts_utc"][:10] == "2018-07-01"}; held = {}
for r in mod:
    if r["ts_utc"][:10] != "2018-07-01": held.setdefault(r["ts_utc"][:10], {})[r["variable"]] = r["value"]
F = [{"day": d, "cut": round(v["reduction_mw"]), "lo": round(v["reduction_mw_lo"]), "hi": round(v["reduction_mw_hi"]), "temp": v["temp_max_f"], "from": int(v["alert_first_hour"]), "to": int(v["alert_last_hour"]),
      "h": [[h, round(x["actual_mw"]), round(x["predicted_mw"]), round(x["predicted_mw_lo"]), round(x["predicted_mw_hi"]), int(x.get("alert_hour", 0))] for h, x in sorted(hrs.get(d, {}).items()) if all(k in x for k in ("actual_mw", "predicted_mw", "predicted_mw_lo", "predicted_mw_hi"))]} for d, v in sorted(days.items()) if "reduction_mw" in v]
H = [[d, round(v["heldout_temp_max_f"], 1), round(v["heldout_error_mw"])] for d, v in sorted(held.items()) if "heldout_error_mw" in v and "heldout_temp_max_f" in v]
P = {k: pool[k] for k in ("pooled_days", "pooled_hours", "pooled_reduction_mw", "pooled_reduction_mw_lo", "pooled_reduction_mw_hi", "pooled_reduction_pct", "oos_bias_mw", "oos_rmse_mw", "oos_days", "heldout_threshold_temp_f")}
write("flex.json", {"built": now, "tables": ["flex_alert_effects", "flex_alert_model"], "method": "docs/methods/flex_alert_scorecard.md", "source": "California ISO, Grid Emergencies History Report; EIA-930; NOAA NCEI", "pool": P, "days": F, "held": H})
print(P); inside = [x["day"] for x in F if x["lo"] <= 0 <= x["hi"]]; print("alert days", len(F), F[0]["day"], F[-1]["day"], "interval includes zero", len(inside), "cut above zero", sum(x["lo"] > 0 for x in F), "use above the model", sum(x["hi"] < 0 for x in F), "held-out", len(H), min(h[2] for h in H), max(h[2] for h in H))

# 2. grid conditions, California: each day against the days of the same month since July 2018
c = read("conditions/caiso.json"); C = {n: i for i, n in enumerate(c["daily_columns"])}; rows = c["daily"]
def rank(col, r):
    v = r[C[col]]
    if v is None: return None
    s = [x[C[col]] for x in rows if x[0][5:7] == r[0][5:7] and x[C[col]] is not None]
    return round(100 * sum(x < v for x in s) / max(1, len(s) - 1))
recent = [[r[0]] + [x for col in ("demand_peak", "out_max", "cons_hours") for x in (r[C[col]], rank(col, r))] + [r[C["alerts"]]] for r in rows[-36:]]
write("cond.json", {"built": now, "file": "data/conditions/caiso.json", "sources": {k: c["strips"][k]["source"] for k in ("demand", "out", "constraints", "alerts")}, "first": rows[0][0], "last": rows[-1][0], "recent": recent,
      "n": {col: sum(1 for x in rows if x[C[col]] is not None) for col in ("demand_peak", "out_max", "cons_hours")}, "peaks": [[r[0], None if r[C["demand_peak"]] is None else round(r[C["demand_peak"]] / 1000, 1), r[C["alerts"]]] for r in rows]})
print("conditions", recent[-3:], "days with a notice", sum(1 for r in rows if r[C["alerts"]]))

# 3. batteries place by place: MW added in each year and MW planned by year
p = read("storage/places.json"); y = lambda z, k: [round(sum(v[k] if isinstance(v, dict) and k in v else 0 for a, v in z.items() if int(a) <= t)) for t in range(2015, 2027)]
one = next(iter(p["states"]["CA"]["by_year_of_start"].values())); two = next(iter(p["states"]["CA"]["planned_by_year"].values())); print("keys", one, two)
def line(z):
    a = {int(k): v for k, v in z["by_year_of_start"].items()}; b = {int(k): v for k, v in z["planned_by_year"].items()}
    mw = lambda v: v["mw"] if isinstance(v, dict) and "mw" in v else v[next(k for k in v if k.endswith("mw"))]
    run = [round(sum(mw(v) for k, v in a.items() if k <= t), 1) for t in range(2015, 2027)]
    return run, [round(z["operating_mw"] + sum(mw(v) for k, v in b.items() if k <= t), 1) for t in range(2026, 2030)]
S = {s: dict(zip(("run", "plan"), line(v)), mw=v["operating_mw"], mwh=v["operating_mwh"], on=v["operating_mw_with_mwh"], planned=v["planned_mw"], units=v["operating_units"]) for s, v in p["states"].items() if v["operating_mw"] or v["planned_mw"]}
write("places.json", {"built": now, "file": "data/storage/places.json", "source": p["source"], "vintage": p["vintage"], "us": {k: p["us"][k] for k in ("operating_mw", "planned_mw", "operating_mwh", "operating_mw_with_mwh")}, "states": S})
bad = [s for s, v in S.items() if abs(v["run"][-1] - v["mw"]) > 0.6]; print("states", len(S), "sum", round(sum(v["mw"] for v in S.values()), 1), "of", p["us"]["operating_mw"], "years do not add for", bad)

# 4. the nine events: every region's demand against the mean of the same weekdays 364 and 728 days before
R = {"CAL": "California", "CAR": "the Carolinas", "CENT": "the Central Plains", "FLA": "Florida", "MIDA": "the Mid-Atlantic", "MIDW": "the Midwest", "NE": "New England", "NW": "the Northwest", "NY": "New York", "SE": "the Southeast", "SW": "the Southwest", "TEN": "Tennessee", "TEX": "Texas"}
def spikes(x):   # a lone hour more than 30 percent off the mean of the hours beside it is a reporting fault, not demand: left out and counted
    x = [v or None for v in x]   # a zero is a missing hour
    bad = [i for i in range(1, len(x) - 1) if None not in (x[i - 1], x[i], x[i + 1]) and abs(x[i] / ((x[i - 1] + x[i + 1]) / 2) - 1) > 0.3 and abs(x[i - 1] / x[i + 1] - 1) < 0.3]
    return [None if i in bad else v for i, v in enumerate(x)], len(bad)
E = []; LEFT = {}
for f in sorted(os.listdir(os.path.join(D, "regions", "events"))):
    j = read("regions/events/" + f); n = j["hours"]["n"]; t0 = dt.datetime.fromisoformat(j["hours"]["start"].replace("Z", "+00:00")); reg = {}
    for k, v in j["regions"].items():
        (a, na), (b, nb) = spikes(v["demand_mw"]), spikes(v["baseline"]["demand_mw"]); v["demand_mw"] = a; v["baseline"]["demand_mw"] = b
        if na + nb: LEFT[f[:-5] + " " + k] = [na, nb]
        pc = [None if a[i] is None or not b[i] else round(100 * (a[i] / b[i] - 1), 1) for i in range(n)]; ok = [i for i in range(n) if pc[i] is not None]
        if not ok: print("no baseline", f, k); continue
        day = {}
        for i in range(23, n):
            w = [q for q in range(i - 23, i + 1) if pc[q] is not None]
            if len(w) >= 22: day[i] = (round(100 * (sum(a[q] for q in w) / sum(b[q] for q in w) - 1), 1), round(sum(a[q] for q in w) / len(w)), round(sum(b[q] for q in w) / len(w)))
        i = max(ok, key=lambda i: pc[i]); dx = max(day, key=lambda q: day[q][0]); dn = min(day, key=lambda q: day[q][0]); pk = max((i for i in range(n) if a[i] is not None), key=lambda i: a[i]); reg[k] = {"max": pc[i], "at": i, "mw": a[i], "usual": round(b[i]), "peak": a[pk], "peak_at": pk, "day": [dx, *day[dx]], "low": [dn, *day[dn]], "all": round(100 * (sum(a[i] for i in ok) / sum(b[i] for i in ok) - 1), 1), "pct": pc}
    E.append({"id": j["event"], "title": j["title"], "start": j["start"], "end": j["end"], "t0": j["hours"]["start"], "n": n, "regions": reg})
    w = max(reg, key=lambda k: reg[k]["day"][1]); g = max(reg, key=lambda k: abs(reg[k]["all"])); print(j["event"], n, "worst day", w, reg[w]["day"], "ends", (t0 + dt.timedelta(hours=reg[w]["day"][0] + 1)).isoformat(), "| whole window", g, reg[g]["all"])
E.sort(key=lambda e: e["start"]); u = next(e for e in E if e["id"] == "elliott_2022"); el = read("regions/events/elliott_2022.json"); print("lone hours left out [event, baseline]", LEFT)
for v in el["regions"].values(): v["demand_mw"] = spikes(v["demand_mw"])[0]; v["baseline"]["demand_mw"] = spikes(v["baseline"]["demand_mw"])[0]
write("storms.json", {"built": now, "files": "data/regions/events/", "baseline": el["baseline"], "left_out": LEFT, "source": "U.S. EIA, Hourly Electric Grid Monitor (Form EIA-930), regions summed from their balancing authorities", "names": R,
      "events": [dict({k: e[k] for k in ("id", "title", "start", "end", "t0", "n")}, regions={k: {a: b for a, b in v.items() if a != "pct"} for k, v in e["regions"].items()}) for e in E],
      "elliott": {"t0": u["t0"], "n": u["n"], "pct": {k: v["pct"] for k, v in u["regions"].items()}, "mw": {k: v["demand_mw"] for k, v in el["regions"].items()}, "usual": {k: [None if x is None else round(x) for x in v["baseline"]["demand_mw"]] for k, v in el["regions"].items()}}})
