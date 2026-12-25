"""Chain 1003, page /states: own recount of every state's page file (site/data/states/<st>.json) from the warehouse tables.
Written from the tables' headers, not from the builder. Generation is taken from EIA's own rows (eia_state_generation_monthly,
all fuels and each fuel), not from the grouped table the page reads, so a stale or double group would show.
    python docs/state/c1003/code/states.py
"""
import glob, json, os
import polars as pl
O = "C:/Users/Shared/Documents/erw/warehouse/output/"
F = {os.path.basename(p)[:2].upper(): json.load(open(p, encoding="utf8")) for p in glob.glob("site/data/states/??.json")}
count = {}


def scan(t):
    return pl.scan_csv(O + t + ".csv", comment_prefix="#", infer_schema_length=0)


def num(c="value"):
    return pl.col(c).cast(pl.Float64, strict=False)


def check(part, key, page, mine, tol):
    a, b = count.setdefault(part, [0, 0]), None
    a[0] += 1
    ok = (page is None and mine is None) or (page is not None and mine is not None and abs(page - mine) <= tol)
    if not ok:
        a[1] += 1
        if a[1] <= 25:
            print("  DIFF", part, key, "page", page, "mine", mine)


def table(t, idx, *cols):
    """{(entity parts chosen by idx), ts}: value; dies on a doubled key"""
    d = scan(t).select("entity", "variable", "ts_utc", num()).collect()
    out = {}
    for e, v, ts, x in d.iter_rows():
        p = e.split(":")
        k = tuple(p[i] for i in idx) + (v, ts[:7])
        assert k not in out, (t, k)
        out[k] = x
    return out


def months(a, b):
    r, y, m = [], int(a[:4]), int(a[5:7])
    while f"{y}-{m:02d}" <= b:
        r.append(f"{y}-{m:02d}"); m += 1
        if m == 13: y, m = y + 1, 1
    return r


def add(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) if xs else None


GRP = dict(coal=["COW"], natural_gas=["NG"], nuclear=["NUC"], hydro=["HYC"], wind=["WND"], solar=["SUN"], other_renewables=["GEO", "BIO"], oil_and_other=["PET", "OOG", "HPS", "OTH"])


def generation():
    g = table("eia_state_generation_monthly", (2, 3))
    n = "net_generation"
    for st, f in F.items():
        G = f["generation"]
        ms = G["months"]
        assert ms == months(ms[0], ms[-1]), st; (ms[0], ms[-1]) == ("2001-01", "2026-10") or print("  months of", st, ms[0], ms[-1])
        L = ms[-12:]
        tot = {m: g.get((st, "ALL", n, m)) for m in ms}
        for i, m in enumerate(ms):
            check("generation month, all fuels against EIA's own total", (st, m), G["total"][i], tot[m], 1.5)
            for s, parts in GRP.items():
                check("generation month by group against EIA's fuels", (st, s, m), G["by_source"][s][i], add([g.get((st, p, n, m)) for p in parts]), 1)
        check("generation 12 months total", st, G["last12"]["total_mwh"], add(tot[m] for m in L), 10)
        for s, parts in GRP.items():
            check("generation 12 months by group", (st, s), G["last12"]["mwh"][s], add([g.get((st, p, n, m)) for p in parts for m in L]), 10)
        for i, y in enumerate(G["years"]):
            v = [tot.get(f"{y}-{k:02d}") for k in range(1, 13)]
            check("generation year total", (st, y), G["annual"]["total"][i], sum(v) if None not in v else None, 12)


def retail():
    s, p = table("eia_retail_sales_monthly", (2, 3)), table("eia_retail_electricity_prices", (2, 3))
    S = dict(residential="RES", commercial="COM", industrial="IND", transportation="TRA", all="ALL")
    for st, f in F.items():
        R = f["retail"]
        L = months(R["last12"]["from"], R["last12"]["to"])
        assert len(L) == 12 and L[-1] == "2026-10" == R["customers"]["month"], st
        parts = 0
        for k, c in S.items():
            a = [s.get((st, c, "retail_sales", m)) for m in L]
            b = [p.get((st, c, "retail_price", m)) for m in L]
            B = R["last12"]["by_sector"][k]
            ok = None not in a and None not in b
            check("retail sales 12 months", (st, k), B["sales_mwh"], sum(a) if ok else None, 5)
            check("retail paid 12 months", (st, k), B["revenue_usd"], sum(x * y for x, y in zip(a, b)) if ok else None, 50)
            check("customers", (st, k), R["customers"]["by_sector"][k], s.get((st, c, "customers", "2026-10")), 0.5)
            if k != "all": parts += sum(x or 0 for x in a)
            for i, m in enumerate(R["months"]):
                check("retail price month", (st, k, m), R["price_usd_per_mwh"][k][i], p.get((st, c, "retail_price", m)), 0.006)
                check("retail sales month", (st, k, m), R["sales_mwh"][k][i], s.get((st, c, "retail_sales", m)), 0.06)
        check("sectors add to all sectors", st, R["last12"]["by_sector"]["all"]["sales_mwh"], parts, 100)


def plants():
    t = {}
    cols = ["entity_id", "plant_id", "name", "state", "county", "balancing_authority", "technology_group", "technology", "status", "nameplate_mw", "net_summer_mw", "energy_capacity_mwh", "vintage"]
    for k, extra in (("operating", ["planned_retirement_date", "planned_retirement_year"]), ("planned", ["planned_operation_date"]), ("retired", ["retirement_date"])):
        t[k] = scan(f"eia860m_{k}_generators").select(cols + extra).with_columns(num("nameplate_mw"), num("net_summer_mw"), num("energy_capacity_mwh"), pl.col("technology_group").fill_null("")).collect()
        assert t[k]["entity_id"].is_unique().all() and t[k]["vintage"].unique().to_list() == ["2026-11"], k
        print(k, t[k].group_by("status").agg(pl.len(), pl.col("nameplate_mw").sum()).rows())
    print("in both operating and planned:", len(set(t["operating"]["entity_id"]) & set(t["planned"]["entity_id"])), "operating and retired:", len(set(t["operating"]["entity_id"]) & set(t["retired"]["entity_id"])))
    pr = t["operating"].filter(pl.col("state") == "PR")["nameplate_mw"].sum()
    print("Puerto Rico operating MW", pr)
    for st, f in F.items():
        P = f["plants"]
        x = {k: v.filter(pl.col("state") != "PR") if st == "US" else v.filter(pl.col("state") == st) for k, v in t.items()}
        o = x["operating"]
        check("capacity total", st, P["capacity_total_mw"], o["nameplate_mw"].sum(), 0.06)
        check("number of plants", st, P["plants"], o["plant_id"].n_unique(), 0)
        for g, n, s, c, e in o.group_by("technology_group").agg(pl.col("nameplate_mw").sum(), pl.col("net_summer_mw").sum(), pl.len(), pl.col("energy_capacity_mwh").sum()).rows():
            q = P["capacity_by_technology"][g]
            check("capacity by source", (st, g), q["nameplate_mw"], n, 0.06); check("capacity by source", (st, g, "summer"), q["net_summer_mw"], s, 0.06); check("capacity by source", (st, g, "units"), q["generators"], c, 0)
            if g == "storage": check("storage MWh", st, q["energy_mwh"], e, 0.06)
        top = o.group_by("plant_id").agg(pl.col("nameplate_mw").sum()).sort("nameplate_mw", descending=True)["nameplate_mw"].to_list()[:10]
        for i, r in enumerate(P["largest"]): check("ten largest", (st, i), r["nameplate_mw"], top[i], 0.06)
        for key, d in (("coming_by_year", x["planned"].with_columns(y=pl.col("planned_operation_date").str.slice(0, 4))),
                       ("retired_by_year", x["retired"].with_columns(y=pl.col("retirement_date").str.slice(0, 4))),
                       ("retiring_by_year", o.with_columns(y=pl.when(pl.col("planned_retirement_date").fill_null("") != "").then(pl.col("planned_retirement_date").str.slice(0, 4)).otherwise(pl.col("planned_retirement_year").fill_null(""))).filter(pl.col("y") != ""))):
            mine = {(y or "no date", g): v for y, g, v in d.group_by("y", "technology_group").agg(pl.col("nameplate_mw").sum()).rows()}
            page = {(y, g): v["nameplate_mw"] for y, r in P[key].items() for g, v in r.items()}
            for k in set(mine) | set(page): check(key, (st, k), page.get(k), mine.get(k), 0.06)
    return t


def annual():
    c = table("eia_power_co2_state_annual", (1, 2)); d = table("eia_state_source_disposition_annual", (1,))
    for st, f in F.items():
        C = f["co2"]
        for i, y in enumerate(C["years"]):
            for k, w in dict(all="ALL", coal="COL", natural_gas="NG", petroleum="PET", other="OTH").items():
                if k in C["tons_by_fuel"]: check("CO2 tons", (st, k, y), C["tons_by_fuel"][k][i], c.get((st, w, "co2", y + "-01")), 0.6)
            check("CO2 rate", (st, y), C["rate_kg_per_mwh"][i], c.get((st, "ALL", "co2_rate", y + "-01")), 0.06)
        D = f["disposition"]
        for v, a in (D["values"] or {}).items():
            for i, y in enumerate(D["years"]):
                if a: check("state profile", (st, v, y), a[i], d.get((st, v, y + "-01")), 0.6)
    e = {}
    for t in ("eia_seds_state_energy", "eia_seds_residential_annual", "eia_seds_industrial_annual"):
        for ent, ts, x in scan(t).select("entity", "ts_utc", num()).collect().iter_rows():
            p = ent.split(":"); e[(p[1], p[2], ts[:4])] = x
    N = dict(total="TETCB", coal="CLTCB", natural_gas="NGTCB", petroleum="PATCB", nuclear="NUETB", renewables="RETCB", electricity_retail_sales="ESTCB", residential="TERCB", industrial="TEICB")
    for st, f in F.items():
        E = f["energy"]
        for k, a in list(E["by_source"].items()) + list(E["by_sector"].items()):
            if a:
                for i, y in enumerate(E["years"]): check("SEDS", (st, k, y), a[i], e.get((N[k], st, y)), 0.06)
    u, m = table("eia_gas_consumption_state_monthly", (2,)), table("eia_gas_production_state_monthly", (1,))
    for st, f in F.items():
        G = f["gas"]
        if not G["months"]: continue
        a = "NUS" if st == "US" else "S" + st
        for k, arr in list(G["consumption"].items()) + [("marketed", G["marketed_production"])]:
            if not arr: continue
            for i, mo in enumerate(G["months"]):
                check("gas month", (st, k, mo), arr[i], m.get((a, "marketed_production", mo)) if k == "marketed" else u.get((a, "consumption_" + k, mo)), 0.6)


def serving():
    c = scan("eia_county_region").collect()
    p = scan("census_county_population").filter(pl.col("variable") == "population_estimate").select("entity", "ts_utc", num()).collect()
    new = p["ts_utc"].max(); print("population of", new)
    pop = {e.split(":")[2]: v for e, t, v in p.iter_rows() if t == new}
    for st, f in F.items():
        S = f["serving"]
        if not S["by_authority"]: print("  no authorities:", st, S["reason"][:80]); continue
        r = c.filter(pl.col("x_state") == st)
        state = sum(v for k, v in pop.items() if k[:2] == r["x_fips"][0].zfill(5)[:2])
        if S.get("shares_reason"): print("  no shares:", st); continue
        check("people of the state", st, S["population"], state, 0.5)
        mine = {}
        for q, b in r.select("x_fips", "x_ba_primary").iter_rows(): mine[b or None] = mine.get(b or None, 0) + pop.get(q.zfill(5), 0)
        for a in S["by_authority"]: check("people by authority", (st, a["code"]), a["population"], mine[a["code"]], 0.5)


if __name__ == "__main__":
    print(len(F), "files", sorted({f["built"][:10] for f in F.values()}))
    generation(); retail(); plants(); annual(); serving()
    for k, (n, bad) in count.items(): print(f"{k}: {n} compared, {bad} differ")
