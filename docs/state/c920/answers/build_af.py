"""Chain 920, Part AF, route 1: answer the twenty questions of questions_af.md (q581 to q600) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q581.csv to q600.csv,
their .py and .do files, and answersAF.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_af.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(581, 601)]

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


MONTH = ["", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
EU27 = {"AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL", "PL",
        "PT", "RO", "SE", "SI", "SK"}
GEO = {"AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany", "DK": "Denmark", "EE": "Estonia",
       "EL": "Greece", "ES": "Spain", "FI": "Finland", "FR": "France", "HR": "Croatia", "HU": "Hungary", "IE": "Ireland", "IT": "Italy",
       "LT": "Lithuania", "LU": "Luxembourg", "LV": "Latvia", "MT": "Malta", "NL": "the Netherlands", "PL": "Poland", "PT": "Portugal",
       "RO": "Romania", "SE": "Sweden", "SI": "Slovenia", "SK": "Slovakia", "IS": "Iceland", "NO": "Norway", "AL": "Albania", "BA": "Bosnia and Herzegovina",
       "GE": "Georgia", "MD": "Moldova", "ME": "Montenegro", "MK": "North Macedonia", "RS": "Serbia", "TR": "Turkey", "UA": "Ukraine", "XK": "Kosovo",
       "LI": "Liechtenstein", "CH": "Switzerland", "UK": "the United Kingdom", "GR": "Greece"}
AREA = {"PGE-TAC": "PG&E's area (the north)", "SCE-TAC": "Southern California Edison's area", "SDGE-TAC": "San Diego Gas & Electric's area",
        "MWD-TAC": "the Metropolitan Water District", "VEA-TAC": "Valley Electric's area"}


def main():
    import collections
    import datetime
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    # ================= FA. Heat and fuel in winter
    # ---------------- q581: Britain's gas, winter quarter against summer quarter
    T = "desnz_uk_gas_quarterly"
    g = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    assert set(g.unit) == {"MWh"}
    g = g[g.variable.isin(["total_demand", "domestic"])]
    rows = []; spec = []
    def q_(v, ym):
        s = g[(g.variable == v) & (g.ts_utc.str[:7] == ym)]
        assert len(s) == 1, (v, ym)
        return s.iloc[0]
    for y in range(2016, 2026):
        for v, ym, ro in (("total_demand", f"{y + 1}-01", f"q1_{y + 1}"), ("total_demand", f"{y}-07", f"q3_{y}")):
            r = q_(v, ym); rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, ro, ym))
        spec += [["val", f"d_q1_{y + 1}", f"q1_{y + 1}"], ["val", f"d_q3_{y}", f"q3_{y}"], ["ratio", f"ratio_q1_{y + 1}_q3_{y}", f"d_q1_{y + 1}", f"d_q3_{y}"]]
    for ym, ro in (("2026-01", "dom_q1_2026"), ("2025-07", "dom_q3_2025")):
        r = q_("domestic", ym); rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, ro, ym))
    spec += [["val", "demand_mwh_2026q1", "q1_2026"], ["val", "demand_mwh_2025q3", "q3_2025"], ["val", "domestic_mwh_2026q1", "dom_q1_2026"],
             ["val", "domestic_mwh_2025q3", "dom_q3_2025"], ["ratio", "domestic_ratio_2026q1_2025q3", "domestic_mwh_2026q1", "domestic_mwh_2025q3"]]
    f = answer("q581", "How much more gas does Britain use in the winter quarter than in the summer quarter?", "", spec, rows, [T],
               "DESNZ, Energy Trends table 4.1, natural gas: its own line total_demand (never its parts summed), a quarter, MWh: January to March 2026 against "
               "July to September 2025, and each such pair from 2016-17; homes (the line domestic) the same way. The table counts the United Kingdom's gas; "
               "only the second quarter of 2026 is marked provisional and it is not used.")
    rs_ = [f[f"ratio_q1_{y + 1}_q3_{y}"] for y in range(2016, 2026)]
    set_("q581", f, "ratio_min_2016_2025", min(rs_)); set_("q581", f, "ratio_max_2016_2025", max(rs_))
    A["q581"]["sentence"] = (f"Britain used {f['ratio_q1_2026_q3_2025']:.1f} times as much gas in January to March 2026 ({f['demand_mwh_2026q1'] / 1e6:.0f} TWh) as in "
                             f"July to September 2025 ({f['demand_mwh_2025q3'] / 1e6:.0f} TWh); its homes used {f['domestic_ratio_2026q1_2025q3']:.1f} times as much. "
                             f"Over the ten winters from 2016-17 the multiple ran from {f['ratio_min_2016_2025']:.1f} to {f['ratio_max_2016_2025']:.1f}.")

    # ---------------- q582: the EU's gas from outside the EU, winter against summer
    T = "eurostat_gas_imports_monthly"
    gi = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_geo_code", "x_siec", "x_partner"])
    assert set(gi.unit) == {"MWh"}
    gi = gi[(gi.x_geo_code == "EU27_2020") & (gi.x_siec == "G3000")]
    win = ["2025-12", "2026-01", "2026-02"]; summ = ["2025-06", "2025-07", "2025-08"]
    rows = []; spec = []
    out_ = gi[~gi.x_partner.isin(list(EU27) + ["TOTAL", "NSP"])]
    for m in win + summ:
        s = out_[out_.ts_utc.str[:7] == m]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"ex_{m}", r.x_partner) for r in s.itertuples()]
        spec.append(["sum", f"extra_eu_mwh_{m}", f"ex_{m}"])
    f = answer("q582", "How much more gas did the European Union bring in during the coldest month of last winter than in summer?", "", spec, rows, [T],
               "Eurostat nrg_ti_gasm, the EU27's natural gas imports (G3000; LNG, G3200, is part of it and not added again), MWh of gross calorific value: "
               "the partners outside the EU only. TOTAL is left out because it counts gas passing from one member to another; NSP (partner not "
               "specified) is left out and named beside. The table has no temperatures, so the largest month of December 2025 to February 2026 stands "
               "for the coldest, against the mean of June to August 2025. Imports are not use: gas is stored in summer and drawn in winter.")
    top = max(win, key=lambda m: f[f"extra_eu_mwh_{m}"])
    set_("q582", f, "top_winter_month", top); set_("q582", f, "top_winter_mwh", f[f"extra_eu_mwh_{top}"])
    set_("q582", f, "summer_mean_mwh", sum(f[f"extra_eu_mwh_{m}"] for m in summ) / 3); set_("q582", f, "winter_mean_mwh", sum(f[f"extra_eu_mwh_{m}"] for m in win) / 3)
    set_("q582", f, "ratio_top_winter_summer_mean", f["top_winter_mwh"] / f["summer_mean_mwh"])
    set_("q582", f, "nsp_mwh_top_month", float(gi[(gi.x_partner == "NSP") & (gi.ts_utc.str[:7] == top)].value.sum()))
    set_("q582", f, "total_mwh_top_month", float(gi[(gi.x_partner == "TOTAL") & (gi.ts_utc.str[:7] == top)].value.sum()))
    A["q582"]["sentence"] = (f"Hardly more: the EU brought in {f['top_winter_mwh'] / 1e6:.0f} TWh of gas from outside the EU in {MONTH[int(top[5:])]} {top[:4]}, the largest "
                             f"month of last winter, {100 * (f['ratio_top_winter_summer_mean'] - 1):.1f}% more than the mean of June to August 2025 "
                             f"({f['summer_mean_mwh'] / 1e6:.0f} TWh); imports run nearly level through the year while storage takes up the swing.")

    # ---------------- q583: the EU's hard coal, last winter against the first winter held
    T = "eurostat_solid_fuels_monthly"
    sf = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_geo_code", "x_siec", "x_nrg_bal"])
    assert set(sf.unit) == {"t"}
    sf = sf[(sf.x_geo_code == "EU27_2020") & (sf.x_siec == "C0100") & (sf.x_nrg_bal == "GID_CAL")]
    rows = []; spec = []
    for y in range(2016, 2026):
        ms = [f"{y}-12", f"{y + 1}-01", f"{y + 1}-02"]
        s = sf[sf.ts_utc.str[:7].isin(ms)]; assert len(s) == 3, (y, len(s))
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"w{y}", r.ts_utc[:7]) for r in s.itertuples()]
        spec.append(["sum", f"winter_t_{y}_{y + 1}", f"w{y}"])
    spec.append(["pct", "change_pct_2025_26_vs_2016_17", "winter_t_2025_2026", "winter_t_2016_2017"])
    f = answer("q583", "How much hard coal did the European Union use last winter, against the same months ten years earlier?", "", spec, rows, [T],
               "Eurostat nrg_cb_sffm, the EU27's hard coal (C0100), gross inland deliveries calculated (GID_CAL), tonnes: December 2025 to February 2026 "
               "against December 2016 to February 2017. The table starts in January 2016, so the winter ten years earlier (December 2015 to February 2016) "
               "is not held whole; the first winter held whole is nine years earlier, and is named as such. Brown coal (C0200) is another line, not added.")
    A["q583"]["sentence"] = (f"The EU used {f['winter_t_2025_2026'] / 1e6:.0f} million tonnes of hard coal from December 2025 to February 2026, "
                             f"{-f['change_pct_2025_26_vs_2016_17']:.0f}% less than the {f['winter_t_2016_2017'] / 1e6:.0f} million of December 2016 to February 2017, "
                             f"the first winter the table holds whole.")

    # ---------------- q584: the EU's oil products, this year against five years ago
    T = "eurostat_oil_monthly"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_geo_code", "x_siec", "x_nrg_bal"], chunks=True):
        parts.append(ch[(ch.x_geo_code == "EU27_2020") & (ch.x_siec == "O4600") & (ch.x_nrg_bal == "GID_OBS")])
    oi = pd.concat(parts); assert set(oi.unit) == {"t"}
    mo26 = sorted(oi[oi.ts_utc.str[:4] == "2026"].ts_utc.str[5:7])
    rows = []; spec = []
    for y in ("2026", "2021", "2019"):
        s = oi[(oi.ts_utc.str[:4] == y) & oi.ts_utc.str[5:7].isin(mo26)]; assert len(s) == len(mo26), y
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"p{y}", r.ts_utc[:7]) for r in s.itertuples()]
        spec.append(["sum", f"products_t_{y}", f"p{y}"])
    spec += [["pct", "products_change_pct_vs_2021", "products_t_2026", "products_t_2021"], ["pct", "products_change_pct_vs_2019", "products_t_2026", "products_t_2019"]]
    f = answer("q584", "Did the European Union use more or less oil this year than five years ago?", "", spec, rows, [T],
               f"Eurostat nrg_cb_oilm, the EU27's oil products (O4600), gross inland deliveries observed (GID_OBS), tonnes: the months 2026 holds (January "
               f"to {MONTH[int(mo26[-1])]}) against the same months of 2021 and of 2019, the year before the pandemic. Crude oil's deliveries to users are "
               f"zero by definition (crude goes to the refineries) and are not used. The first half of 2021 still had lockdowns in places.")
    set_("q584", f, "months_2026", float(len(mo26))); set_("q584", f, "last_month_2026", float(mo26[-1]))
    A["q584"]["sentence"] = (f"About the same: the EU took {f['products_t_2026'] / 1e6:.0f} million tonnes of oil products from January to {MONTH[int(mo26[-1])]} 2026, "
                             f"{f['products_change_pct_vs_2021']:+.1f}% against the same months of 2021 and {f['products_change_pct_vs_2019']:+.1f}% against 2019.")

    # ---------------- q585: LNG export approvals (refused as asked)
    T = "doe_lng_export_applications"
    ln = read(T); ln = ln[ln.x_section == "lower48"]
    bc = pd.to_numeric(ln.x_non_fta_bcfd, errors="coerce").fillna(0.0)
    ln = ln.assign(bc=bc)
    rows = [row(T, r.entity_id, "x_non_fta_bcfd", f"{r.x_as_of}T00:00:00Z", r.bc, "l48", r.name) for r in ln.itertuples()]
    rows += [row(T, r.entity_id, "x_non_fta_bcfd", f"{r.x_as_of}T00:00:00Z", r.bc, "appr", r.name) for r in ln[ln.x_non_fta_status.isin(["Approved", "Approved (F)"])].itertuples()]
    rows += [row(T, r.entity_id, "x_non_fta_bcfd", f"{r.x_as_of}T00:00:00Z", r.bc, "rev", r.name) for r in ln[ln.x_non_fta_status == "Under DOE Review"].itertuples()]
    spec = [["count", "lower48_applications", "l48"], ["count", "non_fta_approved", "appr"], ["sum", "non_fta_approved_bcfd", "appr"],
            ["count", "non_fta_under_review", "rev"], ["sum", "non_fta_under_review_bcfd", "rev"]]
    f = answer("q585", "How many requests to export liquefied natural gas did the government approve in 2026, against earlier years?", "", spec, rows, [T],
               "Refused as asked: DOE's summary gives each application's status on one day (30 September 2026), not the day any part was approved, so "
               "approvals by year are not held. Held: the lower 48's long-term applications by the status of their part for countries without a free "
               "trade agreement (non-FTA), counted, and that part's quantity (Bcf/d) summed as printed; quantities of one project's applications may overlap.")
    set_("q585", f, "as_of", str(ln.x_as_of.iloc[0]))
    A["q585"]["sentence"] = (f"Refused as asked: the summary holds each application's status on {f['as_of']}, not when it was approved. Held: of the lower 48's "
                             f"{f['lower48_applications']:.0f} applications, {f['non_fta_approved']:.0f} had approval to ship to countries without a trade deal "
                             f"({f['non_fta_approved_bcfd']:.0f} Bcf/d as printed) and {f['non_fta_under_review']:.0f} were under review ({f['non_fta_under_review_bcfd']:.0f} Bcf/d).")

    # ================= FB. Abroad in winter
    # ---------------- q586: Ireland's November (refused as asked: output, not use)
    T = "cso_ireland_electricity_monthly"
    ie = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    assert set(ie.unit) == {"MWh"}
    ie = ie[ie.variable == "net_electricity_output"]
    rows = []
    for ym, ro in (("2025-11", "n25"), ("2020-11", "n20")):
        r = ie[ie.ts_utc.str[:7] == ym].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, ro, ym))
    for y in ("2025", "2020"):
        s = ie[ie.ts_utc.str[:4] == y]; assert len(s) == 12
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"y{y}", r.ts_utc[:7]) for r in s.itertuples()]
    spec = [["val", "nov_mwh_2025", "n25"], ["val", "nov_mwh_2020", "n20"], ["pct", "nov_change_pct", "nov_mwh_2025", "nov_mwh_2020"],
            ["sum", "year_mwh_2025", "y2025"], ["sum", "year_mwh_2020", "y2020"]]
    f = answer("q586", "Did Ireland use more electricity in the newest November held than five years earlier?", "", spec, rows, [T],
               "Refused as asked: CSO's table MSM01 holds the electricity Ireland's plants put out (net output), not what Ireland used; power over the "
               "cables to Britain and Northern Ireland is not in it. Held: net output, November 2025 (the newest November; 2026 holds January to August) "
               "against November 2020, and the two whole years.")
    A["q586"]["sentence"] = (f"Refused as asked: the table holds what Ireland's plants put out, not what Ireland used. Held: net output in November 2025 was "
                             f"{f['nov_mwh_2025'] / 1e6:.2f} TWh, {f['nov_change_pct']:+.1f}% against November 2020; the whole of 2025 {f['year_mwh_2025'] / 1e6:.1f} TWh "
                             f"against {f['year_mwh_2020'] / 1e6:.1f} TWh in 2020.")

    # ---------------- q587: Hong Kong, summer against winter
    T = "censtatd_hk_electricity"
    hk = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    assert set(hk.unit) == {"MWh"}
    hk = hk[hk.ts_utc.str[:4] == "2025"]
    rows = []
    for v, k in (("consumption_total", "tot"), ("consumption_domestic", "dom")):
        s = hk[hk.variable == v]; assert len(s) == 12, v
        for r in s.itertuples():
            m = r.ts_utc[5:7]
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}_y", m))
            if m in ("06", "07", "08"):
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}_s", m))
            if m in ("01", "02", "12"):
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}_w", m))
    spec = [["mean", "total_summer_mean_mwh", "tot_s"], ["mean", "total_winter_mean_mwh", "tot_w"], ["ratio", "total_ratio_summer_winter", "total_summer_mean_mwh", "total_winter_mean_mwh"],
            ["mean", "domestic_summer_mean_mwh", "dom_s"], ["mean", "domestic_winter_mean_mwh", "dom_w"], ["ratio", "domestic_ratio_summer_winter", "domestic_summer_mean_mwh", "domestic_winter_mean_mwh"],
            ["count", "months_2025", "tot_y"], ["argmax", "top_month", "tot_y"], ["argmin", "low_month", "tot_y"]]
    f = answer("q587", "Does Hong Kong use more electricity in summer or in winter?", "", spec, rows, [T],
               "C&SD, Hong Kong Energy Statistics table 915-91201: consumption_total a month (never its parts summed), MWh, 2025 (the newest whole year): "
               "the mean of June to August against the mean of January, February and December; homes (consumption_domestic) the same way. Consumption is "
               "counted by billing; C&SD notes some March 2023 consumption billed in April, not in the year used.")
    A["q587"]["sentence"] = (f"In summer, by far: Hong Kong used {f['total_ratio_summer_winter']:.2f} times as much electricity a month in June to August 2025 as in "
                             f"its winter months, and its homes {f['domestic_ratio_summer_winter']:.1f} times as much; {MONTH[int(f['top_month'])]} was the largest month, "
                             f"{MONTH[int(f['low_month'])]} the smallest.")

    # ---------------- q588: the Faroe Islands' wind and water
    T = "hagstova_faroe_electricity_annual"
    fo = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    assert set(fo.unit) == {"MWh"}
    fo = fo[fo.variable == "generation"]
    rows = []; spec = []
    for y in ("2025", "2015"):
        for s_ in ("total", "wind", "hydro", "thermal"):
            s = fo[(fo.entity == f"hagstova:fo:{s_}") & (fo.ts_utc.str[:4] == y)]; assert len(s) == 1, (s_, y)
            r = s.iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{s_}_{y}", s_))
            spec.append(["val", f"{s_}_mwh_{y}", f"{s_}_{y}"])
        spec += [["share", f"wind_share_pct_{y}", f"wind_mwh_{y}", f"total_mwh_{y}"], ["share", f"hydro_share_pct_{y}", f"hydro_mwh_{y}", f"total_mwh_{y}"],
                 ["share", f"thermal_share_pct_{y}", f"thermal_mwh_{y}", f"total_mwh_{y}"]]
    f = answer("q588", "How much of the Faroe Islands' electricity comes from wind and water, against ten years ago?", "", spec, rows, [T],
               "Statistics Faroe Islands, table UO03020, SEV's generation by source, MWh: wind and hydro against the line Total (never the sources summed "
               "for it), 2025 (the newest year) and 2015. Solar, tidal and biogas are small lines, not added to wind and water. SEV is the islands' utility; "
               "power made by others for their own use is not in the table.")
    for y in ("2025", "2015"):
        set_("q588", f, f"wind_hydro_share_pct_{y}", f[f"wind_share_pct_{y}"] + f[f"hydro_share_pct_{y}"])
    A["q588"]["sentence"] = (f"Less than ten years ago: wind and water made {f['wind_hydro_share_pct_2025']:.0f}% of the Faroe Islands' electricity in 2025 against "
                             f"{f['wind_hydro_share_pct_2015']:.0f}% in 2015. Wind rose from {f['wind_share_pct_2015']:.0f}% to {f['wind_share_pct_2025']:.0f}%, but "
                             f"generation grew {100 * (f['total_mwh_2025'] / f['total_mwh_2015'] - 1):.0f}% and fuel-burning (thermal) plants made {f['thermal_share_pct_2025']:.0f}%.")

    # ---------------- q589: Luxembourg's imports
    T = "statec_lu_electricity_trade_annual"; T2 = "statec_lu_electricity_generation_annual"
    tr = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); gn = read(T2, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    assert set(tr.unit) == {"MWh"} and set(gn.unit) == {"MWh"}
    rows = []; spec = []
    for y in ("2024", "2014"):
        for tb, d, e_, ro in ((T, tr, "statec_trade:lu:l01", "im"), (T, tr, "statec_trade:lu:l02", "ex"), (T2, gn, "statec_elec:lu:l02", "ng")):
            s = d[(d.entity == e_) & (d.ts_utc.str[:4] == y)]; assert len(s) == 1, (e_, y)
            r = s.iloc[0]; rows.append(row(tb, r.entity, r.variable, r.ts_utc, r.value, f"{ro}{y}", e_.split(":")[2]))
        spec += [["val", f"imports_mwh_{y}", f"im{y}"], ["val", f"exports_mwh_{y}", f"ex{y}"], ["val", f"net_generation_mwh_{y}", f"ng{y}"]]
    f = answer("q589", "How much of the electricity Luxembourg uses does it bring in from abroad?", "", spec, rows, [T, T2],
               "STATEC: imports (L01) and exports (L02) from DF_A4208, and net generation (L02) from DF_A4203 (also public in docs/licenses.md), MWh, 2024 "
               "(the newest year) and 2014. Electricity put to use in Luxembourg = net generation + imports - exports (losses inside it); the share brought "
               "in = (imports - exports) over that. The Vianden pumped-storage plant trades with the German grid; its flows are in both tables and net out "
               "only in part, so the share is a measure of the books, not of each plant.")
    for y in ("2024", "2014"):
        u_ = f[f"net_generation_mwh_{y}"] + f[f"imports_mwh_{y}"] - f[f"exports_mwh_{y}"]
        set_("q589", f, f"use_mwh_{y}", u_); set_("q589", f, f"net_import_share_pct_{y}", 100 * (f[f"imports_mwh_{y}"] - f[f"exports_mwh_{y}"]) / u_)
    A["q589"]["sentence"] = (f"About two thirds: in 2024 Luxembourg brought in, net of what it sent out, {f['net_import_share_pct_2024']:.0f}% of the "
                             f"{f['use_mwh_2024'] / 1e6:.1f} TWh it put to use, against {f['net_import_share_pct_2014']:.0f}% in 2014.")

    # ---------------- q590: southeast Europe's sun, December against June
    T = "energy_charts_southeast_europe_daily"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "geo", "x_type"], chunks=True):
        parts.append(ch[ch.x_type.isin(["Solar", "Load"]) & ch.ts_utc.str[:7].isin(["2025-12", "2025-06"])])
    se = pd.concat(parts); assert set(se.unit) == {"MWh"}
    se = se.assign(d=se.ts_utc.str[:10])
    rows = []; spec = []
    for mo in ("2025-12", "2025-06"):
        tg = f"{mo[:4]}_{mo[5:]}"
        for c in ("HU", "RO", "GR", "BG"):
            s = se[(se.geo == c) & (se.ts_utc.str[:7] == mo)]
            both = set(s[s.x_type == "Solar"].d) & set(s[s.x_type == "Load"].d)
            s = s[s.d.isin(both)]
            for ty, k in (("Solar", "sol"), ("Load", "load")):
                ss = s[s.x_type == ty]
                rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{c.lower()}_{k}_{tg}", r.d) for r in ss.itertuples()]
                rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"all_{k}_{tg}", r.d) for r in ss.itertuples()]
            spec += [["sum", f"{c.lower()}_sol_mwh_{tg}", f"{c.lower()}_sol_{tg}"], ["sum", f"{c.lower()}_load_mwh_{tg}", f"{c.lower()}_load_{tg}"],
                     ["share", f"{c.lower()}_share_pct_{tg}", f"{c.lower()}_sol_mwh_{tg}", f"{c.lower()}_load_mwh_{tg}"], ["count", f"{c.lower()}_days_{tg}", f"{c.lower()}_sol_{tg}"]]
        spec += [["sum", f"four_sol_mwh_{tg}", f"all_sol_{tg}"], ["sum", f"four_load_mwh_{tg}", f"all_load_{tg}"], ["share", f"four_share_pct_{tg}", f"four_sol_mwh_{tg}", f"four_load_mwh_{tg}"]]
    f = answer("q590", "How much of southeast Europe's electricity comes from the sun in December, against June?", "", spec, rows, [T],
               "Energy-Charts (Fraunhofer ISE), Hungary, Romania, Greece and Bulgaria: the day rows of Solar (public net production) and of Load, MWh, the "
               "days of December 2025 (the newest December) and of June 2025 on which a country holds both; solar's share of load, each country and the four "
               "together. Public net production leaves out panels on roofs that feed no public meter; trade across borders fills the rest of load.")
    A["q590"]["sentence"] = (f"The sun gave Hungary, Romania, Greece and Bulgaria {f['four_share_pct_2025_12']:.1f}% of the electricity they used in December 2025 "
                             f"against {f['four_share_pct_2025_06']:.0f}% in June 2025; Greece kept the most in December ({f['gr_share_pct_2025_12']:.0f}%), "
                             f"Romania the least ({f['ro_share_pct_2025_12']:.1f}%).")

    # ================= FC. Far from home
    # ---------------- q591: Brazil's homes against its industry
    T = "epe_brazil_consumption_monthly"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"], chunks=True):
        parts.append(ch[(ch.variable == "consumption") & ch.ts_utc.str[:4].isin(["2025", "2015", "2011"])])
    br = pd.concat(parts); assert set(br.unit) == {"MWh"}
    br = br.assign(sec=br.entity.str.split(":").str[4]); br = br[br.sec.isin(["residencial", "industrial"]) & br.value.notna()]
    rows = []; spec = []
    for sec in ("residencial", "industrial"):
        for y in ("2025", "2015", "2011"):
            s = br[(br.sec == sec) & (br.ts_utc.str[:4] == y)]
            rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{sec}_{y}", r.entity.split(":")[2]) for r in s.itertuples()]
            spec.append(["sum", f"{sec}_mwh_{y}", f"{sec}_{y}"])
        spec += [["pct", f"{sec}_growth_pct_2015_2025", f"{sec}_mwh_2025", f"{sec}_mwh_2015"], ["pct", f"{sec}_growth_pct_2011_2025", f"{sec}_mwh_2025", f"{sec}_mwh_2011"]]
    f = answer("q591", "Is the electricity Brazil's homes use growing faster than its industry's?", "", spec, rows, [T],
               "EPE, Statistical Yearbook of Electricity, raw data: consumption, MWh, the 27 states, the captive and free markets together, the sectors "
               "residencial (homes) and industrial; the other six (commerce, rural, public lighting, public power, public service, own use) are named "
               "and not added. 2025 (the newest year) against 2015, and against 2011, the first year held.")
    A["q591"]["sentence"] = (f"Yes: Brazil's homes used {f['residencial_growth_pct_2015_2025']:.0f}% more electricity in 2025 than in 2015 "
                             f"({f['residencial_mwh_2025'] / 1e6:.0f} TWh), its industry {f['industrial_growth_pct_2015_2025']:.0f}% more ({f['industrial_mwh_2025'] / 1e6:.0f} TWh); "
                             f"since 2011, the first year held, homes rose {f['residencial_growth_pct_2011_2025']:.0f}% and industry {f['industrial_growth_pct_2011_2025']:.0f}%.")

    # ---------------- q592: Panama's water (refused as asked)
    T = "sne_panama_generation_monthly"
    pa = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    assert set(pa.unit) == {"MWh"} and set(pa.variable) == {"generation_gross_total"}
    s = pa[pa.ts_utc.str[:4] == "2021"]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "y2021", r.ts_utc[:7]) for r in s.itertuples()]
    spec = [["sum", "total_mwh_2021", "y2021"], ["count", "months_2021", "y2021"]]
    f = answer("q592", "How much of Panama's electricity comes from water in the dry season, against the wet season?", "", spec, rows, [T],
               "Refused as asked: the table holds Panama's total gross generation a month (Cuadro GE-10, 1980 to 2021) with no split by source, so water's "
               "share is not held. Held: the newest year's total.")
    set_("q592", f, "newest_month", pa.ts_utc.max()[:7])
    A["q592"]["sentence"] = (f"Refused as asked: the table holds only Panama's total generation, with no split by source, and ends in {f['newest_month']}. Held: "
                             f"{f['total_mwh_2021'] / 1e6:.1f} TWh generated in 2021.")

    # ---------------- q593: Botswana's own electricity
    T = "statsbots_botswana_electricity_monthly"
    bw = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "freq"])
    assert set(bw.unit) == {"MWh"}
    bw = bw[(bw.freq == "P1M") & bw.variable.isin(["generation", "imports"])]
    mo26 = sorted(bw[(bw.variable == "generation") & (bw.ts_utc.str[:4] == "2026")].ts_utc.str[5:7])
    rows = []; spec = []
    for tg, y, ms in (("2025", "2025", None), ("2016", "2016", None), ("2026h", "2026", mo26), ("2025h", "2025", mo26)):
        for v, k in (("generation", "gen"), ("imports", "imp")):
            s = bw[(bw.variable == v) & (bw.ts_utc.str[:4] == y)]
            if ms is not None:
                s = s[s.ts_utc.str[5:7].isin(ms)]
            assert len(s) == (12 if ms is None else len(ms)), (tg, v)
            rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}_{tg}", r.ts_utc[:7]) for r in s.itertuples()]
            rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"both_{tg}", r.ts_utc[:7]) for r in s.itertuples()]
        spec += [["sum", f"generation_mwh_{tg}", f"gen_{tg}"], ["sum", f"imports_mwh_{tg}", f"imp_{tg}"], ["sum", f"supply_mwh_{tg}", f"both_{tg}"],
                 ["share", f"own_share_pct_{tg}", f"generation_mwh_{tg}", f"supply_mwh_{tg}"]]
    f = answer("q593", "How much of the electricity Botswana uses does it make itself?", "", spec, rows, [T],
               "Statistics Botswana, Electricity Generation and Distribution Stats Brief: generation (made in Botswana) against generation plus imports, "
               "MWh, 2025 (the newest whole year), 2016 (the first year held), and the months 2026 holds (January to June) against the same months of "
               "2025. The brief's distribution line is not used: its February 2026 is that month's generation printed again.")
    set_("q593", f, "months_2026", float(len(mo26)))
    A["q593"]["sentence"] = (f"Botswana made {f['own_share_pct_2026h']:.0f}% of its electricity itself from January to June 2026, against "
                             f"{f['own_share_pct_2025h']:.0f}% in the same months of 2025; over the whole of 2025 it made {f['own_share_pct_2025']:.0f}% and "
                             f"bought the rest abroad.")

    # ---------------- q594: Britain's batteries
    T = "desnz_uk_storage_annual"
    us = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    rows = []; spec = []
    for e_, y, ro in (("battery_grid_scale", "2025", "b25"), ("battery_grid_scale", "2020", "b20"), ("battery_grid_scale", "2024", "b24"), ("pumped_storage", "2025", "p25")):
        s = us[(us.entity == f"desnz_st:{e_}") & (us.variable == "power_capacity") & (us.ts_utc.str[:4] == y)]; assert len(s) == 1 and s.iloc[0].unit == "MW"
        r = s.iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, ro, e_))
    spec = [["val", "battery_mw_2025", "b25"], ["val", "battery_mw_2020", "b20"], ["val", "battery_mw_2024", "b24"], ["val", "pumped_mw_2025", "p25"],
            ["ratio", "battery_multiple_2020_2025", "battery_mw_2025", "battery_mw_2020"]]
    f = answer("q594", "How fast has Britain's battery storage grown since 2020?", "", spec, rows, [T],
               "DESNZ, DUKES 2026 table 5.16: power capacity (MW) of the type battery_grid_scale, 2020 and 2025 (the newest year), and of pumped storage. "
               "Batteries behind the meter (in homes and businesses) are not counted (DESNZ's note). Power capacity, not the energy a battery holds.")
    A["q594"]["sentence"] = (f"Britain's grid batteries could deliver {f['battery_mw_2025']:,.0f} MW at the end of 2025, {f['battery_multiple_2020_2025']:.1f} times "
                             f"the {f['battery_mw_2020']:,.0f} MW of 2020 and {100 * (f['battery_mw_2025'] / f['battery_mw_2024'] - 1):.0f}% more than in 2024; "
                             f"pumped storage stood at {f['pumped_mw_2025']:,.0f} MW.")

    # ---------------- q595: the EU's new solar
    T = "eurostat_electricity_capacity_annual"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_geo_code", "x_siec"], chunks=True):
        parts.append(ch[(ch.x_siec == "RA420") & (ch.variable == "net_capacity_total") & ch.ts_utc.str[:4].isin(["2024", "2023"])])
    pv = pd.concat(parts); assert set(pv.unit) == {"MW"}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"c{r.ts_utc[2:4]}", r.x_geo_code) for r in pv[pv.x_geo_code.isin(EU27)].itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"eu{r.ts_utc[2:4]}", r.x_geo_code) for r in pv[pv.x_geo_code == "EU27_2020"].itertuples()]
    spec = [["val", "eu27_mw_2024", "eu24"], ["val", "eu27_mw_2023", "eu23"], ["diff", "eu27_added_mw", "eu27_mw_2024", "eu27_mw_2023"]]
    f = answer("q595", "Which European Union country added the most solar capacity in the newest year held?", "", spec, rows, [T],
               "Eurostat nrg_inf_epc, solar photovoltaic (RA420; RA410, solar thermal, is not added), net capacity of all operators (net_capacity_total), "
               "MW: each member's 2024 (the newest year) less its 2023, and the EU27's own line. A change in capacity held is new capacity less any taken out.")
    p_ = pv[pv.x_geo_code.isin(EU27)].pivot_table(index="x_geo_code", columns=pv.ts_utc.str[:4], values="value", aggfunc="sum").dropna()
    chg = (p_["2024"] - p_["2023"]).sort_values(ascending=False)
    set_("q595", f, "members_held", float(len(chg)))
    for i in range(3):
        set_("q595", f, f"rank{i + 1}_geo", chg.index[i]); set_("q595", f, f"rank{i + 1}_added_mw", float(chg.iloc[i]))
    set_("q595", f, "top_share_pct_of_eu27_added", 100 * f["rank1_added_mw"] / f["eu27_added_mw"])
    A["q595"]["sentence"] = (f"{GEO[f['rank1_geo']]}: it added {f['rank1_added_mw'] / 1000:.1f} GW of solar panels in 2024, {f['top_share_pct_of_eu27_added']:.0f}% of the "
                             f"EU's {f['eu27_added_mw'] / 1000:.0f} GW; {GEO[f['rank2_geo']]} ({f['rank2_added_mw'] / 1000:.1f} GW) and {GEO[f['rank3_geo']]} "
                             f"({f['rank3_added_mw'] / 1000:.1f} GW) came next.")

    # ================= FD. The grid and the year
    # ---------------- q596: SPP's next-day forecast, winter against summer
    T = "spp_mtlf_hourly"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "vintage", "x_horizon_hours"], chunks=True):
        ch = ch[(ch.entity == "spp:SPP") & (ch.ts_utc >= "2025-06") & (ch.ts_utc < "2026-09")]
        h = pd.to_numeric(ch.x_horizon_hours, errors="coerce")
        parts.append(ch[(ch.variable == "load_actual_mw") | ((ch.variable == "load_forecast_mtlf_mw") & (h >= 15) & (h <= 38))])
    sp = pd.concat(parts); assert set(sp.unit) == {"MW"}
    sp = sp.sort_values("vintage").drop_duplicates(["variable", "ts_utc"], keep="last")
    fc = sp[sp.variable == "load_forecast_mtlf_mw"].set_index("ts_utc"); ac = sp[sp.variable == "load_actual_mw"].set_index("ts_utc")
    rows = []; spec = []
    for k, ms in (("winter_2025_26", ("2025-12", "2026-01", "2026-02")), ("summer_2025", ("2025-06", "2025-07", "2025-08")), ("summer_2026", ("2026-06", "2026-07", "2026-08"))):
        hs = sorted(t for t in fc.index if t[:7] in ms and t in ac.index and ac.loc[t, "value"] > 0)
        for t in hs:
            rows.append(row(T, "spp:SPP", "load_forecast_mtlf_mw", t, fc.loc[t, "value"], f"fc_{k}", fc.loc[t, "vintage"]))
            rows.append(row(T, "spp:SPP", "load_actual_mw", t, ac.loc[t, "value"], f"ac_{k}", ac.loc[t, "vintage"]))
        spec += [["count", f"hours_{k}", f"fc_{k}"], ["mean", f"fc_mean_mw_{k}", f"fc_{k}"], ["mean", f"ac_mean_mw_{k}", f"ac_{k}"]]
    f = answer("q596", "How far off is the Southwest Power Pool's forecast of the next day's demand in winter, against summer?", "", spec, rows, [T],
               "SPP's mid-term load forecast beside its actual load, the footprint (spp:SPP), MW an hour: for each hour, the forecast in the file published the "
               "day before at 09:00 central time (the rows 15 to 38 hours ahead), against the actual load printed for that hour (the newest printing). The "
               "mean of the absolute error over the actual, winter (December 2025 to February 2026) against the summers of 2025 and 2026 (June to August).")
    for k in ("winter_2025_26", "summer_2025", "summer_2026"):
        ss = [r_ for r_ in rows if r_["role"] == f"fc_{k}"]; aa = {r_["ts_utc"]: r_["value"] for r_ in rows if r_["role"] == f"ac_{k}"}
        set_("q596", f, f"mape_pct_{k}", 100 * sum(abs(r_["value"] - aa[r_["ts_utc"]]) / aa[r_["ts_utc"]] for r_ in ss) / len(ss))
    A["q596"]["sentence"] = (f"About as close in winter as in summer: SPP's forecast of the next day's demand missed by {f['mape_pct_winter_2025_26']:.1f}% an hour on "
                             f"average from December 2025 to February 2026, against {f['mape_pct_summer_2025']:.1f}% in the summer of 2025 and "
                             f"{f['mape_pct_summer_2026']:.1f}% in the summer of 2026.")

    # ---------------- q597: California's areas, winter peak against summer peak
    T = "caiso_area_load_hourly"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"], chunks=True):
        parts.append(ch[ch.ts_utc.str[:7].isin(["2025-12", "2026-01", "2026-02", "2025-06", "2025-07", "2025-08", "2025-09"])])
    ca = pd.concat(parts); assert set(ca.unit) == {"MW"}
    ca = ca.assign(season=ca.ts_utc.str[:7].map(lambda m: "winter" if m in ("2025-12", "2026-01", "2026-02") else "summer"))
    rows = []; spec = []
    for a_ in ("PGE-TAC", "SCE-TAC", "SDGE-TAC", "MWD-TAC", "VEA-TAC", "system"):
        n = a_.split("-")[0].lower()
        for se_ in ("winter", "summer"):
            s = ca[(ca.entity == f"caiso:{a_}") & (ca.season == se_)]
            rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{n}_{se_}", r.ts_utc[:13]) for r in s.itertuples()]
            spec.append(["max", f"{n}_{se_}_peak_mw", f"{n}_{se_}"])
        spec.append(["share", f"{n}_winter_over_summer_pct", f"{n}_winter_peak_mw", f"{n}_summer_peak_mw"])
    f = answer("q597", "Which part of California's grid uses the most power at its winter peak, against its summer peak?", "", spec, rows, [T],
               "CAISO OASIS, hourly actual load by transmission access charge (TAC) area, MW: each area's largest hour in winter (December 2025 to February "
               "2026) and in summer (June to September 2025). The five areas are PG&E's, Southern California Edison's, San Diego Gas & Electric's, the "
               "Metropolitan Water District's and Valley Electric's; caiso:system is their whole and is not added. The utilities outside CAISO "
               "(Los Angeles's, Sacramento's, Imperial's) are not in the table.")
    ar = ("PGE-TAC", "SCE-TAC", "SDGE-TAC", "MWD-TAC", "VEA-TAC")
    set_("q597", f, "top_winter_area", max(ar, key=lambda a_: f[f"{a_.split('-')[0].lower()}_winter_peak_mw"]))
    set_("q597", f, "top_summer_area", max(ar, key=lambda a_: f[f"{a_.split('-')[0].lower()}_summer_peak_mw"]))
    A["q597"]["sentence"] = (f"Southern California Edison's area, in winter as in summer: its winter peak was {f['sce_winter_peak_mw']:,.0f} MW, "
                             f"{f['sce_winter_over_summer_pct']:.0f}% of its summer peak ({f['sce_summer_peak_mw']:,.0f} MW); PG&E's area in the north peaked at "
                             f"{f['pge_winter_peak_mw']:,.0f} MW in winter, {f['pge_winter_over_summer_pct']:.0f}% of its summer peak.")

    # ---------------- q598: the EU's renewable shares
    T = "eurostat_renewable_shares_annual"
    rr = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_geo_code", "x_nrg_bal"])
    assert set(rr.unit) == {"pct"}
    rr = rr[(rr.x_nrg_bal == "REN") & rr.ts_utc.str[:4].isin(["2024", "2014"])]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"m{r.ts_utc[2:4]}", r.x_geo_code) for r in rr[rr.x_geo_code.isin(EU27)].itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"eu{r.ts_utc[2:4]}", r.x_geo_code) for r in rr[rr.x_geo_code == "EU27_2020"].itertuples()]
    spec = [["count", "members_2024", "m24"], ["max", "top_pct", "m24"], ["argmax", "top_geo", "m24"], ["min", "low_pct", "m24"], ["argmin", "low_geo", "m24"],
            ["val", "eu27_pct_2024", "eu24"], ["val", "eu27_pct_2014", "eu14"]]
    f = answer("q598", "Which European Union country gets the most of its energy from renewables, and which rose the most in ten years?", "", spec, rows, [T],
               "Eurostat nrg_ind_ren, the overall share of energy from renewable sources (REN, the Renewable Energy Directive's measure), %, the 27 members, "
               "2024 (the newest year every member holds; 2025 is partial and provisional) and 2014; the EU27's own line beside.")
    p_ = rr[rr.x_geo_code.isin(EU27)].pivot_table(index="x_geo_code", columns=rr.ts_utc.str[:4], values="value", aggfunc="sum").dropna()
    ri = (p_["2024"] - p_["2014"]).sort_values(ascending=False)
    set_("q598", f, "rise_geo", ri.index[0]); set_("q598", f, "rise_points", float(ri.iloc[0])); set_("q598", f, "rise_from_pct", float(p_.loc[ri.index[0], "2014"]))
    A["q598"]["sentence"] = (f"{GEO[f['top_geo']]} got the most, {f['top_pct']:.0f}% of its energy from renewables in 2024; {GEO[f['rise_geo']]} rose the most since 2014, "
                             f"{f['rise_points']:.0f} points from {f['rise_from_pct']:.0f}%. {GEO[f['low_geo']]} had the least ({f['low_pct']:.0f}%); the EU as a whole "
                             f"{f['eu27_pct_2024']:.0f}%, up from {f['eu27_pct_2014']:.0f}%.")

    # ---------------- q599: electricity's share of final energy
    T = "eurostat_electrification_rate_annual"
    er = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_geo_code", "x_nrg_bal"])
    assert set(er.unit) == {"pct"}
    er = er[(er.x_nrg_bal == "FC_E") & (er.ts_utc.str[:4] == "2023")]
    cn = er[~(er.x_geo_code.str.startswith("EU") | er.x_geo_code.str.startswith("EA"))]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "c", r.x_geo_code) for r in cn.itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "eu", r.x_geo_code) for r in er[er.x_geo_code == "EU27_2020"].itertuples()]
    spec = [["count", "countries_2023", "c"], ["min", "low_pct", "c"], ["argmin", "low_geo", "c"], ["val", "eu27_pct", "eu"]]
    f = answer("q599", "In which European country does electricity make up the largest share of the energy people and firms use?", "", spec, rows, [T],
               "Eurostat nrg_ind_re, rate of electrification of final energy consumption (FC_E), %, 2023 (the newest year), every country held; the "
               "aggregates (codes beginning EU or EA) are left out and the EU27's own line is given beside. Iceland and Norway are not members of the EU.")
    od = cn.sort_values("value", ascending=False)
    for i in range(3):
        set_("q599", f, f"rank{i + 1}_geo", od.x_geo_code.iloc[i]); set_("q599", f, f"rank{i + 1}_pct", float(od.value.iloc[i]))
    A["q599"]["sentence"] = (f"{GEO[f['rank1_geo']]}: electricity made up {f['rank1_pct']:.0f}% of the energy its people and firms used in 2023, then "
                             f"{GEO[f['rank2_geo']]} ({f['rank2_pct']:.0f}%) and {GEO[f['rank3_geo']]} ({f['rank3_pct']:.0f}%); in the EU as a whole "
                             f"{f['eu27_pct']:.0f}%, and least in {GEO[f['low_geo']]} ({f['low_pct']:.0f}%).")

    # ---------------- q600: the longest lull of Texas's wind
    T = "ercot_wind_solar_output_hourly"
    wd = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    assert set(wd.unit) == {"MW"}
    wd = wd[(wd.variable == "wind_generation_mw") & wd.ts_utc.str[:4].isin(["2023", "2024", "2025"])].sort_values("ts_utc")
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"y{r.ts_utc[:4]}", r.ts_utc[:13]) for r in wd.itertuples()]
    spec = [["max", f"peak_mw_{y}", f"y{y}"] for y in ("2023", "2024", "2025")]
    f = answer("q600", "How long was the longest lull of Texas's wind farms this year, against last year?", "", spec, rows, [T],
               "ERCOT's yearly wind and solar workbooks, hourly wind output (ERCOT.WIND.GEN), MW: each whole year held, 2023 to 2025 (2026 is not held: the "
               "public list keeps 2023, 2024 and 2025; the table's six 2026 rows are the last hours of 2025 in central time). A lull is a run of "
               "consecutive hours below a tenth of that year's highest hour; the longest run each year, and the hours below that line in all.")
    for y in ("2023", "2024", "2025"):
        s = wd[wd.ts_utc.str[:4] == y]; th = f[f"peak_mw_{y}"] / 10
        t_ = pd.to_datetime(s.ts_utc.str[:13], format="%Y-%m-%dT%H"); lo = (s.value < th).values
        best, bstart, run, start, prev = 0, "", 0, "", None
        for tt, l_, ts in zip(t_, lo, s.ts_utc):
            if l_:
                run = run + 1 if run and prev is not None and tt - prev == pd.Timedelta(hours=1) else 1
                start = ts if run == 1 else start
                if run > best:
                    best, bstart = run, start
            else:
                run = 0
            prev = tt
        set_("q600", f, f"lull_hours_{y}", float(best)); set_("q600", f, f"lull_start_{y}", bstart[:13]); set_("q600", f, f"hours_below_{y}", float(lo.sum()))
    A["q600"]["sentence"] = (f"2026 is not held; in 2025 the longest lull of Texas's wind farms, below a tenth of the year's highest hour, lasted "
                             f"{f['lull_hours_2025']:.0f} hours (from {f['lull_start_2025'][8:10].lstrip('0')} {MONTH[int(f['lull_start_2025'][5:7])]}), against "
                             f"{f['lull_hours_2024']:.0f} hours in 2024 and {f['lull_hours_2023']:.0f} in 2023.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_af.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAF.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
