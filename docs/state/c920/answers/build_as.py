"""Chain 920, Part AS, route 1: answer the twenty questions of questions_as.md (q841 to q860) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q841.csv to q860.csv,
their .py and .do files, and answersAS.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_as.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(841, 861)]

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


ISO7 = ["CISO", "ERCO", "ISNE", "MISO", "NYIS", "PJM", "SWPP"]
GRID = {"CISO": "California (CAISO)", "ERCO": "Texas (ERCOT)", "ISNE": "New England (ISO-NE)", "MISO": "the Midwest (MISO)",
        "NYIS": "New York (NYISO)", "PJM": "the Mid-Atlantic (PJM)", "SWPP": "the central plains (SPP)", "US48": "the lower 48"}
FUEL = {"natural_gas": "gas", "coal": "coal", "nuclear": "nuclear", "wind": "wind", "solar": "solar", "hydro": "water (hydro)"}


def main():
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def chunks(T, cols, keep):
        return pd.concat([keep(ch) for ch in read(T, usecols=cols, chunks=True)])

    def local(s, tz):
        return pd.to_datetime(s, utc=True).dt.tz_convert(tz)

    def ldate(s, tz):
        return local(s, tz).dt.strftime("%Y-%m-%d")

    def pc(a, b):
        return float(100 * (a / b - 1))

    # ================= AS1. The grid this December
    # ---------------- q841
    T = "eia930_all_generation"
    g = read(T, usecols=["entity", "variable", "ts_utc", "value"]); g = g[(g.entity == "eia930:US48") & g.value.notna()].copy()
    g["d"] = g.ts_utc.str[:10]
    rows = []
    f = answer("q841", "Which fuel made the most of the lower 48's electricity in the first two weeks of December 2026, and how did its share compare with September's?",
               "", [], rows, [T],
               "In part: eia930_all_generation begins 26 August 2026, so no December 2025. EIA-930's hourly net generation of the lower 48 by fuel, "
               "MW in each hour taken as MWh: each fuel's share of all net generation (net_generation_mw), 1 to 14 December 2026 (UTC days, the last "
               "whole day held) against 1 to 30 September 2026. A fuel missing in an hour counts as zero in that hour.")
    set_("q841", f, "last_hour", g.ts_utc.max())
    fuels = sorted(x for x in g.variable.unique() if x != "net_generation_mw")
    for s_, (a, b) in {"dec": ("2026-12-01", "2026-12-14"), "sep": ("2026-09-01", "2026-09-30")}.items():
        x = g[(g.d >= a) & (g.d <= b)]
        tot = x[x.variable == "net_generation_mw"]
        hrs = set(tot.ts_utc)
        set_("q841", f, f"{s_}_hours", int(len(hrs))); T_ = float(tot.value.sum()); set_("q841", f, f"{s_}_total_mwh", T_)
        y = x[x.ts_utc.isin(hrs) & (x.variable != "net_generation_mw")].groupby("variable").value.sum()
        sh = {fu: float(100 * y.get(fu, 0.0) / T_) for fu in fuels}
        for fu in fuels:
            set_("q841", f, f"{s_}_{fu[15:-3]}_share_pct", sh[fu])
            rows.append(row(T, "eia930:US48", fu.replace("_mw", "_share_pct"), f"{a}T00:00:00Z", sh[fu], s_, fu[15:-3]))
        set_("q841", f, f"{s_}_top_fuel", max(fuels, key=lambda z: (sh[z], z))[15:-3])
    for k in ("natural_gas", "wind", "solar"):
        set_("q841", f, f"{'gas' if k == 'natural_gas' else k}_share_change_pts", f[f"dec_{k}_share_pct"] - f[f"sep_{k}_share_pct"])
    A["q841"]["sentence"] = (f"Gas made the most of the lower 48's electricity from 1 to 14 December 2026, {f['dec_natural_gas_share_pct']:.1f}%, a little less than in "
                             f"September ({f['sep_natural_gas_share_pct']:.1f}%); wind rose from {f['sep_wind_share_pct']:.1f}% to {f['dec_wind_share_pct']:.1f}% "
                             f"and nuclear from {f['sep_nuclear_share_pct']:.1f}% to {f['dec_nuclear_share_pct']:.1f}%, while solar fell from "
                             f"{f['sep_solar_share_pct']:.1f}% to {f['dec_solar_share_pct']:.1f}% (no December 2025 held).")
    assert f["dec_top_fuel"] == "natural_gas"

    # ---------------- q842
    T = "ercot_rtm_node_prices"
    e = chunks(T, ["entity", "ts_utc", "value", "x_point_type"], lambda c: c[(c.ts_utc >= "2026-12-01") & (c.ts_utc < "2026-12-17") & c.value.notna()])
    e["d"] = ldate(e.ts_utc, "America/Chicago"); e = e[(e.d >= "2026-12-01") & (e.d <= "2026-12-15")]
    m = e.groupby("entity").value.agg(["mean", "size"]); ty = e.groupby("entity").x_point_type.first()
    rn = m[ty.reindex(m.index) == "RN"]
    rows = []
    f = answer("q842", "Which place on Texas's grid paid the most for power in real time in the first half of December 2026, and how far above the hub?",
               "", [], rows, [T],
               "ERCOT's real-time settlement point prices, USD per MWh, every 15 minutes: the mean of 1 to 15 December 2026 (Central days) at each "
               "resource node (x_point_type RN; the table holds 293 of them, and the hubs and load zones apart), against ERCOT's hub average (HB_HUBAVG). "
               "The table begins 28 September 2026, so no December 2025.")
    hub = float(m.loc["ercot:HB_HUBAVG", "mean"])
    top = max(rn.index, key=lambda k: (rn.loc[k, "mean"], k)); low = min(rn.index, key=lambda k: (rn.loc[k, "mean"], k))
    set_("q842", f, "nodes", int(len(rn))); set_("q842", f, "intervals_hub", int(m.loc["ercot:HB_HUBAVG", "size"]))
    set_("q842", f, "top_node", top); set_("q842", f, "top_mean", float(rn.loc[top, "mean"])); set_("q842", f, "top_intervals", int(rn.loc[top, "size"]))
    set_("q842", f, "hub_mean", hub); set_("q842", f, "top_minus_hub", float(rn.loc[top, "mean"]) - hub)
    set_("q842", f, "low_node", low); set_("q842", f, "low_mean", float(rn.loc[low, "mean"]))
    for h in ("HB_HOUSTON", "HB_NORTH", "HB_PAN", "HB_SOUTH", "HB_WEST"):
        set_("q842", f, f"{h}_mean", float(m.loc[f"ercot:{h}", "mean"]))
    set_("q842", f, "nodes_above_hub", int((rn["mean"] > hub).sum()))
    for k in sorted(rn.index, key=lambda k: -rn.loc[k, "mean"])[:10] + ["ercot:HB_HUBAVG", low]:
        rows.append(row(T, k, "spp_rtm_mean_1_to_15_december", "2026-12-01T06:00:00Z", float(m.loc[k, "mean"]), "node_mean", k.split(":")[1]))
    A["q842"]["sentence"] = (f"From 1 to 15 December 2026 the dearest of {len(rn)} resource nodes on Texas's grid in real time was {top.split(':')[1]}, "
                             f"${f['top_mean']:.2f} a MWh on average, ${f['top_minus_hub']:.2f} above ERCOT's hub average (${hub:.2f}); the cheapest, "
                             f"{low.split(':')[1]}, ${f['low_mean']:.2f}.")

    # ---------------- q843
    T = "price_congestion_hourly"
    c = chunks(T, ["entity", "variable", "ts_utc", "value", "market"],
               lambda x: x[(x.variable == "congestion_dam") & x.value.notna() & (x.ts_utc.str[5:7].isin(["11", "12"])) & x.ts_utc.str[:4].isin(["2025", "2026"])])
    c["d"] = ""
    for mk, tz in (("caiso_dam", "America/Los_Angeles"), ("spp_dam", "America/Chicago")):
        c.loc[c.market == mk, "d"] = ldate(c.loc[c.market == mk, "ts_utc"], tz)
    c = c[(c.d.str[5:] >= "12-01") & (c.d.str[5:] <= "12-15") & c.d.str[:4].isin(["2025", "2026"])]
    c["y"] = c.d.str[:4]
    gm = c.groupby(["entity", "y"]).value.agg(["mean", "size"])
    rows = []
    f = answer("q843", "Which hub paid the most for crowded wires in the first half of December 2026, against the same days of 2025?", "", [], rows, [T],
               "The congestion part of the day-ahead price, USD per MWh, hourly, at the nine places the table holds: seven CAISO pricing points "
               "(the four utility load points DLAP and the three trading hubs) and SPP's North and South hubs. The mean of 1 to 15 December, local days "
               "(Pacific, Central), 2026 against 2025. A positive part means power at that place costs more because of crowded wires.")
    es = sorted(c.entity.unique())
    for en in es:
        k = en.split(":")[1]
        for y in ("2025", "2026"):
            set_("q843", f, f"{k}_mean_{y}", float(gm.loc[(en, y), "mean"])); set_("q843", f, f"{k}_hours_{y}", int(gm.loc[(en, y), "size"]))
            rows.append(row(T, en, "congestion_dam_mean_1_to_15_december", f"{y}-12-01T08:00:00Z", float(gm.loc[(en, y), "mean"]), "mean", f"{k} {y}"))
    set_("q843", f, "top_2026", max(es, key=lambda en: (gm.loc[(en, "2026"), "mean"], en)).split(":")[1])
    set_("q843", f, "top_2025", max(es, key=lambda en: (gm.loc[(en, "2025"), "mean"], en)).split(":")[1])
    set_("q843", f, "lowest_2026", min(es, key=lambda en: (gm.loc[(en, "2026"), "mean"], en)).split(":")[1])
    A["q843"]["sentence"] = (f"Of the nine places held, PG&E's load point in Northern California paid the most for crowded wires a day ahead from 1 to 15 December 2026, "
                             f"${f['DLAP_PGAE-APND_mean_2026']:.2f} a MWh on average, against ${f['DLAP_PGAE-APND_mean_2025']:.2f} on the same days of 2025; "
                             f"at Valley Electric's point the part was ${f['DLAP_VEA-APND_mean_2026']:.2f}, the lowest.")
    assert f["top_2026"] == "DLAP_PGAE-APND" and f["lowest_2026"] == "DLAP_VEA-APND"

    # ---------------- q844
    T = "constraints_binding_hourly"
    b = chunks(T, ["entity", "ts_utc", "value", "market"],
               lambda x: x[x.ts_utc.str[:10].between("2025-11-30", "2025-12-16") | x.ts_utc.str[:10].between("2026-11-30", "2026-12-16")])
    b["d"] = ""
    for mk, tz in (("caiso_dam", "America/Los_Angeles"), ("spp_dam", "America/Chicago")):
        b.loc[b.market == mk, "d"] = ldate(b.loc[b.market == mk, "ts_utc"], tz)
    b = b[(b.d.str[5:] >= "12-01") & (b.d.str[5:] <= "12-15")]; b["y"] = b.d.str[:4]
    hh = b.groupby(["market", "entity", "y"]).ts_utc.nunique()
    rows = []
    f = answer("q844", "Which transmission limit bound for the most hours in the first half of December 2026?", "", [], rows, [T],
               "The day-ahead binding constraints CAISO and SPP publish: a limit (constraint and contingency, the table's entity) counts in an hour when "
               "the table holds a row for it in that hour, whatever its shadow price. 1 to 15 December, local days (Pacific, Central), 2026 against 2025.")
    for mk in ("caiso_dam", "spp_dam"):
        for y in ("2025", "2026"):
            s_ = hh.xs((mk,), level=[0]).xs(y, level=1)
            set_("q844", f, f"{mk}_limits_{y}", int(len(s_))); set_("q844", f, f"{mk}_limit_hours_{y}", int(s_.sum()))
            top = max(s_.index, key=lambda k: (s_[k], k))
            set_("q844", f, f"{mk}_top_{y}", top); set_("q844", f, f"{mk}_top_hours_{y}", int(s_[top]))
            for k in sorted(s_.index, key=lambda k: (-s_[k], k))[:5]:
                rows.append(row(T, k, "binding_hours_1_to_15_december", f"{y}-12-01T08:00:00Z", int(s_[k]), f"{mk}_top", f"{y}"))
        t26 = f[f"{mk}_top_2026"]
        set_("q844", f, f"{mk}_top2026_hours_2025", int(hh.get((mk, t26, "2025"), 0)))
    s26 = hh.xs("2026", level=2)
    set_("q844", f, "top_overall_2026", max(s26.index, key=lambda k: (s26[k], k[1]))[1])
    A["q844"]["sentence"] = (f"From 1 to 15 December 2026 the limit that bound for the most hours a day ahead was SPP's Sooner phase shifter in Oklahoma "
                             f"({f['spp_dam_top_2026'].split(':')[1]}), {f['spp_dam_top_hours_2026']} hours of 360 (it bound {f['spp_dam_top2026_hours_2025']} "
                             f"hours on the same days of 2025); in California the Inyo-Kern export limit bound {f['caiso_dam_top_hours_2026']} hours.")
    assert f["top_overall_2026"] == f["spp_dam_top_2026"]

    # ---------------- q845, q846
    def dam(q, T, tz, ent, question, careful):
        d = read(T, usecols=["entity", "ts_utc", "value"]); d = d[d.value.notna()].copy()
        d["d"] = ldate(d.ts_utc, tz); d = d[(d.d.str[5:] >= "12-01") & (d.d.str[5:] <= "12-12") & d.d.str[:4].isin(["2025", "2026"])]
        d["y"] = d.d.str[:4]
        rows = []
        f = answer(q, question, "", [], rows, [T], careful)
        gg = d.groupby(["entity", "y"]).value.agg(["sum", "size"])
        for (en, y) in gg.index:
            k = en.split(":")[1]
            set_(q, f, f"{k}_mwh_{y}", float(gg.loc[(en, y), "sum"])); set_(q, f, f"{k}_hours_{y}", int(gg.loc[(en, y), "size"]))
        dd = d.groupby(["entity", "d"]).value.sum()
        for (en, dy), x in dd.items():
            rows.append(row(T, en, "dam_cleared_energy_mwh_day", f"{dy}T12:00:00Z", float(x), "day", f"{en.split(':')[1]} {dy}"))
        set_(q, f, "change_pct", pc(gg.loc[(ent, "2026"), "sum"], gg.loc[(ent, "2025"), "sum"]))
        return f

    f = dam("q845", "caiso_dam_cleared_energy", "America/Los_Angeles", "caiso:system",
            "How much power did California buy a day ahead in the first half of December 2026, against the same days of 2025?",
            "CAISO's day-ahead cleared load (ISO_TOT_LOAD_MW), hourly MW taken as MWh, summed over 1 to 12 December, Pacific days (the last whole day "
            "held in 2026), 2026 against 2025.")
    A["q845"]["sentence"] = (f"California bought {f['system_mwh_2026'] / 1e6:.2f} million MWh a day ahead from 1 to 12 December 2026, "
                             f"{abs(f['change_pct']):.1f}% {'less' if f['change_pct'] < 0 else 'more'} than on the same days of 2025 ({f['system_mwh_2025'] / 1e6:.2f} million).")
    f = dam("q846", "spp_dam_cleared_energy", "America/Chicago", "spp:SPP",
            "How much power did the central plains grid buy a day ahead in the first half of December 2026, against the same days of 2025?",
            "SPP's day-ahead cleared demand (Total Demand), hourly MW taken as MWh, summed over 1 to 12 December, Central days (the last whole day held "
            "in 2026), 2026 against 2025. SPP's own footprint (spp:SPP) is compared; its western part (spp:SWPW), which joined SPP's market in April 2026 "
            "and is held only in 2026, is given apart.")
    set_("q846", f, "with_swpw_change_pct", pc(f["SPP_mwh_2026"] + f["SWPW_mwh_2026"], f["SPP_mwh_2025"]))
    A["q846"]["sentence"] = (f"SPP's own footprint bought {f['SPP_mwh_2026'] / 1e6:.2f} million MWh a day ahead from 1 to 12 December 2026, "
                             f"{abs(f['change_pct']):.1f}% {'less' if f['change_pct'] < 0 else 'more'} than on the same days of 2025 ({f['SPP_mwh_2025'] / 1e6:.2f} million); "
                             f"with its new western part ({f['SWPW_mwh_2026'] / 1e6:.2f} million) the market bought {f['with_swpw_change_pct']:.1f}% more.")

    # ---------------- q847
    T = "caiso_wind_solar_forecast"
    s = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    s = s[s.variable.isin(["solar_actual_mw", "solar_forecast_dam_mw"]) & s.value.notna()].copy()
    s["d"] = ldate(s.ts_utc, "America/Los_Angeles"); s = s[(s.d.str[5:] >= "12-01") & (s.d.str[5:] <= "12-15") & s.d.str[:4].isin(["2025", "2026"])]
    w = s.pivot_table(index=["ts_utc", "entity"], columns="variable", values="value", aggfunc="first").dropna().reset_index()
    w["y"] = w.ts_utc.str[:4]
    hz = w.groupby(["y", "ts_utc"]).agg(a=("solar_actual_mw", "sum"), fc=("solar_forecast_dam_mw", "sum"), n=("entity", "size")).reset_index()
    hz = hz[(hz.n == 3) & ((hz.a > 0) | (hz.fc > 0))]
    rows = []
    f = answer("q847", "How far off was California's next-day forecast of its solar power in the first half of December 2026, against the same days of 2025?",
               "", [], rows, [T],
               "CAISO's day-ahead solar forecast against the solar power made, MW each hour, the three trading zones (NP15, SP15, ZP26) summed in the "
               "hours holding both for all three and with sun forecast or made: the miss is the sum of |forecast less made| over the sum made; the bias "
               "is the sum of (forecast less made) over the sum made, positive when the forecast was too high. 1 to 15 December, Pacific days, each year.")
    for y in ("2025", "2026"):
        x = hz[hz.y == y]
        set_("q847", f, f"hours_{y}", int(len(x))); set_("q847", f, f"actual_mwh_{y}", float(x.a.sum()))
        set_("q847", f, f"miss_pct_{y}", float(100 * (x.fc - x.a).abs().sum() / x.a.sum())); set_("q847", f, f"bias_pct_{y}", float(100 * (x.fc - x.a).sum() / x.a.sum()))
        rows.append(row(T, "caiso:NP15+SP15+ZP26", "solar_forecast_miss_pct", f"{y}-12-01T08:00:00Z", f[f"miss_pct_{y}"], "miss_pct", y))
        rows.append(row(T, "caiso:NP15+SP15+ZP26", "solar_forecast_bias_pct", f"{y}-12-01T08:00:00Z", f[f"bias_pct_{y}"], "bias_pct", y))
    A["q847"]["sentence"] = (f"California's day-ahead solar forecast missed by {f['miss_pct_2026']:.1f}% of the solar power made from 1 to 15 December 2026, "
                             f"against {f['miss_pct_2025']:.1f}% on the same days of 2025, nearly all of it too high ({f['bias_pct_2026']:+.1f}% in 2026).")

    # ---------------- q848
    T = "ercot_wind_solar_forecast"
    k = read(T, usecols=["variable", "ts_utc", "value"]); k = k[k.variable.isin(["wind_actual_mw", "wind_forecast_24h_mw"]) & k.value.notna()]
    kw = k.pivot_table(index="ts_utc", columns="variable", values="value", aggfunc="first").dropna().reset_index()
    kw["d"] = ldate(kw.ts_utc, "America/Chicago"); kw["e"] = kw.wind_forecast_24h_mw - kw.wind_actual_mw
    rows = []
    f = answer("q848", "How far off was Texas's forecast of its wind power in the first half of December 2026?", "", [], rows, [T],
               "In part: the table begins 27 September 2026, so no December 2025. ERCOT's next-day (24-hour) wind forecast against the wind power "
               "made, MW each hour, the whole system: the miss is the sum of |forecast less made| over the sum made, the bias the sum of (forecast less "
               "made) over the sum made. 1 to 15 December 2026 against 1 to 15 November 2026, Central days, the hours holding both.")
    for s_, (a, b_) in {"dec": ("2026-12-01", "2026-12-15"), "nov": ("2026-11-01", "2026-11-15")}.items():
        x = kw[(kw.d >= a) & (kw.d <= b_)]
        set_("q848", f, f"{s_}_hours", int(len(x))); set_("q848", f, f"{s_}_actual_mean_mw", float(x.wind_actual_mw.mean()))
        set_("q848", f, f"{s_}_miss_pct", float(100 * x.e.abs().sum() / x.wind_actual_mw.sum())); set_("q848", f, f"{s_}_bias_pct", float(100 * x.e.sum() / x.wind_actual_mw.sum()))
        set_("q848", f, f"{s_}_max_miss_mw", float(x.e.abs().max()))
        rows.append(row(T, "ercot:SYSTEM", "wind_forecast_miss_pct", f"{a}T06:00:00Z", f[f"{s_}_miss_pct"], "miss_pct", s_))
    A["q848"]["sentence"] = (f"Texas's next-day wind forecast missed by {f['dec_miss_pct']:.1f}% of the wind power made from 1 to 15 December 2026, "
                             f"about as in the first half of November ({f['nov_miss_pct']:.1f}%), and was too high on balance ({f['dec_bias_pct']:+.1f}%); "
                             f"the wind made averaged {f['dec_actual_mean_mw']:,.0f} MW (no December 2025 held).")

    # ---------------- q849
    T = "caiso_area_load_hourly"
    l = read(T, usecols=["entity", "ts_utc", "value"]); l = l[l.value.notna()].copy()
    l["d"] = ldate(l.ts_utc, "America/Los_Angeles"); l = l[(l.d.str[5:] >= "12-01") & (l.d.str[5:] <= "12-11") & l.d.str[:4].isin(["2025", "2026"])]
    l["y"] = l.d.str[:4]
    gl = l.groupby(["entity", "y"]).value.agg(["sum", "size"])
    rows = []
    f = answer("q849", "Which part of California's grid used the most more power in the first half of December 2026 than in the same days of 2025?", "", [], rows, [T],
               "CAISO's hourly load by transmission access charge area (TAC: PG&E, SCE, SDG&E, Valley Electric, and the Metropolitan Water District), "
               "MW each hour taken as MWh, summed over 1 to 11 December, Pacific days (the last whole day held in 2026), 2026 against 2025; the system "
               "total apart.")
    es = sorted(l.entity.unique())
    for en in es:
        k_ = en.split(":")[1]
        for y in ("2025", "2026"):
            set_("q849", f, f"{k_}_mwh_{y}", float(gl.loc[(en, y), "sum"])); set_("q849", f, f"{k_}_hours_{y}", int(gl.loc[(en, y), "size"]))
            rows.append(row(T, en, "load_mwh_1_to_11_december", f"{y}-12-01T08:00:00Z", float(gl.loc[(en, y), "sum"]), "mwh", f"{k_} {y}"))
        set_("q849", f, f"{k_}_change_mwh", float(gl.loc[(en, "2026"), "sum"] - gl.loc[(en, "2025"), "sum"]))
        set_("q849", f, f"{k_}_change_pct", pc(gl.loc[(en, "2026"), "sum"], gl.loc[(en, "2025"), "sum"]))
    ar = [en for en in es if en != "caiso:system"]
    set_("q849", f, "top_area_mwh", max(ar, key=lambda en: (f[f"{en.split(':')[1]}_change_mwh"], en)).split(":")[1])
    set_("q849", f, "top_area_pct", max(ar, key=lambda en: (gl.loc[(en, "2026"), "sum"] / gl.loc[(en, "2025"), "sum"], en)).split(":")[1])
    set_("q849", f, "areas_sum_equals_system_pct_2026", float(100 * sum(gl.loc[(en, "2026"), "sum"] for en in ar) / gl.loc[("caiso:system", "2026"), "sum"]))
    A["q849"]["sentence"] = (f"From 1 to 11 December 2026 Southern California Edison's area used {f['SCE-TAC_change_mwh']:,.0f} MWh more than on the same days of 2025 "
                             f"(+{f['SCE-TAC_change_pct']:.1f}%), the most of California's grid; San Diego's grew fastest, +{f['SDGE-TAC_change_pct']:.1f}%, while "
                             f"PG&E's fell {abs(f['PGE-TAC_change_pct']):.1f}%; the whole grid {f['system_change_pct']:+.1f}%.")
    assert f["top_area_mwh"] == "SCE-TAC" and f["top_area_pct"] == "SDGE-TAC"

    # ---------------- q850
    T = "eia930_subba_demand_hourly"
    u = read(T, usecols=["entity", "variable", "ts_utc", "value", "node"]); u = u[(u.variable == "demand_mw") & u.value.notna()].copy()
    u["d"] = u.ts_utc.str[:10]
    rows = []
    f = answer("q850", "Which piece of a big grid used the most more power in the first days of December 2026 than in the same days of 2025?", "", [], rows, [T],
               "In part: eia930_subba_demand_hourly begins 16 September 2026, so no December 2025. EIA-930's hourly demand of the pieces (subregions) "
               "of the big grids, MW each hour taken as MWh: 1 to 13 December 2026 (UTC days) against 1 to 13 November 2026; a piece counts when it "
               "holds every hour of both spans. The fastest growth is also given among pieces using at least 1,000 MW on average in November. "
               "December against November is mostly the season's heating and lighting, not growth.")
    set_("q850", f, "pieces", int(u.entity.nunique()))
    dec = u[(u.d >= "2026-12-01") & (u.d <= "2026-12-13")].groupby("entity").value.agg(["sum", "size"])
    nov = u[(u.d >= "2026-11-01") & (u.d <= "2026-11-13")].groupby("entity").value.agg(["sum", "size"])
    j = dec.join(nov, lsuffix="_d", rsuffix="_n", how="inner"); j = j[(j.size_d == 312) & (j.size_n == 312)]
    set_("q850", f, "pieces_whole", int(len(j)))
    j = j[j.sum_n > 0]; j["ch"] = j.sum_d - j.sum_n; j["r"] = j.sum_d / j.sum_n
    top = max(j.index, key=lambda en: (j.loc[en, "ch"], en)); tp = max(j.index, key=lambda en: (j.loc[en, "r"], en))
    set_("q850", f, "top_mwh", top); set_("q850", f, "top_mwh_change", float(j.loc[top, "ch"])); set_("q850", f, "top_mwh_change_pct", float(100 * (j.loc[top, "r"] - 1)))
    set_("q850", f, "top_pct", tp); set_("q850", f, "top_pct_change", float(100 * (j.loc[tp, "r"] - 1))); set_("q850", f, "top_pct_nov_mwh", float(j.loc[tp, "sum_n"]))
    big = j[j.sum_n / 312 >= 1000]; tb = max(big.index, key=lambda en: (big.loc[en, "r"], en))
    set_("q850", f, "pieces_1gw", int(len(big))); set_("q850", f, "top_pct_1gw", tb); set_("q850", f, "top_pct_1gw_change", float(100 * (big.loc[tb, "r"] - 1)))
    set_("q850", f, "pieces_fell", int((j.sum_d < j.sum_n).sum()))
    assert top == "eia930_subba:MISO:8910" and tb == "eia930_subba:SWPW:WACM", (top, tb)
    nm = u.groupby("entity").node.first()
    for en in j.index:
        rows.append(row(T, en, "demand_change_pct_dec_vs_nov", "2026-12-01T00:00:00Z", float(100 * (j.loc[en, "r"] - 1)), "change_pct", nm[en]))
    A["q850"]["sentence"] = (f"In part (no December 2025 held): from 1 to 13 November to 1 to 13 December 2026 the piece of a big grid that added the most energy was "
                             f"{nm[top].split(' (')[0]} of the Midwest grid ({top.split(':', 1)[1]}), {f['top_mwh_change']:,.0f} MWh more (+{f['top_mwh_change_pct']:.1f}%); among the {len(big)} pieces "
                             f"using at least 1,000 MW, Western's Colorado-Missouri area (WACM, in SPP's western part) grew fastest, +{f['top_pct_1gw_change']:.1f}%; mostly the season, not growth.")

    # ---------------- q851
    T = "eia930_all_emissions"
    m_ = read(T, usecols=["entity", "variable", "ts_utc", "value"]); m_ = m_[(m_.entity == "eia930:US48") & m_.value.notna()].copy()
    rows = []
    f = answer("q851", "How much carbon dioxide did the lower 48's power plants give off in the first two weeks of December 2026, against the same days of 2025?",
               "", [], rows, [T],
               "In part: eia930_all_emissions ends 17 November 2026, so no December. EIA-930's hourly carbon dioxide from the lower 48's power plants "
               "(co2_emissions_generated), and the coal and gas parts, tonnes summed over 1 to 17 November (UTC days), 2026 against 2025.")
    set_("q851", f, "last_hour", m_[m_.variable == "co2_emissions_generated"].ts_utc.max())
    x = m_[(m_.ts_utc.str[5:10] >= "11-01") & (m_.ts_utc.str[5:10] <= "11-17") & m_.ts_utc.str[:4].isin(["2025", "2026"])].copy(); x["y"] = x.ts_utc.str[:4]
    gx = x.groupby(["variable", "y"]).value.agg(["sum", "size"])
    for k_ in ("co2_emissions_generated", "co2_emissions_coal", "co2_emissions_natural_gas"):
        for y in ("2025", "2026"):
            set_("q851", f, f"{k_}_t_{y}", float(gx.loc[(k_, y), "sum"])); set_("q851", f, f"{k_}_hours_{y}", int(gx.loc[(k_, y), "size"]))
            rows.append(row(T, "eia930:US48", k_ + "_t_1_to_17_november", f"{y}-11-01T00:00:00Z", float(gx.loc[(k_, y), "sum"]), k_[14:], y))
        set_("q851", f, f"{k_}_change_pct", pc(gx.loc[(k_, "2026"), "sum"], gx.loc[(k_, "2025"), "sum"]))
    A["q851"]["sentence"] = (f"In part (the table ends 17 November 2026): the lower 48's power plants gave off {f['co2_emissions_generated_t_2026'] / 1e6:.1f} million tonnes "
                             f"of carbon dioxide from 1 to 17 November 2026, {f['co2_emissions_generated_change_pct']:+.1f}% on the same days of 2025; gas's part rose "
                             f"{f['co2_emissions_natural_gas_change_pct']:.1f}% and coal's fell {abs(f['co2_emissions_coal_change_pct']):.1f}%.")

    # ---------------- q852
    T = "ercot_zone_prices_history"
    z = chunks(T, ["entity", "variable", "ts_utc", "value"],
               lambda c: c[(c.variable == "spp_rtm") & c.value.notna() & c.ts_utc.str[5:7].isin(["11", "12"]) & c.ts_utc.str[:4].isin(["2025", "2026"])])
    z["d"] = ldate(z.ts_utc, "America/Chicago"); z = z[(z.d.str[5:] >= "12-01") & (z.d.str[5:] <= "12-12") & z.d.str[:4].isin(["2025", "2026"])]
    z["y"] = z.d.str[:4]
    gz = z.groupby(["entity", "y"]).value.agg(["mean", "size", "max"])
    rows = []
    f = answer("q852", "Which of Texas's load zones paid the most for power in real time in the first days of December 2026, against the same days of 2025?",
               "", [], rows, [T],
               "In part: the table holds real-time prices for four load zones only (Houston, North, South, West; the other four day-ahead only). "
               "ERCOT's real-time settlement point price, USD per MWh, every 15 minutes: the mean and the highest of 1 to 12 December, Central days "
               "(the last whole day held in 2026), 2026 against 2025.")
    es = sorted(z.entity.unique())
    for en in es:
        k_ = en.split(":")[1]
        for y in ("2025", "2026"):
            set_("q852", f, f"{k_}_mean_{y}", float(gz.loc[(en, y), "mean"])); set_("q852", f, f"{k_}_intervals_{y}", int(gz.loc[(en, y), "size"]))
            set_("q852", f, f"{k_}_max_{y}", float(gz.loc[(en, y), "max"]))
            rows.append(row(T, en, "spp_rtm_mean_1_to_12_december", f"{y}-12-01T06:00:00Z", float(gz.loc[(en, y), "mean"]), "mean", f"{k_} {y}"))
        set_("q852", f, f"{k_}_change_pct", pc(gz.loc[(en, "2026"), "mean"], gz.loc[(en, "2025"), "mean"]))
        for y in ("2025", "2026"):   # round Y43's charts and faults: the median, the quarter-hours above $100, each day's mean
            zz = z[(z.entity == en) & (z.y == y)]
            set_("q852", f, f"{k_}_median_{y}", float(zz.value.median())); set_("q852", f, f"{k_}_above100_{y}", int((zz.value > 100).sum()))
            rows.append(row(T, en, "spp_rtm_median_1_to_12_december", f"{y}-12-01T06:00:00Z", f[f"{k_}_median_{y}"], "median", f"{k_} {y}"))
            for d_, x_ in zz.groupby("d").value.mean().items():
                set_("q852", f, f"{k_}_day_{d_}", float(x_))
                rows.append(row(T, en, "spp_rtm_mean_day", f"{d_}T06:00:00Z", float(x_), "day", f"{k_} {d_}"))
    set_("q852", f, "top_2026", max(es, key=lambda en: (gz.loc[(en, "2026"), "mean"], en)).split(":")[1])
    set_("q852", f, "top_2025", max(es, key=lambda en: (gz.loc[(en, "2025"), "mean"], en)).split(":")[1])
    set_("q852", f, "zones", int(len(es)))
    A["q852"]["sentence"] = (f"Houston paid the most of Texas's four load zones held for power in real time from 1 to 12 December 2026, ${f['LZ_HOUSTON_mean_2026']:.2f} a MWh, "
                             f"{abs(f['LZ_HOUSTON_change_pct']):.0f}% less than on the same days of 2025; the West zone, the dearest then (${f['LZ_WEST_mean_2025']:.2f}), "
                             f"fell {abs(f['LZ_WEST_change_pct']):.0f}% to ${f['LZ_WEST_mean_2026']:.2f}, and North and South about as much.")
    assert f["top_2026"] == "LZ_HOUSTON" and f["top_2025"] == "LZ_WEST"

    # ================= AS2. What entered the queues in 2026
    def queue(q, T, kind, last_md, question, careful):
        d = read(T, usecols=["queue_date", "fuel_technology", "capacity_mw"]).copy()
        d["queue_date"] = d.queue_date.fillna("").astype(str); d["fuel_technology"] = d.fuel_technology.fillna("").astype(str)
        d = d[d.queue_date.str[:4].isin(["2025", "2026"]) & (d.queue_date.str[5:10] <= last_md)].copy()
        d["k"] = d.fuel_technology.map(kind); d["y"] = d.queue_date.str[:4]; d["mw"] = pd.to_numeric(d.capacity_mw, errors="coerce").fillna(0.0)
        rows = []
        f = answer(q, question, "", [], rows, [T], careful)
        gq = d.groupby(["k", "y"]).mw.agg(["sum", "size"]); al = d.groupby("y").mw.agg(["sum", "size"])
        ks = sorted(d.k.unique())
        for k_ in ks:
            for y in ("2025", "2026"):
                set_(q, f, f"{k_}_mw_{y}", float(gq["sum"].get((k_, y), 0.0))); set_(q, f, f"{k_}_n_{y}", int(gq["size"].get((k_, y), 0)))
                rows.append(row(T, f"{T}:{k_}", "capacity_mw_requested", f"{y}-01-01T00:00:00Z", f[f"{k_}_mw_{y}"], "kind_mw", f"{k_} {y}"))
        for y in ("2025", "2026"):
            set_(q, f, f"all_mw_{y}", float(al.loc[y, "sum"])); set_(q, f, f"all_n_{y}", int(al.loc[y, "size"]))
        set_(q, f, "top_kind_2026", max(ks, key=lambda k_: (f[f"{k_}_mw_2026"], k_))); set_(q, f, "top_kind_2025", max(ks, key=lambda k_: (f[f"{k_}_mw_2025"], k_)))
        set_(q, f, "all_change_pct", pc(f["all_mw_2026"], f["all_mw_2025"]))
        d["m"] = d.queue_date.str[:7]; gm_ = d.groupby(["k", "m"]).mw.sum()   # round Y43's charts: MW requested each month, by kind
        for k_ in ks:
            for y in ("2025", "2026"):
                for mm in range(1, 13):
                    x_ = float(gm_.get((k_, f"{y}-{mm:02d}"), 0.0))
                    set_(q, f, f"{k_}_mw_{y}-{mm:02d}", x_)
                    rows.append(row(T, f"{T}:{k_}", "capacity_mw_requested_month", f"{y}-{mm:02d}-01T00:00:00Z", x_, "kind_month", f"{k_} {y}-{mm:02d}"))
        return f

    def kind_e(x):
        if x == "Other - Battery Energy Storage":
            return "battery"
        return {"Solar": "solar", "Wind": "wind", "Gas": "gas"}.get(x.split(" - ")[0], "other")

    def kind_s(x):
        k_ = x.split(" - ")[0].strip()
        return "Wind" if k_.lower() == "wind" else ("(blank)" if k_ == "" else k_)

    f = queue("q853", "ercot_interconnection_queue", kind_e, "12-14",
              "How many MW of batteries, solar, wind and gas asked to connect to Texas's grid in 2026, against 2025?",
              "In part: ERCOT's queue as the ERW read it on 14 December 2026 holds active and completed projects only, not those withdrawn, so a year's "
              "requests that were later dropped are missing (more of them for 2025, which has had longer to drop out). Projects by their queue date, "
              "1 January to 14 December of each year, MW requested by kind: battery, solar, wind, gas (every gas technology), other.")
    A["q853"]["sentence"] = (f"Of the projects still in ERCOT's queue, those that asked to connect from 1 January to 14 December 2026 hold {f['gas_mw_2026'] / 1e3:.1f} GW of gas, "
                             f"against {f['gas_mw_2025'] / 1e3:.1f} GW for the same span of 2025, now the largest kind; batteries fell from {f['battery_mw_2025'] / 1e3:.1f} to "
                             f"{f['battery_mw_2026'] / 1e3:.1f} GW, solar from {f['solar_mw_2025'] / 1e3:.1f} to {f['solar_mw_2026'] / 1e3:.1f} GW and wind from "
                             f"{f['wind_mw_2025'] / 1e3:.1f} to {f['wind_mw_2026'] / 1e3:.1f} GW (withdrawn projects are not held).")
    assert f["top_kind_2026"] == "gas" and f["top_kind_2025"] == "battery"
    f = queue("q854", "spp_interconnection_queue", kind_s, "12-07",
              "How many MW of each kind asked to connect to the central plains grid in 2026, against 2025?",
              "SPP's queue as the ERW read it on 7 December 2026, every request including those withdrawn, by queue date, 1 January to 7 December of each "
              "year; MW by kind, the part of fuel_technology before ' - ' (Wind, Solar, Battery/Storage, Hybrid, Thermal, Hydro). SPP takes requests in "
              "cluster windows, so a year's total depends on when a window closed.")
    A["q854"]["sentence"] = (f"Requests to connect to SPP dated 1 January to 7 December 2026 total {f['all_mw_2026'] / 1e3:.1f} GW in {f['all_n_2026']} requests, against "
                             f"{f['all_mw_2025'] / 1e3:.1f} GW in {f['all_n_2025']} for the same span of 2025, when a cluster window closed; 2026's are mostly batteries "
                             f"({f['Battery/Storage_mw_2026'] / 1e3:.1f} GW), 2025's mostly thermal ({f['Thermal_mw_2025'] / 1e3:.1f} GW).")
    T = "caiso_interconnection_queue"
    cq = read(T, usecols=["queue_date"]); ds = cq.queue_date.dropna().astype(str); ds = ds[ds != ""]
    rows = []
    f = answer("q855", "How many MW of each kind asked to connect to California's grid in 2026, against 2025?", "", [], rows, [T],
               "Answered in part: CAISO's queue as the ERW read it on 14 December 2026 holds no request dated after 2023 (CAISO takes requests in "
               "cluster windows; the table holds none for 2024, 2025 or 2026). The latest queue date held and the requests of each year are given.")
    set_("q855", f, "latest_queue_date", ds.max()); set_("q855", f, "requests_2025", int((ds.str[:4] == "2025").sum())); set_("q855", f, "requests_2026", int((ds.str[:4] == "2026").sum()))
    ly = ds.max()[:4]; set_("q855", f, "latest_year", ly); set_("q855", f, "requests_latest_year", int((ds.str[:4] == ly).sum()))
    set_("q855", f, "requests_2021", int((ds.str[:4] == "2021").sum()))
    for y, n in ds.str[:4].value_counts().sort_index().items():
        rows.append(row(T, "caiso:queue", "requests_by_queue_year", f"{y}-01-01T00:00:00Z", int(n), "requests", y))
    A["q855"]["sentence"] = (f"Cannot be answered from the table for 2025 or 2026: CAISO's queue as held lists no request dated after {f['latest_queue_date']} "
                             f"({f['requests_latest_year']} in {ly}; the last large window was 2021, {f['requests_2021']} requests).")

    # ================= AS3. The week before Christmas
    # ---------------- q856
    T = "weather_forecast_hourly"
    wf = read(T, usecols=["entity", "variable", "ts_utc", "value", "node", "retrieved_at"])
    wf = wf[(wf.variable == "temperature_f") & wf.value.notna()].copy()
    la = wf.groupby("entity").retrieved_at.max()
    wf = wf[wf.retrieved_at == wf.entity.map(la)]; wf = wf[wf.ts_utc >= wf.retrieved_at.str[:13] + ":00:00Z"]
    rows = []
    f = answer("q856", "How cold is the coldest hour forecast for the coming days at the airports beside each grid?", "", [], rows, [T],
               "The National Weather Service's hourly forecast temperature, degrees F, at the seven airports the ERW reads for the grids: the latest "
               "forecast held for each (retrieved on 16 December 2026), its hours from the hour it was retrieved to its end (22 December), the lowest.")
    wf["s"] = wf.entity.str.split(":").str[1]
    for s_, x in wf.groupby("s"):
        lo = float(x.value.min())
        set_("q856", f, f"{s_}_grid", x.node.iloc[0]); set_("q856", f, f"{s_}_retrieved", la["nws:" + s_])
        set_("q856", f, f"{s_}_min_f", lo); set_("q856", f, f"{s_}_min_hour", x[x.value == lo].ts_utc.min())
        set_("q856", f, f"{s_}_hours", int(len(x))); set_("q856", f, f"{s_}_last_hour", x.ts_utc.max())
        rows.append(row(T, "nws:" + s_, "temperature_f_forecast_min", f[f"{s_}_min_hour"], lo, "forecast_min", f"{s_} {x.node.iloc[0]}"))
        for t_, v_ in zip(x.ts_utc, x.value):
            rows.append(row(T, "nws:" + s_, "temperature_f_forecast", t_, float(v_), "forecast", s_))
    st = sorted(wf.s.unique())
    set_("q856", f, "coldest", min(st, key=lambda s_: (f[f"{s_}_min_f"], s_))); set_("q856", f, "mildest", max(st, key=lambda s_: (f[f"{s_}_min_f"], s_)))
    A["q856"]["sentence"] = (f"The forecasts of 16 December 2026 put the coldest coming hour at Indianapolis (MISO), {f['KIND_min_f']:.1f}°F; Oklahoma City (SPP) and "
                             f"Philadelphia (PJM) {f['KOKC_min_f']:.1f}°F, Boston {f['KBOS_min_f']:.1f}°F, Dallas-Fort Worth and New York {f['KDFW_min_f']:.1f}°F, "
                             f"Los Angeles {f['KLAX_min_f']:.1f}°F, to 22 December.")
    assert f["coldest"] == "KIND" and f["mildest"] == "KLAX"

    # ---------------- q857
    T = "eia_nuclear_outages_generator_daily"
    nu = read(T, usecols=["variable", "ts_utc", "value", "node"]); nu = nu[nu.variable.isin(["capacity", "outage"]) & nu.value.notna()].copy()
    nu["d"] = nu.ts_utc.str[:10]; nu = nu[(nu.d.str[5:] >= "12-01") & (nu.d.str[5:] <= "12-15") & nu.d.str[:4].isin(["2025", "2026"])]; nu["y"] = nu.d.str[:4]
    rows = []
    f = answer("q857", "How much of the nuclear fleet's capacity was out in the first half of December 2026, against the same days of 2025?", "", [], rows, [T],
               "EIA's daily nuclear outages by reactor, MW: the capacity out summed over every reactor in the table (95 each day) over the capacity "
               "summed, 1 to 15 December (the table's days), 2026 against 2025; the day with the most out, and the reactor out the most on average.")
    for y in ("2025", "2026"):
        x = nu[nu.y == y]
        cap = x[x.variable == "capacity"].groupby("d").value.sum(); out = x[x.variable == "outage"].groupby("d").value.sum()
        set_("q857", f, f"days_{y}", int(len(cap))); set_("q857", f, f"reactors_{y}", int((x[(x.variable == "capacity") & (x.d == cap.index.min())]).shape[0]))
        set_("q857", f, f"outage_share_pct_{y}", float(100 * out.sum() / cap.sum()))
        set_("q857", f, f"outage_mean_mw_{y}", float(out.sum() / len(cap))); set_("q857", f, f"capacity_mean_mw_{y}", float(cap.sum() / len(cap)))
        mx = max(out.index, key=lambda d: (out[d], d)); set_("q857", f, f"max_day_{y}", mx); set_("q857", f, f"max_day_outage_mw_{y}", float(out[mx]))
        rr = x[x.variable == "outage"].groupby("node").value.sum(); tr = max(rr.index, key=lambda k_: (rr[k_], k_))
        set_("q857", f, f"top_reactor_{y}", tr); set_("q857", f, f"top_reactor_mean_mw_{y}", float(rr[tr] / len(cap)))
        for d_ in cap.index:
            rows.append(row(T, "eia_nuclear_outages_gen:all", "outage_share_pct_day", f"{d_}T00:00:00Z", float(100 * out[d_] / cap[d_]), "day", d_))
    A["q857"]["sentence"] = (f"From 1 to 15 December 2026 {f['outage_share_pct_2026']:.1f}% of the nuclear fleet's capacity was out on average, {f['outage_mean_mw_2026']:,.0f} MW, "
                             f"against {f['outage_share_pct_2025']:.1f}% ({f['outage_mean_mw_2025']:,.0f} MW) on the same days of 2025; the most out on one day was "
                             f"{f['max_day_outage_mw_2026']:,.0f} MW, on {f['max_day_2026']}.")

    # ---------------- q858
    T = "ercot_peak_premium_node_monthly"
    pp = read(T, usecols=["entity", "variable", "ts_utc", "value"]); pp = pp[(pp.variable == "peak_minus_midday_median") & pp.value.notna()].copy()
    pp["m"] = pp.ts_utc.str[:7]; v = pp.pivot_table(index="entity", columns="m", values="value", aggfunc="first").dropna()
    rows = []
    f = answer("q858", "Which place on Texas's grid had the largest evening price premium in November 2026, against October?", "", [], rows, [T],
               "The ERW's ERCOT peak premium by node: the median real-time price of the evening peak less the median of midday, USD per MWh, each "
               "month; the table holds October and November 2026 only, at 312 places (resource nodes, hubs and load zones).")
    set_("q858", f, "nodes", int(len(v)))
    top = max(v.index, key=lambda k_: (v.loc[k_, "2026-11"], k_)); to_ = max(v.index, key=lambda k_: (v.loc[k_, "2026-10"], k_))
    set_("q858", f, "top_nov", top); set_("q858", f, "top_nov_value", float(v.loc[top, "2026-11"])); set_("q858", f, "top_nov_oct_value", float(v.loc[top, "2026-10"]))
    set_("q858", f, "top_oct", to_); set_("q858", f, "top_oct_value", float(v.loc[to_, "2026-10"]))
    set_("q858", f, "median_nov", float(v["2026-11"].median())); set_("q858", f, "median_oct", float(v["2026-10"].median()))
    set_("q858", f, "nodes_up", int((v["2026-11"] > v["2026-10"]).sum()))
    set_("q858", f, "hub_nov", float(v.loc["ercot:HB_HUBAVG", "2026-11"])); set_("q858", f, "hub_oct", float(v.loc["ercot:HB_HUBAVG", "2026-10"]))
    for en in v.index:
        for mm in ("2026-10", "2026-11"):
            rows.append(row(T, en, "peak_minus_midday_median", f"{mm}-01T00:00:00Z", float(v.loc[en, mm]), "premium", mm))
    A["q858"]["sentence"] = (f"In November 2026 the largest evening premium on Texas's grid was at {top.split(':')[1]}, a battery's node: the evening's median price "
                             f"${f['top_nov_value']:.2f} a MWh above midday's, against ${f['top_nov_oct_value']:.2f} in October; at the hub average the premium rose "
                             f"from ${f['hub_oct']:.2f} to ${f['hub_nov']:.2f}, and it rose at {f['nodes_up']} of {len(v)} places.")
    assert top == "ercot:ALP_BESS_RN"

    # ---------------- q859
    T = "eia930_daily_total_interchange"
    ti = read(T, usecols=["entity", "ts_utc", "value"]); ti = ti[ti.value.notna()].copy(); ti["b"] = ti.entity.str.split(":").str[1]
    ti = ti[ti.b.isin(ISO7) & (ti.ts_utc.str[5:10] >= "12-01") & (ti.ts_utc.str[5:10] <= "12-14") & ti.ts_utc.str[:4].isin(["2025", "2026"])]
    ti["md"] = ti.ts_utc.str[5:10]; ti["y"] = ti.ts_utc.str[:4]
    pv = ti.pivot_table(index=["b", "md"], columns="y", values="value", aggfunc="first").dropna()
    rows = []
    f = answer("q859", "Which grid brought in the most power from its neighbours in the first half of December 2026, against the same days of 2025?", "", [], rows, [T],
               "EIA-930's daily total interchange of the seven ISO grids, MWh (positive: more sent out than brought in; negative: a net import), summed "
               "over the days of 1 to 14 December held in both years for that grid (ERCOT misses three days of December 2025, CAISO and ISO-NE one of "
               "2026).")
    for b_ in ISO7:
        x = pv.loc[b_]
        set_("q859", f, f"{b_}_days", int(len(x)))
        for y in ("2025", "2026"):
            set_("q859", f, f"{b_}_mwh_{y}", float(x[y].sum()))
            rows.append(row(T, f"eia930:{b_}", "total_interchange_mwh_1_to_14_december", f"{y}-12-01T00:00:00Z", float(x[y].sum()), "interchange", f"{b_} {y}"))
    set_("q859", f, "top_importer_2026", min(ISO7, key=lambda b_: (f[f"{b_}_mwh_2026"], b_))); set_("q859", f, "top_importer_2025", min(ISO7, key=lambda b_: (f[f"{b_}_mwh_2025"], b_)))
    set_("q859", f, "top_exporter_2026", max(ISO7, key=lambda b_: (f[f"{b_}_mwh_2026"], b_)))
    A["q859"]["sentence"] = (f"California brought in the most power from its neighbours of the seven big grids from 1 to 14 December 2026, {abs(f['CISO_mwh_2026']) / 1e6:.2f} million MWh net "
                             f"over the {f['CISO_days']} days held in both years, against {abs(f['CISO_mwh_2025']) / 1e6:.2f} million in 2025; the Midwest (MISO) brought in "
                             f"{abs(f['MISO_mwh_2026']) / 1e6:.2f} million, against {abs(f['MISO_mwh_2025']) / 1e6:.2f} million.")
    assert f["top_importer_2026"] == "CISO"

    # ---------------- q860
    T = "ercot_wind_solar_hsl_hourly"
    hs = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    hs = hs[(hs.entity == "ercot:system") & hs.variable.isin(["wind_hsl_mw", "solar_hsl_mw"]) & hs.value.notna()]
    hw = hs.pivot_table(index="ts_utc", columns="variable", values="value", aggfunc="first").dropna().reset_index()
    hw["t"] = hw.wind_hsl_mw + hw.solar_hsl_mw; hw["d"] = ldate(hw.ts_utc, "America/Chicago")
    rows = []
    f = answer("q860", "In the darkest, calmest hour of December 2026 so far, how much wind and solar power could Texas's grid have made, against December 2025?",
               "", [], rows, [T],
               "In part: the table begins 28 September 2026, so no December 2025. ERCOT's high sustained limits of all its wind and solar plants (what "
               "they could have made), MW each hour, wind and solar added in the hours holding both: the lowest hour of 1 to 15 December 2026, against the "
               "lowest of November 2026, Central days.")
    set_("q860", f, "last_hour", hs.ts_utc.max())
    for s_, (a, b_) in {"dec": ("2026-12-01", "2026-12-15"), "nov": ("2026-11-01", "2026-11-30")}.items():
        x = hw[(hw.d >= a) & (hw.d <= b_)]
        lo = x.sort_values(["t", "ts_utc"]).iloc[0]; hi = x.sort_values(["t", "ts_utc"]).iloc[-1]
        set_("q860", f, f"{s_}_hours", int(len(x))); set_("q860", f, f"{s_}_min_hour", lo.ts_utc); set_("q860", f, f"{s_}_min_mw", float(lo.t))
        set_("q860", f, f"{s_}_min_wind_mw", float(lo.wind_hsl_mw)); set_("q860", f, f"{s_}_min_solar_mw", float(lo.solar_hsl_mw))
        set_("q860", f, f"{s_}_max_mw", float(hi.t)); set_("q860", f, f"{s_}_mean_mw", float(x.t.mean()))
        for t_, v_ in zip(x.ts_utc, x.t):
            rows.append(row(T, "ercot:system", "wind_plus_solar_hsl_mw", t_, float(v_), "hour", s_))
    A["q860"]["sentence"] = (f"In part (no December 2025 held): in the darkest, calmest hour of 1 to 15 December 2026, 6 pm Central on 8 December, Texas's wind and solar "
                             f"plants could have made only {f['dec_min_mw']:,.0f} MW, against an average of {f['dec_mean_mw']:,.0f} MW; November's lowest hour was "
                             f"{f['nov_min_mw']:,.0f} MW.")
    assert f["dec_min_hour"] == "2026-12-09T00:00:00Z"

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_as.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAS.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
