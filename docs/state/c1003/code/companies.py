"""Chain 1003, first check of /companies, /policy and /industry: the figures of the three pages worked out again.

    <python> docs/state/c1003/code/companies.py industry|companies|policy

Reads the warehouse's tables and the pages as served on 25 December 2026; writes nothing. The rules below are this
check's own, written from the method notes; no code of the site or of a builder is imported. No held row is printed.
"""
import collections
import html
import json
import os
import re
import sys

import polars as pl

sys.stdout.reconfigure(encoding="utf-8")
ROOT = "C:/Users/Shared/Documents/erw-c1003/"
OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
PAGES = ROOT + "runs/c1003/pages/"
TODAY = "2026-12-25"


def table(name, cols=None):
    """A table's rows; header lines skipped by count, so that a name holding "#" is not cut."""
    path = OUT + name + ".csv"
    with open(path, encoding="utf-8") as f:
        skip = 0
        for line in f:
            if not line.startswith("#"):
                break
            skip += 1
    t = pl.scan_csv(path, skip_rows=skip, infer_schema_length=0)
    return t.select(cols) if cols else t


def same(shown, value, how):
    """Is the page's text the value at the page's own rounding?"""
    if value is None:
        return shown is None
    if shown is None:
        return False
    x = float(re.sub(r"[^0-9.\-]", "", shown.replace("bn", "")))
    nd = len(shown.replace("%", "").replace(" bn", "").split(".")[1]) if "." in shown else 0
    return abs(x - value / {"bn": 1e9, "twh": 1e6}.get(how, 1)) <= 0.5 * 10 ** -nd + 1e-6


# ---------------------------------------------------------------------------------------------------------------- industry
def industry():
    page = open(PAGES + "industry.html", encoding="utf-8").read()
    shown = {k: html.unescape(v) for k, v in re.findall(r'data-fig="([^"]+)"[^>]*>([^<]*)<', page)}
    blank = set(re.findall(r'data-not-held="([^"]+)"', page))
    want, how = {}, {}

    def put(k, v, h=""):
        want[k], how[k] = v, h

    # the Monthly Energy Review
    m = table("eia_sector_energy_consumption_monthly", ["entity", "ts_utc", "value"]).collect()
    series = {"total": "TEICBUS", "end_use_total": "TNICBUS", "natural_gas": "NNICBUS", "petroleum": "PAICBUS", "electricity_retail_sales": "ESICBUS",
              "electrical_system_losses": "LOICBUS", "renewables": "REICBUS", "coal": "CLICBUS"}
    for name, code in series.items():
        v = {t[:7]: float(x) for t, x in m.filter(pl.col("entity") == "eia:" + code).select("ts_utc", "value").iter_rows()}
        months = sorted(v)
        last, ago = months[-1], months[-13]
        a, b = sum(v[x] for x in months[-12:]), sum(v[x] for x in months[-24:-12])
        put("m-" + name, v[last]), put("m1-" + name, v[ago])
        put("mc-" + name, 100 * (v[last] / v[ago] - 1)), put("m12c-" + name, 100 * (a / b - 1))
        if name == "total":
            print("newest month", last, "; months in a row", len(months), months[0])
            put("h-month", v[last]), put("h-year", sum(v[f"2025-{i:02d}"] for i in range(1, 13)))
    # the 2022 survey
    s = table("eia_mecs_manufacturing", ["entity", "variable", "value", "x_naics"]).filter(pl.col("entity").str.starts_with("mecs:us_")).collect()
    cell = {(n, v): float(x) for n, v, x in s.select("x_naics", "variable", "value").iter_rows()}
    three = sorted({n for n, v in cell if v == "fuel_total" and re.fullmatch(r"\d{3}", n)}, key=lambda n: -cell[n, "fuel_total"])
    whole = sum(cell[n, "fuel_total"] for n in three)
    print("three-digit industries", len(three), "sum", round(whole), "EIA's own total", cell.get(("total", "fuel_total")))
    fuels = ["total", "net_electricity", "natural_gas", "coal", "coke_and_breeze", "residual_fuel_oil", "distillate_fuel_oil", "hgl", "hydrogen", "other"]
    put("h-top", cell[three[0], "fuel_total"])
    for n in three:
        put("sh-" + n, 100 * cell[n, "fuel_total"] / whole)
        for f in fuels:
            put(f"f-{n}-{f}", cell.get((n, "fuel_" + f)))
        parts = sum(cell.get((n, "fuel_" + f), 0) for f in fuels[1:])
        if abs(parts - cell[n, "fuel_total"]) > 12:
            print("  parts held do not reach the total:", n, parts, cell[n, "fuel_total"])
    for side, n in (("a", three[0]), ("b", three[1])):
        for f in fuels:
            put(f"{side}-{f}", cell.get((n, "fuel_" + f)))
        for e in ("elec_net_demand", "elec_purchases", "elec_transfers_in", "elec_onsite_generation", "gen_cogeneration", "gen_renewable", "gen_other",
                  "elec_sales_transfers_offsite"):
            put(f"e{side}-{e}", cell.get((n, e)))
        print("  net demand = purchases + in + onsite - out:", n, cell[n, "elec_net_demand"], cell[n, "elec_purchases"] + cell[n, "elec_transfers_in"]
              + cell[n, "elec_onsite_generation"] - cell[n, "elec_sales_transfers_offsite"])
    # the states
    d = {}
    for name in ("eia_seds_industrial_annual", "eia_seds_state_energy"):
        t = table(name, ["entity", "ts_utc", "value"]).collect()
        for e, ts, x in t.iter_rows():
            _, sid, st = e.split(":")
            if sid[:2] and sid[-1] in "BVD" and sid[2:4] == "IC" and x:
                d[sid, st, ts[:4]] = float(x)
    year = max(y for (sid, st, y) in d if sid == "TEICB")
    states = sorted({st for (sid, st, y) in d if sid == "TEICB" and st != "US"}, key=lambda x: -d["TEICB", x, year])
    print("states", len(states), "newest year", year, "; sum of states", round(sum(d["TEICB", x, year] for x in states)), "US", round(d["TEICB", "US", year]))
    for st in states:
        put("s-" + st, d["TEICB", st, year]), put("sp-" + st, d["TEICD", st, year]), put("se-" + st, d["TEICV", st, year], "bn")
    sales = table("eia_retail_sales_monthly", ["entity", "variable", "ts_utc", "value"]).filter(
        (pl.col("variable") == "retail_sales") & pl.col("entity").str.ends_with(":IND")).collect()
    for side, st in (("a", states[0]), ("b", states[1])):
        for f, sid in (("total", "TEICB"), ("natural_gas", "NGICB"), ("petroleum", "PAICB"), ("electricity", "ESICB"),
                       ("electrical_system_losses", "LOICB"), ("renewables", "REICB"), ("coal", "CLICB")):
            put(f"s{side}-{f}", d[sid, st, year])
        put(f"s{side}-chg", 100 * (d["TEICB", st, year] / d["TEICB", st, "2019"] - 1))
        put(f"s{side}-price", d["TEICD", st, year]), put(f"s{side}-exp", d["TEICV", st, year], "bn")
        z = sales.filter(pl.col("entity").str.contains(f":{st}:") & pl.col("ts_utc").str.starts_with(year))
        assert len(z) == 12
        put(f"s{side}-sales", z["value"].cast(pl.Float64).sum(), "twh")
    # the outlook
    o = table("eia_aeo_industrial", ["ts_utc", "value", "node", "x_scenario"]).filter(
        (pl.col("node") == "Iron and Steel : Energy Use : Total") & pl.col("ts_utc").str.slice(3, 1).is_in(["0", "5"])).collect()
    for ts, x, _, c in o.iter_rows():
        put(f"o-{c}-{ts[:4]}", float(x))
    good = [k for k in shown if k in want and same(shown[k], want[k], how[k])]
    bad = [(k, shown[k], want.get(k)) for k in shown if k not in good]
    print("figures on the page", len(shown), "agree", len(good), "differ or not worked out", bad[:20])
    print("cells 'not held'", len(blank), "; of them with a value in the table", [k for k in blank if want.get(k) is not None])


# --------------------------------------------------------------------------------------------------------------- companies
def companies():
    ix = json.load(open(ROOT + "site/data/companies/index.json", encoding="utf-8"))
    page = {r[0]: dict(zip(ix["columns"], r)) for r in ix["rows"]}
    links = table("company_links", ["company_id", "input_table", "input_row", "role", "license", "mw", "detail"]).collect()
    held = set(ix["held_tables"])
    print("links", len(links), "companies", links["company_id"].n_unique(), "; held links", links.filter(pl.col("input_table").is_in(list(held))).height,
          "=", sum(ix["held_links"].values()))
    pub = links.filter(~pl.col("input_table").is_in(list(held)))
    print("companies with a public row", pub["company_id"].n_unique(), "listed", len(page))
    mw = collections.defaultdict(lambda: collections.defaultdict(float))
    seen, operated, own = set(), collections.defaultdict(set), collections.defaultdict(list)
    plants = collections.defaultdict(set)
    for cid, tab, row, role, _, x, det in pub.iter_rows():
        c = cid.split(":", 1)[1]
        if (c, tab, row, role) in seen:
            print("a row twice", c, tab, row)
        seen.add((c, tab, row, role))
        x = float(x or 0)
        if tab == "eia860m_operating_generators":
            mw[c]["op"] += x
            operated[c].add(tuple(row.split(":")[1:3]))
            plants[c].add(row.split(":")[1])
        elif tab == "eia860m_planned_generators":
            mw[c]["plan"] += x
        elif tab == "eia860_generator_owners":
            mw[c]["own"] += x
            own[c].append((tuple(row.split(":")[1:3]), x))
        elif tab == "ercot_interconnection_queue" and det == "Active":
            mw[c]["q"] += x
    n = collections.Counter()
    worst = []
    for cid, d in page.items():
        c = cid.split(":", 1)[-1]
        both = sum(x for g, x in own[c] if g in operated[c])
        w = {"plants_mw": mw[c]["op"], "planned_mw": mw[c]["plan"], "owned_mw": mw[c]["own"], "queue_mw": mw[c]["q"], "n_plants": len(plants[c]),
             "footprint_mw": mw[c]["op"] + mw[c]["plan"] + mw[c]["own"] - both + mw[c]["q"]}
        for k, v in w.items():
            ok = abs((d[k] or 0) - v) <= 0.35
            n[k, ok] += 1
            if not ok:
                worst.append((round(abs((d[k] or 0) - v), 1), c, k, d[k], round(v, 1)))
    print("figures by column (column, agrees)", dict(n))
    print("largest differences", sorted(worst, reverse=True)[:12])
    # what each input holds: the operating list as the warehouse holds it today, a month newer than the page's
    g = table("eia860m_operating_generators", ["entity_id", "utility_id", "nameplate_mw", "vintage", "eia_status"]).collect()
    print("operating list held today", g["vintage"].unique().to_list(), "rows", len(g), "generators twice", len(g) - g["entity_id"].n_unique(),
          dict(g["eia_status"].value_counts().iter_rows()))
    p = table("eia860m_planned_generators", ["entity_id", "utility_id", "nameplate_mw", "eia_status_label"]).collect()
    print("planned and operating at once", len(set(p["entity_id"]) & set(g["entity_id"])))
    lk_op = set(pub.filter(pl.col("input_table") == "eia860m_operating_generators")["input_row"])
    lk_pl = set(pub.filter(pl.col("input_table") == "eia860m_planned_generators")["input_row"])
    print("in the page's inputs, both operating and planned", len(lk_op & lk_pl))
    for u in ("6452", "18642", "55951"):
        now = g.filter(pl.col("utility_id") == u)["nameplate_mw"].cast(pl.Float64).sum()
        pn = p.filter(pl.col("utility_id") == u)["nameplate_mw"].cast(pl.Float64).sum()
        print("  utility", u, "today's list operates", round(now, 1), "plans", round(pn, 1), "; page", page.get("eia-" + u, page.get("company:eia-" + u))["plants_mw"])
    # generators counted at two companies: run by one, owned in part by another (the page says rows are not groups)
    run_by = {gg: c for c, s in operated.items() for gg in s}
    cross = sum(x for c in own for gg, x in own[c] if gg in run_by and run_by[gg] != c)
    print("owned shares also inside another company's operating MW", round(cross), "MW; all operating", round(sum(v["op"] for v in mw.values())))


# ------------------------------------------------------------------------------------------------------------------ policy
def policy():
    """The monitor's records against the documents they are made of. Only public Federal Register facts are printed."""
    f = json.load(open(ROOT + "site/data/policy/monitor.json", encoding="utf-8"))
    rows = f["rows"]
    acts = table("policy_actions", ["event_id", "event_date", "action_type", "action_status", "dates", "figure_value", "figure_unit", "figure_evidence"]).collect()
    doc = {r["event_id"]: r for r in acts.to_dicts()}
    five = [r for r in rows if (r.get("significance") or -1) >= 5]
    page = open(PAGES + "policy.txt", encoding="utf-8").read()
    head = page[page.index("Filters"):page.index("From To Significance")]
    n = agree = 0
    words = {"body": lambda r: [r["body"]], "status": lambda r: [r["status"]], "state": lambda r: r.get("states", []), "grid": lambda r: r.get("grids", []),
             "sector": lambda r: [r.get("sector")], "instrument": lambda r: [r["instrument"]]}
    names = {"rule": "Final rule", "effective": "In effect", "open": "Open for comment", "isone": "ISO-NE", "lng": "LNG", "meeting": "Meeting or hearing"}
    line = {"body": "Body", "status": "Status", "state": "State", "grid": "Grid", "sector": "Sector", "instrument": "Instrument"}
    text = {ln.split(" ")[0]: ln for ln in head.splitlines() if ln}
    for k, get in words.items():
        c = collections.Counter(x for r in five for x in set(get(r)) if x)
        for x, v in c.items():
            w = names.get(x, x.replace("_", " "))
            n += 1
            ok = bool(re.search(rf"(?<![\w-]){re.escape(w)} {v}\b", text[line[k]], re.I))
            agree += ok
            if not ok:
                print("  filter count differs:", k, x, v)
    print("records", len(rows), "at 5 or more", len(five), "; filter counts checked", n, "agree", agree)
    ids = [e for r in rows for h in r["history"] for e in h.split(" ")[3].split(",")]
    print("documents in the file", len(ids), "twice", len(ids) - len(set(ids)), "; not in today's table", len([i for i in ids if i not in doc and not i.startswith("ll")]))
    # each step and figure against its document's row
    s_ok = s_all = f_ok = f_all = 0
    for r in rows:
        for s in r.get("steps", []):
            if s["event_id"] in doc:
                s_all += 1
                s_ok += f"{s['kind']}={s['date']}" in (doc[s["event_id"]]["dates"] or "")
        g = r.get("figure")
        if g and g["event_id"] in doc:
            f_all += 1
            f_ok += abs(float(doc[g["event_id"]]["figure_value"] or 0) - g["value"]) < 1e-6
    print("dated steps", s_ok, "of", s_all, "; figures", f_ok, "of", f_all, "as the table holds them")
    # 1. a rule or proposal shown with an effective date that belongs to another document of the docket, or that was withdrawn
    for r in rows:
        newest = r["history"][-1]
        for s in r.get("steps", []):
            if s["kind"] == "effective" and s["date"] >= TODAY and r["status"] in ("proposed", "withdrawn") and s["event_id"] not in newest:
                print("  takes effect, but", r["status"], ":", r["id"], s["date"], "from", s["event_id"], "newest", newest.split(" ")[3])
    # 2. rules shown "final" whose own effective date has passed
    for name, rr in (("at 5 or more", five), ("all", rows)):
        c = collections.Counter()
        for r in rr:
            if r["instrument"] in ("rule", "approval"):
                e = [s["date"] for s in r.get("steps", []) if s["kind"] == "effective" and s["event_id"] in r["history"][-1]]
                c[r["status"], "in effect by today" if e and min(e) <= TODAY else "not yet or no date"] += 1
        print("  rules and approvals", name, dict(c))
    # 3. whose decision a "decision due" is
    c = collections.Counter()
    for r in rows:
        for s in r.get("steps", []):
            if s["kind"] == "decision_due":
                w = s["words"].lower()
                c["other federal agencies" if "federal authorization" in w else "a state's or tribe's water certification" if "certification request" in w else "the body's own"] += 1
    print("  decision due", dict(c))
    # 4. megawatts of heat shown as MW
    heat = [r for r in rows if r.get("figure", {}).get("unit") == "MW" and "thermal" in r["figure"]["words"].lower() and r["figure"]["value"] != 300]
    top = collections.defaultdict(list)
    for r in rows:
        if r.get("figure", {}).get("unit") == "MW":
            top[r["date"][:7]].append(r)
    lead = [m for m, x in sorted(top.items()) if max(x, key=lambda r: r["figure"]["value"]) in heat]
    print("  MW figures", sum(len(x) for x in top.values()), "of them heat", len(heat), "; largest of the month is heat in", len(lead), "of", len(top), lead)
    # 5. figures that are the old value of a change, or a digit too many
    for r in rows:
        g = r.get("figure")
        if g and (re.search(r"\d,\d{4,}\b", g["words"]) or re.search(r"\bfrom \$?[\d.,]+ [^.]{0,40}\bto \$?[\d.,]+", g["words"]) and g["unit"] in ("MW", "Dth/d")):
            print("  figure to read:", r["id"], r["date"][:7], g["value"], g["unit"])
    # the states' laws, all public rows
    w = table("state_large_load_laws", ["x_state", "x_bill", "status", "x_effective_date", "x_status_date", "x_session"]).collect()
    print("laws", len(w), dict(w["status"].value_counts().iter_rows()), "bills twice", len(w) - w.select("x_state", "x_bill").n_unique())
    for r in w.sort("status", "x_state").iter_rows():
        print("   ", r)


if __name__ == "__main__":
    {"industry": industry, "companies": companies, "policy": policy}[sys.argv[1]]()
