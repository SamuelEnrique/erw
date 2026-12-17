"""Chain 920, Part BI, route 1: answer the twenty questions of questions_bi.md (q1161 to q1180) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1161.csv to q1180.csv,
their .py and .do files, and answersBI.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bi.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1161, 1181)]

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
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def pc(a, b):
        return float(100 * (a / b - 1))

    def rank(d, y, high=True):
        order = sorted(d, key=lambda k: (-d[k], k) if high else (d[k], k))
        return order.index(y) + 1, order[0]

    def years_(q, f, d, key):
        for y in sorted(d):
            set_(q, f, f"{key}_{y}", d[y])
        set_(q, f, "first_year", min(d)); set_(q, f, "years", len(d))

    def ym9(d, mm):
        """d: Series indexed by YYYY-MM; the sum over months 01..mm of each year holding all of them."""
        out = {}
        for y in sorted({k[:4] for k in d.index}):
            ks = [f"{y}-{m:02d}" for m in range(1, mm + 1)]
            if all(k in d.index for k in ks):
                out[y] = float(sum(d[k] for k in ks))
        return out

    def ext(s, high=True):
        """the key with the highest (lowest) value, ties to the later (earlier) key, as route 2 takes them."""
        return max(s.index, key=lambda k: (s[k], k)) if high else min(s.index, key=lambda k: (s[k], k))

    import calendar
    def S(d, cols):
        """the columns as strings, missing as ''."""
        for c in cols:
            d[c] = d[c].astype(str).replace("nan", "")
        return d

    def num(s):
        return pd.to_numeric(s, errors="coerce")

    def first_max(dct):
        """the key with the highest value, ties to the earliest key, as route 2 takes them."""
        return sorted(dct, key=lambda k: (-dct[k], k))[0]

    def first_min(dct):
        return sorted(dct, key=lambda k: (dct[k], k))[0]

    def mdays(ym):
        return calendar.monthrange(int(ym[:4]), int(ym[5:7]))[1]

    MONTH = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    SER = ["entity", "variable", "ts_utc", "value"]
    BA = {"CISO": "California's (CAISO)", "ERCO": "Texas's (ERCOT)", "ISNE": "New England's (ISO-NE)", "MISO": "the Midwest's (MISO)", "NYIS": "New York's (NYISO)",
          "PJM": "the mid-Atlantic's (PJM)", "SWPP": "the central plains' (SPP)"}

    # ================= BI1. Winter on the grid
    # ---------------- q1161
    T = "eia930_demand_weather"
    d = S(read(T, usecols=SER + ["x_at"]), ["x_at"])
    d = d[d.variable.isin(["winter_peak_mw", "summer_peak_mw"])].copy()
    d["ba"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]; d["s"] = d.variable.str.split("_").str[0]
    p = d.pivot_table(index=["ba", "y"], columns="s", values="value", aggfunc="sum").dropna()
    at = {(r.ba, r.y, r.s): r.x_at for r in d.itertuples()}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"the {r.s}'s highest hour (MW)", f"{r.ba} {r.y} {r.x_at}") for r in d.itertuples()]
    f = answer("q1161", "In which of America's grids did a cold winter day add more electricity use than a hot summer day, in 2025?", "", [], rows, [T],
               "The ERW's demand and weather table, from EIA-930's hourly demand: each grid operator's highest hour of winter (December of the year before to February) and of summer "
               "(June to September) in each local year; the years that hold both, 2022 to 2026. Peaks are hours, not days; New England's summer peaks of 2025 and 2026 are not held.")
    for (ba, y), r in p.iterrows():
        set_("q1161", f, f"winter_mw_{ba}_{y}", float(r.winter)); set_("q1161", f, f"summer_mw_{ba}_{y}", float(r.summer))
        set_("q1161", f, f"winter_over_summer_pct_{ba}_{y}", float(100 * r.winter / r.summer))
    p25 = p.xs("2025", level="y")
    set_("q1161", f, "grids_2025", len(p25)); set_("q1161", f, "winter_above_summer_2025", int((p25.winter > p25.summer).sum()))
    set_("q1161", f, "closest_2025", first_max((p25.winter / p25.summer).to_dict()))
    for ba in p25.index:
        set_("q1161", f, f"winter_at_{ba}_2025", at[(ba, "2025", "winter")]); set_("q1161", f, f"summer_at_{ba}_2025", at[(ba, "2025", "summer")])
    set_("q1161", f, "years", ";".join(sorted(p.index.get_level_values("y").unique())))
    wins = sorted(f"{ba} {y}" for (ba, y), r in p.iterrows() if r.winter > r.summer)
    set_("q1161", f, "winter_above_summer_any", ";".join(wins)); set_("q1161", f, "winter_above_summer_count", len(wins)); set_("q1161", f, "pairs", len(p))
    set_("q1161", f, "isne_summer_2025_held", ("ISNE", "2025") in p.index)
    set_("q1161", f, "refused_in_part", "the table holds each season's highest hour, not each day's use")
    A["q1161"]["sentence"] = (f"Answered in part, by each season's highest hour: in none of the {f['grids_2025']} grids held for 2025 did the winter's highest hour pass the summer's. "
                              f"Texas's came closest, {f['winter_over_summer_pct_ERCO_2025']:.0f}% of its summer peak ({f['winter_mw_ERCO_2025'] / 1e3:.1f} GW on 20 February against "
                              f"{f['summer_mw_ERCO_2025'] / 1e3:.1f} GW on 18 August); California's winter peak was {f['winter_over_summer_pct_CISO_2025']:.0f}% of its summer's. "
                              f"In none of the {f['pairs']} grid years held (2022 to 2026) did winter pass summer.")
    assert f["closest_2025"] == "ERCO" and f["winter_above_summer_count"] == 0

    # ---------------- q1162
    T = "eia_capacity_factors_monthly"
    d = read(T, usecols=SER)
    d = d[(d.variable == "capacity_factor") & d.entity.isin(["eia_epa_cf:wind:all", "eia_epa_cf:solar:photovoltaic"])].copy()
    d["k"] = d.entity.str.split(":").str[1]; d["ym"] = d.ts_utc.str[:7]
    rows = [row(T, r.entity, "capacity_factor", r.ts_utc, r.value, f"{r.k}'s capacity factor in the month", r.ym) for r in d.itertuples()]
    f = answer("q1162", "In which month of 2025 did America's wind farms run hardest, and its solar farms least, and how hard did each run in December 2025?", "", [], rows, [T],
               "EIA's Electric Power Annual, tables 4.8.A and 4.8.B: the capacity factor of utility-scale generators a month (the energy made over what the capacity could have made "
               "running the whole month), wind (all) and solar photovoltaic, 2023 to 2025.")
    for k, g in d.groupby("k"):
        s = dict(zip(g.ym, g.value.astype(float)))
        for ym in sorted(s):
            set_("q1162", f, f"{k}_{ym}", s[ym])
        for y in ("2023", "2024", "2025"):
            dy = {ym: v for ym, v in s.items() if ym[:4] == y}
            set_("q1162", f, f"{k}_months_{y}", len(dy))
            set_("q1162", f, f"{k}_top_month_{y}", first_max(dy)); set_("q1162", f, f"{k}_low_month_{y}", first_min(dy))
            set_("q1162", f, f"{k}_top_{y}", dy[first_max(dy)]); set_("q1162", f, f"{k}_low_{y}", dy[first_min(dy)])
    set_("q1162", f, "wind_dec_2025", f["wind_2025-12"]); set_("q1162", f, "solar_dec_2025", f["solar_2025-12"])
    A["q1162"]["sentence"] = (f"America's wind farms ran hardest in {MONTH[int(f['wind_top_month_2025'][5:]) - 1]} 2025, at {100 * f['wind_top_2025']:.1f}% of their capacity, and least in "
                              f"{MONTH[int(f['wind_low_month_2025'][5:]) - 1]} ({100 * f['wind_low_2025']:.1f}%); solar farms least in {MONTH[int(f['solar_low_month_2025'][5:]) - 1]} "
                              f"({100 * f['solar_low_2025']:.1f}%) and most in {MONTH[int(f['solar_top_month_2025'][5:]) - 1]} ({100 * f['solar_top_2025']:.1f}%). In December 2025 wind ran at "
                              f"{100 * f['wind_dec_2025']:.1f}%, solar at {100 * f['solar_dec_2025']:.1f}%.")

    # ---------------- q1163
    T = "caiso_curtailment_profile"
    d = read(T, usecols=SER)
    d = d[d.variable == "curtailed_solar_mwh"].copy(); d["ym"] = d.ts_utc.str[:7]
    m = dict(zip(d.ym, d.value.astype(float)))
    rows = [row(T, "caiso:ISO", "curtailed_solar_mwh", r.ts_utc, r.value, "solar curtailed in the month (MWh)", r.ym) for r in d.itertuples()]
    f = answer("q1163", "In which month of the year does California throw away the most solar power, and how much did it throw away in the months of 2026 held (to October), against the same months of 2019?", "", [], rows, [T],
               "The ERW's curtailment profile from CAISO's production and curtailment data: solar curtailed, MWh a month, January 2019 to November 2026; each calendar month's mean over "
               "the seven full years 2019 to 2025. A month is written when 90% of its days are held. Curtailment is solar the grid could not take or did not want, for any reason.")
    for ym in sorted(m):
        set_("q1163", f, f"solar_mwh_{ym}", m[ym])
    set_("q1163", f, "months", len(m)); set_("q1163", f, "first_month", min(m)); set_("q1163", f, "last_month", max(m))
    full = [str(y) for y in range(2019, 2026)]
    mean = {f"{mm:02d}": float(pd.Series([m[f"{y}-{mm:02d}"] for y in full]).mean()) for mm in range(1, 13)}
    for mm, v in mean.items():
        set_("q1163", f, f"mean_2019_2025_m{mm}", v)
    set_("q1163", f, "top_calendar_month", first_max(mean)); set_("q1163", f, "low_calendar_month", first_min(mean))
    tops = {}
    jo = {}
    for y in full + ["2026"]:
        dy = {ym: v for ym, v in m.items() if ym[:4] == y}
        set_("q1163", f, f"top_month_{y}", first_max(dy))
        if y != "2026":
            tops[first_max(dy)[5:]] = tops.get(first_max(dy)[5:], 0) + 1
        jo[y] = sum(m[f"{y}-{mm:02d}"] for mm in range(1, 11))
        set_("q1163", f, f"jan_oct_{y}", jo[y]); set_("q1163", f, f"year_{y}", sum(dy.values()))
    set_("q1163", f, "top_month_years_mode", first_max(tops)); set_("q1163", f, "top_month_years_mode_n", tops[first_max(tops)])
    set_("q1163", f, "jan_oct_2026_times_2019", jo["2026"] / jo["2019"]); set_("q1163", f, "jan_oct_rank_2026", rank(jo, "2026")[0])
    A["q1163"]["sentence"] = (f"April: California threw away the most solar in {MONTH[int(f['top_calendar_month']) - 1]} on average over 2019 to 2025 (the top month in "
                              f"{f['top_month_years_mode_n']} of the 7 years), and the least in {MONTH[int(f['low_calendar_month']) - 1]}. From January to October 2026 it threw away "
                              f"{f['jan_oct_2026'] / 1e6:.2f} TWh, {f['jan_oct_2026_times_2019']:.1f} times the same months of 2019 ({f['jan_oct_2019'] / 1e6:.2f} TWh), the most of the 8 years.")
    assert f["top_calendar_month"] == "04" and f["jan_oct_rank_2026"] == 1

    # ---------------- q1164
    T = "aedg_alaska_generation_monthly"
    d = read(T, usecols=SER)
    d["y"] = d.ts_utc.str[:4]; d["fuel"] = d.entity.str.split(":").str[-1]; d["m"] = d.ts_utc.str[5:7]
    OIL = ["distillate_oil", "jet_fuel", "waste_oil", "residual_oil"]
    tot = d.groupby("y").value.sum(); oil = d[d.fuel.isin(OIL)].groupby("y").value.sum()
    om = d[d.fuel.isin(OIL) & (d.y == "2021")].groupby("m").value.sum()
    f21 = d[d.y == "2021"].groupby("fuel").value.sum()
    rows = [row(T, "aedg:ak", "generation, all fuels", f"{y}-01-01T00:00:00Z", v, "the year's generation, every service area held (MWh)", y) for y, v in tot.items()]
    rows += [row(T, "aedg:ak", "generation, oil", f"{y}-01-01T00:00:00Z", v, "the year's generation from oil: distillate, jet fuel, waste and residual oil (MWh)", y) for y, v in oil.items()]
    rows += [row(T, "aedg:ak", "generation, oil", f"2021-{mm}-01T00:00:00Z", v, "the month's generation from oil, 2021 (MWh)", f"2021-{mm}") for mm, v in om.items()]
    f = answer("q1164", "How much of Alaska's electricity came from oil in 2021, against 2001, and in which month of 2021 the most?", "", [], rows, [T],
               "The Alaska Energy Data Gateway (ACEP, University of Alaska Fairbanks), generation a month by service area and fuel, 2001 to 2021; oil is distillate, jet fuel, waste oil "
               "and residual oil; negatives (storage) as published. Not all of Alaska: the gateway's 2021 sum is 5.1 TWh, EIA's total 6.6 TWh.")
    for y in tot.index:
        set_("q1164", f, f"total_mwh_{y}", float(tot[y])); set_("q1164", f, f"oil_mwh_{y}", float(oil.get(y, 0.0))); set_("q1164", f, f"oil_share_{y}", float(100 * oil.get(y, 0.0) / tot[y]))
    set_("q1164", f, "oil_top_month_2021", first_max(om.to_dict())); set_("q1164", f, "oil_low_month_2021", first_min(om.to_dict()))
    for mm, v in om.items():
        set_("q1164", f, f"oil_mwh_2021_m{mm}", float(v))
    tf = first_max(f21.to_dict())
    set_("q1164", f, "top_fuel_2021", tf); set_("q1164", f, "top_fuel_share_2021", float(100 * f21[tf] / tot["2021"]))
    set_("q1164", f, "hydro_share_2021", float(100 * f21["hydro"] / tot["2021"])); set_("q1164", f, "gas_share_2021", float(100 * f21["natural_gas"] / tot["2021"]))
    sh = (oil / tot).to_dict()
    set_("q1164", f, "oil_share_rank_low_2021", rank(sh, "2021", False)[0]); set_("q1164", f, "oil_share_lowest_year", rank(sh, "2021", False)[1])
    A["q1164"]["sentence"] = (f"In the service areas the gateway holds, oil made {f['oil_share_2021']:.1f}% of Alaska's electricity in 2021, against {f['oil_share_2001']:.1f}% in 2001; "
                              f"natural gas made the most ({f['gas_share_2021']:.0f}%), then water ({f['hydro_share_2021']:.0f}%). Oil made the most in "
                              f"{MONTH[int(f['oil_top_month_2021']) - 1]} 2021 and the least in {MONTH[int(f['oil_low_month_2021']) - 1]}.")

    # ---------------- q1165
    T = "cer_gas_trade"
    d = read(T, usecols=SER)
    d = d[(d.entity == "cer_gas_trade:CA") & (d.variable == "exports") & (d.ts_utc.str[:4] == "2025")].copy(); d["ym"] = d.ts_utc.str[:7]
    m = dict(zip(d.ym, d.value.astype(float)))
    pdd = {ym: v / mdays(ym) for ym, v in m.items()}
    rows = [row(T, "cer_gas_trade:CA", "exports", r.ts_utc, r.value, "pipeline exports to the US in the month (Mcf)", r.ym) for r in d.itertuples()]
    f = answer("q1165", "In which months of 2025 did Canada send the US the most and the least natural gas, and how much more in winter than in summer?", "", [], rows, [T],
               "The Canada Energy Regulator's Natural Gas Trade Summary, pipeline exports to the US, thousand cubic feet (Mcf) a month, 2025; a day's average divides by the month's days. "
               "Winter is January, February and December 2025; summer June to August 2025.")
    for ym in sorted(m):
        set_("q1165", f, f"exports_mcf_{ym}", m[ym]); set_("q1165", f, f"per_day_mcf_{ym}", pdd[ym])
    set_("q1165", f, "months_2025", len(m)); set_("q1165", f, "total_2025", sum(m.values()))
    hi, lo = first_max(pdd), first_min(pdd)
    set_("q1165", f, "top_month", hi); set_("q1165", f, "low_month", lo); set_("q1165", f, "top_per_day", pdd[hi]); set_("q1165", f, "low_per_day", pdd[lo])
    set_("q1165", f, "top_over_low_pct", pc(pdd[hi], pdd[lo]))
    w = ("2025-01", "2025-02", "2025-12"); s_ = ("2025-06", "2025-07", "2025-08")
    wpd = sum(m[k] for k in w) / sum(mdays(k) for k in w); spd = sum(m[k] for k in s_) / sum(mdays(k) for k in s_)
    set_("q1165", f, "winter_per_day", wpd); set_("q1165", f, "summer_per_day", spd); set_("q1165", f, "winter_over_summer_pct", pc(wpd, spd))
    set_("q1165", f, "top_month_by_volume", first_max(m))
    A["q1165"]["sentence"] = (f"Canada sent the US the most gas by pipeline in {MONTH[int(hi[5:]) - 1]} 2025, {f['top_per_day'] / 1e6:.2f} billion cubic feet a day, and the least in "
                              f"{MONTH[int(lo[5:]) - 1]} ({f['low_per_day'] / 1e6:.2f}), {f['top_over_low_pct']:.0f}% more. In the winter months it sent {f['winter_over_summer_pct']:.0f}% more a day "
                              f"than in summer; {f['total_2025'] / 1e9:.2f} trillion cubic feet in the year.")

    # ================= BI2. Homes, meters and bills
    # ---------------- q1166
    T = "eia861_dynamic_pricing"
    d = S(read(T, usecols=SER + ["x_state", "x_tou_residential"]), ["x_state", "x_tou_residential"])
    d = d[d.variable == "customers_enrolled_residential"].copy(); d["y"] = d.ts_utc.str[:4]; d["value"] = d.value.astype(float)
    st = d.groupby(["y", "x_state"]).value.sum()
    rows = [row(T, "eia861_dp:" + s, "customers_enrolled_residential", f"2025-01-01T00:00:00Z", v, "homes enrolled in dynamic pricing, the state's utilities summed", s)
            for s, v in st.xs("2025").items()]
    tt = d.groupby("y").value.sum()
    rows += [row(T, "eia861_dp:US", "customers_enrolled_residential", f"{y}-01-01T00:00:00Z", v, "homes enrolled in dynamic pricing, every utility", y) for y, v in tt.items()]
    f = answer("q1166", "In which states did the most homes pay time-of-use prices for electricity in 2025, and how many homes in all, against 2020?", "", [], rows, [T],
               "EIA-861's dynamic pricing file: homes (residential customers) enrolled in a utility's dynamic pricing programs, which EIA counts together (time-of-use, real-time, "
               "variable peak, critical peak pricing and critical peak rebates); summed over each state's utilities. EIA's time-of-use flag marks a utility that offers it, not the homes on it.")
    tou = d[d.x_tou_residential == "Y"].groupby("y").value.sum(); nut = d[d.value > 0].groupby("y").size()
    for y in tt.index:
        set_("q1166", f, f"res_total_{y}", float(tt[y])); set_("q1166", f, f"res_tou_flag_{y}", float(tou.get(y, 0.0))); set_("q1166", f, f"utilities_enrolling_{y}", int(nut.get(y, 0)))
    s25 = st.xs("2025").to_dict()
    for k, v in s25.items():
        set_("q1166", f, f"res_{k}_2025", float(v))
    o = sorted(s25, key=lambda k: (-s25[k], k))
    set_("q1166", f, "top_state", o[0]); set_("q1166", f, "second_state", o[1]); set_("q1166", f, "third_state", o[2])
    set_("q1166", f, "top_share_pct", float(100 * s25[o[0]] / sum(s25.values()))); set_("q1166", f, "top3_share_pct", float(100 * sum(s25[k] for k in o[:3]) / sum(s25.values())))
    set_("q1166", f, "change_2025_vs_2020_pct", pc(tt["2025"], tt["2020"])); set_("q1166", f, "states_2025", sum(1 for v in s25.values() if v > 0))
    set_("q1166", f, "refused_in_part", "EIA counts the dynamic pricing programs together; time-of-use alone is not held")
    A["q1166"]["sentence"] = (f"Answered in part, for dynamic pricing as EIA counts it (time-of-use among others): {f['res_total_2025'] / 1e6:.1f} million homes were enrolled in 2025, "
                              f"{f['change_2025_vs_2020_pct']:+.0f}% on 2020 ({f['res_total_2020'] / 1e6:.1f} million). California had the most, {f['res_CA_2025'] / 1e6:.1f} million "
                              f"({f['top_share_pct']:.0f}%), then Michigan ({f['res_MI_2025'] / 1e6:.1f}) and Maryland ({f['res_MD_2025'] / 1e6:.1f}).")
    assert (f["top_state"], f["second_state"], f["third_state"]) == ("CA", "MI", "MD")

    # ---------------- q1167
    T = "eia861_demand_response"
    d = S(read(T, usecols=SER + ["x_state"]), ["x_state"]); d["y"] = d.ts_utc.str[:4]; d["value"] = d.value.astype(float)
    pot = d[d.variable == "potential_peak_savings_total"].groupby(["y", "x_state"]).value.sum()
    act = d[d.variable == "actual_peak_savings_total"].groupby("y").value.sum(); cus = d[d.variable == "customers_enrolled_total"].groupby("y").value.sum()
    pt = pot.groupby(level="y").sum()
    rows = [row(T, "eia861_dr:" + s, "potential_peak_savings_total", "2025-01-01T00:00:00Z", v, "potential peak savings, the state's utilities summed (MW)", s) for s, v in pot.xs("2025").items()]
    rows += [row(T, "eia861_dr:US", "potential_peak_savings_total", f"{y}-01-01T00:00:00Z", v, "potential peak savings, every utility (MW)", y) for y, v in pt.items()]
    rows += [row(T, "eia861_dr:US", "actual_peak_savings_total", f"{y}-01-01T00:00:00Z", v, "actual peak savings, every utility (MW)", y) for y, v in act.items()]
    rows += [row(T, "eia861_dr:US", "customers_enrolled_total", f"{y}-01-01T00:00:00Z", v, "customers enrolled, every utility", y) for y, v in cus.items()]
    f = answer("q1167", "Which states' utilities could cut the most peak demand with demand response in 2025, and how much in all, against 2015?", "", [], rows, [T],
               "EIA-861's demand response file: potential peak savings (MW, what the programs could cut at the peak) and actual peak savings (what they did cut), every sector, summed "
               "over each state's utilities; customers enrolled beside. A utility reports what it runs; programs run by a grid operator alone are not here.")
    for y in pt.index:
        set_("q1167", f, f"potential_mw_{y}", float(pt[y])); set_("q1167", f, f"actual_mw_{y}", float(act.get(y, 0.0))); set_("q1167", f, f"customers_{y}", float(cus.get(y, 0.0)))
    s25 = pot.xs("2025").to_dict(); o = sorted(s25, key=lambda k: (-s25[k], k))
    for k in o[:10]:
        set_("q1167", f, f"potential_mw_{k}_2025", float(s25[k]))
    set_("q1167", f, "top_state", o[0]); set_("q1167", f, "second_state", o[1]); set_("q1167", f, "third_state", o[2])
    set_("q1167", f, "top_share_pct", float(100 * s25[o[0]] / sum(s25.values())))
    set_("q1167", f, "potential_change_pct", pc(pt["2025"], pt["2015"])); set_("q1167", f, "actual_change_pct", pc(act["2025"], act["2015"]))
    set_("q1167", f, "customers_change_pct", pc(cus["2025"], cus["2015"])); set_("q1167", f, "potential_max_year", first_max(pt.to_dict()))
    shr = {y: float(100 * act[y] / pt[y]) for y in pt.index}
    set_("q1167", f, "actual_of_potential_min_pct", min(shr.values())); set_("q1167", f, "actual_of_potential_max_pct", max(shr.values()))
    A["q1167"]["sentence"] = (f"Florida's utilities could cut the most, {f['potential_mw_FL_2025'] / 1e3:.1f} GW at the peak ({f['top_share_pct']:.0f}% of the US), then Alabama's "
                              f"({f['potential_mw_AL_2025'] / 1e3:.1f} GW) and Minnesota's ({f['potential_mw_MN_2025'] / 1e3:.1f}). In all {f['potential_mw_2025'] / 1e3:.1f} GW in 2025, "
                              f"{f['potential_change_pct']:+.0f}% on 2015 ({f['potential_mw_2015'] / 1e3:.1f}); they cut {f['actual_mw_2025'] / 1e3:.1f} GW in fact.")
    assert (f["top_state"], f["second_state"], f["third_state"]) == ("FL", "AL", "MN")

    # ---------------- q1168
    T = "eia861_net_metering"
    V = ["photovoltaic_capacity_mw_residential", "photovoltaic_capacity_mw_commercial", "photovoltaic_capacity_mw_industrial",
         "photovoltaic_customers_residential", "photovoltaic_customers_commercial", "photovoltaic_customers_industrial"]
    d = read(T, usecols=SER); d["y"] = d.ts_utc.str[:4]
    d = d[d.y.isin(["2015", "2025"]) & d.variable.isin(V)].copy(); d["value"] = d.value.astype(float)
    c = d.groupby(["variable", "y"]).value.sum()
    rows = [row(T, "eia861_nm:US", v, f"{y}-01-01T00:00:00Z", x, "net-metered solar, every utility summed", f"{v} {y}") for (v, y), x in c.items()]
    f = answer("q1168", "How much net-metered capacity did America's businesses have in 2025, against its homes, and which grew faster since 2015?", "", [], rows, [T],
               "EIA-861's net metering file, photovoltaic capacity (MW) and customers, by sector, every utility summed; businesses are the commercial and industrial sectors. "
               "Net metering is solar behind a customer's meter that can send power back; other solar is not here.")
    for (v, y), x in c.items():
        set_("q1168", f, f"{v}_{y}", float(x))
    for y in ("2015", "2025"):
        res = c[("photovoltaic_capacity_mw_residential", y)]; bus = c[("photovoltaic_capacity_mw_commercial", y)] + c[("photovoltaic_capacity_mw_industrial", y)]
        set_("q1168", f, f"res_mw_{y}", float(res)); set_("q1168", f, f"bus_mw_{y}", float(bus)); set_("q1168", f, f"bus_share_{y}", float(100 * bus / (res + bus)))
    set_("q1168", f, "res_times", f["res_mw_2025"] / f["res_mw_2015"]); set_("q1168", f, "bus_times", f["bus_mw_2025"] / f["bus_mw_2015"])
    A["q1168"]["sentence"] = (f"America's businesses had {f['bus_mw_2025'] / 1e3:.1f} GW of net-metered solar in 2025, against {f['res_mw_2025'] / 1e3:.1f} GW on homes; homes grew faster, "
                              f"{f['res_times']:.1f} times 2015's {f['res_mw_2015'] / 1e3:.1f} GW, against {f['bus_times']:.1f} times for businesses ({f['bus_mw_2015'] / 1e3:.1f} GW). Businesses' "
                              f"share fell from {f['bus_share_2015']:.0f}% to {f['bus_share_2025']:.0f}%.")

    # ---------------- q1169
    T = "lbnl_tracking_the_sun"
    d = S(read(T, usecols=SER + ["geo", "x_segment"]), ["geo", "x_segment"])
    d = d[(d.x_segment == "RES") & d.variable.isin(["capacity_dc", "systems"])].copy(); d["y"] = d.ts_utc.str[:4]; d["st"] = d.geo.str[3:]
    p = d.pivot_table(index=["y", "st"], columns="variable", values="value", aggfunc="sum").dropna()
    rows = [row(T, f"tts:{st.lower()}_res", v, f"{y}-01-01T00:00:00Z", r[v], f"home systems installed: {v}", f"{st} {y}") for (y, st), r in p.iterrows() if y in ("2010", "2024")
            for v in ("capacity_dc", "systems")]
    f = answer("q1169", "How large was the typical home solar system installed in America in 2024, against 2010, and in which state the largest?", "", [], rows, [T],
               "Berkeley Lab's Tracking the Sun, the 2024 public data file, the residential segment: DC capacity over the number of systems (a mean, not a median) in the states the file "
               "holds that year (22 in 2010, 15 in 2024 of its 27); a state's size where it holds 100 systems or more. Systems with no size are left out of the capacity, not of the count.")
    for y in ("2010", "2024"):
        py = p.xs(y)
        set_("q1169", f, f"res_kw_{y}", float(1000 * py.capacity_dc.sum() / py.systems.sum())); set_("q1169", f, f"res_systems_{y}", float(py.systems.sum())); set_("q1169", f, f"states_{y}", len(py))
    set_("q1169", f, "change_pct", pc(f["res_kw_2024"], f["res_kw_2010"]))
    p24 = p.xs("2024"); big = {s: float(1000 * r.capacity_dc / r.systems) for s, r in p24.iterrows() if r.systems >= 100}
    for s_ in sorted(big):
        set_("q1169", f, f"kw_{s_}_2024", big[s_])
    set_("q1169", f, "states_100_2024", len(big)); set_("q1169", f, "top_state", first_max(big)); set_("q1169", f, "top_kw", big[first_max(big)])
    set_("q1169", f, "low_state", first_min(big)); set_("q1169", f, "low_kw", big[first_min(big)]); set_("q1169", f, "top_state_systems", float(p24.loc[first_max(big), "systems"]))
    A["q1169"]["sentence"] = (f"A home solar system installed in 2024 averaged {f['res_kw_2024']:.1f} kW, against {f['res_kw_2010']:.1f} kW in 2010 ({f['change_pct']:+.0f}%), in the states "
                              f"Tracking the Sun holds ({f['states_2024']} in 2024). Of the {f['states_100_2024']} states with 100 systems or more, Vermont's were the largest "
                              f"({f['top_kw']:.1f} kW, {f['top_state_systems']:.0f} systems) and Colorado's the smallest ({f['low_kw']:.1f} kW).")
    assert (f["top_state"], f["low_state"]) == ("VT", "CO")

    # ---------------- q1170
    T = "desnz_gb_regional_gas_consumption_annual"
    d = read(T, usecols=SER); d["a"] = d.entity.str.split(":").str[1]; d["item"] = d.entity.str.split(":").str[2]; d["y"] = d.ts_utc.str[:4]
    d = d[d.y.isin(["2005", "2024"]) & d.item.isin(["consumption_domestic", "meters_domestic"])]
    v = {(r.a, r.y, r.item): float(r.value) for r in d.itertuples()}
    AREAS = ["north_east", "north_west", "yorkshire_humber", "east_midlands", "west_midlands", "east_of_england", "london", "south_east", "south_west", "wales", "scotland"]
    rows = []; kwh = {}
    f = answer("q1170", "How much less gas did a home in each region of Great Britain burn in 2024 than in 2005?", "", [], rows, [T],
               "DESNZ's subnational gas consumption statistics, weather corrected: domestic consumption over domestic meters, kWh a home, 2005 against 2024 (gas years: 2024 is mid-May 2024 "
               "to mid-May 2025, 2005 October 2004 to September 2005). From 2015 DESNZ gives Scotland and Great Britain with the gas it cannot place; the 2024 figures for them use that.")
    for a in AREAS + ["great_britain"]:
        for y in ("2005", "2024"):
            k = a if (a, y, "consumption_domestic") in v else a + "_inc_unallocated"
            kwh[(a, y)] = 1000 * v[(k, y, "consumption_domestic")] / v[(k, y, "meters_domestic")]
            set_("q1170", f, f"kwh_home_{a}_{y}", kwh[(a, y)]); set_("q1170", f, f"area_used_{a}_{y}", k)
            rows.append(row(T, f"desnz_subgas:{k}", "consumption_domestic", f"{y}-01-01T00:00:00Z", v[(k, y, "consumption_domestic")], "domestic gas (MWh)", f"{a} {y}"))
            rows.append(row(T, f"desnz_subgas:{k}", "meters_domestic", f"{y}-01-01T00:00:00Z", v[(k, y, "meters_domestic")], "domestic meters", f"{a} {y}"))
    ch = {a: pc(kwh[(a, "2024")], kwh[(a, "2005")]) for a in AREAS}
    for a in AREAS:
        set_("q1170", f, f"change_pct_{a}", ch[a])
    set_("q1170", f, "most_fall", first_min(ch)); set_("q1170", f, "least_fall", first_max(ch)); set_("q1170", f, "areas", len(ch))
    set_("q1170", f, "gb_change_pct", pc(kwh[("great_britain", "2024")], kwh[("great_britain", "2005")]))
    k24 = {a: kwh[(a, "2024")] for a in AREAS}
    set_("q1170", f, "top_2024", first_max(k24)); set_("q1170", f, "low_2024", first_min(k24))
    A["q1170"]["sentence"] = (f"A British home burned {-f['gb_change_pct']:.0f}% less gas in 2024 than in 2005 ({f['kwh_home_great_britain_2024']:,.0f} kWh against "
                              f"{f['kwh_home_great_britain_2005']:,.0f}, weather corrected). Wales fell the most ({f['change_pct_wales']:.0f}%), London the least ({f['change_pct_london']:.0f}%), "
                              f"and a London home burned the most in 2024 ({f['kwh_home_london_2024']:,.0f} kWh).")
    assert (f["most_fall"], f["least_fall"], f["top_2024"]) == ("wales", "london", "london")

    # ================= BI3. Fuel, mines, dams and buses
    # ---------------- q1171
    T = "eia_lng_storage_annual"
    d = S(read(T, usecols=SER + ["geo"]), ["geo"]); d = d[d.geo == "US"].copy(); d["y"] = d.ts_utc.str[:4]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"US LNG storage {r.variable} (MMcf)", r.y) for r in d.itertuples()]
    f = answer("q1171", "How much natural gas went into and came out of America's LNG peak-shaving tanks in 2024, against the most of any year since 1969?", "", [], rows, [T],
               "EIA's Natural Gas Annual, LNG storage additions and withdrawals, the US, million cubic feet (MMcf): the tanks utilities fill in summer and draw on the coldest days, "
               "not export terminals. EIA gives 1969, then 1980 to 2024 (withdrawals from 1980).")
    for var, g in d.groupby("variable"):
        s = dict(zip(g.y, g.value.astype(float)))
        set_("q1171", f, f"{var}_2024", s["2024"]); set_("q1171", f, f"{var}_max_year", first_max(s)); set_("q1171", f, f"{var}_max", s[first_max(s)])
        set_("q1171", f, f"{var}_rank_2024", rank(s, "2024")[0]); set_("q1171", f, f"{var}_years", len(s)); set_("q1171", f, f"{var}_first_year", min(s))
        set_("q1171", f, f"{var}_2024_of_max_pct", 100 * s["2024"] / s[first_max(s)])
        for y in sorted(s):
            set_("q1171", f, f"{var}_{y}", s[y])
    A["q1171"]["sentence"] = (f"In 2024 {f['additions_2024'] / 1e3:.1f} billion cubic feet of gas went into America's LNG peak-shaving tanks and {f['withdrawals_2024'] / 1e3:.1f} billion came out, "
                              f"about {f['withdrawals_2024_of_max_pct']:.0f}% of the most, {f['withdrawals_max'] / 1e3:.1f} billion withdrawn in {f['withdrawals_max_year']} (added: "
                              f"{f['additions_max'] / 1e3:.1f} billion, also {f['additions_max_year']}).")

    # ---------------- q1172
    T = "eia_coal_mine_production_annual"
    d = S(read(T, usecols=SER + ["x_msha_id", "x_rank", "node"]), ["x_msha_id", "x_rank", "node"])
    d = d[(d.variable == "production") & (d.entity.str.split(":").str[2] != "PRP") & (d.x_rank != "Preparation Plant")].copy(); d["y"] = d.ts_utc.str[:4]
    d["value"] = d.value.astype(float)
    pr = d[d.y.isin(["2001", "2024"])].groupby(["y", "x_msha_id"]).value.sum()
    nm = d[d.y == "2024"].groupby("x_msha_id").node.last().to_dict()
    rows = [row(T, f"eia_coal_mine:{i}", "production", f"{y}-01-01T00:00:00Z", v, "the mine's production, its ranks and types summed (short tons)", f"{y} {nm.get(i, i)}")
            for (y, i), v in pr.items()]
    f = answer("q1172", "How many of America's coal mines produced coal in 2024, against 2001, and how much of all the coal did the ten largest produce?", "", [], rows, [T],
               "EIA's Annual Coal Report, production by mine (MSHA id), short tons; preparation plants are left out, since they wash coal mined elsewhere. A mine is counted when it "
               "produced more than 0 in the year.")
    for y in ("2001", "2024"):
        p = pr.xs(y)
        set_("q1172", f, f"mines_{y}", int((p > 0).sum())); set_("q1172", f, f"tons_{y}", float(p.sum()))
    p = pr.xs("2024").to_dict(); o = sorted(p, key=lambda k: (-p[k], k))
    set_("q1172", f, "top10_share_2024", 100 * sum(p[k] for k in o[:10]) / sum(p.values()))
    set_("q1172", f, "top_mine_2024", nm[o[0]]); set_("q1172", f, "top_mine_share_2024", 100 * p[o[0]] / sum(p.values()))
    set_("q1172", f, "mines_change_pct", pc(f["mines_2024"], f["mines_2001"])); set_("q1172", f, "tons_change_pct", pc(f["tons_2024"], f["tons_2001"]))
    p1 = pr.xs("2001").to_dict(); o1 = sorted(p1, key=lambda k: (-p1[k], k))
    set_("q1172", f, "top10_share_2001", 100 * sum(p1[k] for k in o1[:10]) / sum(p1.values()))
    A["q1172"]["sentence"] = (f"{f['mines_2024']} of America's coal mines produced coal in 2024, against {f['mines_2001']} in 2001 ({f['mines_change_pct']:.0f}%), and they dug "
                              f"{f['tons_2024'] / 1e6:.0f} million short tons against {f['tons_2001'] / 1e6:.0f}. The ten largest dug {f['top10_share_2024']:.0f}% of it "
                              f"({f['top10_share_2001']:.0f}% in 2001); the largest, {f['top_mine_2024']}, {f['top_mine_share_2024']:.0f}%.")

    # ---------------- q1173
    T = "eia_coal_delivered_price_annual"
    d = S(read(T, usecols=SER + ["geo"]), ["geo"]); d["place"] = d.entity.str.split(":").str[1]; d["sec"] = d.entity.str.split(":").str[2]
    d = d[d.sec == "98"].copy(); d["y"] = d.ts_utc.str[:4]; d["value"] = d.value.astype(float)
    st = {r.place: r.value for r in d[d.geo.str.startswith("US-") & (d.y == "2025")].itertuples()}
    us = {r.y: r.value for r in d[d["place"] == "US"].itertuples()}
    rows = [row(T, f"eia_coal_delivered:{k}:98", "price", "2025-01-01T00:00:00Z", v, "delivered price to the electric power sector, 2025 (USD a short ton)", k) for k, v in st.items()]
    rows += [row(T, "eia_coal_delivered:US:98", "price", f"{y}-01-01T00:00:00Z", v, "US delivered price to the electric power sector (USD a short ton)", y) for y, v in us.items()]
    f = answer("q1173", "In which states did power plants pay the most and the least for delivered coal in 2025, and how much did the US price change since 2000?", "", [], rows, [T],
               "EIA's Quarterly Coal Report, the average delivered price of coal to the electric power sector (code 98), dollars a short ton as paid (not adjusted for inflation), by state "
               "where EIA gives it (26 states in 2025); the sector's US series begins in 2001, so 2000 is not held for power plants. Coal differs in heat by basin, so a ton is not a like amount of energy.")
    hi, lo = first_max(st), first_min(st)
    set_("q1173", f, "states_2025", len(st)); set_("q1173", f, "top_state", hi); set_("q1173", f, "top", st[hi]); set_("q1173", f, "low_state", lo); set_("q1173", f, "low", st[lo])
    for k in st:
        set_("q1173", f, f"price_{k}_2025", st[k])
    set_("q1173", f, "us_2025", us["2025"]); set_("q1173", f, "us_first_year", min(us)); set_("q1173", f, "us_first", us[min(us)])
    set_("q1173", f, "us_change_pct", pc(us["2025"], us[min(us)])); set_("q1173", f, "us_max_year", first_max(us)); set_("q1173", f, "us_max", us[first_max(us)])
    set_("q1173", f, "top_over_low", st[hi] / st[lo])
    set_("q1173", f, "refused_in_part", "the power sector's price is held from 2001, not 2000")
    A["q1173"]["sentence"] = (f"Answered in part (the power plants' price is held from 2001): in 2025 North Carolina's power plants paid the most for delivered coal, ${f['top']:.2f} a short ton, "
                              f"and Nebraska's the least, ${f['low']:.2f}, {f['top_over_low']:.1f} times less. The US price was ${f['us_2025']:.2f}, {f['us_change_pct']:+.0f}% on 2001 "
                              f"(${f['us_first']:.2f}), not adjusted for inflation.")
    assert (hi, lo) == ("NC", "NE")

    # ---------------- q1174
    T = "ornl_hydropower_relicensing"
    d = read(T)
    d = S(d, ["status", "x_application_date", "x_ferc_issued", "x_project_name", "x_capacity_new_mw"])
    d = d[(d.status == "Issued Relicense") & (d.x_application_date != "") & (d.x_ferc_issued != "")].copy()
    d["yrs"] = (pd.to_datetime(d.x_ferc_issued.str[:10]) - pd.to_datetime(d.x_application_date.str[:10])).dt.days / 365.25
    rows = [row(T, r.event_id, "years from application to issue", r.x_ferc_issued[:10] + "T00:00:00Z", r.yrs, "an issued relicense: years from the application to FERC's issuance",
                r.x_project_name) for r in d.itertuples()]
    f = answer("q1174", "Among America's hydropower dams relicensed from 2001 to 2025, how long did a new licence take, from application to issue?", "", [], rows, [T],
               "Oak Ridge National Laboratory's relicensing data, 2026 (FERC projects in relicensing on 31 December 2025): issued relicenses, from the application's date to FERC's issuance, "
               "in years of 365.25 days. The relicenses held were issued from 2007 to 2025; the years of work before the application (the notice of intent) are not counted.")
    y_ = d.yrs.sort_values()
    set_("q1174", f, "relicenses", len(d)); set_("q1174", f, "median_years", float(y_.median())); set_("q1174", f, "mean_years", float(y_.mean()))
    set_("q1174", f, "max_years", float(y_.iloc[-1])); set_("q1174", f, "min_years", float(y_.iloc[0]))
    lg = max(((r.yrs, r.x_project_name, r.x_ferc_issued[:4], 0) for r in d.itertuples()))
    set_("q1174", f, "longest_project", lg[1]); set_("q1174", f, "longest_issued_year", lg[2])
    set_("q1174", f, "over_5_years", int((d.yrs > 5).sum())); set_("q1174", f, "over_10_years", int((d.yrs > 10).sum()))
    set_("q1174", f, "first_issued_year", d.x_ferc_issued.str[:4].min()); set_("q1174", f, "last_issued_year", d.x_ferc_issued.str[:4].max())
    rec = d[d.x_ferc_issued.str[:4] >= "2021"].yrs; old = d[d.x_ferc_issued.str[:4] <= "2015"].yrs
    set_("q1174", f, "median_years_2021_on", float(rec.median())); set_("q1174", f, "relicenses_2021_on", len(rec))
    set_("q1174", f, "median_years_to_2015", float(old.median())); set_("q1174", f, "relicenses_to_2015", len(old))
    A["q1174"]["sentence"] = (f"Half of the {f['relicenses']} relicenses held took more than {f['median_years']:.1f} years from application to issue (the mean {f['mean_years']:.1f}); "
                              f"{f['over_5_years']} took more than five years and {f['over_10_years']} more than ten. The longest, {f['longest_project']}, took {f['max_years']:.1f} years "
                              f"(issued {f['longest_issued_year']}).")

    # ---------------- q1175
    T = "ntd_transit_energy_annual"
    d = S(read(T, usecols=SER + ["x_ntd_id", "x_agency"]), ["x_ntd_id", "x_agency"])
    d = d[d.variable.isin(["electric_propulsion", "electric_battery"])].copy(); d["y"] = d.ts_utc.str[:4]; d["value"] = d.value.astype(float)
    e = d.groupby(["y", "x_ntd_id"]).value.sum(); nm = d.groupby("x_ntd_id").x_agency.last().to_dict()
    bp = d.groupby(["y", "variable"]).value.sum()
    rows = [row(T, f"ntd:{i}", "electricity", "2025-01-01T00:00:00Z", v, "the agency's electricity, propulsion and battery (MWh)", nm[i]) for i, v in e.xs("2025").items()]
    rows += [row(T, "ntd:US", v, f"{y}-01-01T00:00:00Z", x, f"every agency's {v} (MWh)", y) for (y, v), x in bp.items()]
    f = answer("q1175", "Which of America's transit agencies used the most electricity in 2025, and how much did all of them use, against 2022?", "", [], rows, [T],
               "The National Transit Database's fuel and energy, report years 2022 to 2025: electricity for electric propulsion (trains, trolleybuses) and for battery vehicles, MWh. "
               "Only full reporters report energy (2025 holds a few reduced reporters); battery electricity is zero in 2022 and 2023 where blank from 2024.")
    ey = e.groupby(level="y").sum()
    for y in ey.index:
        set_("q1175", f, f"elec_mwh_{y}", float(ey[y])); set_("q1175", f, f"battery_mwh_{y}", float(bp.get((y, "electric_battery"), 0.0)))
        set_("q1175", f, f"propulsion_mwh_{y}", float(bp.get((y, "electric_propulsion"), 0.0))); set_("q1175", f, f"agencies_{y}", int((e.xs(y) > 0).sum()))
    p = e.xs("2025").to_dict(); o = sorted(p, key=lambda k: (-p[k], k))
    set_("q1175", f, "top_agency", nm[o[0]]); set_("q1175", f, "top_mwh", p[o[0]]); set_("q1175", f, "top_share_pct", 100 * p[o[0]] / sum(p.values()))
    set_("q1175", f, "second_agency", nm[o[1]]); set_("q1175", f, "second_mwh", p[o[1]])
    set_("q1175", f, "change_2025_vs_2022_pct", pc(ey["2025"], ey["2022"]))
    b22 = bp.get(("2022", "electric_battery"), 0.0)
    set_("q1175", f, "battery_times_2025_vs_2022", float(bp[("2025", "electric_battery")] / b22) if b22 else -1.0)
    A["q1175"]["sentence"] = (f"New York City's subway and buses (MTA New York City Transit) used the most, {f['top_mwh'] / 1e6:.2f} TWh in 2025, {f['top_share_pct']:.0f}% of all; then "
                              f"Washington's Metro ({f['second_mwh'] / 1e6:.2f} TWh). All agencies used {f['elec_mwh_2025'] / 1e6:.2f} TWh, {f['change_2025_vs_2022_pct']:+.0f}% on 2022; "
                              f"battery vehicles used {f['battery_times_2025_vs_2022']:.1f} times 2022's electricity.")

    # ================= BI4. Abroad
    # ---------------- q1176
    T = "desnz_uk_co2_intensity_annual"
    d = read(T, usecols=SER); d = d[d.entity == "desnz_ci:all_fuels"].copy(); d["y"] = d.ts_utc.str[:4]
    s = dict(zip(d.y, d.value.astype(float)))
    rows = [row(T, "desnz_ci:all_fuels", "co2_intensity", r.ts_utc, r.value, "the UK's electricity supplied, all fuels (kgCO2 a MWh)", r.y) for r in d.itertuples()]
    f = answer("q1176", "In which year from 1996 to 2025 was Britain's electricity cleanest per kilowatt-hour, and how much cleaner than in 2012?", "", [], rows, [T],
               "DESNZ, DUKES 2026 table 5.14: the estimated CO2 intensity of the UK's electricity supplied, all fuels (nuclear and renewables included), kgCO2 a MWh, 1996 to 2025; "
               "2025's emissions are provisional. The table is the UK's, Northern Ireland included.")
    for y in sorted(s):
        set_("q1176", f, f"ci_{y}", s[y])
    set_("q1176", f, "min_year", first_min(s)); set_("q1176", f, "min", s[first_min(s)]); set_("q1176", f, "max_year", first_max(s))
    set_("q1176", f, "fall_vs_2012_pct", pc(s["2025"], s["2012"])); set_("q1176", f, "fall_vs_1996_pct", pc(s["2025"], s["1996"])); set_("q1176", f, "years", len(s))
    A["q1176"]["sentence"] = (f"2025, the newest year: the UK's electricity emitted {f['min']:.0f} g of CO2 a kWh, the least of the {f['years']} years held, {-f['fall_vs_2012_pct']:.0f}% less "
                              f"than in 2012 ({f['ci_2012']:.0f} g) and {-f['fall_vs_1996_pct']:.0f}% less than in 1996 ({f['ci_1996']:.0f} g); 2025 is provisional.")
    assert f["min_year"] == "2025"

    # ---------------- q1177
    T = "eurostat_import_dependency_annual"
    d = S(read(T, usecols=SER + ["geo", "x_siec"]), ["geo", "x_siec"]); d = d[d.x_siec == "TOTAL"].copy(); d["y"] = d.ts_utc.str[:4]
    d["g"] = d.geo.replace("", "EU27")
    v = {(r.g, r.y): float(r.value) for r in d.itertuples()}
    eu = sorted({g for g, _ in v if g in EU27 or g == "GR"})
    v24 = {g: v[(g, "2024")] for g in eu if (g, "2024") in v}
    rows = [row(T, f"eurostat_import_dependency:{g}:TOTAL", "import_dependency", f"{y}-01-01T00:00:00Z", v[(g, y)], "net imports over gross available energy, all products (%)", f"{g} {y}")
            for g in eu + ["EU27"] for y in ("1990", "2024") if (g, y) in v]
    f = answer("q1177", "Which EU countries depended least and most on energy from abroad in 2024, against 1990?", "", [], rows, [T],
               "Eurostat's energy import dependency (nrg_ind_id), all products: net imports over gross available energy, percent; the 27 EU countries (Greece as GR in the table) "
               "and the EU27 total. Energy a country makes from imported fuel counts as imported.")
    set_("q1177", f, "countries_2024", len(v24))
    for g in sorted(v24):
        set_("q1177", f, f"dep_{g}_2024", v24[g])
        if (g, "1990") in v:
            set_("q1177", f, f"dep_{g}_1990", v[(g, "1990")])
    lo, hi = first_min(v24), first_max(v24)
    set_("q1177", f, "least", lo); set_("q1177", f, "most", hi); set_("q1177", f, "least_2024", v24[lo]); set_("q1177", f, "most_2024", v24[hi])
    o = sorted(v24, key=lambda k: (v24[k], k)); set_("q1177", f, "second_least", o[1]); set_("q1177", f, "second_most", o[-2])
    set_("q1177", f, "eu_2024", v[("EU27", "2024")]); set_("q1177", f, "eu_1990", v[("EU27", "1990")])
    set_("q1177", f, "above_90_2024", sum(1 for x in v24.values() if x > 90)); set_("q1177", f, "below_50_2024", sum(1 for x in v24.values() if x < 50))
    A["q1177"]["sentence"] = (f"Estonia depended least on energy from abroad in 2024, {f['least_2024']:.0f}% (against {f['dep_EE_1990']:.0f}% in 1990), then Sweden ({f['dep_SE_2024']:.0f}%); "
                              f"Malta the most, {f['most_2024']:.0f}%, then Luxembourg ({f['dep_LU_2024']:.0f}%). The EU as a whole: {f['eu_2024']:.0f}%, against {f['eu_1990']:.0f}% in 1990.")
    assert (lo, hi, o[1], o[-2]) == ("EE", "MT", "SE", "LU")

    # ---------------- q1178
    T = "epra_kenya_electricity_annual"
    d = read(T, usecols=SER); d = d[d.variable.str.startswith("consumption_")].copy(); d["k"] = d.variable.str[12:]; d["y"] = d.ts_utc.str[:4]
    FY = {"2023": "2024", "2024": "2025", "2025": "2026"}
    v = {(r.k, r.y): float(r.value) for r in d.itertuples()}
    rows = [row(T, "epra:KE", r.variable, r.ts_utc, r.value, f"consumption, fiscal year to June {FY[r.y]} (MWh)", f"{r.k} FY{FY[r.y]}") for r in d.itertuples()]
    f = answer("q1178", "How much electricity did Kenya sell in the year to June 2025, against the year to June 2023, and to which kinds of customers?", "", [], rows, [T],
               "EPRA's Energy and Petroleum Statistics Reports, table 2.2: electricity consumption by customer category, GWh (held as MWh), fiscal years to June 2024, 2025 and 2026. "
               "The year to June 2023 is not held, so the year to June 2025 is set against the year to June 2024.")
    for (k, y), x in v.items():
        set_("q1178", f, f"{k}_fy{FY[y]}", x)
    for fy, y in (("2025", "2024"), ("2026", "2025")):
        for k in ("industrial", "domestic", "small_commercial", "street_lighting", "e_mobility"):
            set_("q1178", f, f"{k}_share_fy{fy}", 100 * v[(k, y)] / v[("total", y)])
    set_("q1178", f, "total_change_fy2025_pct", pc(v[("total", "2024")], v[("total", "2023")])); set_("q1178", f, "total_change_fy2026_pct", pc(v[("total", "2025")], v[("total", "2024")]))
    set_("q1178", f, "domestic_change_fy2026_vs_fy2024_pct", pc(v[("domestic", "2025")], v[("domestic", "2023")]))
    set_("q1178", f, "total_change_fy2026_vs_fy2024_pct", pc(v[("total", "2025")], v[("total", "2023")]))
    set_("q1178", f, "fy2023_held", False); set_("q1178", f, "refused_in_part", "the year to June 2023 is not held")
    A["q1178"]["sentence"] = (f"Answered in part (the year to June 2023 is not held): Kenya sold {f['total_fy2025'] / 1e6:.2f} TWh in the year to June 2025, {f['total_change_fy2025_pct']:+.1f}% on the "
                              f"year before, and {f['total_fy2026'] / 1e6:.2f} TWh in the year to June 2026. Industry took {f['industrial_share_fy2025']:.0f}%, homes {f['domestic_share_fy2025']:.0f}%, "
                              f"small businesses {f['small_commercial_share_fy2025']:.0f}%; homes grew {f['domestic_change_fy2026_vs_fy2024_pct']:+.0f}% in two years.")

    # ---------------- q1179
    T = "fbos_fiji_electricity_annual"
    d = read(T, usecols=SER); d["y"] = d.ts_utc.str[:4]; d["k"] = d.entity.str.split(":").str[-1]
    g_ = {r.y: float(r.value) for r in d[d.variable == "generation"].itertuples()}
    sl = {(r.k, r.y): float(r.value) for r in d[d.variable == "sales"].itertuples()}
    rows = [row(T, "fbos:fj:efl", "generation", f"{y}-01-01T00:00:00Z", x, "units produced by Energy Fiji (MWh)", y) for y, x in g_.items()]
    rows += [row(T, f"fbos:fj:{k}", "sales", f"{y}-01-01T00:00:00Z", x, "units sold (MWh)", f"{k} {y}") for (k, y), x in sl.items() if y == "2024"]
    f = answer("q1179", "How much more electricity did Fiji make in 2024 than in 2011, and how much of it came from diesel and oil?", "", [], rows, [T],
               "The Fiji Bureau of Statistics, Key Statistics table 3.7[A] and Electricity 2024 Appendix III (from Energy Fiji Ltd): units produced and sold by Energy Fiji, the national "
               "utility, MWh, 2011 to 2024. The table holds no fuels, so diesel and oil cannot be said from it.")
    for y in sorted(g_):
        set_("q1179", f, f"gen_{y}", g_[y])
    set_("q1179", f, "change_pct", pc(g_["2024"], g_["2011"])); set_("q1179", f, "max_year", first_max(g_)); set_("q1179", f, "years", len(g_))
    parts = {k: x for (k, y), x in sl.items() if y == "2024" and k != "efl"}
    tot = sum(parts.values())
    set_("q1179", f, "sales_efl_2024", sl[("efl", "2024")]); set_("q1179", f, "sales_parts_equal_total", abs(tot - sl[("efl", "2024")]) < 500)
    for k, x in parts.items():
        set_("q1179", f, f"sales_{k}_2024", x); set_("q1179", f, f"sales_share_{k}_2024", 100 * x / tot)
    set_("q1179", f, "sales_2024", tot); set_("q1179", f, "change_2024_vs_2023_pct", pc(g_["2024"], g_["2023"]))
    set_("q1179", f, "refused_in_part", "the table holds no fuels")
    A["q1179"]["sentence"] = (f"Answered in part (the table holds no fuels): Energy Fiji made {f['gen_2024'] / 1e6:.2f} TWh in 2024, {f['change_pct']:+.0f}% on 2011 ({f['gen_2011'] / 1e6:.2f}), "
                              f"the most of the {f['years']} years held. Of what it sold, businesses took {f['sales_share_commercial_2024']:.0f}%, homes {f['sales_share_domestic_2024']:.0f}% "
                              f"and industry {f['sales_share_industrial_2024']:.0f}%.")

    # ---------------- q1180
    T = "asli_liechtenstein_electricity_annual"
    d = read(T, usecols=SER); d["k"] = d.entity.str.split(":").str[-1]; d["y"] = d.ts_utc.str[:4]
    v = {(r.k, r.y): float(r.value) for r in d.itertuples()}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"Liechtenstein's {r.k} (MWh)", r.y) for r in d.itertuples() if r.y in ("1985", "2025")]
    f = answer("q1180", "How much electricity did Liechtenstein use in 2025, against 1985, and how much of what it made came from the sun?", "", [], rows, [T],
               "Amt fuer Statistik Liechtenstein, Energie 2025, Tabelle 5: production, imports, exports and consumption, MWh, 1985 to 2025; the counting of solar in production changed "
               "in 2022. Production is one figure, so its solar part cannot be said from it.")
    c = {y: x for (k, y), x in v.items() if k == "consumption"}; pr_ = {y: x for (k, y), x in v.items() if k == "production"}
    set_("q1180", f, "cons_1985", c["1985"]); set_("q1180", f, "cons_2025", c["2025"]); set_("q1180", f, "cons_change_pct", pc(c["2025"], c["1985"]))
    set_("q1180", f, "cons_max_year", first_max(c)); set_("q1180", f, "cons_max", c[first_max(c)])
    for k in ("production", "imports", "exports"):
        set_("q1180", f, f"{k}_2025", v[(k, "2025")]); set_("q1180", f, f"{k}_1985", v[(k, "1985")])
    set_("q1180", f, "imported_share_2025", 100 * v[("imports", "2025")] / c["2025"]); set_("q1180", f, "own_share_2025", 100 * v[("production", "2025")] / c["2025"])
    set_("q1180", f, "own_share_1985", 100 * v[("production", "1985")] / c["1985"])
    set_("q1180", f, "production_change_pct", pc(v[("production", "2025")], v[("production", "1985")])); set_("q1180", f, "production_max_year", first_max(pr_))
    set_("q1180", f, "refused_in_part", "production is one figure; its solar is not held")
    A["q1180"]["sentence"] = (f"Answered in part (its solar is not held): Liechtenstein used {f['cons_2025'] / 1e3:.0f} GWh in 2025, {f['cons_change_pct']:+.0f}% on 1985 ({f['cons_1985'] / 1e3:.0f}), "
                              f"a little under its most, {f['cons_max'] / 1e3:.0f} GWh in {f['cons_max_year']}. It made {f['own_share_2025']:.0f}% of it itself ({f['own_share_1985']:.0f}% in 1985) "
                              f"and brought in {f['imported_share_2025']:.0f}%.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bi.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBI.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
