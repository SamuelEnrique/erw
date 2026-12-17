"""Chain 920, Part J, route 2: recount the headline figures of q141 to q160 from the source tables
with the csv module alone (no pandas, no numpy), and set them beside route 1 (answersJ.json).

Written separately from build_j.py: it reads the tables in warehouse/output directly, not the answers' csv files.
Usage: python count_csv_j.py   Writes count_check_j.txt beside it; exit 1 if any figure differs.
"""
import csv, json, os, sys
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}
STATES = set("AK AL AR AZ CA CO CT DC DE FL GA HI IA ID IL IN KS KY LA MA MD ME MI MN MO MS MT NC ND NE NH NJ NM NV NY OH OK OR PA RI SC SD TN TX UT VA VT WA WI WV WY".split())
NY = ZoneInfo("America/New_York")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def mean(v):
    return sum(v) / len(v)


def eastern_hours(d):
    y, m, dd = map(int, d.split("-"))
    a = datetime(y, m, dd, tzinfo=NY)
    n = date(y, m, dd) + timedelta(days=1)
    b = datetime(n.year, n.month, n.day, tzinfo=NY)
    return round((b.astimezone(timezone.utc) - a.astimezone(timezone.utc)).total_seconds() / 3600)


def main():
    # q141 to q143: weekly stocks
    wk = {}
    for r in rows("eia_petroleum_stocks_weekly"):
        if r["value"] != "":
            wk.setdefault(r["entity"], {})[r["ts_utc"][:10]] = float(r["value"])
    spr = wk["eia:WCSSTUS1"]
    last = max(spr)
    put("q141", "now", spr[last]); put("q141", "end20", spr[max(d for d in spr if d <= "2020-12-31")])
    put("q141", "peak", max(spr.values())); put("q141", "peak_week", max(spr, key=spr.get))
    lower = [d for d, v in spr.items() if v <= spr[last] and d < last]
    put("q141", "last_as_low_week", max(lower) if lower else "")
    for e, q in (("eia:WCESTUS1", "q142"), ("eia:WDISTUS1", "q143")):
        s = wk[e]; L = max(s); Ld = date.fromisoformat(L)
        five = []
        for k in range(1, 6):
            tgt = Ld - timedelta(days=364 * k)
            near = min(s, key=lambda d: abs((date.fromisoformat(d) - tgt).days))
            five.append(s[near])
        put(q, "now", s[L]); put(q, "avg5", mean(five)); put(q, "pct5", (s[L] / mean(five) - 1) * 100)

    # q144: refinery utilization
    ut = {r["ts_utc"][:10]: float(r["value"]) for r in rows("eia_petroleum_supply_weekly") if r["entity"] == "eia:WPULEUS3" and r["value"] != ""}
    dall = []; sall = []; hi = 0
    for y in range(2011, 2026):
        dv = [v for d, v in ut.items() if d[:7] == f"{y}-12"]
        sv = [v for d, v in ut.items() if d[:4] == str(y) and d[5:7] in ("06", "07", "08")]
        dall += dv; sall += sv; hi += mean(dv) > mean(sv)
    put("q144", "dall", mean(dall)); put("q144", "sall", mean(sall)); put("q144", "years_dec_higher", hi)

    # q145: fuel ethanol, January to the latest month
    et = {r["ts_utc"][:7]: float(r["value"]) for r in rows("eia_oxygenate_production_monthly") if r["entity"] == "eia_oxygenate_production:M_EPOOXE_YOP_NUS_2" and r["value"] != ""}
    ml = int(max(et)[5:7])
    ym = {y: mean([v for m, v in et.items() if m[:4] == str(y) and int(m[5:7]) <= ml]) for y in range(2011, 2027)}
    put("q145", "e2026", ym[2026]); put("q145", "e2025", ym[2025]); put("q145", "best_year", max(ym, key=ym.get))

    # q146: Gulf Coast jet fuel and diesel
    sp = {}
    for r in rows("eia_product_spot_prices"):
        if r["entity"] in ("eia:EER_EPJK_PF4_RGC_DPG", "eia:EER_EPD2DXL0_PF4_RGC_DPG") and r["value"] != "":
            sp.setdefault(r["entity"], {})[r["ts_utc"][:10]] = float(r["value"])
    last = max(d for e in sp.values() for d in e if d >= "2026")
    for e, k in (("eia:EER_EPJK_PF4_RGC_DPG", "jet"), ("eia:EER_EPD2DXL0_PF4_RGC_DPG", "dsl")):
        for y in ("2025", "2026"):
            put("q146", f"{k}{y[2:]}", mean([x for d, x in sp[e].items() if d[:4] == y and d[5:] <= last[5:]]))
    j26 = {d: x for d, x in sp["eia:EER_EPJK_PF4_RGC_DPG"].items() if d[:4] == "2026"}
    put("q146", "jet_max_day", max(j26, key=j26.get))

    # q148: days of 2026 by mean MW of the Eastern day; hours of US48
    dd = {r["ts_utc"][:10]: float(r["value"]) for r in rows("eia930_daily_demand")
          if r["entity"] == "eia930:US48" and r["variable"] == "demand_mwh" and r["ts_utc"] >= "2026" and r["value"] != ""}
    dl = max(dd); dd.pop(dl)
    mw = {d: v / eastern_hours(d) for d, v in dd.items()}
    put("q148", "dmin", min(mw.values())); put("q148", "dmin_day", min(mw, key=mw.get)); put("q148", "dmax_day", max(mw, key=mw.get))
    hh = [float(r["value"]) for r in rows("eia930_all_demand") if r["entity"] == "eia930:US48" and r["variable"] == "demand_mw" and r["value"] != ""]
    put("q148", "hmin", min(hh)); put("q148", "hmax", max(hh)); put("q148", "hours", len(hh))

    # q149, q151: retail sales, January to the latest month
    rs = {}
    for r in rows("eia_retail_sales_monthly"):
        if r["variable"] == "retail_sales" and r["value"] != "":
            rs[(r["entity"], r["ts_utc"][:7])] = float(r["value"])
    ml = int(max(m for e, m in rs if e == "eia:retail_sales:US:ALL")[5:7])

    def ytd(e, y):
        return sum(rs[(e, f"{y}-{m:02d}")] for m in range(1, ml + 1))
    put("q149", "u2026", ytd("eia:retail_sales:US:ALL", 2026)); put("q149", "u2016", ytd("eia:retail_sales:US:ALL", 2016))
    put("q149", "pct16", (R2["q149"]["u2026"] / R2["q149"]["u2016"] - 1) * 100)
    put("q149", "com_pct", (ytd("eia:retail_sales:US:COM", 2026) / ytd("eia:retail_sales:US:COM", 2016) - 1) * 100)
    va26, va25 = ytd("eia:retail_sales:VA:COM", 2026), ytd("eia:retail_sales:VA:COM", 2025)
    us26, us25 = ytd("eia:retail_sales:US:COM", 2026), ytd("eia:retail_sales:US:COM", 2025)
    put("q151", "va26", va26); put("q151", "va_pct", (va26 / va25 - 1) * 100); put("q151", "us_pct", (us26 / us25 - 1) * 100); put("q151", "va_share_us", va26 / us26 * 100)

    # q150: household price, winter and summer months of 2025
    pr = {r["ts_utc"][:7]: float(r["value"]) / 10 for r in rows("eia_retail_electricity_prices") if r["entity"] == "eia:retail_price:US:RES" and r["value"] != ""}
    put("q150", "sum25", mean([pr[f"2025-{m}"] for m in ("06", "07", "08")])); put("q150", "win25", mean([pr[f"2025-{m}"] for m in ("01", "02", "12")]))

    # q152: coal production, January to the latest month
    cl = {r["ts_utc"][:7]: float(r["value"]) for r in rows("eia_primary_energy_monthly") if r["entity"] == "eia:CLPRBUS" and r["value"] != ""}
    ml = int(max(cl)[5:7])
    cy = {}
    for m, v in cl.items():
        if int(m[5:7]) <= ml:
            cy[int(m[:4])] = cy.get(int(m[:4]), 0.0) + v
    put("q152", "c2026", cy[2026]); put("q152", "c2025", cy[2025]); put("q152", "c2008", cy[2008]); put("q152", "best_year", max(cy, key=cy.get))

    # q153: geothermal, 2025
    g = {}; a = {}
    for r in rows("eia_state_generation_monthly"):
        if r["ts_utc"][:4] != "2025" or r["value"] == "":
            continue
        _, _, st, src = r["entity"].split(":")
        if src == "GEO":
            g[st] = g.get(st, 0.0) + float(r["value"])
    put("q153", "US_g", g["US"]); put("q153", "CA_g", g["CA"]); put("q153", "NV_g", g["NV"])
    put("q153", "states", sum(1 for s, v in g.items() if s in STATES and v > 0))

    # q154 to q156: EIA-860M operating generators
    og = list(rows("eia860m_operating_generators"))
    p26 = {}
    for r in og:
        if r["operating_year"] and int(float(r["operating_year"])) == 2026:
            p26[r["plant_id"]] = p26.get(r["plant_id"], 0.0) + float(r["nameplate_mw"])
    top = max(p26, key=p26.get)
    put("q154", "p2026_0", p26[top]); put("q154", "p2026_0_name", next(r["name"] for r in og if r["plant_id"] == top))
    for y in (2021, 2026):
        u = [r for r in og if r["technology"] == "Batteries" and r["energy_capacity_mwh"] not in ("", "0", "0.0") and float(r["energy_capacity_mwh"]) > 0
             and r["operating_year"] and int(float(r["operating_year"])) == y]
        put("q155", f"h{y}", sum(float(r["energy_capacity_mwh"]) for r in u) / sum(float(r["nameplate_mw"]) for r in u)); put("q155", f"n{y}", len(u))
    w = [r for r in og if r["technology"] == "Onshore Wind Turbine"]
    tot = sum(float(r["nameplate_mw"]) for r in w)
    put("q156", "age", sum((2026 - int(float(r["operating_year"]))) * float(r["nameplate_mw"]) for r in w) / tot)
    put("q156", "old_sh", sum(float(r["nameplate_mw"]) for r in w if int(float(r["operating_year"])) <= 2006) / tot * 100)

    # q157: Canada, January to November
    s = {"2025": [0.0, 0.0], "2026": [0.0, 0.0]}
    for r in rows("eia930_region_pair_hourly"):
        if not r["entity"].startswith("eia930:CAN-") or r["value"] == "":
            continue
        t = r["ts_utc"]
        if t[:4] in s and t[5:7] <= "11":
            v = float(r["value"])
            if v > 0:
                s[t[:4]][0] += v
            else:
                s[t[:4]][1] -= v
    put("q157", "s2026", s["2026"][0]); put("q157", "n2026", s["2026"][1]); put("q157", "net2025", s["2025"][0] - s["2025"][1])

    # q158: gas exports, January to the latest month
    gt = {}
    for r in rows("eia_gas_trade_monthly"):
        if r["entity"] in ("eia:N9132MX2", "eia:N9133US2") and r["value"] != "":
            gt[(r["entity"], r["ts_utc"][:7])] = float(r["value"])
    ml = int(max(m for e, m in gt)[5:7])
    put("q158", "mx26", sum(gt[("eia:N9132MX2", f"2026-{m:02d}")] for m in range(1, ml + 1)))
    put("q158", "lng26", sum(gt[("eia:N9133US2", f"2026-{m:02d}")] for m in range(1, ml + 1)))

    # q159: heating degree days, December to February
    hd = {r["ts_utc"][:10]: float(r["value"]) for r in rows("noaa_cpc_degree_days_daily") if r["entity"] == "cpc_dd:conus" and r["variable"] == "hdd" and r["value"] != ""}
    w26 = {d: v for d, v in hd.items() if "2025-12-01" <= d <= "2026-02-28"}
    put("q159", "w26", sum(w26.values())); put("q159", "w25", sum(v for d, v in hd.items() if "2024-12-01" <= d <= "2025-02-28"))
    put("q159", "cold26_day", max(w26, key=w26.get))

    # compare
    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersJ.json"), encoding="utf-8"))["answers"]}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1[q]["figures"].get(k)
            n_ += 1
            if isinstance(v, str):
                ok = e_ == v
            else:
                ok = e_ is not None and not isinstance(e_, str) and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_j.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
