"""Chain 920, Part BG, route 2: the headline figures of q1121 to q1140 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBG.json).

Written from questions_bg.md and the tables' shapes (runs/c920/explore_bg1.out, explore_bg2.out, read after the questions were
committed) before route 1's code was written. Rounding is left to the sentences.
By rule:
- q1121: ERCOT's notices that are a system-wide call on supply or demand (x_counts yes), February 2011 to 14 October 2026; days
  counted once however many notices they hold; months of the year.
- q1122: CAISO's grid emergencies history, 1998 to 7 October 2026; a row is a notice and the day it covers.
- q1123: SPP's region SPP (not SWPW), day-ahead regulation-up cleared, the mean of each Central hour of September.
- q1124: ERCOT's storage resources' net output, summed over resources each hour; Central days 1 February to 27 August 2026.
- q1125: ERCOT's day-ahead energy awards of storage resources: below zero bought (to charge), above zero sold; MW over an hour
  is MWh; Central days 6 December 2025 to 2 September 2026.
- q1126: NRC event reports counted once by event number; the table holds the reports of the months it names.
- q1127: the NRC's licence renewals issued, each a plant's application (it may cover several units), by year issued.
- q1130: EIA's in-situ recovery plants (pounds of U3O8 a year) by state, status of the second quarter of 2026; mills (tons
  of ore a day) apart.
- q1131: operating cooling systems in EIA-860 (2025), the first cooling type, grouped; in service 2010 on against before 1980.
- q1132: a plant is in a grid operator's market when its balancing authority is CISO, ERCO, PJM, MISO, NYIS, ISNE or SWPP.
- q1133: EIA-861's utility data, 2025 and 2015, utilities marking transmission as an activity, by ownership.
- q1134: BLM's California rights of way for solar and wind, BLM acres by disposition.
- q1135: EIA's densified biomass facilities and full-time-equivalent employees, the US total, each May.
- q1136: Destatis' general supply (allgemeine Versorgung) for July 2026, net generation and its part in CHP.
- q1137: February 2026's distribution is not held: distribution March to June, supply (generation and imports) January to June.
- q1137 to q1140: monthly rows only; months 1 to 6, 8, 9 of each year that holds them all.
"""
import calendar, collections, csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bg_cache.json"
csv.field_size_limit(10 ** 9)
R2 = {}
YRS = ("2025", "2026")
EU27 = ("AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL",
        "PL", "PT", "RO", "SE", "SI", "SK")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def pct(a, b):
    return 100 * (a / b - 1)


def days(ym):
    return calendar.monthrange(int(ym[:4]), int(ym[5:7]))[1]


def ytd(monthly, last_mm, years=None):
    """monthly: {ym: value}; the sum over months 01..last_mm of each year that holds all of them."""
    out = {}
    for y in sorted({k[:4] for k in monthly}):
        ks = [f"{y}-{m:02d}" for m in range(1, int(last_mm) + 1)]
        if all(k in monthly for k in ks) and (years is None or y in years):
            out[y] = sum(monthly[k] for k in ks)
    return out


def ytd_rate(monthly, last_mm):
    """monthly rates {ym: per day}; the day-weighted mean over months 01..last_mm of each year that holds all of them."""
    out = {}
    for y in sorted({k[:4] for k in monthly}):
        ks = [f"{y}-{m:02d}" for m in range(1, int(last_mm) + 1)]
        if all(k in monthly for k in ks):
            out[y] = sum(monthly[k] * days(k) for k in ks) / sum(days(k) for k in ks)
    return out


def ranks(d, y, high=True):
    """the rank of year y in d, 1 the highest (or the lowest), and the year holding rank 1."""
    order = sorted(d, key=lambda k: (-d[k], k) if high else (d[k], k))
    return order.index(y) + 1, order[0]


def series_years(q, d, key):
    for y in sorted(d):
        put(q, f"{key}_{y}", d[y])
    put(q, "first_year", min(d)); put(q, "years", len(d))



import statistics

ISO_BA = {"CISO": "CAISO", "ERCO": "ERCOT", "PJM": "PJM", "MISO": "MISO", "NYIS": "NYISO", "ISNE": "ISO-NE", "SWPP": "SPP"}
COOL = {"RI": "tower", "RN": "tower", "RF": "tower", "ON": "once_through", "OC": "once_through", "RC": "pond", "DC": "dry",
        "HRI": "hybrid", "HT": "hybrid", "OT": "other"}   # EIA-860's cooling type codes, grouped: recirculating towers, once-through, recirculating pond, dry, hybrid


def flt(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def central(ts):
    """a UTC timestamp 'YYYY-MM-DDTHH:MM:SSZ' as the US Central local date-time string, by the US daylight rule of 2007 on."""
    import datetime
    t = datetime.datetime.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S")
    y = t.year
    mar = datetime.datetime(y, 3, 8 + (6 - datetime.date(y, 3, 8).weekday()) % 7, 8)
    nov = datetime.datetime(y, 11, 1 + (6 - datetime.date(y, 11, 1).weekday()) % 7, 7)
    off = 5 if mar <= t < nov else 6
    return (t - datetime.timedelta(hours=off)).strftime("%Y-%m-%d %H:%M")


# ---------------- BG1. The grid in winter's hours
def q1121():
    days = collections.defaultdict(set); kinds = collections.Counter()
    for r in rows("ercot_grid_notices"):
        if r["x_counts"] != "yes" or not ("2011-02-01" <= r["event_date"][:10] <= "2026-10-14"):
            continue
        days[r["event_date"][5:7]].add(r["event_date"][:10]); kinds[r["event_type"]] += 1
    alld = set().union(*days.values())
    put("q1121", "days", len(alld)); put("q1121", "notice_rows", sum(kinds.values()))
    for m in [f"{i:02d}" for i in range(1, 13)]:
        put("q1121", f"days_month_{m}", len(days.get(m, ())))
    put("q1121", "days_winter_dec_feb", sum(len(days.get(m, ())) for m in ("12", "01", "02")))
    put("q1121", "days_summer_jun_sep", sum(len(days.get(m, ())) for m in ("06", "07", "08", "09")))
    put("q1121", "top_month", max(sorted(days), key=lambda m: len(days[m])))
    put("q1121", "years_with_days", len({d[:4] for d in alld}))
    put("q1121", "days_2021", sum(1 for d in alld if d[:4] == "2021")); put("q1121", "days_2026", sum(1 for d in alld if d[:4] == "2026"))
    for k, v in kinds.items():
        put("q1121", f"rows_{k}", v)


def q1122():
    kind = collections.Counter(); kdays = collections.defaultdict(set); mdays = collections.defaultdict(set)
    for r in rows("caiso_grid_emergencies"):
        if r["event_date"][:10] > "2026-10-07":
            continue
        kind[r["event_type"]] += 1; kdays[r["event_type"]].add(r["event_date"][:10]); mdays[r["event_date"][5:7]].add(r["event_date"][:10])
    alld = set().union(*mdays.values())
    put("q1122", "rows", sum(kind.values())); put("q1122", "days", len(alld)); put("q1122", "kinds", len(kind))
    for k in kind:
        put("q1122", f"rows_{k}", kind[k]); put("q1122", f"days_{k}", len(kdays[k]))
    top = max(sorted(kind), key=lambda k: kind[k]); put("q1122", "top_kind", top)
    for m in [f"{i:02d}" for i in range(1, 13)]:
        put("q1122", f"days_month_{m}", len(mdays.get(m, ())))
    put("q1122", "top_month", max(sorted(mdays), key=lambda m: len(mdays[m])))
    put("q1122", "days_dec", len(mdays.get("12", ()))); put("q1122", "days_jul_sep", sum(len(mdays.get(m, ())) for m in ("07", "08", "09")))
    put("q1122", "first_date", min(alld)); put("q1122", "last_date", max(alld))
    fy = collections.Counter(d[:4] for d in kdays["flex_alert"]); put("q1122", "flex_alert_years", ";".join(sorted(fy)))
    put("q1122", "years_with_days", len({d[:4] for d in alld}))
    put("q1122", "days_2001", sum(1 for d in alld if d[:4] == "2001"))


def q1123():
    h = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in rows("spp_as_quantities"):
        if r["entity"] != "spp:SPP" or r["variable"] != "quantity_mw_dam_regup" or not r["value"]:
            continue
        c = central(r["ts_utc"])
        if c[5:7] == "09" and c[:4] in ("2025", "2026"):
            h[c[:4]][c[11:13]].append(float(r["value"]))
    for y in ("2025", "2026"):
        m = {hh: sum(v) / len(v) for hh, v in h[y].items()}
        top = max(sorted(m), key=lambda k: m[k]); low = min(sorted(m), key=lambda k: m[k])
        put("q1123", f"hours_{y}", sum(len(v) for v in h[y].values())); put("q1123", f"top_hour_{y}", top); put("q1123", f"top_mw_{y}", m[top])
        put("q1123", f"low_hour_{y}", low); put("q1123", f"low_mw_{y}", m[low])
        put("q1123", f"mean_mw_{y}", sum(sum(v) for v in h[y].values()) / sum(len(v) for v in h[y].values()))
        for hh in sorted(m):
            put("q1123", f"mw_{y}_h{hh}", m[hh])


def q1124():
    tot = collections.defaultdict(float); n = collections.Counter(); neg = collections.defaultdict(float); pos = collections.defaultdict(float)
    for r in rows("ercot_sced_esr_hourly"):
        if r["value"] == "" or not ("2026-02-01" <= central(r["ts_utc"])[:10] <= "2026-08-27"):
            continue
        v = float(r["value"])
        tot[r["ts_utc"]] += v; n[r["ts_utc"]] += 1
        if v < 0:
            neg[r["ts_utc"]] += v
        else:
            pos[r["ts_utc"]] += v
    put("q1124", "rt_drawn_mwh", -sum(neg.values())); put("q1124", "rt_given_mwh", sum(pos.values()))
    lo = min(sorted(tot), key=lambda t: tot[t]); hi = max(sorted(tot), key=lambda t: tot[t])
    put("q1124", "hours", len(tot)); put("q1124", "min_net_mwh", tot[lo]); put("q1124", "min_ts", lo); put("q1124", "min_central", central(lo))
    put("q1124", "min_resources", n[lo])
    put("q1124", "max_net_mwh", tot[hi]); put("q1124", "max_ts", hi); put("q1124", "max_central", central(hi))
    put("q1124", "hours_net_charging", sum(1 for t in tot if tot[t] < 0))
    put("q1124", "min_hour_drawn_mwh", -neg[lo]); put("q1124", "min_hour_given_mwh", pos[lo]); put("q1124", "max_hour_drawn_mwh", -neg[hi]); put("q1124", "max_hour_given_mwh", pos[hi])
    wk = sorted(t for t in tot if "2026-08-16" <= central(t)[:10] <= "2026-08-23")
    put("q1124", "week_hours", len(wk))
    for t in wk:
        put("q1124", f"week_{t}", tot[t])
    md = collections.defaultdict(float); mg = collections.defaultdict(float)
    for t in neg:
        md[central(t)[:7]] += -neg[t]
    for t in pos:
        mg[central(t)[:7]] += pos[t]
    for k in sorted(md):
        put("q1124", f"rt_drawn_mwh_{k}", md[k]); put("q1124", f"rt_given_mwh_{k}", mg[k])
    mo = collections.defaultdict(float)
    for t in tot:
        c = central(t)[:7]
        mo[c] = min(mo.get(c, 0.0), tot[t])
    for k in sorted(mo):
        put("q1124", f"min_net_mwh_{k}", mo[k])


def q1125():
    buy = sell = 0.0; nb = ns = 0; mo = collections.defaultdict(lambda: [0.0, 0.0]); hrs = set()
    for r in rows("ercot_dam_esr_awards"):
        v = flt(r["x_energy_award_mw"])
        c = central(r["ts_utc"])[:10]
        if v is None or not ("2025-12-06" <= c <= "2026-09-02"):
            continue
        hrs.add(r["ts_utc"])
        if v < 0:
            buy += -v; nb += 1; mo[c[:7]][0] += -v
        elif v > 0:
            sell += v; ns += 1; mo[c[:7]][1] += v
    put("q1125", "buy_mwh", buy); put("q1125", "sell_mwh", sell); put("q1125", "buy_over_sell_pct", 100 * buy / sell)
    put("q1125", "award_rows_buy", nb); put("q1125", "award_rows_sell", ns); put("q1125", "hours", len(hrs))
    b2 = s2 = 0.0
    for r in rows("ercot_dam_esr_awards"):
        v = flt(r["x_energy_award_mw"])
        if v is not None and "2026-02-01" <= central(r["ts_utc"])[:10] <= "2026-08-27":
            if v < 0:
                b2 += -v
            else:
                s2 += v
    put("q1125", "feb_aug_buy_mwh", b2); put("q1125", "feb_aug_sell_mwh", s2)
    fb = collections.defaultdict(float); fs = collections.defaultdict(float)
    for r in rows("ercot_dam_esr_awards"):
        v = flt(r["x_energy_award_mw"]); c = central(r["ts_utc"])[:10]
        if v is not None and "2026-02-01" <= c <= "2026-08-27":
            if v < 0:
                fb[c[:7]] += -v
            else:
                fs[c[:7]] += v
    for k in sorted(fb):
        put("q1125", f"fa_buy_mwh_{k}", fb[k]); put("q1125", f"fa_sell_mwh_{k}", fs[k])
    for k in sorted(mo):
        put("q1125", f"buy_mwh_{k}", mo[k][0]); put("q1125", f"sell_mwh_{k}", mo[k][1])


# ---------------- BG2. Reactors and uranium
def q1126():
    ev = collections.defaultdict(set); scr = collections.defaultdict(set); fac = collections.defaultdict(set); months = set()
    for r in rows("nrc_event_notifications"):
        d = r["event_date"][:10]
        if not ("2025-05-07" <= d <= "2026-10-16"):
            continue
        ev[r["x_state"]].add(r["x_en_number"]); fac[r["x_facility"]].add(r["x_en_number"]); months.add(d[:7])
        if r["event_type"] == "reactor_scram":
            scr[r["x_state"]].add(r["x_en_number"])
    alle = set().union(*ev.values())
    put("q1126", "reports", len(alle)); put("q1126", "states", len(ev)); put("q1126", "months_held", ";".join(sorted(months)))
    top = max(sorted(ev), key=lambda s: len(ev[s])); put("q1126", "top_state", top); put("q1126", "top_state_reports", len(ev[top]))
    put("q1126", "states_tied_top", sum(1 for s in ev if len(ev[s]) == len(ev[top])))
    for s in ev:
        put("q1126", f"reports_{s}", len(ev[s]))
    put("q1126", "scram_reports", len(set().union(*scr.values())) if scr else 0)
    tf = max(sorted(fac), key=lambda f: len(fac[f])); put("q1126", "top_facility", tf); put("q1126", "top_facility_reports", len(fac[tf]))


def q1127():
    yr = collections.Counter(); wd = 0; plants = []
    for r in rows("nrc_license_actions"):
        if r["event_type"] != "license_renewal":
            continue
        if r["status"] == "issued":
            yr[r["event_date"][:4]] += 1; plants.append(r["x_plant"])
        else:
            wd += 1
    put("q1127", "renewals_issued", sum(yr.values())); put("q1127", "withdrawn", wd)
    top = max(sorted(yr), key=lambda y: yr[y]); put("q1127", "top_year", top); put("q1127", "top_year_renewals", yr[top])
    put("q1127", "years_tied_top", sum(1 for y in yr if yr[y] == yr[top]))
    for y in sorted(yr):
        put("q1127", f"renewals_{y}", yr[y])
    put("q1127", "first_year", min(yr)); put("q1127", "last_year", max(yr))
    put("q1127", "renewals_2026", yr.get("2026", 0)); put("q1127", "renewals_2000s", sum(v for y, v in yr.items() if "2000" <= y <= "2009"))
    put("q1127", "renewals_2010s", sum(v for y, v in yr.items() if "2010" <= y <= "2019")); put("q1127", "renewals_2020s", sum(v for y, v in yr.items() if y >= "2020"))
    iss = sorted((r["event_date"][:10], r["x_plant"]) for r in rows("nrc_license_actions") if r["event_type"] == "license_renewal" and r["status"] == "issued")
    put("q1127", "last_renewal_date", iss[-1][0]); put("q1127", "last_renewal_plant", iss[-1][1]); put("q1127", "first_renewal_date", iss[0][0]); put("q1127", "first_renewal_plant", iss[0][1])


def q1128():
    rs = list(rows("nrc_new_reactor_applications"))
    put("q1128", "applications", len(rs))
    for r in rs:
        k = r["event_id"].split(":", 1)[1]
        put("q1128", f"type_{k}", r["event_type"]); put("q1128", f"reactor_{k}", r["x_reactor_type"]); put("q1128", f"power_{k}", r["x_power_level"])
        put("q1128", f"date_{k}", r["event_date"][:10]); put("q1128", f"state_{k}", r["x_state"])
    put("q1128", "construction_permit_applications", sum(1 for r in rs if r["event_type"] == "construction_permit_application"))
    put("q1128", "htgr_applications", sum(1 for r in rs if "gas-cooled" in r["x_reactor_type"].lower()))
    put("q1128", "mwe_stated", sum(flt(r["mw"]) or 0 for r in rs))


def q1129():
    rs = list(rows("nrc_advanced_reactor_preapplicants"))
    put("q1129", "entries", len(rs)); put("q1129", "micro", sum(r["x_microreactor"] == "yes" for r in rs))
    put("q1129", "inactive", sum(r["x_active"] == "no" for r in rs)); put("q1129", "active", sum(r["x_active"] == "yes" for r in rs))
    put("q1129", "micro_active", sum(r["x_microreactor"] == "yes" and r["x_active"] == "yes" for r in rs))
    put("q1129", "companies", len({r["name"] for r in rs}))
    t = collections.Counter(r["x_technology"] for r in rs if r["x_active"] == "yes")
    for k, v in t.items():
        put("q1129", "active_tech_" + (k or "blank"), v)
    tm = collections.Counter(r["x_technology"] for r in rs if r["x_active"] == "yes" and r["x_microreactor"] == "yes")
    for k, v in tm.items():
        put("q1129", "micro_active_tech_" + (k or "blank"), v)


def q1130():
    cap = collections.defaultdict(float); op = collections.defaultdict(float); n = collections.Counter(); mill = []
    for r in rows("eia_uranium_facilities"):
        st = r["geo"][3:]
        if r["x_kind"] == "isr":
            c = flt(r["x_capacity"]) or 0.0
            cap[st] += c; n[st] += 1
            if r["x_status_second_quarter_2026"] == "operating":
                op[st] += c
        else:
            mill.append((r["name"], st, flt(r["x_capacity"]), r["x_capacity_unit"], r["x_status_second_quarter_2026"]))
    top = max(sorted(cap), key=lambda s: cap[s])
    put("q1130", "isr_lb_per_year", sum(cap.values())); put("q1130", "isr_operating_lb_per_year", sum(op.values()))
    put("q1130", "isr_facilities", sum(n.values())); put("q1130", "isr_operating", sum(1 for r in rows("eia_uranium_facilities") if r["x_kind"] == "isr" and r["x_status_second_quarter_2026"] == "operating"))
    put("q1130", "top_state", top)
    for s in cap:
        put("q1130", f"isr_lb_{s}", cap[s]); put("q1130", f"isr_operating_lb_{s}", op[s]); put("q1130", f"isr_n_{s}", n[s])
    put("q1130", "mills", len(mill)); put("q1130", "mills_operating", sum(1 for m in mill if m[4] == "operating"))
    for m in mill:
        put("q1130", "mill_" + m[0], f"{m[1]};{m[2]};{m[3]};{m[4]}")


# ---------------- BG3. Plants, utilities, land and pellets
def q1131():
    g = {"new": collections.Counter(), "old": collections.Counter()}
    for r in rows("eia860_cooling_systems"):
        if r["x_cooling_status"] != "OP" or not r["x_inservice_year"]:
            continue
        y = int(r["x_inservice_year"]); k = COOL.get(r["x_cooling_type_1"], "blank")
        if y >= 2010:
            g["new"][k] += 1
        elif y < 1980:
            g["old"][k] += 1
    for p in g:
        put("q1131", f"{p}_systems", sum(g[p].values()))
        for k, v in g[p].items():
            put("q1131", f"{p}_{k}", v); put("q1131", f"{p}_{k}_pct", 100 * v / sum(g[p].values()))
    put("q1131", "operating_systems", sum(1 for r in rows("eia860_cooling_systems") if r["x_cooling_status"] == "OP"))


def q1132():
    c = collections.Counter(); storage = collections.Counter()
    for r in rows("eia860_plants_annual"):
        k = ISO_BA.get(r["x_balancing_authority_code"], "none")
        c[k] += 1
    put("q1132", "plants", sum(c.values())); put("q1132", "in_market", sum(v for k, v in c.items() if k != "none"))
    put("q1132", "in_market_pct", 100 * sum(v for k, v in c.items() if k != "none") / sum(c.values()))
    for k, v in c.items():
        put("q1132", f"plants_{k}", v)
    put("q1132", "top_market", max(sorted(k for k in c if k != "none"), key=lambda k: c[k]))
    put("q1132", "no_ba", sum(1 for r in rows("eia860_plants_annual") if not r["x_balancing_authority_code"]))


def q1133():
    t = collections.defaultdict(collections.Counter)
    for r in rows("eia861_utility_data"):
        if r["x_year"] in ("2015", "2025"):
            t[r["x_year"]]["all"] += 1
            t[r["x_year"]]["all_" + r["x_ownership"]] += 1
            if r["x_transmission"] == "Y":
                t[r["x_year"]]["tx"] += 1; t[r["x_year"]]["tx_" + r["x_ownership"]] += 1
    for y in t:
        for k, v in t[y].items():
            put("q1133", f"{y}_{k}", v)
    put("q1133", "tx_pct_2025", 100 * t["2025"]["tx"] / t["2025"]["all"])
    own = [k[3:] for k in t["2025"] if k.startswith("tx_")]
    put("q1133", "top_owner_2025", max(sorted(own), key=lambda o: t["2025"]["tx_" + o]))


def q1134():
    a = collections.defaultdict(float); n = collections.Counter(); pa = collections.defaultdict(float)
    for r in rows("blm_ca_renewable_rows"):
        com = "solar" if "solar" in r["x_commodity"].lower() else "wind"
        k = f"{r['x_disposition'].lower()}_{com}"
        a[k] += flt(r["x_blm_acres"]) or 0.0; pa[k] += flt(r["x_project_acres"]) or 0.0; n[k] += 1
    for k in a:
        put("q1134", f"blm_acres_{k}", a[k]); put("q1134", f"project_acres_{k}", pa[k]); put("q1134", f"rows_{k}", n[k])
    put("q1134", "rows", sum(n.values()))
    put("q1134", "blank_blm_acres", sum(1 for r in rows("blm_ca_renewable_rows") if flt(r["x_blm_acres"]) is None))


def q1135():
    f = {}; e = {}
    for r in rows("eia_wood_pellets_monthly"):
        if r["entity"] == "eia_wood_pellets:capacity:US-TOTAL" and r["ts_utc"][5:7] == "05" and r["value"]:
            (f if r["variable"] == "facilities" else e)[r["ts_utc"][:4]] = float(r["value"])
    for y in sorted(f):
        put("q1135", f"facilities_{y}", f[y])
    for y in sorted(e):
        put("q1135", f"fte_{y}", e[y])
    put("q1135", "facilities_rank_2026", ranks(f, "2026")[0]); put("q1135", "facilities_top_year", ranks(f, "2026")[1])
    put("q1135", "fte_rank_2026", ranks(e, "2026")[0]); put("q1135", "fte_top_year", ranks(e, "2026")[1])
    put("q1135", "years", len(f)); put("q1135", "first_year", min(f))
    put("q1135", "facilities_change_pct", pct(f["2026"], f["2025"])); put("q1135", "fte_change_pct", pct(e["2026"], e["2025"]))


# ---------------- BG4. Abroad
def q1136():
    chp = {}; net = {}
    for r in rows("destatis_de_electricity_monthly"):
        if r["ts_utc"][:7] != "2026-07" or not r["value"]:
            continue
        if r["variable"] == "net_generation_chp":
            chp[r["entity"]] = float(r["value"])
        elif r["variable"] == "net_generation":
            net[r["entity"]] = float(r["value"])
    put("q1136", "net_mwh", net["destatis:de"]); put("q1136", "chp_mwh", chp["destatis:de"]); put("q1136", "chp_pct", 100 * chp["destatis:de"] / net["destatis:de"])
    parts = {k: v for k, v in chp.items() if k != "destatis:de"}
    put("q1136", "chp_parts_sum_mwh", sum(parts.values()))
    top = max(sorted(parts), key=lambda k: parts[k]); put("q1136", "chp_top", top); put("q1136", "chp_top_mwh", parts[top])
    put("q1136", "chp_top_share_pct", 100 * parts[top] / chp["destatis:de"])
    for k, v in parts.items():
        put("q1136", "chp_" + k.split(":")[-1], v)
    for k in ("erdgas_erdoelgas", "braunkohlen_insgesamt", "steinkohlen_insgesamt", "kernenergie"):
        if f"destatis:de:{k}" in net:
            put("q1136", "net_" + k, net[f"destatis:de:{k}"])


def ytd_var(table, var, mm, entity=None):
    m = {}
    for r in rows(table):
        if r["variable"] == var and r["value"] and r.get("freq", "P1M") == "P1M" and (entity is None or r["entity"] == entity):
            m[r["ts_utc"][:7]] = m.get(r["ts_utc"][:7], 0.0) + float(r["value"])
    return ytd(m, mm)


def series_put(q, d, key):
    for y in sorted(d):
        put(q, f"{key}_{y}", d[y])
    put(q, "years", len(d)); put(q, "first_year", min(d))
    put(q, "rank_2026", ranks(d, "2026")[0]); put(q, "top_year", ranks(d, "2026")[1]); put(q, "change_pct", pct(d["2026"], d["2025"]))


def q1137():
    # February 2026's distribution is not held (the connector does not take a month that fails the brief's identity):
    # distribution March to June of each year holding all four; supply (generation and imports) January to June.
    m = {}
    for r in rows("statsbots_botswana_electricity_monthly"):
        if r["variable"] == "distribution" and r["freq"] == "P1M" and r["value"]:
            m[r["ts_utc"][:7]] = float(r["value"])
    put("q1137", "distribution_2026_02_held", "2026-02" in m)
    d = {y: sum(m[f"{y}-{k:02d}"] for k in range(3, 7)) for y in sorted({k[:4] for k in m}) if all(f"{y}-{k:02d}" in m for k in range(3, 7))}
    series_put("q1137", d, "distribution_mar_jun_mwh")
    s = {y: v + ytd_var("statsbots_botswana_electricity_monthly", "imports", "06")[y] for y, v in ytd_var("statsbots_botswana_electricity_monthly", "generation", "06").items()}
    for y in sorted(s):
        put("q1137", f"supply_jan_jun_mwh_{y}", s[y])
    put("q1137", "supply_rank_2026", ranks(s, "2026")[0]); put("q1137", "supply_change_pct", pct(s["2026"], s["2025"]))
    g = ytd_var("statsbots_botswana_electricity_monthly", "generation", "06"); i = ytd_var("statsbots_botswana_electricity_monthly", "imports", "06")
    put("q1137", "generation_mwh_2026", g["2026"]); put("q1137", "imports_mwh_2026", i["2026"])
    put("q1137", "generation_mwh_2025", g["2025"]); put("q1137", "imports_mwh_2025", i["2025"])


def q1138():
    w = ytd_var("statfi_finland_electricity_monthly", "wind_power", "06")
    series_put("q1138", w, "wind_mwh")
    t = ytd_var("statfi_finland_electricity_monthly", "total_electricity_generation", "06")
    put("q1138", "wind_share_pct_2026", 100 * w["2026"] / t["2026"]); put("q1138", "wind_share_pct_2025", 100 * w["2025"] / t["2025"])
    n = ytd_var("statfi_finland_electricity_monthly", "nuclear_power", "06"); put("q1138", "nuclear_mwh_2026", n["2026"])


def q1139():
    w = ytd_var("scb_sweden_electricity_monthly", "wind", "08")
    series_put("q1139", w, "wind_mwh")
    h = ytd_var("scb_sweden_electricity_monthly", "hydro_power", "08"); n = ytd_var("scb_sweden_electricity_monthly", "nuclear_power", "08")
    put("q1139", "hydro_mwh_2026", h["2026"]); put("q1139", "nuclear_mwh_2026", n["2026"])
    put("q1139", "wind_over_nuclear_pct_2026", 100 * w["2026"] / n["2026"])


def q1140():
    x = ytd_var("ssb_norway_electricity_monthly", "export", "09"); i = ytd_var("ssb_norway_electricity_monthly", "import", "09")
    net = {y: x[y] - i[y] for y in x if y in i}
    series_put("q1140", net, "net_export_mwh")
    put("q1140", "export_mwh_2026", x["2026"]); put("q1140", "import_mwh_2026", i["2026"])
    put("q1140", "export_mwh_2025", x["2025"]); put("q1140", "import_mwh_2025", i["2025"])
    g = ytd_var("ssb_norway_electricity_monthly", "total_electricity_generation", "09")
    put("q1140", "net_export_share_of_generation_pct_2026", 100 * net["2026"] / g["2026"])
    put("q1140", "years_net_importer", sum(1 for y in net if net[y] < 0))
    for v in ("hydro_power_generation", "gross_electricity_consumption", "total_electricity_generation"):
        z = ytd_var("ssb_norway_electricity_monthly", v, "09")
        put("q1140", f"{v}_mwh_2026", z["2026"]); put("q1140", f"{v}_mwh_2025", z["2025"]); put("q1140", f"{v}_change_pct", pct(z["2026"], z["2025"]))


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1121, 1141)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBG.json")
    r1 = {a_["id"]: a_ for a_ in json.load(open(p, encoding="utf-8"))["answers"]} if os.path.exists(p) else {}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1.get(q, {}).get("figures", {}).get(k)
            n_ += 1
            if isinstance(v, (str, bool)):
                ok_ = e_ == v
            else:
                ok_ = e_ is not None and not isinstance(e_, (str, bool)) and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_bg.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
