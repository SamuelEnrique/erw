"""Chain 920, Part BB, route 1: answer the twenty questions of questions_bb.md (q1021 to q1040) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1021.csv to q1040.csv,
their .py and .do files, and answersBB.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bb.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1021, 1041)]

def _verdicts():
    """Each table's ERW verdict: the last column of docs/licenses.md's table headed | Table | Publishers | Verdict today |."""
    import re
    v, on = {}, False
    for l in open(os.path.join(HERE, "..", "..", "..", "licenses.md"), encoding="utf-8"):
        if l.startswith("| Table | Publishers | Verdict today |"):
            assert l.rstrip().endswith("| ERW verdict |"), l
            on = True
            continue
        if on and not l.startswith("|"):
            break
        m = re.match(r"\| `([a-z0-9_]+)` \|", l) if on else None
        if m:
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            assert len(c) == 9 and m.group(1) not in v, l[:80]
            v[m.group(1)] = c[-1]
    assert len(v) > 100, len(v)
    return v


VERDICT = _verdicts()


def read(table, usecols=None, chunks=False):
    """B.read, for a table whose ERW verdict is public; any other table stops the build."""
    if VERDICT.get(table) != "public":
        raise SystemExit(f"refused: the ERW verdict of {table} in docs/licenses.md is {VERDICT.get(table, 'not listed')!r}, not public")
    return B.read(table, usecols=usecols, chunks=chunks)

ET = "America/New_York"
STATES = ['AK', 'AL', 'AR', 'AZ', 'CA', 'CO', 'CT', 'DC', 'DE', 'FL', 'GA', 'HI', 'IA', 'ID', 'IL', 'IN', 'KS', 'KY', 'LA', 'MA', 'MD', 'ME', 'MI', 'MN', 'MO', 'MS',
          'MT', 'NC', 'ND', 'NE', 'NH', 'NJ', 'NM', 'NV', 'NY', 'OH', 'OK', 'OR', 'PA', 'RI', 'SC', 'SD', 'TN', 'TX', 'UT', 'VA', 'VT', 'WA', 'WI', 'WV', 'WY']


def row(table, entity, variable, ts, value, role, label=""):
    return {"table": table, "entity": entity, "variable": variable, "ts_utc": ts, "value": float(value), "role": role, "label": str(label)}


YRS = ("2025", "2026")
COAL = ("BIT", "SUB", "LIG", "RC", "WC", "ANT", "SGC")
EU27 = ("AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL",
        "PL", "PT", "RO", "SE", "SI", "SK")


def main():
    import calendar
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def pc(a, b):
        return float(100 * (a / b - 1))

    def ysum(s, mm):
        z = s[s.index.str[5:7].astype(int) <= mm]
        g = z.groupby(z.index.str[:4]).agg(["count", "sum"])
        g = g[g["count"] == mm]["sum"]
        return {y: float(v) for y, v in g.items()}

    def rank(d, y, high=True):
        order = sorted(d, key=lambda k: (-d[k], k) if high else (d[k], k))
        return order.index(y) + 1, order[0]

    def years_(q, f, d, key):
        for y in sorted(d):
            set_(q, f, f"{key}_{y}", d[y])
        set_(q, f, "first_year", min(d)); set_(q, f, "years", len(d))

    def monthly(d):
        d = d.copy(); d["ym"] = d.ts_utc.str[:7]
        return d.drop_duplicates("ym", keep="last").set_index("ym").value.astype(float)

    # ================= BB1
    # ---------------- q1021
    T = "usbr_mead_powell_daily"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    al = d[(d.entity == "usbr_hydrodata:921") & (d.variable == "pool_elevation") & d.value.notna() & (d.ts_utc >= "1938")].copy()
    al["dd"] = al.ts_utc.str[:10]; al = al.drop_duplicates("dd", keep="last").set_index("dd").value.astype(float)
    d = d[(d.entity == "usbr_hydrodata:921") & (d.ts_utc.str[5:10] == "10-22") & d.value.notna()].copy(); d["y"] = d.ts_utc.str[:4]
    e = d[d.variable == "pool_elevation"].drop_duplicates("y", keep="last").set_index("y").value.astype(float).to_dict()
    s = d[d.variable == "storage"].drop_duplicates("y", keep="last").set_index("y").value.astype(float).to_dict()
    rows = []
    f = answer("q1021", "How high did Lake Mead stand on 22 October 2026, the newest day held, against the same day of each year held?", "", [], rows, [T],
               "The Bureau of Reclamation's pool elevation of Lake Mead (feet above sea level) on 22 October of each year from 1935; storage beside.")
    years_("q1021", f, e, "ft")
    for y in sorted(e):
        rows.append(row(T, "usbr_hydrodata:921", "pool_elevation", f"{y}-10-22T00:00:00Z", e[y], "22 October (feet)", "Lake Mead"))
    set_("q1021", f, "rank_low_2026", rank(e, "2026", high=False)[0]); set_("q1021", f, "lowest_year", rank(e, "2026", high=False)[1])
    set_("q1021", f, "highest_year", rank(e, "2026")[1]); set_("q1021", f, "change_ft", e["2026"] - e["2025"])
    set_("q1021", f, "years_lower", ",".join(sorted(y for y in e if e[y] < e["2026"])))
    set_("q1021", f, "storage_af_2026", s["2026"]); set_("q1021", f, "storage_af_2025", s["2025"]); set_("q1021", f, "storage_change_pct", pc(s["2026"], s["2025"]))
    set_("q1021", f, "ft_below_2000", e["2000"] - e["2026"])
    lo_d = min(al.index, key=lambda k: (al[k], k)); set_("q1021", f, "alldays_min_ft", float(al[lo_d])); set_("q1021", f, "alldays_min_date", lo_d)
    pre = al[al.index < "2026"]; pd_ = min(pre.index, key=lambda k: (pre[k], k)); set_("q1021", f, "pre2026_min_ft", float(pre[pd_])); set_("q1021", f, "pre2026_min_date", pd_)
    below = sorted(k for k in al.index if k >= "2026" and al[k] < pre[pd_])
    set_("q1021", f, "days_2026_below_pre2026_min", len(below)); set_("q1021", f, "first_day_below_pre2026_min", below[0]); set_("q1021", f, "ft_below_pre2026_min", float(pre[pd_] - al[lo_d]))
    rows.append(row(T, "usbr_hydrodata:921", "pool_elevation", f"{pd_}T00:00:00Z", float(pre[pd_]), "the lowest day from 1938 to 2025 (feet)", "Lake Mead"))
    # for the charts (Y45): the last day held of each month from January 2000, and each year's lowest day from 2000
    a2 = al[al.index >= "2000"]
    me = a2.groupby(a2.index.str[:7]).tail(1)
    for k, v in me.items():
        set_("q1021", f, f"monthend_ft_{k[:7]}", float(v)); set_("q1021", f, f"monthend_day_{k[:7]}", k)
        rows.append(row(T, "usbr_hydrodata:921", "pool_elevation, month end", f"{k}T00:00:00Z", float(v), "the last day held of the month (feet)", "Lake Mead"))
    for y in range(2000, 2027):
        z = a2[a2.index.str[:4] == str(y)]; k = min(z.index, key=lambda k: (z[k], k))
        set_("q1021", f, f"yearmin_ft_{y}", float(z[k])); set_("q1021", f, f"yearmin_date_{y}", k)
        rows.append(row(T, "usbr_hydrodata:921", "pool_elevation, lowest day of the year", f"{k}T00:00:00Z", float(z[k]), "the lowest day of the year (feet)", "Lake Mead"))
    A["q1021"]["sentence"] = (f"On 22 October 2026 Lake Mead stood at {f['ft_2026']:,.1f} feet, {abs(f['change_ft']):.1f} feet lower than a year before and lower than on that day "
                              f"in any of the {f['years']} years held but 1935 and 1936, as the lake was first filling; it held {abs(f['storage_change_pct']):.0f}% less water than in 2025.")
    assert f["years_lower"] == "1935,1936"

    # ---------------- q1022
    T = "noaa_region_station_hourly_2026"; T2 = "noaa_region_stations"
    st = read(T2, usecols=["node", "x_station_name", "x_region"]).drop_duplicates("node", keep="last").set_index("node")
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"], chunks=True)
    d = pd.concat([c_[(c_.variable == "temperature_f") & c_.value.notna() & (c_.ts_utc.str[:10] <= "2026-11-07")] for c_ in d])
    d["k"] = d.entity.str.split(":").str[1]; d["v"] = d.value.astype(float)
    d = d.drop_duplicates(["k", "ts_utc"], keep="last").sort_values(["k", "ts_utc"])
    prev = d.groupby("k").v.shift(1); nxt = d.groupby("k").v.shift(-1)
    spike = (d.v - prev > 15) & (d.v - nxt > 15)
    g = d[~spike]
    b = g.sort_values(["k", "v", "ts_utc"], ascending=[True, False, True]).drop_duplicates("k", keep="first").set_index("k")
    o = sorted(b.index, key=lambda k: (-b.v[k], b.ts_utc[k], k))
    rows = []
    f = answer("q1022", "What was the hottest hour of 2026, from 1 January to 7 November, at the weather stations held, and where was it?", "", [], rows, [T, T2],
               "In part: NOAA's hourly temperature at the 215 stations the ERW chose for EIA's regions, 1 January to 7 November 2026 (UTC); a reading more "
               "than 15 degrees above both the hour before and the hour after is a spike and is not counted.")
    set_("q1022", f, "stations", int(len(b))); set_("q1022", f, "spikes_left_out", int(spike.sum()))
    for i, k in enumerate(o[:5]):
        nm_ = st.x_station_name.get(k, "not named"); rg = st.x_region.get(k, "")
        set_("q1022", f, f"top{i + 1}_station", k); set_("q1022", f, f"top{i + 1}_f", float(b.v[k])); set_("q1022", f, f"top{i + 1}_ts", b.ts_utc[k])
        set_("q1022", f, f"top{i + 1}_name", nm_); set_("q1022", f, f"top{i + 1}_region", rg)
        rows.append(row(T, f"noaa:{k}", "temperature_f", b.ts_utc[k], float(b.v[k]), "the hottest hour held (degrees F)", nm_))
    set_("q1022", f, "stations_100f_or_more", int((b.v >= 100).sum()))
    A["q1022"]["sentence"] = (f"In part: the hottest hour held from 1 January to 7 November 2026 was {f['top1_f']:.1f} degrees F at Phoenix Sky Harbor, at 23:00 UTC on 24 July "
                              f"(4 pm in Phoenix); Las Vegas reached {f['top2_f']:.1f} on 1 August. {f['stations_100f_or_more']} of the {f['stations']} stations reached 100 degrees.")
    assert f["top1_name"].startswith("PHOENIX") and f["top1_ts"] == "2026-07-24T23:00:00Z" and f["top2_name"].startswith("MCCARRAN")

    # ---------------- q1023, q1024
    T = "eia930_ba_wind_solar_hourly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"], chunks=True)
    d = pd.concat([c_[c_.value.notna() & c_.ts_utc.str[:4].isin(YRS) & (c_.ts_utc.str[5:10] <= "11-30")] for c_ in d])
    d["v"] = d.value.astype(float); d["y"] = d.ts_utc.str[:4]; d["md"] = d.ts_utc.str[5:]
    for q, var, word, question in (
            ("q1023", "net_generation_wind_mw", "wind", "Which American grid made the most more electricity from the wind from 1 January to 30 November 2026 than in the same span of 2025?"),
            ("q1024", "net_generation_solar_mw", "sun", "Which American grid made the most more electricity from the sun from 1 January to 30 November 2026 than in the same span of 2025?")):
        z = d[d.variable == var].drop_duplicates(["entity", "ts_utc"], keep="last")
        rows = []
        f = answer(q, question, "", [], rows, [T],
                   f"In part: EIA-930's hourly net generation from the {word} of each grid (MWh), 1 January to 30 November (UTC), summed over the hours held in both "
                   "years; a grid holding fewer than nine in ten of the span's hours in both years is left out.")
        tot = {}
        for e_, w in z.groupby("entity"):
            both = set(w[w.y == "2025"].md) & set(w[w.y == "2026"].md)
            if len(both) < 0.9 * 8016:
                continue
            ww = w[w.md.isin(both)]
            tot[e_] = {y: float(ww[ww.y == y].v.sum()) for y in YRS}
            k = e_.split(":")[1]
            set_(q, f, f"{k}_mwh_2025", tot[e_]["2025"]); set_(q, f, f"{k}_mwh_2026", tot[e_]["2026"]); set_(q, f, f"{k}_hours", len(both))
            for y in YRS:
                rows.append(row(T, e_, var + ", sum", f"{y}-01-01T00:00:00Z", tot[e_][y], "1 January to 30 November, hours held in both years (MWh)", k))
        ch = {e_: tot[e_]["2026"] - tot[e_]["2025"] for e_ in tot}
        t_ = max(ch, key=lambda e_: (ch[e_], e_)); l_ = min(ch, key=lambda e_: (ch[e_], e_))
        set_(q, f, "grids", len(tot)); set_(q, f, "top_add", t_.split(":")[1]); set_(q, f, "top_add_mwh", ch[t_]); set_(q, f, "top_add_pct", pc(tot[t_]["2026"], tot[t_]["2025"]))
        set_(q, f, "top_fall", l_.split(":")[1]); set_(q, f, "top_fall_mwh", ch[l_])
        set_(q, f, "all_mwh_2025", sum(v["2025"] for v in tot.values())); set_(q, f, "all_mwh_2026", sum(v["2026"] for v in tot.values()))
        set_(q, f, "all_change_pct", pc(f["all_mwh_2026"], f["all_mwh_2025"]))
        o = sorted(ch, key=lambda e_: (-ch[e_], e_)); set_(q, f, "second_add", o[1].split(":")[1]); set_(q, f, "second_add_mwh", ch[o[1]])
    f = A["q1023"]["figures"]
    A["q1023"]["sentence"] = (f"In part: the central plains grid (SPP) made the most more power from the wind, {f['top_add_mwh'] / 1e6:.1f} TWh more from 1 January to 30 November 2026 "
                              f"than in the same hours of 2025 ({f['top_add_pct']:.1f}%), then Texas (ERCOT, {f['second_add_mwh'] / 1e6:.1f} TWh); the {f['grids']} grids together "
                              f"made {f['all_change_pct']:.1f}% more.")
    assert (f["top_add"], f["second_add"]) == ("SWPP", "ERCO")
    f = A["q1024"]["figures"]
    A["q1024"]["sentence"] = (f"In part: Texas's grid (ERCOT) made the most more power from the sun, {f['top_add_mwh'] / 1e6:.1f} TWh more from 1 January to 30 November 2026 "
                              f"than in the same hours of 2025 ({f['top_add_pct']:.0f}%), just ahead of MISO ({f['second_add_mwh'] / 1e6:.1f} TWh); the {f['grids']} grids together "
                              f"made {f['all_change_pct']:.0f}% more.")
    assert (f["top_add"], f["second_add"]) == ("ERCO", "MISO")

    # ---------------- q1025
    T = "ercot_as_prices"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d.variable == "mcpc_dam") & d.value.notna() & (d.ts_utc.str[5:7] <= "10")].copy()
    d["p"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]; d["v"] = d.value.astype(float)
    g = d.groupby(["p", "y"]).v.agg(["sum", "count"])
    rows = []
    f = answer("q1025", "What did Texas's grid pay on average for its reserves from January to October 2026, against the same months of each year held?", "", [], rows, [T],
               "In part: ERCOT's day-ahead clearing price of each reserve product (dollars per MW an hour), the simple mean of the hours of January to "
               "October of each year from 2018 (ECRS from 2023).")
    prods = sorted(d.p.unique())
    for p_ in prods:
        m = {y: float(g.loc[(p_, y), "sum"] / g.loc[(p_, y), "count"]) for y in sorted(g.loc[p_].index)}
        for y in sorted(m):
            set_("q1025", f, f"{p_}_usd_{y}", m[y]); set_("q1025", f, f"{p_}_hours_{y}", int(g.loc[(p_, y), "count"]))
            rows.append(row(T, f"ercot:{p_}", "mcpc_dam, mean", f"{y}-01-01T00:00:00Z", m[y], "January to October (USD per MW-hour)", p_))
        set_("q1025", f, f"{p_}_rank_2026", rank(m, "2026")[0]); set_("q1025", f, f"{p_}_max_year", rank(m, "2026")[1]); set_("q1025", f, f"{p_}_change_pct", pc(m["2026"], m["2025"]))
    set_("q1025", f, "products", ",".join(prods))
    A["q1025"]["sentence"] = (f"In part (the simple mean of the hours): from January to October 2026 Texas's grid paid ${f['RRS_usd_2026']:.2f} per MW an hour for its responsive "
                              f"reserves, {abs(f['RRS_change_pct']):.0f}% less than in 2025 and the least of the nine years held, against ${f['RRS_usd_2018']:.2f} in 2018; "
                              f"regulation up and down were also the cheapest held.")
    assert f["RRS_rank_2026"] == 9 and f["REGUP_rank_2026"] == 9 and f["REGDN_rank_2026"] == 9

    # ================= BB2
    # ---------------- q1026
    T = "eia860_generator_owners"; T2 = "eia860m_operating_generators"
    gcap = read(T2, usecols=["plant_id", "generator_id", "nameplate_mw", "capacity_mw"]).astype(str)
    gcap["mw"] = [float(a_ if a_ not in ("", "nan") else (b_ if b_ not in ("", "nan") else 0)) for a_, b_ in zip(gcap.nameplate_mw, gcap.capacity_mw)]
    gcap = gcap.drop_duplicates(["plant_id", "generator_id"], keep="last").set_index(["plant_id", "generator_id"]).mw
    d = read(T, usecols=["name", "x_eia_status", "x_plant_code", "x_generator_id", "x_percent_owned"]).astype(str)
    d = d[d.x_eia_status == "OP"].copy()
    key = list(zip(d.x_plant_code, d.x_generator_id))
    d["cap"] = [gcap.get(k) for k in key]
    miss = int(d.cap.isna().sum()); d = d[d.cap.notna()].copy()
    d["own"] = d.cap.astype(float) * pd.to_numeric(d.x_percent_owned, errors="coerce").fillna(0.0)
    own = d.groupby("name").own.sum(); gens = d.groupby("name").size()
    o = sorted(own.index, key=lambda k: (-own[k], k))
    rows = []
    f = answer("q1026", "In EIA's list of generator owners of October 2026, which company owns the most generating capacity, and how much?", "", [], rows, [T, T2],
               "In part: EIA-860's ownership sheet (2025) lists only generators not wholly owned by their operator, so this ranks owners of shared and "
               "third-party-owned generators; capacity is each operating generator's nameplate (EIA-860M) times the share owned.")
    set_("q1026", f, "rows_operating", int(len(key))); set_("q1026", f, "rows_unmatched", miss); set_("q1026", f, "owners", int(len(own))); set_("q1026", f, "owned_mw_all", float(own.sum()))
    for i, k in enumerate(o[:5]):
        set_("q1026", f, f"top{i + 1}", k); set_("q1026", f, f"top{i + 1}_mw", float(own[k])); set_("q1026", f, f"top{i + 1}_generators", int(gens[k]))
        rows.append(row(T, f"eia860_owner:{k}", "owned nameplate MW", "2025-01-01T00:00:00Z", float(own[k]), "operating generators, share owned (MW)", k))
    A["q1026"]["sentence"] = (f"In part (only generators not wholly owned by their operator): Constellation Nuclear owns the most, {f['top1_mw']:,.0f} MW in {f['top1_generators']} "
                              f"generators, then Georgia Power ({f['top2_mw']:,.0f} MW) and Oglethorpe Power ({f['top3_mw']:,.0f} MW).")
    assert (f["top1"], f["top2"], f["top3"]) == ("Constellation Nuclear", "Georgia Power Co", "Oglethorpe Power Corporation")

    # ---------------- q1027
    T = "nrc_power_reactors"
    d = read(T, usecols=["entity_id", "name", "status", "x_license_expires", "x_subsequent_renewal"]).astype(str).replace("nan", "")
    d = d[d.status == "operating"]
    ex = d[d.x_license_expires != ""].set_index("entity_id").x_license_expires.to_dict(); nm = d.set_index("entity_id").name.to_dict()
    o = sorted(ex, key=lambda k: (ex[k], k))
    rows = []
    f = answer("q1027", "In the NRC's list of power reactors of October 2026, which reactor's operating licence ends soonest, and how many end before 2035?", "", [], rows, [T, "nrc_license_actions"],
               "In part: the NRC's list of operating power reactors (retrieved 23 October 2026), each licence's expiry as the list gives it, from the NRC's "
               "dataset of 2022; the renewals issued since, from the NRC's list of renewed licences (round Y52's readers found the fault).")
    set_("q1027", f, "reactors", int(len(d))); set_("q1027", f, "with_expiry", len(ex)); set_("q1027", f, "subsequent_renewals", int((d.x_subsequent_renewal != "").sum()))
    for i, k in enumerate(o[:5]):
        set_("q1027", f, f"soonest{i + 1}", nm[k]); set_("q1027", f, f"soonest{i + 1}_date", ex[k])
        rows.append(row(T, k, "license_expires", f"{ex[k]}T00:00:00Z", float((pd.Timestamp(ex[k]) - pd.Timestamp("2026-10-23")).days), "days from 23 October 2026 to the licence's expiry", nm[k]))
    set_("q1027", f, "expiring_before_2035", sum(1 for k in ex if ex[k] < "2035-01-01")); set_("q1027", f, "expired_by_2026_10", sum(1 for k in ex if ex[k] < "2026-10-23"))
    set_("q1027", f, "latest_expiry", max(ex.values()))
    # round Y52's fault: the list's dates come from the NRC's dataset of 2022; the renewals issued since, for the four whose date has passed
    T2 = "nrc_license_actions"
    REN = {"Diablo Canyon 1": "Diablo Canyon 1 & 2", "Diablo Canyon 2": "Diablo Canyon 1 & 2", "Perry 1": "Perry Nuclear Power Plant, Unit 1", "Clinton": "Clinton Power Station, Unit 1"}
    la = read(T2, usecols=["event_type", "status", "event_date", "x_plant", "x_extended_operation"]).astype(str)
    la = la[(la.event_type == "license_renewal") & (la.status == "issued")]
    set_("q1027", f, "renewals_issued_since_2023", int((la.event_date >= "2023-01-01").sum()))
    iss = la.drop_duplicates("x_plant", keep="last").set_index("x_plant")
    for i in range(1, 5):
        k = f[f"soonest{i}"]; x = iss.loc[REN[k]]
        set_("q1027", f, f"soonest{i}_renewal_issued", x.event_date); set_("q1027", f, f"soonest{i}_renewed_to", x.x_extended_operation)
        rows.append(row(T2, f"nrc:renewal:{REN[k]}", "license_renewal issued", f"{x.event_date}T00:00:00Z", 1.0, "renewal issued (1 = issued)", k))
    A["q1027"]["sentence"] = (f"In part: the NRC's list gives the licence dates of its 2022 dataset, so 30 of its {f['reactors']} reactors appear to end before 2035, and four "
                              f"(Diablo Canyon 1 and 2, Perry 1, Clinton) show dates already passed; but all four were renewed since, Perry on {f['soonest3_renewal_issued']}, "
                              f"Clinton on {f['soonest4_renewal_issued']} and Diablo Canyon on {f['soonest1_renewal_issued']}, so the list's dates are out of date.")
    assert f["expired_by_2026_10"] == 4

    # ---------------- q1028
    T = "egrid_power_plants"
    d = read(T, usecols=["name", "state", "primary_fuel", "co2_tons", "net_generation_mwh", "data_year"])
    d = d[d.co2_tons.notna()].copy(); d["c"] = d.co2_tons.astype(float); d["g"] = pd.to_numeric(d.net_generation_mwh, errors="coerce").fillna(0.0)
    d = d.sort_values(["c", "name"], ascending=[False, True]); tot = float(d.c.sum())
    rows = []
    f = answer("q1028", "Which American power plant gave off the most carbon dioxide in eGRID's newest year, and how much?", "", [], rows, [T],
               "In part: EPA's eGRID2023, each plant's carbon dioxide (short tons) in 2023, the newest year eGRID holds.")
    set_("q1028", f, "data_year", str(d.data_year.iloc[0])); set_("q1028", f, "plants", int(len(d))); set_("q1028", f, "all_co2_tons", tot)
    for i in range(5):
        x = d.iloc[i]
        set_("q1028", f, f"top{i + 1}", x["name"]); set_("q1028", f, f"top{i + 1}_state", x.state); set_("q1028", f, f"top{i + 1}_fuel", x.primary_fuel)
        set_("q1028", f, f"top{i + 1}_co2_tons", float(x.c)); set_("q1028", f, f"top{i + 1}_mwh", float(x.g)); set_("q1028", f, f"top{i + 1}_share_pct", 100 * float(x.c) / tot)
        rows.append(row(T, f"egrid:{x['name']}", "co2_tons", "2023-01-01T00:00:00Z", float(x.c), "2023 (short tons)", f"{x['name']}, {x.state}"))
    set_("q1028", f, "top10_share_pct", 100 * float(d.c.iloc[:10].sum()) / tot)
    A["q1028"]["sentence"] = (f"In part (2023, eGRID's newest year): the James H. Miller Jr. coal plant in Alabama gave off the most carbon dioxide, {f['top1_co2_tons'] / 1e6:.1f} million "
                              f"tons, {f['top1_share_pct']:.1f}% of all the plants' {f['all_co2_tons'] / 1e9:.2f} billion; the ten largest emitters gave off {f['top10_share_pct']:.1f}%.")
    assert f["top1"] == "James H Miller Jr"

    # ---------------- q1029
    T = "eia860_boilers"; T2 = "eia860_emission_controls"
    d = read(T, usecols=["x_boiler_status", "x_primary_fuel_1", "x_mercury_control_ids", "x_mercury_control_existing_strategy_1", "x_plant_code"]).astype(str).replace("nan", "")
    d = d[(d.x_boiler_status.str.upper() == "OP") & d.x_primary_fuel_1.isin(COAL)]
    hg = (d.x_mercury_control_ids != "") | (d.x_mercury_control_existing_strategy_1 != "")
    c2 = read(T2, usecols=["x_status", "x_mercury_control_id", "x_equipment_type"]).astype(str).replace("nan", "")
    c2 = c2[(c2.x_status == "OP") & (c2.x_mercury_control_id != "")]
    rows = []
    f = answer("q1029", "In EIA's list of emission controls of October 2026, how many coal-burning units have equipment to capture mercury?", "", [], rows, [T, T2],
               "In part: EIA-860 (2025): the operating boilers whose first fuel is coal that list mercury control equipment or an existing mercury "
               "strategy; the mercury equipment in service beside.")
    set_("q1029", f, "coal_boilers_operating", int(len(d))); set_("q1029", f, "coal_boilers_with_mercury", int(hg.sum())); set_("q1029", f, "coal_boilers_without_mercury", int((~hg).sum()))
    set_("q1029", f, "share_with_pct", 100 * float(hg.sum()) / len(d)); set_("q1029", f, "plants_with", int(d[hg].x_plant_code.nunique()))
    set_("q1029", f, "mercury_equipment_operating", int(len(c2)))
    for k, v in c2.groupby("x_equipment_type").size().items():
        set_("q1029", f, f"equipment_{k}", int(v))
    rows.append(row(T, "eia860:boilers:coal", "operating, with mercury control", "2025-01-01T00:00:00Z", int(hg.sum()), "boilers", "coal"))
    rows.append(row(T, "eia860:boilers:coal", "operating, without", "2025-01-01T00:00:00Z", int((~hg).sum()), "boilers", "coal"))
    A["q1029"]["sentence"] = (f"In part: {f['coal_boilers_with_mercury']} of the {f['coal_boilers_operating']} operating coal boilers in EIA-860 (2025) list equipment or a strategy "
                              f"to capture mercury ({f['share_with_pct']:.0f}%), at {f['plants_with']} plants; {f['coal_boilers_without_mercury']} list none.")

    # ---------------- q1030
    T = "epa_lmop_landfill_projects"
    d = read(T, usecols=["entity_id", "project_start_date", "capacity_mw"]).astype(str).replace("nan", "")
    d["pid"] = [x.split(":")[2] if x.count(":") >= 2 else "" for x in d.entity_id]
    d = d[(d.pid != "") & (d.project_start_date != "")].drop_duplicates("pid", keep="first").copy()
    d["y"] = d.project_start_date.str[:4]; d["mw"] = pd.to_numeric(d.capacity_mw, errors="coerce").fillna(0.0)
    c = d.groupby("y").size(); m = d.groupby("y").mw.sum()
    yy = sorted(y for y in c.index if y.isdigit())
    rows = []
    f = answer("q1030", "How many landfill gas projects started in 2025, against each year held, in EPA's list of October 2026?", "", [], rows, [T],
               "In part: EPA's LMOP file was last modified in September 2024, so a project dated 2025 or later is one planned then; projects by the year each "
               "started (or was to start), each project once.")
    set_("q1030", f, "projects_dated", int(len(d))); set_("q1030", f, "newest_year", yy[-1]); set_("q1030", f, "first_year", yy[0])
    for y in yy:
        if y >= "2000":
            set_("q1030", f, f"started_{y}", int(c[y])); set_("q1030", f, f"mw_{y}", float(m[y]))
            rows.append(row(T, "lmop:projects", "started", f"{y}-01-01T00:00:00Z", int(c[y]), "projects", y))
    set_("q1030", f, "most_year", max(yy, key=lambda y: (c[y], y))); set_("q1030", f, "most_count", int(max(c[y] for y in yy)))
    set_("q1030", f, "held_2025", int(c.get("2025", 0)))
    A["q1030"]["sentence"] = (f"In part (EPA's file of September 2024): {f['held_2025']} landfill gas projects were dated to start in 2025, plans when the file was written; the most "
                              f"to start in one year was {f['most_count']}, in {f['most_year']}.")

    # ---------------- q1031
    T = "eia_biofuel_plants"
    d = read(T, usecols=["x_year", "x_fuel", "x_capacity_mmgal_per_year"]).astype(str)
    d["c"] = pd.to_numeric(d.x_capacity_mmgal_per_year, errors="coerce")
    n = d.groupby(["x_year", "x_fuel"]).size(); cap = d.groupby(["x_year", "x_fuel"]).c.sum(); un = d[d.c.isna()].groupby(["x_year", "x_fuel"]).size()
    rows = []
    f = answer("q1031", "In EIA's list of biofuel plants of October 2026, how much renewable diesel can the plants make, against ethanol and biodiesel?", "", [], rows, [T],
               "EIA's biofuel capacity lists of 2025 and 2026 (million gallons a year); renewable diesel is counted with the other biofuels EIA lists beside it.")
    for (y, f_), v in cap.items():
        set_("q1031", f, f"{f_}_mmgal_{y}", float(v)); set_("q1031", f, f"{f_}_plants_{y}", int(n[(y, f_)])); set_("q1031", f, f"{f_}_plants_unnumbered_{y}", int(un.get((y, f_), 0)))
        rows.append(row(T, f"eia_biofuel:{f_}", "capacity", f"{y}-01-01T00:00:00Z", float(v), "million gallons a year", f_))
    t6 = float(cap.loc["2026"].sum())
    set_("q1031", f, "renewable_share_2026_pct", 100 * float(cap[("2026", "renewable_diesel_and_other")]) / t6)
    set_("q1031", f, "renewable_change_pct", pc(cap[("2026", "renewable_diesel_and_other")], cap[("2025", "renewable_diesel_and_other")]))
    set_("q1031", f, "renewable_per_plant_2026", float(cap[("2026", "renewable_diesel_and_other")]) / int(n[("2026", "renewable_diesel_and_other")]))
    set_("q1031", f, "ethanol_per_plant_2026", float(cap[("2026", "ethanol")]) / int(n[("2026", "ethanol")]))
    A["q1031"]["sentence"] = (f"In EIA's 2026 list, {f['renewable_diesel_and_other_plants_2026']} renewable diesel and other biofuel plants can make {f['renewable_diesel_and_other_mmgal_2026']:,.0f} "
                              f"million gallons a year, {f['renewable_change_pct']:.1f}% more than in 2025 and {f['renewable_share_2026_pct']:.0f}% of all biofuel capacity; "
                              f"{f['ethanol_plants_2026']} ethanol plants can make {f['ethanol_mmgal_2026']:,.0f} million, and biodiesel plants {f['biodiesel_mmgal_2026']:,.0f}.")

    # ---------------- q1032
    T = "boem_offshore_platforms"
    d = read(T, usecols=["x_removal_date", "x_install_date"]).astype(str).replace("nan", "")
    rem = d[d.x_removal_date != ""].x_removal_date.str[:4].value_counts(); ins = d[d.x_install_date != ""].x_install_date.str[:4].value_counts()
    rows = []
    f = answer("q1032", "How many oil and gas platforms were removed from the Gulf in 2025, against each year held, in BOEM's list of October 2026?", "", [], rows, [T],
               "BOEM's list of offshore structures (October 2026), each counted in the year of its removal date; structures of every kind.")
    set_("q1032", f, "structures", int(len(d))); set_("q1032", f, "standing", int((d.x_removal_date == "").sum()))
    yy = sorted(rem.index)
    for y in yy:
        if y >= "2000":
            set_("q1032", f, f"removed_{y}", int(rem[y]))
            rows.append(row(T, "boem:structures", "removed", f"{y}-01-01T00:00:00Z", int(rem[y]), "structures removed", y))
    R = {y: int(rem[y]) for y in yy if y <= "2025"}
    set_("q1032", f, "first_removal_year", yy[0]); set_("q1032", f, "rank_2025", rank(R, "2025")[0]); set_("q1032", f, "max_year", rank(R, "2025")[1]); set_("q1032", f, "max_removed", max(R.values()))
    set_("q1032", f, "removed_2026_to_vintage", int(rem.get("2026", 0))); set_("q1032", f, "installed_2025", int(ins.get("2025", 0)))
    set_("q1032", f, "removed_2016_2025", sum(int(rem[str(y)]) for y in range(2016, 2026)))
    A["q1032"]["sentence"] = (f"BOEM's list shows {f['removed_2025']} structures removed from the Gulf in 2025, against {f['max_removed']} in {f['max_year']}, the most of any year, "
                              f"and {f['installed_2025']} installed; {f['standing']:,} of its {f['structures']:,} structures still stand.")

    # ================= BB3
    # ---------------- q1033
    T = "eia_gas_storage_type_monthly"
    d = read(T, usecols=["variable", "ts_utc", "value"])
    d = d[(d.ts_utc.str[5:7] == "07") & d.value.notna()].copy(); d["y"] = d.ts_utc.str[:4]
    m = d[d.variable == "salt_working_gas"].drop_duplicates("y", keep="last").set_index("y").value.astype(float).to_dict()
    a = d[d.variable == "all_working_gas"].drop_duplicates("y", keep="last").set_index("y").value.astype(float).to_dict()
    rows = []
    f = answer("q1033", "How much natural gas did America's salt caverns hold at the end of July 2026, against the end of July of each year held?", "", [], rows, [T],
               "EIA's working gas in salt caverns (MMcf) at the end of July of each year from 1994; their share of all working gas beside.")
    years_("q1033", f, m, "mmcf")
    for y in sorted(m):
        rows.append(row(T, "eia_gas_storage_type:salt", "salt_working_gas", f"{y}-07-01T00:00:00Z", m[y], "end of July (MMcf)", y))
        if y in a:
            set_("q1033", f, f"share_pct_{y}", 100 * m[y] / a[y])
    set_("q1033", f, "rank_2026", rank(m, "2026")[0]); set_("q1033", f, "max_year", rank(m, "2026")[1]); set_("q1033", f, "change_pct", pc(m["2026"], m["2025"]))
    A["q1033"]["sentence"] = (f"America's salt caverns held {f['mmcf_2026'] / 1e3:.0f} billion cubic feet of working gas at the end of July 2026, {abs(f['change_pct']):.1f}% less than a year "
                              f"before and the {f['rank_2026']}th most of the {f['years']} years held (the most in {f['max_year']}); {f['share_pct_2026']:.1f}% of all working gas.")

    # ---------------- q1034
    T = "gas_balance_weekly"
    d = read(T, usecols=["variable", "ts_utc", "value"])
    m = monthly(d[(d.variable == "power_burn") & d.value.notna()])
    s = {y: float(m[f"{y}-06"] + m[f"{y}-07"]) for y in sorted({k[:4] for k in m.index}) if f"{y}-06" in m.index and f"{y}-07" in m.index}
    rows = []
    f = answer("q1034", "How much natural gas did America's power plants burn in the weeks of June to August 2026, against the same weeks of each year held?", "", [], rows, [T],
               "In part: the ERW's gas balance holds the power burn by month, to July 2026, so June and July of each year from 2001 (MMcf).")
    years_("q1034", f, s, "mmcf_jun_jul")
    for y in sorted(s):
        rows.append(row(T, "gas_balance:US", "power_burn, sum", f"{y}-06-01T00:00:00Z", s[y], "June and July (MMcf)", y))
    set_("q1034", f, "last_month", m.index.max()); set_("q1034", f, "rank_2026", rank(s, "2026")[0]); set_("q1034", f, "max_year", rank(s, "2026")[1]); set_("q1034", f, "change_pct", pc(s["2026"], s["2025"]))
    set_("q1034", f, "bcf_d_2026", s["2026"] / 61 / 1e3); set_("q1034", f, "jul_2026_mmcf", float(m["2026-07"]))
    J = {y: float(m[f"{y}-07"]) for y in s}; set_("q1034", f, "jul_rank_2026", rank(J, "2026")[0]); set_("q1034", f, "jul_max_year", rank(J, "2026")[1])
    M = {k: float(v) for k, v in m.items()}
    set_("q1034", f, "months_held", len(M)); set_("q1034", f, "first_month", min(M)); set_("q1034", f, "jul_2026_rank_all_months", rank(M, "2026-07")[0])
    o = sorted((k for k in M if k != "2026-07"), key=lambda k: (-M[k], k)); set_("q1034", f, "next_month", o[0]); set_("q1034", f, "next_month_mmcf", M[o[0]])
    set_("q1034", f, "jul_2026_vs_next_pct", pc(M["2026-07"], M[o[0]])); set_("q1034", f, "jul_2026_bcf_d", M["2026-07"] / 31 / 1e3); set_("q1034", f, "jul_2025_mmcf", M["2025-07"])
    set_("q1034", f, "jul_2026_vs_2025_pct", pc(M["2026-07"], M["2025-07"])); set_("q1034", f, "jul_2001_mmcf", M["2001-07"]); set_("q1034", f, "jul_2026_vs_2001_pct", pc(M["2026-07"], M["2001-07"]))
    for k in ("2001-07", "2024-07", "2025-07", "2026-07"):
        rows.append(row(T, "gas_balance:US", "power_burn", f"{k}-01T00:00:00Z", M[k], "the month (MMcf)", k))
    A["q1034"]["sentence"] = (f"In part (June and July, the months held): America's power plants burned {f['bcf_d_2026']:.1f} billion cubic feet of gas a day in June and July 2026, "
                              f"{f['change_pct']:.1f}% more than in 2025 and second only to 2024; July 2026, {f['jul_2026_mmcf'] / 1e6:.2f} trillion cubic feet, was the most of any July held.")
    assert f["max_year"] == "2024" and f["jul_max_year"] == "2026"

    # ---------------- q1035
    T = "eia_crude_first_purchase_prices"
    nm = {"eia:F002038__3": "North Dakota", "eia:F003048__3": "Texas", "eia:F003022__3": "Louisiana", "eia:F003035__3": "New Mexico", "eia:F003075793": "Mars Blend"}
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"]); d = d[d.value.notna()]
    rows = []
    f = answer("q1035", "In which state did crude oil fetch the least at its first sale from January to September 2026, and how far below the country's price?", "", [], rows, [T],
               "Refused as asked: EIA's first purchase prices held are four states' (North Dakota, Texas, Louisiana, New Mexico) and the Mars blend's, "
               "not every state's, and no price for the country. The four are compared, the simple mean of January to September (dollars a barrel).")
    set_("q1035", f, "refused", "eia_crude_first_purchase_prices holds four states and one blend, not every state, and no price for the country")
    for e_ in sorted(d.entity.unique()):
        mm_ = monthly(d[d.entity == e_]); k = nm[e_]
        set_("q1035", f, f"{k}_last_month", mm_.index.max())
        z = {y: v / 9 for y, v in ysum(mm_, 9).items()}
        if "2026" in z:
            set_("q1035", f, f"{k}_usd_2026", z["2026"]); set_("q1035", f, f"{k}_usd_2025", z["2025"]); set_("q1035", f, f"{k}_change_pct", pc(z["2026"], z["2025"]))
            for y in YRS:
                rows.append(row(T, e_, "first_purchase_price, mean", f"{y}-01-01T00:00:00Z", z[y], "January to September (USD per barrel)", k))
    st4 = ["North Dakota", "Texas", "Louisiana", "New Mexico"]
    lo = min(st4, key=lambda k: (f[f"{k}_usd_2026"], k)); hi = max(st4, key=lambda k: (f[f"{k}_usd_2026"], k))
    set_("q1035", f, "cheapest_state_2026", lo); set_("q1035", f, "dearest_state_2026", hi); set_("q1035", f, "gap_usd_2026", f[f"{hi}_usd_2026"] - f[f"{lo}_usd_2026"])
    set_("q1035", f, "cheapest_below_mars_usd_2026", f["Mars Blend_usd_2026"] - f[f"{lo}_usd_2026"])
    A["q1035"]["sentence"] = (f"Refused as asked: the table holds four states and one blend, and no price for the country. Of the four, North Dakota's crude fetched the least from "
                              f"January to September 2026, ${f['North Dakota_usd_2026']:.2f} a barrel, ${f['gap_usd_2026']:.2f} below Texas's; all four rose 26% to 31% on 2025.")
    A["q1035"]["refused"] = True
    assert lo == "North Dakota" and hi == "Texas"

    # ================= BB4
    # ---------------- q1036
    T = "eurostat_solid_fuels_monthly"
    d = read(T, usecols=["variable", "ts_utc", "value", "x_geo_code", "x_siec"])
    d = d[(d.variable == "flow:GID_CAL") & d.x_siec.isin(["C0100", "C0200"]) & d.value.notna() & d.x_geo_code.isin(list(EU27) + ["EU27_2020"])].copy()
    rows = []
    f = answer("q1036", "Which country of the European Union burned the most more coal from January to September 2026 than in the same months of 2025?", "", [], rows, [T],
               "In part: Eurostat's gross inland deliveries of hard coal and of brown coal (tonnes), each apart, January to July (the newest month most "
               "countries hold), the countries holding every month; the EU27 total to June beside.")
    for siec, tag in (("C0100", "hard"), ("C0200", "brown")):
        z = {}
        for g_, w in d[(d.x_siec == siec) & (d.x_geo_code != "EU27_2020")].groupby("x_geo_code"):
            t = ysum(monthly(w), 7)
            if "2025" in t and "2026" in t:
                z[g_] = t
        ch = {g_: z[g_]["2026"] - z[g_]["2025"] for g_ in z}
        t_ = max(ch, key=lambda g_: (ch[g_], g_)); l_ = min(ch, key=lambda g_: (ch[g_], g_))
        set_("q1036", f, f"{tag}_countries", len(z)); set_("q1036", f, f"{tag}_top_add", t_); set_("q1036", f, f"{tag}_top_add_t", ch[t_]); set_("q1036", f, f"{tag}_top_add_pct", pc(z[t_]["2026"], z[t_]["2025"]))
        set_("q1036", f, f"{tag}_top_fall", l_); set_("q1036", f, f"{tag}_top_fall_t", ch[l_]); set_("q1036", f, f"{tag}_countries_up", sum(1 for g_ in ch if ch[g_] > 0))
        for g_ in sorted(z):
            set_("q1036", f, f"{tag}_{g_}_t_2025", z[g_]["2025"]); set_("q1036", f, f"{tag}_{g_}_t_2026", z[g_]["2026"])
            for y in YRS:
                rows.append(row(T, f"eurostat_sff:{g_}:{siec}", "GID_CAL, sum", f"{y}-01-01T00:00:00Z", z[g_][y], "January to July (tonnes)", g_))
        e = ysum(monthly(d[(d.x_siec == siec) & (d.x_geo_code == "EU27_2020")]), 6)
        set_("q1036", f, f"{tag}_eu27_jan_jun_t_2026", e["2026"]); set_("q1036", f, f"{tag}_eu27_jan_jun_change_pct", pc(e["2026"], e["2025"]))
    A["q1036"]["sentence"] = (f"In part (January to July, tonnes): Poland burned the most more hard coal, {f['hard_top_add_t'] / 1e6:.1f} million tonnes more than in 2025 "
                              f"({f['hard_top_add_pct']:.0f}%), and Czechia the most more brown coal ({f['brown_top_add_t'] / 1e6:.2f} million); Germany burned "
                              f"{abs(f['brown_top_fall_t']) / 1e6:.1f} million tonnes less brown coal.")
    assert (f["hard_top_add"], f["brown_top_add"], f["brown_top_fall"]) == ("PL", "CZ", "DE")

    # ---------------- q1037, q1038
    T = "eurostat_oil_monthly"
    d = read(T, usecols=["variable", "ts_utc", "value", "x_geo_code", "x_siec"])
    d = d[(d.x_geo_code == "EU27_2020") & (d.variable == "flow:GID_OBS") & d.value.notna()]
    for q, siec, key, question, what in (
            ("q1037", "O4661XR5230B", "jet_t", "How much jet fuel did the European Union use from January to September 2026, against the same months of each year held?", "kerosene-type jet fuel"),
            ("q1038", "O4671XR5220B", "diesel_t", "How much diesel did the European Union use from January to September 2026, against the same months of each year held?", "gas oil and diesel oil")):
        m = monthly(d[d.x_siec == siec]); last = m.index.max(); s = ysum(m, int(last[5:7]))
        rows = []
        f = answer(q, question, "", [], rows, [T],
                   f"In part: Eurostat's gross inland deliveries observed of {what} (without its biofuel part) in the EU27 (tonnes), January to June, the "
                   "newest month the EU total holds, of each year from 2016.")
        set_(q, f, "last_month", last); years_(q, f, s, key)
        for y in sorted(s):
            rows.append(row(T, f"eurostat_oil:EU27_2020:{siec}", "GID_OBS, sum", f"{y}-01-01T00:00:00Z", s[y], "January to June (tonnes)", y))
        set_(q, f, "rank_2026", rank(s, "2026")[0]); set_(q, f, "max_year", rank(s, "2026")[1]); set_(q, f, "min_year", rank(s, "2026", high=False)[1])
        set_(q, f, "change_pct", pc(s["2026"], s["2025"]))
    f = A["q1037"]["figures"]
    A["q1037"]["sentence"] = (f"In part (January to June, the newest months the EU total holds): the European Union took {f['jet_t_2026'] / 1e6:.1f} million tonnes of jet fuel, "
                              f"{f['change_pct']:.1f}% more than in 2025 and the most of the {f['years']} years held, since 2016.")
    assert f["max_year"] == "2026"
    f = A["q1038"]["figures"]
    A["q1038"]["sentence"] = (f"In part (January to June): the European Union took {f['diesel_t_2026'] / 1e6:.1f} million tonnes of diesel and gas oil, {abs(f['change_pct']):.1f}% less "
                              f"than in 2025 and the least of the {f['years']} years held, since 2016 (the most in {f['max_year']}).")
    assert f["min_year"] == "2026"

    # ---------------- q1039
    T = "bcrp_peru_hydrocarbons_monthly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    m = monthly(d[(d.entity == "bcrp_pe:natural_gas") & d.value.notna()]); s = ysum(m, 8)
    rows = []
    f = answer("q1039", "How much natural gas did Peru produce from January to August 2026, against the same months of each year held?", "", [], rows, [T],
               "Peru's natural gas production as BCRP gives it (million cubic feet), January to August of each year from 2000.")
    years_("q1039", f, s, "mmcf")
    for y in sorted(s):
        rows.append(row(T, "bcrp_pe:natural_gas", "production, sum", f"{y}-01-01T00:00:00Z", s[y], "January to August (MMcf)", y))
    set_("q1039", f, "rank_2026", rank(s, "2026")[0]); set_("q1039", f, "max_year", rank(s, "2026")[1]); set_("q1039", f, "change_pct", pc(s["2026"], s["2025"]))
    set_("q1039", f, "bcf_d_2026", s["2026"] / 243 / 1e3)
    A["q1039"]["sentence"] = (f"Peru produced {f['bcf_d_2026']:.2f} billion cubic feet of natural gas a day from January to August 2026, {abs(f['change_pct']):.1f}% less than in 2025 and "
                              f"the {f['rank_2026']}th most of the {f['years']} years held (the most in {f['max_year']}); 2000's was {f['mmcf_2000'] / 1e3:.1f} billion in all.")

    # ---------------- q1040
    T = "aneel_siga_plants"
    d = read(T, usecols=["x_phase", "x_fuel_origin", "x_capacity_operating_mw", "capacity_mw", "x_dataset_date"]).astype(str).replace("nan", "")
    d = d[d.x_phase == "Operação"].copy()
    d["mw"] = [float(a_ or b_ or 0) for a_, b_ in zip(d.x_capacity_operating_mw, d.capacity_mw)]
    cap = d.groupby("x_fuel_origin").mw.sum(); n = d.groupby("x_fuel_origin").size(); tot = float(cap.sum())
    rows = []
    f = answer("q1040", "In ANEEL's register of October 2026, how much of Brazil's generating capacity runs on water, against wind and the sun?", "", [], rows, [T],
               "ANEEL's register of generation (SIGA, 1 October 2026): the plants in operation, their capacity in operation (MW), by the origin of their fuel.")
    set_("q1040", f, "total_mw", tot); set_("q1040", f, "dataset_dates", ",".join(sorted(set(d.x_dataset_date.str[:10]))))
    for k in sorted(cap.index):
        set_("q1040", f, f"{k}_mw", float(cap[k])); set_("q1040", f, f"{k}_plants", int(n[k])); set_("q1040", f, f"{k}_share_pct", 100 * float(cap[k]) / tot)
        rows.append(row(T, f"aneel:{k}", "capacity in operation", "2026-10-01T00:00:00Z", float(cap[k]), "MW", k))
    set_("q1040", f, "top_source", max(cap.index, key=lambda k: (cap[k], k)))
    A["q1040"]["sentence"] = (f"In ANEEL's register of 1 October 2026, water runs {f['Hídrica_share_pct']:.0f}% of Brazil's generating capacity in operation, {f['Hídrica_mw'] / 1e3:.1f} GW; "
                              f"wind {f['Eólica_share_pct']:.0f}% and the sun {f['Solar_share_pct']:.0f}%, the sun's in {f['Solar_plants']:,} plants.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bb.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
                 f"# Careful: {a['careful']}"]
        for t in a["tables"]:
            for hh in meta[t][:3]:
                lines.append(f"# {t}: {hh[2:]}")
        import csv as _csv, io
        buf = io.StringIO()
        w_ = _csv.DictWriter(buf, fieldnames=["table", "entity", "variable", "ts_utc", "value", "role", "label"], lineterminator="\n")
        w_.writeheader()
        for r in CSVROWS[qid]:
            w_.writerow({kk: (repr(float(r[kk])) if kk == "value" else r[kk]) for kk in w_.fieldnames})
        with open(os.path.join(HERE, f"{qid}.csv"), "w", encoding="utf-8", newline="") as fh:
            fh.write("\n".join(lines) + "\n" + buf.getvalue())
        exp = {kk: (v if isinstance(v, str) else float(v)) for kk, v in B.compute(B.read_back(qid), a["spec"]).items()}
        for kk, v in exp.items():
            v0 = a["figures"][kk]
            assert (v == v0) if isinstance(v, str) else abs(v - float(v0)) <= 1e-6 * max(1, abs(v)), (qid, kk, v, v0)
        with open(os.path.join(HERE, f"{qid}.py"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(B.PY_TEMPLATE.format(qid=qid, question=a["question"], spec=json.dumps(a["spec"]), expected=json.dumps(exp, ensure_ascii=False), compute_body=B.compute_source()))
        with open(os.path.join(HERE, f"{qid}.do"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(B.do_file(qid, a["question"], a["spec"], exp, len(lines)))
    out = {"built": pd.Timestamp.now(tz="UTC").strftime("%Y-%m-%dT%H:%M:%SZ"), "tables": meta, "answers": [A[k] for k in IDS]}
    with open(os.path.join(HERE, "answersBB.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
