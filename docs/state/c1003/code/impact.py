"""Chain 1003, first read of /impact, /severance (and its lease tab) and /ai-energy: a recount with code of its own.
Usage: impact.py severance | impact | ai        (one part at a time; read only; prints, writes nothing)
Nothing is imported from the site or its builders. Statute rates are typed here from the publishers' pages read on 25 December 2026."""
import csv, json, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
R = "C:/Users/Shared/Documents/erw-c1003/"
W = "C:/Users/Shared/Documents/erw/warehouse/output/"
PG = R + "runs/c1003/pages/"


def rows(name, keep=lambda r: True):
    with open(W + name + ".csv", encoding="utf-8", newline="") as f:
        pos = f.tell()
        line = f.readline()
        while line.startswith("#"):
            pos = f.tell()
            line = f.readline()
        f.seek(pos)
        for r in csv.DictReader(f):
            if keep(r):
                yield r


def text(p):
    return open(p, encoding="utf-8", errors="replace").read()


def severance():
    # 1. monthly means of the two spot series
    by = defaultdict(list)
    for r in rows("eia_fuel_spot_prices", lambda r: r["entity"] in ("eia:wti_cushing", "eia:henry_hub") and r["ts_utc"] >= "2023"):
        by[(r["entity"][4:], r["ts_utc"][:7])].append(float(r["value"]))
    fl = text(PG + "severance_tab_lease.flight.txt")
    held = re.findall(r'"(20\d\d-\d\d)":\{"value":([\d.]+),"n":(\d+),"label":"(WTI|Henry)', fl)
    bad = 0
    for m, v, n, s in held:
        xs = by[("wti_cushing" if s == "WTI" else "henry_hub", m)]
        mean = sum(xs) / len(xs)
        ours = mean if s == "WTI" else round(mean, 2) * 1.034
        if abs(ours - float(v)) > 0.0051 or len(xs) != int(n):
            bad += 1
            print("month differs", s, m, "page", v, n, "ours", round(ours, 4), len(xs))
    print("lease tab monthly prices:", len(held), "read,", bad, "differ")
    for s in ("wti_cushing", "henry_hub"):
        xs = by[(s, "2026-11")]
        print(s, "2026-11 mean", round(sum(xs) / len(xs), 4), "of", len(xs), "| newest month 2026-12 days held", len(by[(s, "2026-12")]))
    # 2. the calculator as it opens: 1,000 barrels of Texas oil
    p = 89.38
    print("Texas 1,000 bbl: value", 1000 * p, "tax 4.6%", round(1000 * p * .046, 2), "fee", 1000 * .00625)
    # 3. all of Texas's oil at 4.6 percent, by fiscal year (September to August), and with production one month earlier (the tax is
    #    due on the 25th of the month after, so a fiscal year's cash is of August to July)
    prod = {r["ts_utc"][:7]: r for r in rows("eia_crude_production_state_monthly") if r["geo"] == "US-TX" and r["unit"] == "kbbl" and r["freq"] == "P1M"}
    price = {}
    for r in rows("eia_crude_first_purchase_prices"):
        if r["geo"] == "US-TX":
            price.setdefault(r["entity"] + "|" + r["variable"] + "|" + r["freq"], {})[r["ts_utc"][:7]] = float(r["value"])
    k = next(iter(prod.values()))
    print("production row:", k["entity"], k["variable"], k["unit"], "months", min(prod), max(prod), "| price series:", list(price)[:6])
    got = {2025: 5383668225, 2026: 5876551070}
    wti = {m: sum(v) / len(v) for (s, m), v in by.items() if s == "wti_cushing"}

    def months(fy, lag):
        out = []
        for i in range(12):
            a = (fy - 1) * 12 + 8 + i - lag
            out.append(f"{a // 12}-{a % 12 + 1:02d}")
        return out
    for fy in (2025, 2026):
        for lag in (0, 1):
            ms = months(fy, lag)
            if any(m not in prod for m in ms):
                print(fy, "lag", lag, "months missing", [m for m in ms if m not in prod]); continue
            days = lambda m: __import__("calendar").monthrange(int(m[:4]), int(m[5:]))[1]
            unit = k["unit"].lower()
            vol = lambda m: float(prod[m]["value"]) * (1000 if ("mbbl" in unit or "thousand" in unit or "kbbl" in unit) else 1) * (days(m) if ("/d" in unit or "per day" in unit) else 1)
            t = sum(vol(m) * wti[m] * .046 for m in ms)
            print(f"fiscal {fy}, production months {ms[0]} to {ms[-1]}: 4.6% at WTI USD {t:,.0f}, above collections by {100 * (t / got[fy] - 1):.1f}%")
            for name, ser in price.items():
                if all(m in ser for m in ms):
                    t = sum(vol(m) * ser[m] * .046 for m in ms)
                    print(f"     at {name}: USD {t:,.0f}, {100 * (t / got[fy] - 1):.1f}% above")
    # 4. the Comptroller's certified prices of the report periods as printed on 25 December 2026, against the rules file
    oil = {"2026-11": 53.83, "2026-10": 50.29, "2026-09": 48.59, "2026-08": 53.55, "2026-07": 57.34, "2026-06": 58.09, "2026-05": 49.94, "2026-04": 42.26, "2026-03": 35.95, "2026-02": 35.12, "2026-01": 35.23, "2025-12": 36.52, "2025-11": 37.58, "2025-10": 39.12, "2025-09": 39.91}
    gas = {"2026-11": 1.36, "2026-10": 1.24, "2026-09": 1.23, "2026-08": 1.36, "2026-07": 1.31, "2026-06": 1.34, "2026-05": 1.28, "2026-04": 1.18, "2026-03": 1.17, "2026-02": 1.33, "2026-01": 1.46, "2025-12": 1.42, "2025-11": 1.22, "2025-10": 1.20, "2025-09": 1.27, "2025-08": 1.46, "2025-07": 1.62, "2025-06": 1.90, "2025-05": 1.97, "2025-04": 1.87, "2025-03": 1.57, "2025-02": 1.36, "2025-01": 1.20}
    J = json.load(open(R + "site/data/severance_rules.json", encoding="utf-8"))
    for prod_, opt, pub in (("oil", "tx_lp_oil", oil), ("gas", "tx_lp_gas", gas)):
        o = next(x for x in J["states"]["TX"]["products"][prod_]["options"] if x["id"] == opt)
        h = {c["period"]: c["price"] for c in o["certified"]["prices"]}
        print(opt, "rules file holds", len(h), "periods", min(h), "to", max(h), "| differ:", {m: (h[m], pub[m]) for m in h if m in pub and h[m] != pub[m]}, "| published and not held:", {m: v for m, v in pub.items() if m not in h})
    # what the missing periods cost: a Texas gas well of 60 Mcf a day, September to November 2026
    t = 0
    for m, d in (("2026-09", 30), ("2026-10", 31), ("2026-11", 30)):
        hh = by[("henry_hub", m)]
        t += 60 * d * round(sum(hh) / len(hh), 2) * 1.034 * .075
    print("a 60 Mcf a day Texas gas well, September to November 2026: tax and 100 percent credit USD", round(t, 2), "; the lease tab gives a credit of 0")


def impact():
    F = R + "site/data/forecast/"
    J = lambda n: json.load(open(F + n, encoding="utf-8"))
    defl = J("deflator.json")["index"]
    up = defl["2025"] / defl["2017"]
    cap = J("eia_capex.json")["technologies"]["land_based_wind"]
    cost = J("jedi_costs.json")["technologies"]["land_based_wind"]["states"]
    tax, inc, prop, ex = J("sales_tax.json")["states"], J("income_tax.json")["states"], J("property_rules.json")["states"], J("sales_exemptions.json")["states"]
    e = defaultdict(dict)
    for r in rows("nlr_jedi_multipliers", lambda r: r["x_technology"] == "land_based_wind" and r["variable"] in ("jobs", "earnings", "output")):
        _, _, st, ph, ef = r["entity"].split(":")
        e[st][(ph, ef, r["variable"])] = float(r["value"])
    # totals are the sum of their three parts, and nothing else is in the row
    off = [(s, k) for s, v in e.items() for k in v if k[1] == "total" and abs(v[k] - sum(v[(k[0], p, k[2])] for p in ("onsite", "supply_chain", "induced"))) > 1e-3 * max(1, abs(v[k]))]
    print("JEDI wind:", len(e), "places; totals that are not the sum of on site, supply chain and induced:", off[:5])
    # capacity factors from the two tables
    where = {r["entity_id"].split(":")[1]: r["x_state"].lower() for r in rows("eia860_plants_annual")}
    cf = defaultdict(list); allcf = []
    for r in rows("lbnl_wind_capacity_factors", lambda r: r["ts_utc"].startswith("2025") and r["variable"] == "capacity_factor" and r["x_cod"][:4].isdigit() and 2019 <= int(r["x_cod"][:4]) <= 2024 and r["value"] not in ("", "nan")):
        v = float(r["value"]); allcf.append(v)
        cf[where.get(r["entity"].split(":")[1])].append(v)
    med = lambda x: (sorted(x)[len(x) // 2] + sorted(x)[(len(x) - 1) // 2]) / 2
    held = J("capacity_factors.json")["land_based_wind"]
    print("wind capacity factor, Texas:", round(med(cf["tx"]), 4), "over", len(cf["tx"]), "| nation", round(med(allcf), 4), "over", len(allcf), "| file", held["states"]["tx"], held["us"])
    print("states whose median differs from the file:", [(s, round(med(v), 4), held["states"].get(s)) for s, v in cf.items() if s and len(v) >= 3 and abs(med(v) - held["states"].get(s, {"median": 9})["median"]) > 1e-4])

    def income(st, w):
        s = inc[st]
        if s.get("none"): return 0
        t = max(0, w - (s["standard_deduction_single"] or 0) - (s["personal_exemption_single"] or 0)); b = s["brackets"]; a = 0
        for i, x in enumerate(b):
            hi = b[i + 1]["over_usd"] if i + 1 < len(b) else 1e18
            a += max(0, min(t, hi) - x["over_usd"]) * x["rate"]
        return max(0, a - (s["personal_credit_single"] or 0))
    MW, LIFE, R7 = 200, 25, 1.07
    out = {}
    for s, v in e.items():
        if s == "us" or s not in cost: continue
        kw = cap["states"][s]["usd_per_kw"] if s in cap["states"] else cap["base_usd_per_kw"]
        capex = round(kw * defl["2025"] / defl["2023"], 2)
        S = capex * MW * 1000
        scale = S / up / cost[s]["cost_usd_per_mw"]
        c = {k[1:]: v[k] * scale * (1 if k[2] == "jobs" else up) for k in v if k[0] == "construction"}
        o = {k[1:]: v[k] * MW * (1 if k[2] == "jobs" else up) for k in v if k[0] == "operations"}
        x = ex.get(s, {}).get("land_based_wind", {}).get("exempt_pct", 0)
        sal = S * .819282 * (tax[s]["state_rate"] + tax[s]["avg_local_rate"]) * (1 - x / 100)
        CF = round(held["states"].get(s, held["us"])["median"], 4)
        ic = c[("total", "jobs")] * income(s, c[("total", "earnings")] / c[("total", "jobs")])
        io = o[("total", "jobs")] * income(s, o[("total", "earnings")] / o[("total", "jobs")])
        # property tax of each operating year from the state's rule, where no input is missing
        pt = []
        for i in range(LIFE):
            t, any_ = 0, False
            for q in prop[s]["rules"]:
                if "land_based_wind" not in q["technologies"] or MW < q.get("min_mw", 0): continue
                if q["kind"] == "capacity": t += MW * q["usd_per_mw_year"]; any_ = True
                elif q["kind"] == "production":
                    rate = q.get("usd_per_mwh") or max(z["usd_per_mwh"] for z in q["tiers"])
                    t += 0 if i < q.get("exempt_years", 0) else MW * 8760 * CF * rate; any_ = True
                elif q["kind"] == "valuation" and q.get("requires") != "option":
                    if q.get("default_levy") is None: any_ = None; break
                    sch = q["schedule_pct"]; pc = sch[i] if i < len(sch) else q["then_pct"]
                    t += q.get("usd_per_mw_value", S / MW) * MW * pc / 100 * q["assessment_ratio"] * q["default_levy"] / 1000; any_ = True
                elif q["kind"] == "exempt_years" and i < q["years"]: any_ = True
            pt.append(t if any_ else None)
        whole = all(p is not None for p in pt)
        pv = sal + ic + sum((io + (pt[i] if whole else 0)) / R7 ** (i + 1) for i in range(LIFE))
        pve = c[("total", "earnings")] + sum(o[("total", "earnings")] / R7 ** (i + 1) for i in range(LIFE))
        out[s] = dict(capex=capex, jobs=c[("total", "jobs")], on=c[("onsite", "jobs")], sup=c[("supply_chain", "jobs")], ind=c[("induced", "jobs")], sal=sal, pv=pv, whole=whole, pve=pve, c=c, o=o, S=S, ic=ic, io=io)
    t = out["tx"]
    print(f"Texas: capex {t['capex']}, spending {t['S']:,.0f}, sales {t['sal']:,.0f} (state {t['S'] * .819282 * tax['tx']['state_rate']:,.0f}), PV taxes {t['pv']:,.0f}, PV earnings {t['pve']:,.0f}")
    print("  construction", {" ".join(k): round(x, 1) for k, x in t["c"].items()})
    print("  operations  ", {" ".join(k): round(x, 1) for k, x in t["o"].items()})
    # the page's two state charts
    tx = text(PG + "impact.txt").replace("\n", " ")
    names = {v["name"]: k for k, v in prop.items()}; alt = "|".join(sorted(names, key=len, reverse=True))
    n = bad = 0
    for nm, a, b, c_, d in re.findall(r"(" + alt + r"): ([\d.]+) job-years \(on site ([\d.]+), supply chain ([\d.]+), induced ([\d.]+)\)", tx):
        s = names[nm]
        n += 1
        if any(abs(float(p) - q) > .051 for p, q in zip((a, b, c_, d), (out[s]["jobs"], out[s]["on"], out[s]["sup"], out[s]["ind"]))):
            bad += 1; print("job-years differ", nm, a, b, c_, d, {k: round(out[s][k], 1) for k in ("jobs", "on", "sup", "ind")})
    print("state chart, jobs:", n, "read,", bad, "differ; Texas is", sorted(out, key=lambda s: -out[s]["jobs"]).index("tx") + 1, "of", len(out), "| top", sorted(out, key=lambda s: -out[s]["jobs"])[:10], "| foot", sorted(out, key=lambda s: -out[s]["jobs"])[-5:])
    n = bad = 0
    for nm, a, w in re.findall(r"(" + alt + r"): USD ([\d.]+) million \((a property tax statute is held|no property tax rule held)", tx):
        s = names[nm]
        n += 1
        if abs(float(a) * 1e6 - out[s]["pv"]) > .051e6 or out[s]["whole"] != w.startswith("a "):
            bad += 1; print("taxes differ", nm, a, w[:12], round(out[s]["pv"] / 1e6, 2), out[s]["whole"])
        rules = [q["kind"] for q in prop[s]["rules"] if "land_based_wind" in q["technologies"]]
        if w.startswith("no ") and set(rules) - {"note"}: print("   the page says no rule is held; the file holds", nm, rules)
    print("state chart, taxes:", n, "read,", bad, "differ | order", [(s, round(out[s]["pv"] / 1e6, 1)) for s in sorted(out, key=lambda s: -out[s]["pv"])[:11]])
    # the year figures of the checks file
    ch = [r for r in csv.DictReader(open(PG + "impact.checks.csv", encoding="utf-8"))]
    n = bad = 0
    for r in ch:
        f = r["check"].split("|")[-1]; v = float(r["raw"]); q = f.split(":")
        want = {"c": lambda: t["c"][(q[2], q[1])], "o": lambda: t["o"][(q[2], q[1])]}.get(q[0])
        if want: w = want()
        elif f == "sum:sales": w = t["sal"]
        elif f == "split:state": w = t["S"] * .819282 * .0625
        elif f == "split:local": w = t["S"] * .819282 * tax["tx"]["avg_local_rate"]
        elif f == "pv:taxes": w = t["pv"]
        elif f == "pv:earnings": w = t["pve"]
        elif f == "sum:income": w = 0
        elif q[0] == "year":
            g = t["c"] if q[1] == "2027" else t["o"]
            w = 0 if q[2] == "income" else (t["sal"] if q[2] == "sales" else g[("total", q[2])])
        else: print("not worked", f); continue
        n += 1
        if abs(w - v) > 1e-4 * max(1, abs(v)): bad += 1; print("differs", f, v, w)
    print("figures with a check key:", n, "worked,", bad, "differ")
    # planned wind of Texas
    pl = defaultdict(lambda: [0, "9999", ""])
    for r in rows("energy_projects", lambda r: r["kind"] == "planned" and r["technology_group"] == "wind" and r["state"] == "TX"):
        z = pl[r["entity_id"].split(":")[1]]; z[0] += float(r["capacity_mw"] or 0); z[1] = min(z[1], (r["date"] or "9999")[:4]); z[2] = r["name"]
    print("planned wind plants in Texas:", len(pl), sorted((z[2], round(z[0], 1), z[1]) for z in pl.values()))


def ai():
    """Every figure of the page against the text of the publication as saved, and the counts."""
    f = json.load(open(R + "site/data/ai_energy.json", encoding="utf-8"))["rows"]
    t = {r["event_id"]: r for r in rows("ai_energy_published")}
    sq = lambda s: re.sub(r"[\s\u00ad\u200b]+", "", s).replace("\u2212", "-").replace("-", "")
    miss = 0
    for r in f:
        a = t[r["event_id"]]
        same = all(str(a[k]) == str(r[k]) for k in ("x_printed", "x_unit", "x_subject", "x_measures", "event_date", "parties")) and float(a["x_value"]) == r["x_value"]
        doc = sq(text("C:/Users/Shared/Documents/erw/" + re.sub(r"\.(pdf|html)$", ".txt", a["x_saved_as"])))
        ok = all(sq(p) in doc for p in r["x_printed"].split("[...]"))
        if not (same and ok): miss += 1; print("look:", r["event_id"], "file equals table", same, "words in the saved copy", ok)
    pg = text(PG + "ai_energy.txt")
    print(len(f), "figures,", len({r["x_title"] for r in f}), "publications,", len({r["x_title"] for r in f if r["x_publisher_kind"].startswith("peer")}), "peer-reviewed; newest", max(r["event_date"] for r in f), "| not matched:", miss)
    twins = defaultdict(list)
    for r in f: twins[(r["parties"], r["x_measures"], r["x_subject"])].append((r["x_value"], r["x_unit"], r["x_basis"][:70]))
    print("rows the page gives the same measure and subject with different figures:", {k[1:]: v for k, v in twins.items() if len(v) > 1})
    print("fleet rows whose year is not in the words a reader sees:", [(r["event_id"], r["x_period"][:40]) for r in f if "fleet" in r["x_measures"] and r["x_period"][:4] not in r["x_printed"] and not re.search(r"20\d\d", r["x_printed"] + r["x_subject"])])
    print("page shows the word 'fiscal':", "fiscal" in pg)


if __name__ == "__main__":
    {"severance": severance, "impact": impact, "ai": ai}[sys.argv[1]]()
