"""Chain 1003, page /storage (three tabs): the page's figures worked out again, from EIA's own November 2026 workbook where
it can be and from the warehouse's tables where it cannot. Nothing of the site's or the builders' code is used.
  python docs/state/c1003/code/storage.py fleet|buildout|owners|cycle|charts
The workbook is EIA's november_generator2026.xlsx, saved by pub.py as runs/c1003/tmp/storage/nov.xlsx."""
import csv, collections, datetime as dt, json, os, pickle, re, sys
from zoneinfo import ZoneInfo
import polars as pl
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
O = "C:/Users/Shared/Documents/erw/warehouse/output/"; P = "runs/c1003/pages/"; T = "runs/c1003/tmp/storage/"
ISO = dict(CISO="caiso", ERCO="ercot", ISNE="isone", MISO="miso", NYIS="nyiso", PJM="pjm", SWPP="spp")
num = lambda x: float(x) if str(x or "").strip() not in ("", "NA") else None

def book():
    """EIA's rows for batteries and solar, every sheet, as dictionaries by EIA's own column names."""
    if os.path.exists(T + "book.pkl"): return pickle.load(open(T + "book.pkl", "rb"))
    import openpyxl
    wb, out = openpyxl.load_workbook(T + "nov.xlsx", read_only=True), {}
    for s in wb.sheetnames:
        head, keep = None, []
        for r in wb[s].iter_rows(values_only=True):
            if head is None:
                if "Plant ID" in [str(x) for x in r]: head = [str(x).strip() for x in r]
                continue
            d = dict(zip(head, r))
            if d.get("Prime Mover Code") == "BA" or "Solar" in str(d.get("Technology")): keep.append(d)
        out[s] = keep
    pickle.dump(out, open(T + "book.pkl", "wb")); return out

def sheets(b, name): return b[name] + b[name + "_PR"]
MWN, EN = "Nameplate Capacity (MW)", "Nameplate Energy Capacity (MWh)"
bat = lambda rows: [d for d in rows if d["Prime Mover Code"] == "BA"]
total = lambda rows, c=MWN: round(sum(num(d[c]) or 0 for d in rows), 1)

def checks(f): return {r["check"]: float(r["raw"]) for r in csv.DictReader(open(P + f + ".checks.csv", encoding="utf8"))}

def compare(page, mine, what):
    bad = [(k, page[k], mine.get(k)) for k in page if k in mine and abs(page[k] - mine[k]) > 0.051]
    print(f"{what}: {sum(k in mine for k in page)} of {len(page)} page figures compared, {len(bad)} differ", bad[:12])
    print("  not compared:", [k for k in page if k not in mine][:8])

def fleet():
    b, m = book(), {}
    op, pn = bat(sheets(b, "Operating")), bat(sheets(b, "Planned"))
    rt = [d for d in bat(sheets(b, "Retired")) if int(d["Retirement Year"]) >= 2025]
    uc = lambda d: str(d["Status"]).split(")")[0].strip("( ") in ("U", "V", "TS")
    st = dict(operating=op, under_construction=[d for d in pn if uc(d)], planned=[d for d in pn if not uc(d)], retired=rt)
    for s, r in st.items():
        m[f"storage|mw|{s}"], m[f"storage|n|{s}"] = total(r), len(r)
        if s in ("operating", "retired"): m[f"storage|mwh|{s}"], m[f"storage|n_mwh|{s}"] = total(r, EN), sum(num(d[EN]) is not None for d in r)
    name = dict(CISO="CAISO", ERCO="ERCOT", ISNE="ISO-NE", MISO="MISO", NYIS="NYISO", PJM="PJM", SWPP="SPP")
    for i in list(name.values()) + ["none"]:
        for s in ("operating", "under_construction", "planned"): m[f"storage|iso_mw|{i}|{s}"] = total([d for d in st[s] if name.get(str(d["Balancing Authority Code"]).strip(), "none") == i])
    for s in {d["Plant State"] for d in op}:
        m[f"storage|state_mw|{s}|operating"], m[f"storage|state_mw|{s}|build"] = total([d for d in op if d["Plant State"] == s]), total([d for d in pn if d["Plant State"] == s])
    for y in {int(d["Planned Operation Year"]) for d in pn}: m[f"storage|year_mw|{y}"] = total([d for d in pn if int(d["Planned Operation Year"]) == y])
    compare({k: v for k, v in checks("storage").items() if k.startswith("storage|")}, m, "fleet, from EIA's workbook")
    print("top 15 states", [s for s, _ in collections.Counter({d["Plant State"]: 0 for d in op}).items()][:0], sorted(((total([d for d in op if d["Plant State"] == s]), s) for s in {d["Plant State"] for d in op}), reverse=True)[:16])
    print("statuses", collections.Counter(str(d["Status"])[:5] for d in op), "planned month 2026", collections.Counter(int(d["Planned Operation Month"]) for d in pn if int(d["Planned Operation Year"]) == 2026))

def rebuild(b, with_old_mwh):
    """The table's rows from EIA's workbook: {(entity, variable, month index): value}. with_old_mwh: take the MWh EIA prints for batteries retired before 2025."""
    U = []
    for s in ("Operating", "Retired"):
        for d in sheets(b, s):
            kind = "bat" if d["Prime Mover Code"] == "BA" else "sol"
            end = None
            if s == "Retired":
                end = int(d["Retirement Year"]) * 12 + int(d["Retirement Month"]) - 1
                if kind == "sol" and int(d["Retirement Year"]) < 2025: continue
            e = num(d[EN]) if kind == "bat" else None
            if s == "Retired" and int(d["Retirement Year"]) < 2025 and not with_old_mwh: e = None
            U.append((kind, "iso:" + ISO[d["Balancing Authority Code"].strip()] if str(d["Balancing Authority Code"]).strip() in ISO else "us:outside_isos",
                      int(d["Operating Year"]) * 12 + int(d["Operating Month"]) - 1, end, num(d[MWN]), e))
    R = {}
    for m in range(2015 * 12, 2026 * 12 + 11):
        acc = collections.defaultdict(float)
        for kind, reg, first, end, mw, e in U:
            if first > m or (end is not None and end <= m): continue
            for g in (reg, "us:total"):
                if kind == "sol": acc[g, "solar_operating_mw"] += mw; continue
                acc[g, "battery_operating_mw"] += mw; acc[g, "battery_operating_units"] += 1
                if e is None: acc[g, "battery_operating_mw_energy_not_reported"] += mw; continue
                h = e / mw; k = "lt2h" if h < 2 else "2to4h" if h < 4 else "4to6h" if h < 6 else "ge6h"
                acc[g, "battery_operating_mwh"] += e; acc[g, "battery_operating_mw_" + k] += mw; acc[g, "battery_operating_mwh_" + k] += e; acc[g, "held"] += mw
        for (g, v), x in acc.items(): R[g, v, m] = x
        for g in {g for g, _ in acc}:
            if acc[g, "held"]: R[g, "battery_operating_mwh_per_mw", m] = acc[g, "battery_operating_mwh"] / acc[g, "held"]
            if acc[g, "solar_operating_mw"]: R[g, "battery_mwh_per_solar_mw", m] = acc[g, "battery_operating_mwh"] / acc[g, "solar_operating_mw"]
    for (g, v, m), x in list(R.items()):
        if v in ("battery_operating_mw", "battery_operating_mwh") and m >= 2016 * 12: R[g, v + "_net_added_12m", m] = x - R.get((g, v, m - 12), 0)
        if v in ("battery_operating_mw", "battery_operating_mwh") and 2016 * 12 <= m + 12 <= 2026 * 12 + 10 and (g, v, m + 12) not in R: R[g, v + "_net_added_12m", m + 12] = -x
    last = 2026 * 12 + 10
    for d in bat(sheets(b, "Planned")):
        reg = "iso:" + ISO[d["Balancing Authority Code"].strip()] if str(d["Balancing Authority Code"]).strip() in ISO else "us:outside_isos"
        for g in (reg, "us:total"):
            for v in ("battery_planned_mw", f"battery_planned_mw_online_{int(d['Planned Operation Year'])}"): R[g, v, last] = R.get((g, v, last), 0) + num(d[MWN])
    return R

def buildout():
    b = book(); R = rebuild(b, False); N = rebuild(b, True)
    t = pl.read_csv(O + "storage_buildout_monthly.csv", comment_prefix="#", infer_schema_length=0)
    n = bad = zero = 0; vs = collections.Counter()
    for e, v, ts, x in t.select("entity", "variable", "ts_utc", "value").iter_rows():
        k = (e, v, int(ts[:4]) * 12 + int(ts[5:7]) - 1); x = float(x)
        if k not in R:
            if v.startswith("battery_planned"): vs["planned row not recomputed: " + v[:22] + " " + ts[:7]] += 1
            elif x == 0: zero += 1
            else: bad += 1; vs["no mine " + v] += 1
            continue
        n += 1
        if abs(R[k] - x) > (0.00006 if "per_" in v else 0.051): bad += 1; vs["differs " + v] += 1; (bad < 6) and print("  ", k, x, R[k])
    print(f"table rows compared {n}, zero in the table and none of mine {zero}, faults {bad}", dict(vs))
    pg = checks("storage_tab_buildout"); mine = {}
    for (g, v, m), x in R.items(): mine[f"series|storage_buildout_monthly|{g}|{v}|{m // 12}-{m % 12 + 1:02d}-01T00:00:00Z"] = x
    compare(pg, mine, "build-out tab, from EIA's workbook")
    print("\nyear end, US: page's not-reported MW and MWh and hours, against EIA's own list with its MWh")
    for y in range(2015, 2027):
        m = y * 12 + (10 if y == 2026 else 11); g = "us:total"; f = lambda A, v: A.get((g, v, m), 0)
        print(y, "not reported", round(f(R, "battery_operating_mw_energy_not_reported"), 1), "->", round(f(N, "battery_operating_mw_energy_not_reported"), 1), "| MWh", round(f(R, "battery_operating_mwh"), 1), "->", round(f(N, "battery_operating_mwh"), 1),
              "| hours", round(f(R, "battery_operating_mwh_per_mw"), 2), "->", round(f(N, "battery_operating_mwh_per_mw"), 2), "| MW by bucket", [(round(f(R, "battery_operating_mw_" + k), 1), round(f(N, "battery_operating_mw_" + k), 1)) for k in ("lt2h", "2to4h", "4to6h", "ge6h")],
              "| solar ratio", round(f(R, "battery_mwh_per_solar_mw"), 4), round(f(N, "battery_mwh_per_solar_mw"), 4))
    last = 2026 * 12 + 10
    print("battery MW below solar MW on every grid:", {g: (round(R[g, "battery_operating_mw", last]), round(R[g, "solar_operating_mw", last])) for g in {k[0] for k in R}})

def owners():
    snap = json.load(open("site/data/storage_owners.json", encoding="utf8"))
    t = pl.read_csv(O + "storage_owners_monthly.csv", comment_prefix="#", infer_schema_length=0)
    print("months in the table", t.group_by("ts_utc").len().sort("ts_utc").rows())
    for m in ("2026-09", "2026-10"):
        s = t.filter(pl.col("ts_utc").str.starts_with(m)).with_columns(v=pl.col("value").cast(pl.Float64)); us = s.filter(pl.col("entity") == "us:total")
        print(m, {k: v for k, v in us.select("variable", "v").iter_rows()})
    s = {(e, v): float(x) for e, v, x in t.filter(pl.col("ts_utc").str.starts_with("2026-09")).select("entity", "variable", "value").iter_rows()}
    print("snapshot keys", {k: (type(v).__name__, len(v)) for k, v in snap.items() if hasattr(v, "__len__")})
    n = bad = 0
    for g, d in snap["grids"].items():
        for k, x in d.items():
            if k == "entity": continue
            n += 1; bad += abs(s.get((d["entity"], f"{g}_{k}"), -1) - x) > 1e-6
    print("grid figures of the page's copy against the table's September rows:", n, "differ", bad)
    rows = collections.defaultdict(dict)
    for e, v, x, o in t.filter(pl.col("ts_utc").str.starts_with("2026-09") & pl.col("entity").str.starts_with("eia860:utility") & pl.col("variable").str.starts_with("us_")).select("entity", "variable", "value", "x_owner").iter_rows(): rows[e]["name"] = o; rows[e][v[3:]] = float(x)
    op = sorted((r for r in rows.values() if "operating_mw" in r), key=lambda r: (-r["operating_mw"], r["name"])); tot = sum(r["operating_mw"] for r in op)
    print("September, companies", len(op), "MW", round(tot, 1), "top 5", round(100 * sum(r["operating_mw"] for r in op[:5]) / tot, 1), "top 10", round(100 * sum(r["operating_mw"] for r in op[:10]) / tot, 1))
    pn = [r for r in rows.values() if "planned_mw" in r]; print("planned", round(sum(r["planned_mw"] for r in pn), 1), sum(r["planned_units"] for r in pn), len(pn))
    txt = open(P + "storage_tab_owners.txt", encoding="utf8").read().splitlines()
    fmt = lambda x: f"{x:,.1f}"; miss = [r["name"] for i, r in enumerate(op[:25]) if not (r["name"] in txt and fmt(r["operating_mw"]) in txt[txt.index(r["name"]):] and fmt(r["operating_mwh"]) in txt)]
    print("25 rows of the page's table against the table:", 25 - len(miss), "agree", miss)
    b = book(); A = collections.defaultdict(lambda: [None, 0, 0, 0, 0, 0])
    for d in bat(sheets(b, "Operating")): a = A[d["Entity ID"]]; a[0] = d["Entity Name"]; a[1] += num(d[MWN]); a[2] += num(d[EN]) or 0; a[3] += 1
    for d in bat(sheets(b, "Planned")): a = A[d["Entity ID"]]; a[0] = d["Entity Name"]; a[4] += num(d[MWN]); a[5] += 1
    o = sorted((a for a in A.values() if a[3]), key=lambda a: (-a[1], a[0])); W = sum(a[1] for a in o)
    print("NOVEMBER, EIA's workbook: MW", round(W, 1), "companies", len(o), "units", sum(a[3] for a in o), "top 5", round(100 * sum(a[1] for a in o[:5]) / W, 1), "top 10", round(100 * sum(a[1] for a in o[:10]) / W, 1), "planned", round(sum(a[4] for a in A.values()), 1), sum(a[5] for a in A.values()), sum(a[5] > 0 for a in A.values()))
    old = {r["name"]: r for r in op}
    for i, a in enumerate(o[:16], 1): print("  ", i, a[0], round(a[1], 1), round(a[2], 1), a[3], "| September", old.get(a[0], {}).get("operating_rank"), old.get(a[0], {}).get("operating_mw"))
    for a in sorted(A.values(), key=lambda a: -a[4])[:12]: print("   planned", a[0], round(a[4], 1), a[5], "| September", old.get(a[0], {}).get("planned_mw") or next((r.get("planned_mw") for r in rows.values() if r["name"] == a[0]), None))

ZONE = {"eia930:US48": "America/New_York", "eia930:ERCO": "America/Chicago", "eia930:SWPP": "America/Chicago", "eia930:ISNE": "America/New_York", "eia930:MISO": "EST", "caiso:ISO": "America/Los_Angeles"}
def hours():
    h = {}
    t = pl.scan_csv(O + "eia930_all_storage.csv", comment_prefix="#", infer_schema_length=0).select("entity", "variable", "ts_utc", "value", "unit").collect()
    print("eia930 variables", t.group_by("variable", "unit").len().rows(), "duplicate keys", t.height - t.unique(["entity", "variable", "ts_utc"]).height)
    for e, _, ts, x, _ in t.iter_rows(): h.setdefault(e, {})[dt.datetime.fromisoformat(ts.replace("Z", "+00:00"))] = float(x)
    c = pl.scan_csv(O + "caiso_battery_storage.csv", comment_prefix="#", infer_schema_length=0).select("variable", "ts_utc", "value").collect()
    print("caiso variables", c.group_by("variable").len().rows())
    five = collections.defaultdict(list)
    for v, ts, x in c.iter_rows():
        if v == "batteries_mw": five[dt.datetime.fromisoformat(ts.replace("Z", "+00:00")).replace(minute=0)].append(float(x))
    h["caiso:ISO"] = {k: sum(v) / 12 for k, v in five.items() if len(v) == 12}
    print("caiso hours short of twelve", sum(len(v) != 12 for v in five.values())); return h

def cycle():
    h = hours(); D = {}
    for e, s in h.items():
        z = ZoneInfo(ZONE[e]); by = collections.defaultdict(list)
        for ts, x in s.items(): l = ts.astimezone(z); by[l.date()].append((ts, l.hour, x))
        for day, r in by.items():
            a = dt.datetime.combine(day, dt.time(), z).astimezone(dt.timezone.utc); b = dt.datetime.combine(day + dt.timedelta(1), dt.time(), z).astimezone(dt.timezone.utc)
            if len(r) != (b - a) / dt.timedelta(hours=1): continue
            up, dn = sum(x for *_, x in r if x > 0), -sum(x for *_, x in r if x < 0); r.sort()
            d = dict(mwh_discharged=up, mwh_charged=dn)
            if up and dn: d["round_trip_ratio"] = up / dn
            if up: d["peak_discharge_hour"] = max(r, key=lambda q: q[2])[1]
            if dn: d["peak_charge_hour"] = min(r, key=lambda q: q[2])[1]
            D[e, day] = d
    t = pl.read_csv(O + "storage_daily_cycle.csv", comment_prefix="#", infer_schema_length=0); n = bad = 0; days = collections.defaultdict(set)
    for e, v, ts, x in t.select("entity", "variable", "ts_utc", "value").iter_rows():
        d = dt.date.fromisoformat(ts[:10]); n += 1; days[e].add(d); y = D.get((e, d), {}).get(v)
        if y is None or abs(y - float(x)) > 0.006: bad += 1; bad < 8 and print("  ", e, v, d, x, y)
    print("daily cycle: rows", n, "differ", bad, {e: (min(s), max(s), len(s)) for e, s in days.items()})
    print("complete days of mine not in the table", {e: sorted(str(d) for a, d in D if a == e and d not in days[e])[:9] for e in ZONE})
    pg = {}
    for k, x in checks("storage").items():
        if k.startswith("series|"): _, _, e, v, ts = k.split("|"); pg[k] = x; y = D.get((e, dt.date.fromisoformat(ts[:10])), {}).get(v); abs((y if y is not None else -9) - x) > 0.006 and print("PAGE differs", k, x, y)
    print("page figures of the cycle", len(pg))
    # the thirty points of each sparkline, read from the page's words
    names = {"US Lower 48": "eia930:US48", "ERCOT": "eia930:ERCO", "ISO-NE": "eia930:ISNE", "MISO": "eia930:MISO", "SPP": "eia930:SWPP", "CAISO": "caiso:ISO"}; k = b2 = 0
    for g, d, x in re.findall(r"(US Lower 48|ERCOT|ISO-NE|MISO|SPP|CAISO) battery MWh discharged per day, the last 30 days held: (\d{4}-\d\d-\d\d) ([\d.]+)(?![\d.]| to)", open(P + "storage.txt", encoding="utf8").read()):
        k += 1; y = D[names[g], dt.date.fromisoformat(d)]["mwh_discharged"]; b2 += abs(y - float(x)) > 0.006; abs(y - float(x)) > 0.006 and print("   spark", g, d, x, y)
    print("sparkline points", k, "differ", b2)
    for e, s in h.items(): lo = min(s, key=s.get); hi = max(s, key=s.get); print(e, "lowest", s[lo], lo, "highest", s[hi], hi, "first below zero", min((q for q, x in s.items() if x < 0), default=None), "hours below", sum(x < 0 for x in s.values()), "zero", sum(x == 0 for x in s.values()), "of", len(s), "last", max(s))

def charts():
    h = hours(); f = open(P + "storage.flight.txt", encoding="utf8").read(); n = bad = 0
    lab = {"ERCOT": "eia930:ERCO", "CAISO (CAISO's data)": "caiso:ISO", "SPP": "eia930:SWPP", "ISO-NE": "eia930:ISNE", "MISO": "eia930:MISO", "US Lower 48 (EIA-930, without CAISO, NYISO and PJM)": "eia930:US48"}
    for m in re.finditer(r'"name":"([^"]+)","color"[^\[\]]*?"points":\[(.*?)\]\]', f):
        pts = [(int(a) // 1000, float(b)) for a, b in re.findall(r'\[(\d+),(-?[\d.]+)', m[2] + "]")]
        if m[1] not in lab or not pts: print("other", m[1][:40], len(pts)); continue
        w = [abs(h[lab[m[1]]].get(dt.datetime.fromtimestamp(t, dt.timezone.utc), 1e9) - v) > 0.01 for t, v in pts]; n += len(w); bad += sum(w)
        u = lambda t: dt.datetime.fromtimestamp(t, dt.timezone.utc).strftime("%m-%d %H")
        print(m[1][:22], len(pts), u(pts[0][0]), "to", u(pts[-1][0]), "low", min(pts, key=lambda p: p[1]), "high", max(pts, key=lambda p: p[1]), "differ", sum(w))
    print("chart points", n, "differ", bad)

globals()[sys.argv[1]]()
