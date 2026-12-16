"""Chain 920, Part AZ, route 1: answer the twenty questions of questions_az.md (q981 to q1000) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q981.csv to q1000.csv,
their .py and .do files, and answersAZ.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_az.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(981, 1001)]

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
EU27 = ("AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL",
        "PL", "PT", "RO", "SE", "SI", "SK")


def main():
    import calendar
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def pc(a, b):
        return float(100 * (a / b - 1))

    def ndays(ym):
        return calendar.monthrange(int(ym[:4]), int(ym[5:7]))[1]

    def span_days(y, mm):
        return sum(ndays(f"{y}-{m:02d}") for m in range(1, mm + 1))

    def ysum(s, mm, years=None):
        """s: Series indexed by ym; the sum over months 01..mm of each year holding all of them."""
        z = s[s.index.str[5:7].astype(int) <= mm]
        g = z.groupby(z.index.str[:4]).agg(["count", "sum"])
        g = g[g["count"] == mm]["sum"]
        if years is not None:
            g = g[g.index.isin(years)]
        return {y: float(v) for y, v in g.items()}

    def yrate(s, mm):
        w = pd.Series([float(v) * ndays(k) for k, v in s.items()], index=s.index)
        t = ysum(w, mm)
        return {y: v / span_days(y, mm) for y, v in t.items()}

    def rank(d, y, high=True):
        order = sorted(d, key=lambda k: (-d[k], k) if high else (d[k], k))
        return order.index(y) + 1, order[0]

    def years_(q, f, d, key):
        for y in sorted(d):
            set_(q, f, f"{key}_{y}", d[y])
        set_(q, f, "first_year", min(d)); set_(q, f, "years", len(d))

    def monthly(T, cond, extra=()):
        d = read(T, usecols=["entity", "variable", "ts_utc", "value"] + list(extra)); d = d[cond(d) & d.value.notna()].copy()
        d["ym"] = d.ts_utc.str[:7]
        return d

    # ================= AZ1
    # ---------------- q981
    T = "scripps_co2_mlo_monthly"
    d = monthly(T, lambda d: (d.variable == "co2")); d = d[d.value > 0]
    m = d.drop_duplicates("ym", keep="last").set_index("ym").value
    s = {y: v / 9 for y, v in ysum(m, 9).items()}
    rise = {y: s[y] - s[str(int(y) - 1)] for y in s if str(int(y) - 1) in s}
    rows = []
    f = answer("q981", "By how much did the carbon dioxide in the air at Mauna Loa rise from January to September 2026, against the same months of 2025, and was that the largest rise of any year held?", "", [], rows, [T],
               "Scripps' monthly mean CO2 at Mauna Loa (ppm, not seasonally adjusted); the mean of January to September of each year holding all nine months "
               "(1959 on; 1964 lacks months), and its rise on the year before.")
    years_("q981", f, s, "ppm_jan_sep")
    for y in sorted(rise):
        set_("q981", f, f"rise_ppm_{y}", rise[y]); rows.append(row(T, "scripps:mlo", "co2, January to September mean, rise on the year before", f"{y}-01-01T00:00:00Z", rise[y], "ppm", y))
    set_("q981", f, "rise_years", len(rise)); set_("q981", f, "rise_first_year", min(rise))
    r_, top = rank(rise, "2026"); set_("q981", f, "rise_rank_2026", r_); set_("q981", f, "rise_max_year", top); set_("q981", f, "rise_max_ppm", rise[top])
    set_("q981", f, "rise_2025_rank", rank(rise, "2025")[0])
    set_("q981", f, "sep_2026_ppm", float(m["2026-09"])); set_("q981", f, "sep_2025_ppm", float(m["2025-09"])); set_("q981", f, "last_month", m.index.max())
    set_("q981", f, "mean_rise_2016_2025", sum(rise[str(y)] for y in range(2016, 2026)) / 10)
    set_("q981", f, "last_year_smaller_rise", max((y for y in rise if y < "2026" and rise[y] < rise["2026"]), default=""))
    A["q981"]["sentence"] = (f"No: from January to September 2026 the air at Mauna Loa held {f['ppm_jan_sep_2026']:.1f} ppm of carbon dioxide on average, "
                             f"{f['rise_ppm_2026']:.1f} ppm more than in the same months of 2025, the smallest rise since {f['last_year_smaller_rise']}; "
                             f"the largest of the {f['rise_years']} years compared was 2024's, {f['rise_max_ppm']:.1f} ppm.")

    # ---------------- q982
    T = "wfigs_wildfires"
    w = read(T, usecols=["event_date", "x_name", "x_state", "x_final_acres", "x_incident_size_acres"])
    w["d"] = w.event_date.astype(str).str[:10]; w = w[w.d.str[5:] <= "10-21"].copy()
    w["ac"] = pd.to_numeric(w.x_final_acres, errors="coerce").fillna(pd.to_numeric(w.x_incident_size_acres, errors="coerce")).fillna(0.0)
    w["y"] = w.d.str[:4]
    n = w.groupby("y").size(); a = w.groupby("y").ac.sum()
    rows = []
    f = answer("q982", "How many acres burned in American wildfires from 1 January to 21 October 2026, against the same span of each year held?", "", [], rows, [T],
               "In part: the table holds wildfires of 1,000 acres or more (NIFC's WFIGS incident locations), by the day each was discovered; "
               "acres are the final acres where given, else the incident size.")
    for y in sorted(a.index):
        set_("q982", f, f"fires_{y}", int(n[y])); set_("q982", f, f"acres_{y}", float(a[y]))
        rows.append(row(T, "wfigs:us", "acres of fires of 1,000 acres or more, sum", f"{y}-01-01T00:00:00Z", float(a[y]), "1 January to 21 October (acres)", y))
    A_ = {y: float(a[y]) for y in a.index}; N_ = {y: int(n[y]) for y in n.index}
    set_("q982", f, "first_year", min(A_)); set_("q982", f, "years", len(A_))
    set_("q982", f, "acres_rank_2026", rank(A_, "2026")[0]); set_("q982", f, "acres_max_year", rank(A_, "2026")[1]); set_("q982", f, "fires_rank_2026", rank(N_, "2026")[0])
    set_("q982", f, "acres_change_pct", pc(A_["2026"], A_["2025"])); set_("q982", f, "mean_acres_2015_2025", sum(A_[str(y)] for y in range(2015, 2026)) / 11)
    z = w[w.y == "2026"]; b = max(zip(z.ac, -z.index.values, z.x_name, z.x_state, z.d))
    set_("q982", f, "largest_2026", f"{b[2]} ({b[3]}, {b[4]})"); set_("q982", f, "largest_2026_acres", float(b[0]))
    st = z.groupby("x_state").ac.sum(); t_ = max(st.index, key=lambda k: (st[k], k)); set_("q982", f, "top_state_2026", t_); set_("q982", f, "top_state_2026_acres", float(st[t_]))
    A["q982"]["sentence"] = (f"In part (fires of 1,000 acres or more): {f['acres_2026'] / 1e6:.1f} million acres burned from 1 January to 21 October 2026, "
                             f"{f['acres_change_pct']:.0f}% more than the {f['acres_2025'] / 1e6:.1f} million of the same span of 2025 and the fourth most of the "
                             f"{f['years']} years held; the largest, the Morrill fire in Nebraska, burned {f['largest_2026_acres']:,.0f} acres in March.")
    assert f["acres_rank_2026"] == 4 and f["largest_2026"].startswith("Morrill (US-NE")

    # ---------------- q983
    T = "fema_disaster_declarations"
    fe = read(T, usecols=["event_date", "event_type", "x_incident_type", "x_disaster_number"])
    fe["d"] = fe.event_date.astype(str).str[:10]; fe = fe[fe.d.str[5:] <= "10-17"].copy(); fe["y"] = fe.d.str[:4]
    fe = fe.drop_duplicates(["y", "x_disaster_number"], keep="last")
    n = fe.groupby("y").size(); N_ = {y: int(v) for y, v in n.items()}
    rows = []
    f = answer("q983", "How many disasters did the federal government declare from 1 January to 17 October 2026, against the same span of each year held, and for what kind of event most?", "", [], rows, [T],
               "FEMA's declarations (major disasters, emergencies and fire management assistance), each disaster number counted once, by the day it was declared, "
               "1 January to 17 October of each year from 2015.")
    for y in sorted(N_):
        set_("q983", f, f"declarations_{y}", N_[y]); rows.append(row(T, "fema:us", "declarations", f"{y}-01-01T00:00:00Z", N_[y], "1 January to 17 October (count)", y))
    set_("q983", f, "first_year", min(N_)); set_("q983", f, "years", len(N_))
    set_("q983", f, "rank_2026", rank(N_, "2026")[0]); set_("q983", f, "max_year", rank(N_, "2026")[1])
    set_("q983", f, "change_pct", pc(N_["2026"], N_["2025"])); set_("q983", f, "mean_2015_2025", sum(N_[str(y)] for y in range(2015, 2026)) / 11)
    for y in YRS:
        z = fe[fe.y == y]
        for k, v in z.event_type.value_counts().items():
            set_("q983", f, f"type_{k}_{y}", int(v))
        ic = z.x_incident_type.value_counts(); t_ = max(ic.index, key=lambda k: (ic[k], k)); set_("q983", f, f"top_incident_{y}", t_); set_("q983", f, f"top_incident_n_{y}", int(ic[t_]))
    A["q983"]["sentence"] = (f"The federal government declared {f['declarations_2026']} disasters and emergencies from 1 January to 17 October 2026, "
                             f"{f['change_pct']:.0f}% more than the {f['declarations_2025']} of the same span of 2025 and the third most of the {f['years']} years held; "
                             f"fires drew the most ({f['top_incident_n_2026']}), and emergencies rose from {f['type_emergency_2025']} to {f['type_emergency_2026']}.")
    assert f["top_incident_2026"] == "Fire" and f["rank_2026"] == 3

    # ---------------- q984
    T = "noaa_ncei_storm_events"
    se = read(T, usecols=["event_date", "event_type", "x_deaths_direct", "x_tor_f_scale"])
    se = se[(se.event_type == "tornado") & (se.event_date.astype(str).str[5:7] <= "06")].copy(); se["y"] = se.event_date.astype(str).str[:4]
    se["dd"] = pd.to_numeric(se.x_deaths_direct, errors="coerce").fillna(0).astype(int); se["strong"] = se.x_tor_f_scale.isin(["EF3", "EF4", "EF5", "F3", "F4", "F5"])
    g = se.groupby("y").agg(n=("y", "size"), dd=("dd", "sum"), st=("strong", "sum"))
    rows = []
    f = answer("q984", "How many tornadoes did NOAA record from January to July 2026, against the same months of each year held?", "", [], rows, [T],
               "In part: NOAA's storm events end on 1 July 2026, so January to June of each year from 2015. A tornado that crosses a county "
               "line is one record in each county: the count is of NOAA's tornado records, not of tornadoes.")
    for y in g.index:
        set_("q984", f, f"records_{y}", int(g.n[y])); set_("q984", f, f"deaths_direct_{y}", int(g.dd[y])); set_("q984", f, f"ef3_plus_{y}", int(g.st[y]))
        rows.append(row(T, "noaa_storm:us", "tornado records", f"{y}-01-01T00:00:00Z", int(g.n[y]), "January to June (count)", y))
    N_ = {y: int(g.n[y]) for y in g.index}
    set_("q984", f, "first_year", min(N_)); set_("q984", f, "years", len(N_))
    set_("q984", f, "rank_2026", rank(N_, "2026")[0]); set_("q984", f, "max_year", rank(N_, "2026")[1])
    set_("q984", f, "change_pct", pc(N_["2026"], N_["2025"])); set_("q984", f, "mean_2015_2025", sum(N_[str(y)] for y in range(2015, 2026)) / 11)
    A["q984"]["sentence"] = (f"In part (January to June, the months held): NOAA logged {f['records_2026']} tornado records in 2026, {abs(f['change_pct']):.0f}% fewer "
                             f"than the {f['records_2025']} of 2025 and close to the average of {f['mean_2015_2025']:,.0f} for 2015 to 2025; {f['deaths_direct_2026']} "
                             f"people died in them, against {f['deaths_direct_2025']}.")

    # ================= AZ2
    # ---------------- q985
    T = "eia_refinery_production_monthly"
    d = monthly(T, lambda d: d.entity.isin(["eia_refinery_production:MGFRPUS1", "eia_refinery_production:MDIRPUS1"]))
    gm = d[d.entity.str.endswith("MGFRPUS1")].drop_duplicates("ym", keep="last").set_index("ym").value
    dm = d[d.entity.str.endswith("MDIRPUS1")].drop_duplicates("ym", keep="last").set_index("ym").value
    g = ysum(gm, 7); dz = ysum(dm, 7)
    rows = []
    f = answer("q985", "How much gasoline did America's refineries make from January to July 2026, against the same months of each year held?", "", [], rows, [T],
               "EIA's US refinery and blender net production of finished motor gasoline (thousand barrels), January to July of each year from 2005; "
               "distillate fuel oil beside.")
    years_("q985", f, g, "gasoline_kbbl")
    for y in sorted(g):
        set_("q985", f, f"gasoline_kbbl_d_{y}", g[y] / span_days(y, 7))
        rows.append(row(T, "eia_refinery_production:MGFRPUS1", "net_production, sum", f"{y}-01-01T00:00:00Z", g[y], "January to July (thousand barrels)", y))
    for y in YRS:
        set_("q985", f, f"distillate_kbbl_{y}", dz[y])
    set_("q985", f, "rank_2026", rank(g, "2026")[0]); set_("q985", f, "max_year", rank(g, "2026")[1])
    set_("q985", f, "change_pct", pc(g["2026"], g["2025"])); set_("q985", f, "distillate_change_pct", pc(dz["2026"], dz["2025"])); set_("q985", f, "last_month", gm.index.max())
    A["q985"]["sentence"] = (f"America's refineries made {f['gasoline_kbbl_d_2026'] / 1e3:.2f} million barrels a day of gasoline from January to July 2026, "
                             f"{abs(f['change_pct']):.0f}% less than in the same months of 2025 (the most was 2019), while they made {f['distillate_change_pct']:.1f}% more diesel and heating oil.")

    # ---------------- q986
    T = "eia_basin_production_monthly"
    d = monthly(T, lambda d: d.entity.str.startswith("eia:"), extra=["node"]).drop_duplicates(["entity", "ym"], keep="last")
    nmb = d.drop_duplicates("entity", keep="last").set_index("entity").node
    rows = []
    f = answer("q986", "Which American basin added the most natural gas output from January to September 2026, against the same months of 2025?", "", [], rows, [T],
               "In part: EIA's basin estimates in its Short-Term Energy Outlook, marketed gas (billion cubic feet a day) and crude oil (thousand "
               "barrels a day), five basins and the rest of the lower 48, January to September, weighted by each month's days.")
    for pre, tag in (("eia:NGMP", "gas_bcf_d"), ("eia:COPR", "oil_kbbl_d")):
        dd = {e: yrate(d[d.entity == e].set_index("ym").value, 9) for e in sorted(d.entity.unique()) if e.startswith(pre)}
        for e in dd:
            for y in YRS:
                set_("q986", f, f"{e.split(':')[1]}_{tag}_{y}", dd[e][y])
                rows.append(row(T, e, f"{tag}, mean", f"{y}-01-01T00:00:00Z", dd[e][y], "January to September", nmb[e]))
        for y in YRS:
            set_("q986", f, f"total_{tag}_{y}", sum(dd[e][y] for e in dd))
        ch = {e: dd[e]["2026"] - dd[e]["2025"] for e in dd}
        t_ = max(ch, key=lambda k: (ch[k], k)); l_ = min(ch, key=lambda k: (ch[k], k))
        set_("q986", f, f"{tag}_top_add", nmb[t_]); set_("q986", f, f"{tag}_top_add_amount", ch[t_]); set_("q986", f, f"{tag}_top_add_pct", pc(dd[t_]["2026"], dd[t_]["2025"]))
        set_("q986", f, f"{tag}_least", nmb[l_]); set_("q986", f, f"{tag}_least_amount", ch[l_])
        set_("q986", f, f"{tag}_total_change_pct", pc(sum(dd[e]["2026"] for e in dd), sum(dd[e]["2025"] for e in dd)))
    set_("q986", f, "last_month", d[d.entity == "eia:NGMPHA"].ym.max())
    A["q986"]["sentence"] = (f"In part (EIA's estimates): the Permian added the most natural gas, {f['gas_bcf_d_top_add_amount']:.1f} billion cubic feet a day more from "
                             f"January to September 2026 than in the same months of 2025 ({f['gas_bcf_d_top_add_pct']:.0f}% more), with Haynesville close behind "
                             f"({f['NGMPHA_gas_bcf_d_2026'] - f['NGMPHA_gas_bcf_d_2025']:.1f}, {pc(f['NGMPHA_gas_bcf_d_2026'], f['NGMPHA_gas_bcf_d_2025']):.0f}% more); "
                             f"the lower 48 made {f['gas_bcf_d_total_change_pct']:.1f}% more.")
    assert f["gas_bcf_d_top_add"] == "Natural Gas Permian Marketed Production"

    # ---------------- q987
    T = "rrc_lease_production_monthly"
    rr = read(T, usecols=["variable", "ts_utc", "value", "x_county", "x_operator_name"])
    cts = sorted(rr.x_county.dropna().unique())
    rr = rr[(rr.variable == "oil_bbl") & rr.value.notna() & rr.ts_utc.str[:4].isin(YRS) & (rr.ts_utc.str[5:7] <= "07")].copy(); rr["y"] = rr.ts_utc.str[:4]
    rows = []
    f = answer("q987", "Which Texas county produced the most oil from January to July 2026, and which added the most against the same months of 2025?", "", [], rows, [T],
               "Refused as asked: the table holds the leases of Martin County alone (Texas Railroad Commission production data). Martin County's "
               "oil, January to July, is given instead, with its operators.")
    set_("q987", f, "refused", "rrc_lease_production_monthly holds the leases of Martin County alone"); set_("q987", f, "counties_held", ",".join(cts))
    tot = rr.groupby("y").value.sum(); op = rr.groupby(["y", "x_operator_name"]).value.sum()
    for y in YRS:
        set_("q987", f, f"martin_oil_bbl_{y}", float(tot[y])); set_("q987", f, f"martin_oil_bbl_d_{y}", float(tot[y]) / span_days(y, 7))
        o = op[y]; t_ = max(o.index, key=lambda k: (o[k], k)); set_("q987", f, f"top_operator_{y}", t_); set_("q987", f, f"top_operator_bbl_{y}", float(o[t_]))
        rows.append(row(T, "rrc:martin", "oil_bbl, sum", f"{y}-01-01T00:00:00Z", float(tot[y]), "January to July (barrels)", "Martin County"))
    set_("q987", f, "change_pct", pc(tot["2026"], tot["2025"]))
    o5, o6 = op["2025"], op["2026"]; ks = set(o5.index) | set(o6.index)
    ch = {k: float(o6.get(k, 0.0)) - float(o5.get(k, 0.0)) for k in ks}
    t_ = max(ch, key=lambda k: (ch[k], k)); set_("q987", f, "top_add_operator", t_); set_("q987", f, "top_add_bbl", ch[t_])
    set_("q987", f, "operators_2026", int((o6 > 0).sum()))
    A["q987"]["sentence"] = ("Refused as asked: the table holds Martin County alone. Martin County's leases produced "
                             f"{f['martin_oil_bbl_d_2026'] / 1e3:.0f} thousand barrels a day from January to July 2026, {abs(f['change_pct']):.1f}% less than in 2025; "
                             "Diamondback produced the most and added the most.")
    A["q987"]["refused"] = True

    # ---------------- q988
    T = "onrr_revenue_monthly"
    on = read(T, usecols=["ts_utc", "value", "x_land_class", "x_land_category", "x_revenue_type", "x_commodity"])
    on = on[(on.x_land_class == "Federal") & on.x_commodity.isin(["Oil", "Gas", "Natural gas liquids", "Oil & gas (pre-production)"]) & on.value.notna()
            & (on.ts_utc.str[5:7] <= "08") & (on.ts_utc.str[:4] <= "2026")].copy(); on["y"] = on.ts_utc.str[:4]
    t = on.groupby("y").value.sum(); T_ = {y: float(v) for y, v in t.items()}
    rows = []
    f = answer("q988", "How much did the federal government collect from oil and gas on public land and offshore from January to August 2026, against the same months of 2025?", "", [], rows, [T],
               "In part: ONRR's revenue on federal land and offshore (Native American land left out), the commodities oil, gas, natural gas liquids "
               "and oil and gas before production; royalties, rents, bonuses and other revenue together, USD, January to August of each year from 2003.")
    for y in sorted(T_):
        set_("q988", f, f"usd_{y}", T_[y]); rows.append(row(T, "onrr_revenue:federal:oil_gas", "revenue, sum", f"{y}-01-01T00:00:00Z", T_[y], "January to August (USD)", y))
    set_("q988", f, "first_year", min(T_)); set_("q988", f, "years", len(T_))
    set_("q988", f, "change_pct", pc(T_["2026"], T_["2025"])); set_("q988", f, "rank_2026", rank(T_, "2026")[0]); set_("q988", f, "max_year", rank(T_, "2026")[1])
    for y in YRS:
        z = on[on.y == y]
        for col, tag in (("x_revenue_type", "type"), ("x_commodity", "commodity"), ("x_land_category", "land")):
            for k, v in z.groupby(col).value.sum().items():
                set_("q988", f, f"{tag}_{k}_{y}", float(v))
    # Round Y50's batch: the bonuses by month and by state or offshore region
    on2 = read(T, usecols=["ts_utc", "value", "x_land_class", "x_revenue_type", "x_commodity", "x_state", "x_offshore_region"])
    on2 = on2[(on2.x_land_class == "Federal") & on2.x_commodity.isin(["Oil", "Gas", "Natural gas liquids", "Oil & gas (pre-production)"]) & on2.value.notna()
              & (on2.x_revenue_type == "Bonus") & on2.ts_utc.str[:4].isin(YRS) & (on2.ts_utc.str[5:7] <= "08")].copy()
    on2["ym"] = on2.ts_utc.str[:7]; on2["y"] = on2.ym.str[:4]
    on2["place"] = on2.x_state.fillna("").astype(str).where(on2.x_state.fillna("").astype(str) != "", on2.x_offshore_region.fillna("").astype(str))
    for k, v in on2.groupby("ym").value.sum().items():
        set_("q988", f, f"bonus_{k}", float(v))
        rows.append(row(T, "onrr_revenue:federal:oil_gas:bonus", "revenue, bonus", f"{k}-01T00:00:00Z", float(v), "month (USD)", k))
    for y in YRS:
        bp = on2[on2.y == y].groupby("place").value.sum(); t_ = max(bp.index, key=lambda k: (bp[k], k))
        set_("q988", f, f"bonus_top_place_{y}", t_); set_("q988", f, f"bonus_top_place_usd_{y}", float(bp[t_]))
    set_("q988", f, "royalties_change_pct", pc(f["type_Royalties_2026"], f["type_Royalties_2025"]))
    # Round Y50's kept finding (Y44): every month since 2003, revenue without bonuses, July 2026's bonuses by county, royalties by commodity
    o3 = read(T, usecols=["ts_utc", "value", "x_land_class", "x_revenue_type", "x_commodity", "x_state", "x_county"])
    o3 = o3[(o3.x_land_class == "Federal") & o3.x_commodity.isin(["Oil", "Gas", "Natural gas liquids", "Oil & gas (pre-production)"]) & o3.value.notna()].copy()
    o3["ym"] = o3.ts_utc.str[:7]
    mo = o3.groupby("ym").value.sum()
    for k, v in mo.items():
        if k >= "2025-01":
            set_("q988", f, f"month_usd_{k}", float(v))
            rows.append(row(T, "onrr_revenue:federal:oil_gas", "revenue, each month", f"{k}-01T00:00:00Z", float(v), "each month (USD)", k))
    order = sorted(mo.index, key=lambda k: (-mo[k], k))
    set_("q988", f, "months_compared", len(mo)); set_("q988", f, "first_month", mo.index.min()); set_("q988", f, "month_rank_2026_07", order.index("2026-07") + 1)
    set_("q988", f, "month_max", order[0]); set_("q988", f, "month_second", order[1]); set_("q988", f, "month_second_usd", float(mo[order[1]]))
    old = sorted(float(v) for k, v in mo.items() if k < "2026"); set_("q988", f, "months_2003_2025_median_usd", old[len(old) // 2])
    set_("q988", f, "jul_2026_times_jul_2025", float(mo["2026-07"] / mo["2025-07"]))
    o8 = o3[o3.ym.str[5:7] <= "08"].copy(); o8["y"] = o8.ym.str[:4]; o8 = o8[o8.y <= "2026"]
    tt = o8.groupby("y").value.sum(); bb = o8[o8.x_revenue_type == "Bonus"].groupby("y").value.sum().reindex(tt.index, fill_value=0.0)
    nb = {y: float(tt[y] - bb[y]) for y in tt.index}
    for y in tt.index:
        set_("q988", f, f"nobonus_usd_{y}", nb[y]); set_("q988", f, f"bonus_jan_aug_usd_{y}", float(bb[y]))
        rows.append(row(T, "onrr_revenue:federal:oil_gas", "revenue without bonuses, sum", f"{y}-01-01T00:00:00Z", nb[y], "January to August (USD)", y))
    o2 = sorted(nb, key=lambda y: (-nb[y], y)); set_("q988", f, "nobonus_rank_2026", o2.index("2026") + 1); set_("q988", f, "nobonus_second_year", o2[1]); set_("q988", f, "nobonus_second_usd", nb[o2[1]])
    set_("q988", f, "nobonus_change_pct", pc(nb["2026"], nb["2025"]))
    ob = sorted(bb.index, key=lambda y: (-bb[y], y)); set_("q988", f, "bonus_jan_aug_rank_2026", ob.index("2026") + 1)
    jc = o3[(o3.ym == "2026-07") & (o3.x_revenue_type == "Bonus")].groupby(["x_state", "x_county"]).value.sum()
    for (st, co), v in sorted(jc.items(), key=lambda t_: -t_[1])[:4]:
        set_("q988", f, f"jul_2026_bonus_{st}_{co}", float(v))
        rows.append(row(T, f"onrr_revenue:federal:{st}:{co}:bonus", "bonus, July 2026", "2026-07-01T00:00:00Z", float(v), "July 2026 (USD)", f"{co}, {st}"))
    set_("q988", f, "jul_2026_bonus_lea_eddy", float(jc[("New Mexico", "Lea")] + jc[("New Mexico", "Eddy")]))
    rc = o8[(o8.x_revenue_type == "Royalties") & o8.y.isin(YRS)].groupby(["y", "x_commodity"]).value.sum()
    for (y, k), v in rc.items():
        set_("q988", f, f"royalties_{k}_{y}", float(v))
    set_("q988", f, "royalties_oil_change_pct", pc(rc[("2026", "Oil")], rc[("2025", "Oil")])); set_("q988", f, "royalties_gas_change_pct", pc(rc[("2026", "Gas")], rc[("2025", "Gas")]))
    A["q988"]["sentence"] = (f"In part (federal land and offshore): the government collected ${f['usd_2026'] / 1e9:.1f} billion from oil and gas from January to August 2026, "
                             f"{f['change_pct']:.0f}% more than the ${f['usd_2025'] / 1e9:.1f} billion of the same months of 2025 and the most since 2008; "
                             f"${f['type_Bonus_2026'] / 1e9:.1f} billion of it was bonuses paid for new leases, against ${f['type_Bonus_2025'] / 1e9:.2f} billion.")
    assert f["rank_2026"] == 2 and f["max_year"] == "2008"

    # ---------------- q989
    T = "statcan_oil_gas_supply_monthly"
    d = monthly(T, lambda d: (d.entity == "statcan_gas:ca") & (d.variable == "marketable_production"))
    s = ysum(d.drop_duplicates("ym", keep="last").set_index("ym").value, 8)
    rows = []
    f = answer("q989", "How much natural gas did Canada produce from January to August 2026, against the same months of each year held?", "", [], rows, [T],
               "Statistics Canada's marketable production of natural gas (cubic metres), January to August of each year from 2016; billion cubic feet a "
               "day at 35.3147 cubic feet a cubic metre.")
    years_("q989", f, s, "m3")
    for y in sorted(s):
        rows.append(row(T, "statcan_gas:ca", "marketable_production, sum", f"{y}-01-01T00:00:00Z", s[y], "January to August (m3)", y))
    set_("q989", f, "rank_2026", rank(s, "2026")[0]); set_("q989", f, "max_year", rank(s, "2026")[1]); set_("q989", f, "change_pct", pc(s["2026"], s["2025"]))
    set_("q989", f, "bcf_d_2026", s["2026"] * 35.3147 / 1e9 / span_days("2026", 8)); set_("q989", f, "bcf_d_2025", s["2025"] * 35.3147 / 1e9 / span_days("2025", 8))
    A["q989"]["sentence"] = (f"Canada produced {f['bcf_d_2026']:.1f} billion cubic feet a day of natural gas from January to August 2026, {f['change_pct']:.1f}% more than "
                             f"in the same months of 2025 and the most of the {f['years']} years held since 2016.")
    assert f["max_year"] == "2026"

    # ---------------- q990
    T = "cer_pipeline_throughput"
    cp = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    cp = cp[(cp.variable == "throughput") & cp.value.notna() & (cp.entity.str.startswith("cer_pipe:keystone_pipeline:international_boundary")
                                                                | cp.entity.str.startswith("cer_pipe:enbridge_canadian_mainline_system:ex_gretna:"))].copy()
    cp["p"] = cp.entity.str.split(":").str[1]; cp["ym"] = cp.ts_utc.str[:7]
    rows = []
    f = answer("q990", "Which of Canada's oil pipelines carried the most more from January to June 2026 than in the same months of 2025?", "", [], rows, [T],
               "In part: the table holds two oil pipelines, Enbridge's Mainline and Keystone, each taken at the border (Keystone at Haskett, the "
               "Mainline after Gretna, every crude stream carried there), cubic metres a day weighted by each month's days; barrels at 6.28981 a cubic metre.")
    for p in sorted(cp.p.unique()):
        s = yrate(cp[cp.p == p].groupby("ym").value.sum(), 6)
        for y in YRS:
            set_("q990", f, f"{p}_m3_d_{y}", s[y]); set_("q990", f, f"{p}_bbl_d_{y}", s[y] * 6.28981)
            rows.append(row(T, f"cer_pipe:{p}", "throughput at the border, mean", f"{y}-01-01T00:00:00Z", s[y] * 6.28981, "January to June (barrels a day)", p))
        set_("q990", f, f"{p}_change_pct", pc(s["2026"], s["2025"])); set_("q990", f, f"{p}_change_bbl_d", (s["2026"] - s["2025"]) * 6.28981)
    ps = sorted(cp.p.unique()); set_("q990", f, "lines_held", ",".join(ps)); set_("q990", f, "top_add", max(ps, key=lambda p: (f[f"{p}_change_bbl_d"], p)))
    A["q990"]["sentence"] = (f"In part (two lines held): Enbridge's Mainline carried {f['enbridge_canadian_mainline_system_change_bbl_d'] / 1e3:.0f} thousand barrels a day more "
                             f"from January to June 2026 than in 2025 ({f['enbridge_canadian_mainline_system_change_pct']:.1f}% more, "
                             f"{f['enbridge_canadian_mainline_system_bbl_d_2026'] / 1e6:.2f} million a day), Keystone {f['keystone_pipeline_change_bbl_d'] / 1e3:.0f} thousand more "
                             f"({f['keystone_pipeline_change_pct']:.1f}%).")

    # ---------------- q991
    T = "eurostat_crude_imports_monthly"
    eu = read(T, usecols=["ts_utc", "value", "x_geo_code", "x_partner", "x_partner_name"], chunks=True)
    eu = pd.concat([ch_[(ch_.x_geo_code == "EU27_2020") & ch_.value.notna() & ch_.ts_utc.str[:4].isin(YRS) & (ch_.ts_utc.str[5:7] <= "06")] for ch_ in eu])
    eu["x_partner"] = eu.x_partner.fillna("NA")  # pandas reads Namibia's code, NA, as missing; the csv module keeps it
    eu["y"] = eu.ts_utc.str[:4]
    tot = eu[eu.x_partner == "TOTAL"].groupby("y").value.sum()
    assert all(eu[eu.x_partner == "TOTAL"].groupby("y").ts_utc.nunique() == 6)
    pp = eu[~eu.x_partner.str.contains("_") & ~eu.x_partner.isin(list(EU27) + ["TOTAL", "NSP"])]
    nmp = pp.drop_duplicates("x_partner", keep="last").set_index("x_partner").x_partner_name
    M = pp.groupby(["x_partner", "y"]).value.sum().unstack(fill_value=0.0)
    for y in YRS:
        if y not in M.columns:
            M[y] = 0.0
    rows = []
    f = answer("q991", "Which country sent the European Union the most more crude oil from January to September 2026, against the same months of 2025?", "", [], rows, [T],
               "In part: the EU27 total ends in June 2026 (some members report to September), so January to June. Eurostat's imports of crude oil "
               "into the EU27 (tonnes) from countries outside the EU; aggregates and 'not specified' left out.")
    set_("q991", f, "last_month", eu[eu.x_partner == "TOTAL"].ts_utc.str[:7].max())
    for y in YRS:
        set_("q991", f, f"total_t_{y}", float(tot[y])); set_("q991", f, f"non_eu_sum_t_{y}", float(M[y].sum()))
        t_ = max(M.index, key=lambda p: (M.loc[p, y], p)); set_("q991", f, f"top_supplier_{y}", nmp[t_]); set_("q991", f, f"top_supplier_t_{y}", float(M.loc[t_, y]))
    ch = {p: float(M.loc[p, "2026"] - M.loc[p, "2025"]) for p in M.index}
    order = sorted(ch, key=lambda p: (-ch[p], p))
    for i, p in enumerate(order[:3]):
        set_("q991", f, f"rise{i + 1}", nmp[p]); set_("q991", f, f"rise{i + 1}_t", ch[p]); set_("q991", f, f"rise{i + 1}_t_2026", float(M.loc[p, "2026"]))
    for i, p in enumerate(order[::-1][:3]):
        set_("q991", f, f"fall{i + 1}", nmp[p]); set_("q991", f, f"fall{i + 1}_t", ch[p])
    for p in ("US", "NO", "KZ", "LY", "IQ", "SA", "NG", "RU", "GY", "BR"):
        for y in YRS:
            set_("q991", f, f"{p}_t_{y}", float(M.loc[p, y]))
    for p in M.index:
        for y in YRS:
            rows.append(row(T, f"eurostat_crude_imp:EU27_2020:{p}", "imports, sum", f"{y}-01-01T00:00:00Z", float(M.loc[p, y]), "January to June (tonnes)", nmp[p]))
    set_("q991", f, "total_change_pct", pc(tot["2026"], tot["2025"]))
    # Round Y50's batch: the US and Norway each half-year, 2023 to the first half of 2026
    hh = read(T, usecols=["ts_utc", "value", "x_geo_code", "x_partner"], chunks=True)
    hh = pd.concat([ch_[(ch_.x_geo_code == "EU27_2020") & ch_.x_partner.isin(["US", "NO"]) & ch_.value.notna() & ch_.ts_utc.str[:4].between("2023", "2026")] for ch_ in hh])
    hh["h"] = hh.ts_utc.str[:4] + hh.ts_utc.str[5:7].map(lambda m: "H1" if m <= "06" else "H2")
    for (p, k), v in hh.groupby(["x_partner", "h"]).value.sum().items():
        if k != "2026H2":
            set_("q991", f, f"{p}_t_{k}", float(v))
            rows.append(row(T, f"eurostat_crude_imp:EU27_2020:{p}", "imports, half-year sum", f"{k[:4]}-{'01' if k[4:] == 'H1' else '07'}-01T00:00:00Z", float(v), "half-year (tonnes)", f"{p} {k}"))
    A["q991"]["sentence"] = (f"In part (January to June, the months the EU total holds): the United States, which sent the EU {f['rise1_t'] / 1e6:.1f} million tonnes more crude "
                             f"oil than in the same months of 2025 and became its largest supplier ({f['US_t_2026'] / 1e6:.1f} million tonnes, passing Norway), then Guyana; "
                             f"Iraq and Russia sent the most less.")
    assert f["rise1"] == "United States" and f["top_supplier_2026"] == "United States" and f["rise2"] == "Guyana" and f["fall1"] == "Iraq" and f["fall2"] == "Russia"

    # ================= AZ3
    # ---------------- q992
    T = "smard_germany_monthly"
    d = monthly(T, lambda d: d.variable.str.startswith("generation_")).drop_duplicates(["variable", "ym"], keep="last")
    V = {v: d[d.variable == v].set_index("ym").value for v in d.variable.unique()}
    lig = ysum(V["generation_lignite"], 9); hc = ysum(V["generation_hard_coal"], 9)
    gen = {y: sum(ysum(V[v], 9).get(y, 0.0) for v in V if v != "generation_hydro_pumped_storage") for y in lig}
    rows = []
    f = answer("q992", "How much electricity did Germany make from lignite from January to September 2026, against the same months of each year held?", "", [], rows, [T],
               "SMARD (the Bundesnetzagentur's market data), Germany's generation by source (MWh), January to September of each year from 2015; the share "
               "is over all generation but pumped storage.")
    years_("q992", f, lig, "lignite_mwh")
    for y in sorted(lig):
        set_("q992", f, f"lignite_share_pct_{y}", 100 * lig[y] / gen[y])
        rows.append(row(T, "smard:de", "generation_lignite, sum", f"{y}-01-01T00:00:00Z", lig[y], "January to September (MWh)", y))
    for y in YRS:
        set_("q992", f, f"hard_coal_mwh_{y}", hc[y]); set_("q992", f, f"generation_mwh_{y}", gen[y])
    set_("q992", f, "rank_low_2026", rank(lig, "2026", high=False)[0]); set_("q992", f, "min_year", rank(lig, "2026", high=False)[1])
    set_("q992", f, "change_pct", pc(lig["2026"], lig["2025"])); set_("q992", f, "hard_coal_change_pct", pc(hc["2026"], hc["2025"])); set_("q992", f, "times_2015", lig["2015"] / lig["2026"])
    A["q992"]["sentence"] = (f"Germany made {f['lignite_mwh_2026'] / 1e6:.1f} TWh from lignite from January to September 2026, {abs(f['change_pct']):.1f}% less than in "
                             f"the same months of 2025 and the least of the {f['years']} years held, less than half of 2015's; hard coal made {f['hard_coal_change_pct']:.0f}% more.")
    assert f["min_year"] == "2026"

    # ---------------- q993
    T = "scb_sweden_electricity_monthly"
    d = monthly(T, lambda d: d.variable == "nuclear_power")
    s = ysum(d.drop_duplicates("ym", keep="last").set_index("ym").value, 8)
    rows = []
    f = answer("q993", "How much electricity did Sweden's nuclear plants make from January to August 2026, against the same months of each year held?", "", [], rows, [T],
               "Statistics Sweden's monthly supply of electricity, nuclear power (net, MWh), January to August of each year holding all eight months (1975 on).")
    years_("q993", f, s, "nuclear_mwh")
    for y in sorted(s):
        rows.append(row(T, "scb:se", "nuclear_power, sum", f"{y}-01-01T00:00:00Z", s[y], "January to August (MWh)", y))
    set_("q993", f, "rank_2026", rank(s, "2026")[0]); set_("q993", f, "max_year", rank(s, "2026")[1]); set_("q993", f, "rank_low_2026", rank(s, "2026", high=False)[0])
    set_("q993", f, "change_pct", pc(s["2026"], s["2025"])); set_("q993", f, "last_higher_year", max((y for y in s if y < "2026" and s[y] > s["2026"]), default=""))
    A["q993"]["sentence"] = (f"Sweden's nuclear plants made {f['nuclear_mwh_2026'] / 1e6:.1f} TWh from January to August 2026, {abs(f['change_pct']):.0f}% less than the "
                             f"{f['nuclear_mwh_2025'] / 1e6:.1f} TWh of the same months of 2025, tenth least of the {f['years']} years held since 1975.")

    # ---------------- q994
    T = "censtatd_hk_electricity"
    d = monthly(T, lambda d: (d.entity == "censtatd:915-91201") & d.variable.str.startswith("consumption_")).drop_duplicates(["variable", "ym"], keep="last")
    V = {v: d[d.variable == v].set_index("ym").value for v in d.variable.unique()}
    s = ysum(V["consumption_total"], 8)
    rows = []
    f = answer("q994", "Did Hong Kong use more electricity from January to August 2026 than in the same months of any year held?", "", [], rows, [T],
               "Hong Kong's Census and Statistics Department, electricity consumption by sector (MWh), January to August of each year from 1979.")
    years_("q994", f, s, "use_mwh")
    for y in sorted(s):
        rows.append(row(T, "censtatd:915-91201", "consumption_total, sum", f"{y}-01-01T00:00:00Z", s[y], "January to August (MWh)", y))
    set_("q994", f, "rank_2026", rank(s, "2026")[0]); set_("q994", f, "max_year", rank(s, "2026")[1]); set_("q994", f, "change_pct", pc(s["2026"], s["2025"]))
    for v in ("consumption_commercial", "consumption_domestic", "consumption_industrial"):
        z = ysum(V[v], 8, YRS)
        for y in YRS:
            set_("q994", f, f"{v}_mwh_{y}", z[y])
        set_("q994", f, f"{v}_change_pct", pc(z["2026"], z["2025"]))
    A["q994"]["sentence"] = (f"Yes: Hong Kong used {f['use_mwh_2026'] / 1e6:.1f} TWh from January to August 2026, {f['change_pct']:.1f}% more than in the same months of 2025 "
                             f"and the most of the {f['years']} years held since 1979; offices and shops used two thirds of it.")
    assert f["max_year"] == "2026"

    # ---------------- q995
    T = "singstat_singapore_electricity"
    d = monthly(T, lambda d: d.variable == "m890831_electricity_generation")
    s = ysum(d.drop_duplicates("ym", keep="last").set_index("ym").value, 6)
    rows = []
    f = answer("q995", "Did Singapore use more electricity from January to June 2026 than in the same months of any year held?", "", [], rows, [T],
               "In part: the table holds Singapore's monthly generation, not its use (use is held by year to 2024 only); generation (MWh), January "
               "to June of each year from 1975.")
    years_("q995", f, s, "generation_mwh")
    for y in sorted(s):
        rows.append(row(T, "singstat:sg", "electricity generation, sum", f"{y}-01-01T00:00:00Z", s[y], "January to June (MWh)", y))
    set_("q995", f, "rank_2026", rank(s, "2026")[0]); set_("q995", f, "max_year", rank(s, "2026")[1]); set_("q995", f, "change_pct", pc(s["2026"], s["2025"]))
    set_("q995", f, "change_pct_vs_2019", pc(s["2026"], s["2019"]))
    A["q995"]["sentence"] = (f"In part (generation): Singapore made {f['generation_mwh_2026'] / 1e6:.1f} TWh from January to June 2026, {f['change_pct']:.1f}% more than in the same "
                             f"months of 2025 and the most of the {f['years']} years held since 1975, {f['change_pct_vs_2019']:.0f}% more than in 2019.")
    assert f["max_year"] == "2026"

    # ---------------- q996
    T = "frb_utility_output_monthly"
    d = monthly(T, lambda d: (d.variable == "production") & d.entity.isin(["frb_g17:G2211A2", "frb_g17:G2211", "frb_g17:G2212"])).drop_duplicates(["entity", "ym"], keep="last")
    V = {e.split(":")[1]: d[d.entity == e].set_index("ym").value for e in d.entity.unique()}
    s = {y: v / 9 for y, v in ysum(V["G2211A2"], 9).items()}
    rows = []
    f = answer("q996", "Did America's electric and gas utilities produce more from January to September 2026 than in the same months of any year held, by the Federal Reserve's index?", "", [], rows, [T],
               "The Federal Reserve's industrial production index for electric and gas utilities (G.17, NAICS 2211 and 2212, 2017 = 100, seasonally "
               "adjusted), the mean of January to September of each year from 1939; electric power and gas distribution beside.")
    years_("q996", f, s, "index")
    for y in sorted(s):
        rows.append(row(T, "frb_g17:G2211A2", "production index, mean", f"{y}-01-01T00:00:00Z", s[y], "January to September (2017 = 100)", y))
    set_("q996", f, "rank_2026", rank(s, "2026")[0]); set_("q996", f, "max_year", rank(s, "2026")[1]); set_("q996", f, "change_pct", pc(s["2026"], s["2025"]))
    for k in ("G2211", "G2212"):
        z = {y: v / 9 for y, v in ysum(V[k], 9).items()}
        for y in YRS:
            set_("q996", f, f"{k}_index_{y}", z[y])
        set_("q996", f, f"{k}_rank_2026", rank(z, "2026")[0]); set_("q996", f, f"{k}_change_pct", pc(z["2026"], z["2025"]))
    A["q996"]["sentence"] = (f"Yes: the Federal Reserve's index of electric and gas utilities' output averaged {f['index_2026']:.1f} from January to September 2026 (2017 = 100), "
                             f"{f['change_pct']:.1f}% above 2025 and the highest of the {f['years']} years held since 1939; electric power rose {f['G2211_change_pct']:.1f}%, gas "
                             f"distribution fell {abs(f['G2212_change_pct']):.1f}%.")
    assert f["max_year"] == "2026"

    # ---------------- q997
    T = "uswtdb_wind_turbines"
    wt = read(T, usecols=["project_year", "turbine_capacity_kw", "state", "offshore"])
    wt["y"] = wt.project_year.astype(str).str[:4]; wt = wt[wt.y.between("2000", "2026")].copy()
    wt["kw"] = pd.to_numeric(wt.turbine_capacity_kw, errors="coerce")
    g = wt.groupby("y").agg(n=("y", "size"), mw=("kw", lambda x: float(x.sum()) / 1e3), nocap=("kw", lambda x: int(x.isna().sum())))
    rows = []
    f = answer("q997", "How many wind turbines were completed in the US in 2025, against each year held?", "", [], rows, [T],
               "In part: the US Wind Turbine Database (USGS, LBNL, ACP) lists turbines by project year as it confirms them; 2025's count may still "
               "grow. Capacity is summed where the database gives it.")
    for y in g.index:
        set_("q997", f, f"turbines_{y}", int(g.n[y])); set_("q997", f, f"mw_{y}", float(g.mw[y])); set_("q997", f, f"no_capacity_{y}", int(g.nocap[y]))
        rows.append(row(T, "uswtdb:us", "turbines, count", f"{y}-01-01T00:00:00Z", int(g.n[y]), "by project year (count)", y))
    full = {y: int(g.n[y]) for y in g.index if y <= "2025"}
    set_("q997", f, "rank_2025", rank(full, "2025")[0]); set_("q997", f, "max_year", rank(full, "2025")[1]); set_("q997", f, "change_pct_vs_2024", pc(full["2025"], full["2024"]))
    set_("q997", f, "last_year_fewer_than_2025", max((y for y in full if y < "2025" and full[y] < full["2025"]), default=""))
    z = wt[wt.y == "2025"]; stt = z.state.value_counts(); t_ = max(stt.index, key=lambda k: (stt[k], k))
    set_("q997", f, "top_state_2025", t_); set_("q997", f, "top_state_2025_turbines", int(stt[t_])); set_("q997", f, "offshore_2025", int(z.offshore.astype(str).isin(["1", "1.0", "True", "true"]).sum()))
    set_("q997", f, "mean_mw_per_turbine_2025", float(g.mw["2025"]) / (int(g.n["2025"]) - int(g.nocap["2025"])))
    A["q997"]["sentence"] = (f"In part (the turbines confirmed so far): {f['turbines_2025']:,} wind turbines were completed in 2025, {f['change_pct_vs_2024']:.0f}% more than the "
                             f"{f['turbines_2024']:,} of 2024 but fewer than in most years since 2011 (the most, {f['turbines_2012']:,}, in 2012); New Mexico got the most, {f['top_state_2025_turbines']}.")
    assert f["top_state_2025"] == "NM" and f["max_year"] == "2012"

    # ---------------- q998
    T = "eurostat_electricity_monthly"
    d = monthly(T, lambda d: d.variable.isin(["net_production:RA400", "net_production:TOTAL"]) & d.ts_utc.str[:4].isin(YRS) & (d.ts_utc.str[5:7] <= "08"))
    d["c"] = d.entity.str.split(":").str[1]; d = d.drop_duplicates(["c", "variable", "ym"], keep="last")
    s = {}; t = {}
    for c in list(EU27) + ["EU27_2020"]:
        a_ = ysum(d[(d.c == c) & (d.variable == "net_production:RA400")].set_index("ym").value, 8, YRS); b_ = ysum(d[(d.c == c) & (d.variable == "net_production:TOTAL")].set_index("ym").value, 8, YRS)
        if len(a_) == 2 and len(b_) == 2:
            s[c] = a_; t[c] = b_
    cs = [c for c in s if c != "EU27_2020"]
    rows = []
    f = answer("q998", "In which European Union country did electricity from the sun grow the most from January to August 2026, against the same months of 2025?", "", [], rows, [T],
               "In part: Eurostat's monthly net production from the sun (RA400, MWh), the EU members holding all of January to August in both years; "
               "the share is over each country's total net production.")
    set_("q998", f, "countries", len(cs))
    for c in s:
        for y in YRS:
            set_("q998", f, f"{c}_solar_mwh_{y}", s[c][y]); set_("q998", f, f"{c}_solar_share_pct_{y}", 100 * s[c][y] / t[c][y])
            rows.append(row(T, f"eurostat_elec:{c}", "net_production:RA400, sum", f"{y}-01-01T00:00:00Z", s[c][y], "January to August (MWh)", c))
    ch = {c: s[c]["2026"] - s[c]["2025"] for c in cs}; cp_ = {c: pc(s[c]["2026"], s[c]["2025"]) for c in cs if s[c]["2025"] > 0}
    a_ = max(ch, key=lambda c: (ch[c], c)); set_("q998", f, "top_add", a_); set_("q998", f, "top_add_mwh", ch[a_]); set_("q998", f, "top_add_pct", cp_[a_])
    b_ = max(cp_, key=lambda c: (cp_[c], c)); set_("q998", f, "top_pct", b_); set_("q998", f, "top_pct_value", cp_[b_])
    set_("q998", f, "fell", ",".join(sorted(c for c in cs if ch[c] < 0)))
    if "EU27_2020" in s:
        set_("q998", f, "eu_change_pct", pc(s["EU27_2020"]["2026"], s["EU27_2020"]["2025"]))
    set_("q998", f, "sum_change_pct", pc(sum(s[c]["2026"] for c in cs), sum(s[c]["2025"] for c in cs)))
    set_("q998", f, "top_share_2026", max(cs, key=lambda c: (100 * s[c]["2026"] / t[c]["2026"], c)))
    A["q998"]["sentence"] = (f"In part (the {f['countries']} members whose January to August is held): Spain added the most power from the sun, {f['top_add_mwh'] / 1e6:.1f} TWh more "
                             f"than in the same months of 2025 ({f['top_add_pct']:.0f}% more); together they made {f['sum_change_pct']:.0f}% more, and only Greece made less.")
    assert f["top_add"] == "ES" and f["fell"] == "EL"

    # ---------------- q999
    T = "statcan_electricity_generation_monthly"
    d = monthly(T, lambda d: d.entity.isin(["statcan_gen:ca:all:nuclear_steam_turbine", "statcan_gen:ca:all:total_all_types_of_electricity_generation"])).drop_duplicates(["entity", "ym"], keep="last")
    s = ysum(d[d.entity.str.endswith("nuclear_steam_turbine")].set_index("ym").value, 7); tt = ysum(d[d.entity.str.endswith("total_all_types_of_electricity_generation")].set_index("ym").value, 7)
    rows = []
    f = answer("q999", "How much electricity did Canada's nuclear plants make from January to July 2026, against the same months of each year held?", "", [], rows, [T],
               "Statistics Canada's monthly generation by type (MWh), nuclear steam turbines, all classes of producer, January to July of each year from 2008.")
    years_("q999", f, s, "nuclear_mwh")
    for y in sorted(s):
        set_("q999", f, f"nuclear_share_pct_{y}", 100 * s[y] / tt[y])
        rows.append(row(T, "statcan_gen:ca:all:nuclear_steam_turbine", "generation, sum", f"{y}-01-01T00:00:00Z", s[y], "January to July (MWh)", y))
    set_("q999", f, "rank_2026", rank(s, "2026")[0]); set_("q999", f, "max_year", rank(s, "2026")[1]); set_("q999", f, "change_pct", pc(s["2026"], s["2025"]))
    set_("q999", f, "rank_low_2026", rank(s, "2026", high=False)[0])
    A["q999"]["sentence"] = (f"Canada's nuclear plants made {f['nuclear_mwh_2026'] / 1e6:.1f} TWh from January to July 2026, {abs(f['change_pct']):.1f}% less than in the "
                             f"same months of 2025, the third least of the {f['years']} years held since 2008, {f['nuclear_share_pct_2026']:.1f}% of its power.")

    # ---------------- q1000
    T = "eia_refinery_utilization_monthly"
    d = monthly(T, lambda d: d.entity.isin(["eia_refinery_utilization:MOPUEUS2", "eia_refinery_utilization:MGIRIUS2"])).drop_duplicates(["entity", "ym"], keep="last")
    u = d[d.entity.str.endswith("MOPUEUS2")].set_index("ym").value; gi = d[d.entity.str.endswith("MGIRIUS2")].set_index("ym").value
    s = {y: 100 * v / 7 for y, v in ysum(u, 7).items()}; g = yrate(gi, 7)
    rows = []
    f = answer("q1000", "How hard did America's refineries run, as a share of their capacity, from January to July 2026, against the same months of each year held?", "", [], rows, [T],
               "In part: the simple mean of EIA's monthly utilization of US refineries' operable capacity, January to July of each year from 1985; "
               "gross inputs (thousand barrels a day, weighted by each month's days) beside.")
    years_("q1000", f, s, "utilization_pct")
    for y in sorted(s):
        rows.append(row(T, "eia_refinery_utilization:MOPUEUS2", "utilization, mean", f"{y}-01-01T00:00:00Z", s[y], "January to July (%)", y))
    for y in YRS:
        set_("q1000", f, f"gross_input_kbbl_d_{y}", g[y])
    set_("q1000", f, "rank_2026", rank(s, "2026")[0]); set_("q1000", f, "max_year", rank(s, "2026")[1]); set_("q1000", f, "change_pt", s["2026"] - s["2025"])
    set_("q1000", f, "gross_input_rank_2026", rank(g, "2026")[0]); set_("q1000", f, "last_higher_year", max((y for y in s if y < "2026" and s[y] > s["2026"]), default=""))
    set_("q1000", f, "jul_2026_pct", 100 * float(u["2026-07"]))
    A["q1000"]["sentence"] = (f"America's refineries ran at {f['utilization_pct_2026']:.1f}% of their capacity from January to July 2026, against {f['utilization_pct_2025']:.1f}% "
                              f"in the same months of 2025, the hardest since 2005 and {f['jul_2026_pct']:.1f}% in July.")
    assert f["last_higher_year"] == "2005"
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_az.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAZ.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
