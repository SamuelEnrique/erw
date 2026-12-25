"""Chain 1003, first check of /storage/places, /queues/places and /map: a recount from the warehouse tables.
Reads only. Run: python docs/state/c1003/code/places.py storage|queues|map|geo|tab"""
import csv, json, math, os, re, sys
from collections import Counter, defaultdict
csv.field_size_limit(10**9)
W = "C:/Users/Shared/Documents/erw/warehouse/output/"
SITE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "site", "data")).replace("\\", "/") + "/"

def table(name):
    with open(W + name + ".csv", encoding="utf-8", newline="") as fh:
        pos = fh.tell(); line = fh.readline()
        while line.startswith("#"):
            pos = fh.tell(); line = fh.readline()
        fh.seek(pos)
        yield from csv.DictReader(fh)

def num(x):
    try: return float(x)
    except (TypeError, ValueError): return None

def cmp(label, mine, theirs, tol=0.06):
    a, b = mine or 0, theirs or 0
    ok = abs(a - b) <= tol
    if not ok: print("  DIFFERS", label, "mine", round(a, 2), "page", b)
    return ok

def storage():
    f = json.load(open(SITE + "storage/places.json", encoding="utf-8"))
    op = [r for r in table("eia860m_operating_generators") if r["prime_mover"] == "BA"]
    pl = [r for r in table("eia860m_planned_generators") if r["prime_mover"] == "BA"]
    print("vintage", f["vintage"], {r["vintage"] for r in op + pl}, "units", len(op), len(pl))
    print("technology of BA units", Counter(r["technology"] for r in op), Counter(r["technology"] for r in pl))
    n = good = 0
    def check(who, mine_o, mine_p, p):
        nonlocal n, good
        e = [r for r in mine_o if (num(r["energy_capacity_mwh"]) or 0) > 0]
        pairs = [("mw", sum(num(r["nameplate_mw"]) for r in mine_o), p["operating_mw"]), ("units", len(mine_o), p["operating_units"]),
                 ("mwh", sum(num(r["energy_capacity_mwh"]) for r in e), p["operating_mwh"]), ("mw with mwh", sum(num(r["nameplate_mw"]) for r in e), p["operating_mw_with_mwh"]),
                 ("planned", sum(num(r["nameplate_mw"]) for r in mine_p), p["planned_mw"]), ("planned units", len(mine_p), p["planned_units"])]
        yo, yp = defaultdict(float), defaultdict(float)
        for r in mine_o: yo[r["operating_year"]] += num(r["nameplate_mw"])
        for r in mine_p: yp[r["planned_operation_date"][:4]] += num(r["nameplate_mw"])
        for y in set(yo) | set(p["by_year_of_start"]): pairs.append(("start " + y, yo[y], (p["by_year_of_start"].get(y) or {}).get("mw")))
        for y in set(yp) | set(p["planned_by_year"]): pairs.append(("plan " + y, yp[y], (p["planned_by_year"].get(y) or {}).get("mw")))
        for k, a, b in pairs: n += 1; good += cmp(who + " " + k, a, b)
    check("US", op, pl, f["us"])
    for c, p in f["authorities"].items():
        k = "" if c == "not named" else c
        check(c, [r for r in op if r["balancing_authority"] == k], [r for r in pl if r["balancing_authority"] == k], p)
    for s, p in f["states"].items(): check(s, [r for r in op if r["state"] == s], [r for r in pl if r["state"] == s], p)
    print("figures", n, "agree", good)
    print("codes sum = US", round(sum(p["operating_mw"] for p in f["authorities"].values()), 1), round(sum(p["operating_mw"] for p in f["states"].values()), 1), f["us"]["operating_mw"], f["us"]["planned_mw"], f["us"]["operating_mwh"])
    st = defaultdict(lambda: [0, 0.0])
    for r in op: st[r["eia_status"]][0] += 1; st[r["eia_status"]][1] += num(r["nameplate_mw"])
    print("operating by EIA status", {k: (a, round(b, 1)) for k, (a, b) in st.items()})
    for code in ("ERCO", "CISO"):
        x = [r for r in op if r["balancing_authority"] == code and r["eia_status"] != "OP"]
        print(code, "not OP", len(x), round(sum(num(r["nameplate_mw"]) for r in x), 1))
    late = [r for r in pl if r["planned_operation_date"] < "2026-12"]
    print("planned with a date before December 2026:", len(late), round(sum(num(r["nameplate_mw"]) for r in late), 1), Counter(r["planned_operation_date"] for r in late))
    names = {(r["plant_id"], r["generator_id"]) for r in op} & {(r["plant_id"], r["generator_id"]) for r in pl}
    print("in both sheets", len(names))
    blank = [r for r in op if r["balancing_authority"] == ""]
    print("no authority, operating, by state", Counter(r["state"] for r in blank)); blankp = [r for r in pl if r["balancing_authority"] == ""]
    print("no authority, planned", len(blankp), round(sum(num(r["nameplate_mw"]) for r in blankp), 1), Counter(r["state"] for r in blankp))
    dur = sorted(((num(r["energy_capacity_mwh"]) / num(r["nameplate_mw"]), r["name"], r["state"], r["balancing_authority"], r["nameplate_mw"], r["energy_capacity_mwh"]) for r in op if (num(r["energy_capacity_mwh"]) or 0) > 0 and num(r["nameplate_mw"]) >= 5), reverse=True)
    print("longest", dur[:6]); print("shortest", dur[-6:])
    print("MWh = MW, 20 MW or more:", len([1 for r in op if num(r["energy_capacity_mwh"]) == num(r["nameplate_mw"]) and num(r["nameplate_mw"]) >= 20]))
    pairs = defaultdict(set)
    for r in op + pl: pairs[(r["state"], r["balancing_authority"])].add((r["name"], num(r["nameplate_mw"])))
    for k, v in sorted(pairs.items(), key=lambda t: (t[0][1], t[0][0])): print("  ", k, len(v), round(sum(x[1] for x in v), 1), end=";")
    print()

def queues():
    f = json.load(open(SITE + "queue_places.json", encoding="utf-8"))
    allr = [r for r in table("lbnl_interconnection_queue") if r["region"] in ("West", "Southeast")]
    seen = defaultdict(list)
    for r in allr: seen[(r["lbnl_entity"], r["q_id"])].append(r)
    def best(v): return sorted(v, key=lambda r: (r["q_date"] == "", r["on_date"] == "", r["county"] == ""))[0]
    once = [best(v) if k[1] else x for k, v in seen.items() for x in (v[:1] if k[1] else v)]
    print("rows", len(allr), "once", len(once), "blank id", sum(1 for r in allr if not r["q_id"]))
    print("type of request", Counter(r["project_type"] for r in allr if r["q_status"] == "active"), Counter(r["service"] for r in allr if r["q_status"] == "active").most_common(6))
    def fig(rows):
        o = {}
        for r in rows:
            m = max(num(r["capacity_mw"]) or 0, 0); e = r["lbnl_entity"]; s = r["q_status"]
            for k in [(e, "n"), (e, s), ("st", r["state"], "n")] + ([(e, "type", r["type_clean"]), (e, "year", r["q_year"].split(".")[0]), ("st", r["state"], "active")] if s == "active" else []):
                o[k] = o.get(k, 0) + (1 if k[-1] == "n" else m)
        return o
    A, B = fig(allr), fig(once); n = good = 0; moves = []
    for o in f["owners"]:
        e = o["owner"]; want = [((e, "n"), o["entries"])] + [((e, s), v["mw"]) for s, v in o["by_status"].items()] + [((e, "type", t), v) for t, v in o["active_mw_by_type"].items()] + [((e, "year", y), v) for y, v in o["active_mw_by_year"].items()]
        for k, v in want:
            n += 1; good += cmp(str(k), A.get(k), v)
            if abs(B.get(k, 0) - (v or 0)) > 0.06: moves.append((k, v, round(B.get(k, 0), 1)))
    for s in f["states"]:
        for k, v in ((("st", s["state"], "n"), s["entries"]), (("st", s["state"], "active"), s["active_mw"])):
            n += 1; good += cmp(str(k), A.get(k), v)
            if abs(B.get(k, 0) - (v or 0)) > 0.06: moves.append((k, v, round(B.get(k, 0), 1)))
    print("figures", n, "agree", good); print("moves when a request is counted once:"); [print("  ", m) for m in moves]
    print("active by region", {g: round(sum(max(num(r["capacity_mw"]) or 0, 0) for r in allr if r["region"] == g and r["q_status"] == "active")) for g in ("West", "Southeast")})
    act = [r for r in allr if r["q_status"] == "active"]
    print("active without MW", len([1 for r in act if (num(r["capacity_mw"]) or 0) <= 0]), "of", len(act), Counter(r["lbnl_entity"] for r in act if (num(r["capacity_mw"]) or 0) <= 0).most_common(8))
    print("active with no request year", round(sum(max(num(r["capacity_mw"]) or 0, 0) for r in act if not r["q_year"])), Counter(r["lbnl_entity"] for r in act if not r["q_year"]))
    print("rows with no MW by owner and status", Counter((r["lbnl_entity"], r["q_status"]) for r in allr if (num(r["capacity_mw"]) or 0) <= 0).most_common(14))
    print("active with proposed date before 2026", round(sum(max(num(r["capacity_mw"]) or 0, 0) for r in act if r["prop_date"] and r["prop_date"] < "2026")), len([1 for r in act if r["prop_date"] and r["prop_date"] < "2026"]))
    for e in ("BPA", "SOCO", "TVA"): print(e, "largest active", sorted(((num(r["capacity_mw"]) or 0, r["q_id"], r["type_clean"], r["state"], r["county"], r["q_date"], r["prop_date"]) for r in act if r["lbnl_entity"] == e), reverse=True)[:6])
    fips = {"AL":1,"AK":2,"AZ":4,"AR":5,"CA":6,"CO":8,"FL":12,"GA":13,"ID":16,"IL":17,"IA":19,"KS":20,"KY":21,"LA":22,"MD":24,"MN":27,"MS":28,"MO":29,"MT":30,"NE":31,"NV":32,"NM":35,"NC":37,"ND":38,"OK":40,"OR":41,"SC":45,"SD":46,"TN":47,"TX":48,"UT":49,"VA":51,"WA":53,"WY":56}
    bad = [(r["lbnl_entity"], r["q_id"], r["state"], r["county"], r["fips_code"], r["capacity_mw"], r["q_status"]) for r in allr if num(r["fips_code"]) and r["state"] in fips and int(num(r["fips_code"])) // 1000 != fips[r["state"]]]
    print("state and county code disagree", len(bad), bad[:20])
    print("states named by active rows but not listed", {k[1]: round(v) for k, v in A.items() if k[0] == "st" and k[2] == "active" and k[1] not in {s["state"] for s in f["states"]}})

SEVEN = {"CISO", "ERCO", "ISNE", "MISO", "NYIS", "PJM", "SWPP"}
def shares():
    """The states' share outside the seven grids by EIA-861's customers of 2025 (parts A and C), beside the page's by county."""
    f = json.load(open(SITE + "queue_places.json", encoding="utf-8")); page = {s["state"]: s["share_outside_pct"] for s in f["states"]}
    c = defaultdict(lambda: defaultdict(float))
    for r in table("eia861_utility_sales"):
        if r["ts_utc"][:4] == "2025" and r["variable"] == "total_customers" and r["x_part"] in ("A", "C"): c[r["x_state"]][r["x_ba_code"]] += num(r["value"]) or 0
    for st in sorted(c):
        t = sum(c[st].values()); out = {k: v for k, v in c[st].items() if k not in SEVEN}
        print(st, "page", page.get(st, "not listed"), "customers outside %.1f%%" % (100 * sum(out.values()) / t), {k or "-": round(v) for k, v in sorted(out.items(), key=lambda t: -t[1])[:6]}, "of", round(t))

ISO = {"CISO": "caiso", "ERCO": "ercot", "PJM": "pjm", "MISO": "miso", "SWPP": "spp", "NYIS": "nyiso", "ISNE": "isone"}
def miles(a, b, c, d):
    r = math.radians; h = math.sin(r(c - a) / 2) ** 2 + math.cos(r(a)) * math.cos(r(c)) * math.sin(r(d - b) / 2) ** 2
    return 2 * 3958.8 * math.asin(min(1, math.sqrt(h)))

def map():
    f = json.load(open(SITE + "map.json", encoding="utf-8"))
    print("built", f["built"], f["vintages"], "counts", {k: v for k, v in f["counts"].items() if "held" not in k and k != "datacenters_without_state"})
    print("keys that hold a held count", [k for k in f["counts"] if "held" in k], "held list", [(h["grid"], sorted(h)) for h in f["held"]])
    op, pl = list(table("eia860m_operating_generators")), list(table("eia860m_planned_generators"))
    q = [r for r in table("energy_projects") if r["kind"] == "queue"]
    print("queue rows by table", Counter(r["source_table"] for r in q if r["source_table"][:3] in ("cai", "erc", "spp")))
    shown = [r for r in q if r["source_table"].split("_")[0] in ("caiso", "ercot", "spp") and r["status"] != "withdrawn"]
    page = {}
    for i, k in enumerate(f["k"]): page[f["id"][i] if k == 2 else "eia860:" + f["id"][i]] = i
    n = good = 0; seen = set()
    bad = Counter(); ex = {}
    for kind, rows in ((0, op), (1, pl), (2, shown)):
        for r in rows:
            i = page.get(r["entity_id"]); seen.add(r["entity_id"])
            if i is None: bad["missing"] += 1; continue
            t = r["technology_group"]
            if kind < 2: t = "battery" if t == "storage" and r["prime_mover"] == "BA" else t; g = ISO.get(r["balancing_authority"], "outside")
            else: t = {"storage": "queue_storage", "": "unknown"}.get(t, t); g = r["source_table"].split("_")[0]
            m = num(r["capacity_mw"]); la, lo = num(r["lat"]), num(r["lon"])
            tests = {"kind": f["k"][i] == kind, "mw": (m is None and f["mw"][i] is None) or (m is not None and abs(m - (f["mw"][i] or 0)) < 0.051), "state": f["states"][f["s"][i]] == r["state"], "grid": f["grids"][f["g"][i]]["slug"] == g,
                     "tech": f["techs"][f["t"][i]]["slug"] == (t or "unknown"), "place": (la is None) == (f["la"][i] is None) and (la is None or abs(la - f["la"][i]) + abs(lo - f["lo"][i]) < 2e-4), "name": f["names"][f["n"][i]] == r["name"]}
            for k, v in tests.items():
                n += 1; good += v
                if not v: bad[k] += 1; ex.setdefault(k, (r["entity_id"], t))
    print("row fields", n, "agree", good, dict(bad), ex, "on page and not in tables", len(set(page) - seen))
    def agg(rows, key):
        o = defaultdict(lambda: [0, 0.0])
        for r in rows: o[key(r)][0] += 1; o[key(r)][1] += num(r["capacity_mw"]) or 0
        return {k: (a, round(b, 1)) for k, (a, b) in sorted(o.items(), key=lambda t: -t[1][1])}
    for w, rows in (("operating", op), ("planned", pl), ("queue", shown)): print(w, len(rows), round(sum(num(r["capacity_mw"]) or 0 for r in rows), 1), agg(rows, lambda r: r["technology_group"]))
    print("operating codes", agg(op, lambda r: r["eia_status"])); print("planned codes", agg(pl, lambda r: r["eia_status"]))
    print("queue status", agg(shown, lambda r: r["status"])); print("queue grid status", agg(shown, lambda r: (r["source_table"].split("_")[0], r["status"])))
    print("no coordinates: units", Counter(r["state"] for r in op + pl if num(r["lat"]) is None), "queue", Counter(r["source_table"].split("_")[0] for r in shown if num(r["lat"]) is None), round(sum(num(r["capacity_mw"]) or 0 for r in shown if num(r["lat"]) is None)), "MW")
    print("Puerto Rico units", sum(1 for r in op + pl if r["state"] == "PR"))
    print("planned before December 2026", agg([r for r in pl if r["planned_operation_date"] and r["planned_operation_date"] < "2026-12"], lambda r: (r["planned_operation_date"], r["eia_status"])), "no date", sum(1 for r in pl if not r["planned_operation_date"]))
    print("operating with a planned closing before December 2026", agg([r for r in op if r["planned_retirement_date"] and r["planned_retirement_date"] < "2026-12"], lambda r: (r["planned_retirement_date"], r["name"], r["state"])))
    now = [r for r in shown if r["proposed_date"] and r["proposed_date"] < "2026-12-21" and r["status"] == "active"]
    print("active positions whose proposed date is past", len(now), round(sum(num(r["capacity_mw"]) or 0 for r in now)), Counter(r["source_table"].split("_")[0] for r in now))
    for t in ("nuclear", "hybrid", "hydro", "other", "petroleum"): print(t, sorted([(num(r["capacity_mw"]) or 0, r["name"], r["technology"], r["source_table"].split("_")[0], r["status"]) for r in shown if r["technology_group"] == t], reverse=True)[:7])
    for w, rows in (("operating", op), ("planned", pl), ("queue", shown)): print("largest", w, sorted([(num(r["capacity_mw"]) or 0, r["name"], r["technology_group"], r["state"]) for r in rows], reverse=True)[:6])
    print("same position twice", [k for k, v in Counter((r["name"], r["capacity_mw"], r["county"], r["technology"], r["date"], r["source_table"]) for r in shown if r["name"]).items() if v > 1][:12])

def geo():
    """Each unit's coordinates against its county's internal point (Census gazetteer), and each queue position's against its state."""
    import glob, io, zipfile
    z = sorted(glob.glob("C:/Users/Shared/Documents/erw/warehouse/raw/census_gazetteer/*/*2025_Gaz_counties_national*"))[-1]
    t = zipfile.ZipFile(z).read(zipfile.ZipFile(z).namelist()[0]).decode("utf-8-sig") if z.endswith("zip") else open(z, encoding="utf-8-sig").read()
    rd = csv.reader(io.StringIO(t), delimiter="|" if "|" in t[:200] else "\t"); h = [x.strip() for x in next(rd)]
    C = []
    for r in rd:
        d = dict(zip(h, [x.strip() for x in r])); C.append((d["USPS"], re.sub(r" (County|Parish|Borough|Census Area|Municipio|city|City and Borough|Municipality|Planning Region)$", "", d["NAME"]).lower().replace(".", "").replace(" ", ""), float(d["INTPTLAT"]), float(d["INTPTLONG"]), float(d["ALAND_SQMI"]) + float(d["AWATER_SQMI"])))
    own = {(a, b): (la, lo, sq) for a, b, la, lo, sq in C}
    print("counties", len(C)); far = {}; no = Counter(); units = 0
    for name in ("eia860m_operating_generators", "eia860m_planned_generators"):
        for r in table(name):
            la, lo = num(r["lat"]), num(r["lon"]); units += 1
            k = (r["state"], re.sub(r" (county|parish)$", "", r["county"].lower()).replace(".", "").replace(" ", "")); near = min(C, key=lambda c: (c[2] - la) ** 2 + ((c[3] - lo) * math.cos(math.radians(la))) ** 2)
            if k not in own: no[k] += 1; d = None
            else: d = miles(la, lo, own[k][0], own[k][1]) / math.sqrt(own[k][2])
            if near[0] != r["state"] or (d is not None and d > 1.3):
                x = far.setdefault((r["plant_id"], r["name"], r["state"], r["county"], la, lo, near[0], near[1]), [0, 0.0, None]); x[0] += 1; x[1] += num(r["nameplate_mw"]); x[2] = None if d is None else round(miles(la, lo, own[k][0], own[k][1]))
    print("units", units, "county names not matched", len(no), sum(no.values()), no.most_common(6))
    bad = sorted(((v[2] or 0, v[0], round(v[1], 1), k) for k, v in far.items()), reverse=True)
    print("plants whose point is far from their county", len(bad)); [print("  ", b) for b in bad if b[0] > 60][:40]
    q = [r for r in table("energy_projects") if r["kind"] == "queue" and r["status"] != "withdrawn" and r["source_table"].split("_")[0] in ("caiso", "ercot", "spp")]
    print("queue positions by precision", Counter((r["source_table"].split("_")[0], r["geo_precision"]) for r in q))
    print("not placed", [(r["source_table"].split("_")[0], r["county"], r["state"], r["capacity_mw"], r["status"]) for r in q if r["geo_precision"] == "none"][:40])
    print("placed at a town", Counter((r["county"], r["state"], r["geo_note"][:60]) for r in q if r["geo_precision"] == "place").most_common(30))
    c = Counter((r["county"], r["state"]) for r in q if r["geo_precision"] == "county"); print("several counties in the words", [k for k in c if re.search(r"[/,&;]| and ", k[0])][:30])
    print("state odd for the grid", Counter((r["source_table"].split("_")[0], r["state"]) for r in q))

def tab():
    """The Queues tab: iso_queue_statistics as the live set holds it (saved by live.py) against the queue tables."""
    import datetime as dt, statistics
    d = lambda x: dt.date.fromisoformat(x[:10]) if x else None
    for iso in ("caiso", "ercot", "spp"):
        live = {(r["entity"], r["variable"]): float(r["value"]) for r in csv.DictReader(open(f"runs/c1003/tmp/places/{iso}_stats.csv", encoding="utf-8"))}
        years = defaultdict(list)
        for r in table(iso + "_interconnection_queue"): years[r["queue_date"][:4]].append(r)
        n = good = 0; early = 0; tot = Counter()
        for y, rows in sorted(years.items()):
            if not y: print(iso, "no queue date", len(rows)); continue
            c = Counter(r["status"] for r in rows); w = []
            for r in rows:
                if r["status"] == "completed" and r["actual_in_service_date"]:
                    a, b = d(r["queue_date"]), d(r["actual_in_service_date"])
                    if b >= a: w.append((b - a).days / 365.25)
                    else: early += 1
            mine = {"positions_entered": len(rows), "positions_operating": c["completed"], "positions_waiting": c["active"] + c["suspended"], "positions_status_not_stated": c[""], "mw_entered": sum(num(r["capacity_mw"]) or 0 for r in rows), "wait_positions": len(w)}
            if iso != "ercot": mine["positions_withdrawn"] = c["withdrawn"]; mine["withdrawal_rate"] = c["withdrawn"] / len(rows)
            if w: mine["wait_years_median"] = statistics.median(w)
            for k, v in mine.items():
                n += 1; good += cmp(f"{iso} {y} {k}", v, live.get((f"{iso}:queue_{y}", k)), 0.006)
                tot[k] += v
        print(iso, "figures", n, "agree", good, "live years", len({k[0] for k in live if re.search(r":queue_[0-9]{4}$", k[0])}), "date before the queue date", early, {k: round(v, 1) for k, v in tot.items() if k.startswith("positions") or k == "mw_entered"})

def workbook():
    """Every unit of our two tables against EIA's own November workbook, and the batteries summed from the workbook alone."""
    import openpyxl
    wb = openpyxl.load_workbook("runs/c1003/tmp/places/nov.xlsx", read_only=True); X = {}; H = None
    for sh in ("Operating", "Operating_PR", "Planned", "Planned_PR"):
        head = None
        for row in wb[sh].iter_rows(values_only=True):
            if head is None:
                if row and "Plant ID" in [str(c).strip() for c in row if c]: head = [str(c).replace("\n", " ").strip() if c else "" for c in row]
                continue
            d = dict(zip(head, row))
            if d.get("Generator ID") is None or d.get("Plant State") is None: continue
            X[(sh[:2], str(d["Plant ID"]).strip(), str(d["Generator ID"]).strip())] = d
    print("workbook units", Counter(k[0] for k in X), "columns", [h for h in head][:40])
    n = Counter(); bad = Counter(); ex = {}
    for sh, name in (("Op", "eia860m_operating_generators"), ("Pl", "eia860m_planned_generators")):
        for r in table(name):
            d = X.get((sh, r["plant_id"], r["generator_id"])); n["units"] += 1
            if d is None: bad["missing"] += 1; ex.setdefault("missing", r["entity_id"]); continue
            ba = str(d.get("Balancing Authority Code") or "").strip(); ba = "" if ba == "NA" else ba
            t = {"mw": abs((num(d["Nameplate Capacity (MW)"]) or 0) - num(r["nameplate_mw"])) < 0.051, "ba": ba == r["balancing_authority"], "state": str(d["Plant State"]).strip() == r["state"], "county": str(d.get("County") or "").strip() == r["county"],
                 "lat": abs((num(d["Latitude"]) or 0) - (num(r["lat"]) or 0)) < 1e-3, "lon": abs((num(d["Longitude"]) or 0) - (num(r["lon"]) or 0)) < 1e-3}
            for k, v in t.items():
                n[k] += v
                if not v: bad[k] += 1; ex.setdefault(k, (r["entity_id"], ba, r["balancing_authority"]))
    print("agree", dict(n), "not", dict(bad), ex)
    for pid in ("69290", "68906", "71020", "70218", "64670", "70597", "67982", "68296", "68833"):
        for k, d in X.items():
            if k[1] == pid: print(k, d.get("Plant Name"), d.get("Plant State"), d.get("County"), d.get("Balancing Authority Code"), d.get("Latitude"), d.get("Longitude"), d.get("Nameplate Capacity (MW)"), d.get("Prime Mover Code"), d.get("Status"))

def outside():
    """Units EIA's own coordinates place outside the state EIA gives them, by the Census outlines the map draws (states-10m)."""
    T = json.load(open("C:/Users/Shared/Documents/erw/site/node_modules/us-atlas/states-10m.json", encoding="utf-8")); (sx, sy), (tx, ty) = T["transform"]["scale"], T["transform"]["translate"]
    arcs = []
    for a in T["arcs"]:
        x = y = 0; o = []
        for dx, dy in a: x += dx; y += dy; o.append((x * sx + tx, y * sy + ty))
        arcs.append(o)
    names = {v: k for k, v in json.loads(open(SITE + "states/index.json", encoding="utf-8").read()) and {s["state"]: s["name"] for s in json.load(open(SITE + "states/index.json", encoding="utf-8"))["states"]}.items()}
    G = {}
    for g in T["objects"]["states"]["geometries"]:
        polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]; rings = []
        for p in polys:
            for ring in p:
                pts = []
                for i in ring: pts += (arcs[i] if i >= 0 else arcs[~i][::-1])
                rings.append(pts)
        G[names.get(g["properties"]["name"], g["properties"]["name"])] = rings
    def inside(x, y, rings):
        c = False
        for p in rings:
            for (x1, y1), (x2, y2) in zip(p, p[1:]):
                if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
        return c
    seen = {}; n = 0
    for name in ("eia860m_operating_generators", "eia860m_planned_generators"):
        for r in table(name):
            if r["state"] not in G: continue
            la, lo = num(r["lat"]), num(r["lon"]); k = (r["plant_id"], r["name"], r["state"], r["county"], la, lo); n += 1
            if k not in seen: seen[k] = [inside(lo, la, G[r["state"]]), 0, 0.0]
            seen[k][1] += 1; seen[k][2] += num(r["nameplate_mw"])
    out = []
    for k, v in seen.items():
        if v[0]: continue
        dist = min(miles(k[4], k[5], y, x) for p in G[k[2]] for x, y in p); where = [s for s, g in G.items() if inside(k[5], k[4], g)]
        out.append((round(dist, 1), k, where, v[1], round(v[2], 1)))
    out.sort(key=lambda t: -t[0]); print("units tested", n, "plants", len(seen), "outside their state", len(out), "over 5 miles", sum(1 for o in out if o[0] > 5), "units", sum(o[3] for o in out if o[0] > 5), "MW", round(sum(o[4] for o in out if o[0] > 5), 1))
    [print("  ", o) for o in out if o[0] > 5]

if __name__ == "__main__":
    globals()[sys.argv[1]]()
