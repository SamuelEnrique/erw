"""Chain 920, Part AL, route 1: answer the twenty questions of questions_al.md (q701 to q720) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q701.csv to q720.csv,
their .py and .do files, and answersAL.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_al.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(701, 721)]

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


MONTH = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def main():
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def day_of(ts, tz):
        return pd.to_datetime(ts, utc=True).dt.tz_convert(tz).dt.strftime("%Y-%m-%d")

    def held(q, question, why, tables):
        f = answer(q, question, "", [], [], tables, why)
        return f

    # ================= LA. The holiday cold
    # ---------------- q701: the storm of Christmas 2022 (refused as asked)
    T = "eia930_event_hourly_interchange"
    ev = read(T, usecols=["ts_utc", "event"])
    f = held("q701", "In the winter storm of Christmas 2022, how much power did the grids hit hardest bring in from their neighbours on the worst day, against the week before?",
             "Refused as asked: the table holds the interchange of two events only, Winter Storm Uri (February 2021) and the eastern heat of June 2025.", [T])
    set_("q701", f, "events_held", ",".join(sorted(ev.event.unique()))); set_("q701", f, "first_ts", ev.ts_utc.min()); set_("q701", f, "last_ts", ev.ts_utc.max())
    A["q701"]["sentence"] = ("Refused as asked: the storm of Christmas 2022 is not among the table's events; it holds the grids' exchanges in Winter Storm "
                             "Uri (February 2021) and the eastern heat of June 2025 only.")
    assert f["events_held"] == "east_heat_2025,uri_2021"

    # ---------------- q702: the Northeast's hubs at the turn of 2018 (refused as asked)
    T = "iso_hub_prices_history_2018"
    hp = read(T, usecols=["entity", "ts_utc"])
    f = held("q702", "In the cold snap at the turn of 2018, what did power cost at the hubs of the Northeast, against the rest of that winter?",
             "Refused as asked: the table holds the central plains' two hubs (SPP North and South) from 1 July 2018, not the Northeast's hubs or January 2018.", [T])
    set_("q702", f, "entities_held", ",".join(sorted(hp.entity.unique()))); set_("q702", f, "first_ts", hp.ts_utc.min())
    A["q702"]["sentence"] = ("Refused as asked: the table holds the prices of the central plains' two hubs from July 2018 on, not the Northeast's "
                             "hubs and not January 2018.")

    # ---------------- q703: Texas's coldest Christmas Day
    W = read("noaa_region_stations", usecols=["variable", "value", "node", "x_region"])
    W = W[(W.x_region == "TEX") & (W.variable == "station_weight")].groupby("node").value.sum()

    def region_days(years, keep):
        parts = []
        for y in years:
            t = read(f"noaa_region_station_hourly_{y}", usecols=["entity", "variable", "ts_utc", "value"])
            t = t[(t.variable == "temperature_f") & t.entity.str[5:].isin(W.index)].copy()
            t["d"] = day_of(t.ts_utc, "America/Chicago"); t = t[t.d.map(keep)]
            parts.append(t)
        t = pd.concat(parts); t["st"] = t.entity.str[5:]
        low = t.groupby("d").value.min()
        g = t.groupby(["d", "st"]).value.agg(["mean", "count"]).reset_index()
        g = g[g["count"] == 24]; g["w"] = g.st.map(W)
        g["mw"] = g["mean"] * g.w
        m = g.groupby("d").mw.sum() / g.groupby("d").w.sum()
        n = g.groupby("d").st.count()
        return t, m, n, low

    t, m, n, low = region_days(range(2018, 2026), lambda d: d[5:] == "12-25")
    rows = [row("noaa_region_station_hourly_" + d[:4], "TEX stations (weighted)", "temperature_f_central_day_mean", d + "T06:00:00Z", m[d], "xm", d) for d in m.index]
    f = answer("q703", "Which Christmas Day of those held was the coldest where Texas's grid measures its weather?", "",
               [["argmin", "coldest_day", "xm"], ["argmax", "warmest_day", "xm"], ["min", "coldest_mean_f", "xm"], ["max", "warmest_mean_f", "xm"], ["count", "years_held", "xm"]],
               rows, [f"noaa_region_station_hourly_{y}" for y in range(2018, 2026)] + ["noaa_region_stations"],
               "The ERW's 21 weather stations of EIA's Texas region (noaa_region_stations, each weighted by the people of the counties it "
               "stands for), hourly temperature (NOAA ISD-Lite, and Local Climatological Data from August 2025). Christmas Day is the Central "
               "day; a station counts only when it holds all 24 hours, and the weights are taken over those stations. Rows: each Christmas "
               "Day's weighted mean, computed from the tables (route 2 recounts each from them). 2026's Christmas is not yet held.")
    set_("q703", f, "tex_stations", int(len(W)))
    for d in m.index:
        y = d[:4]; set_("q703", f, f"xmas_mean_f_{y}", float(m[d])); set_("q703", f, f"xmas_stations_{y}", int(n[d])); set_("q703", f, f"xmas_low_f_{y}", float(low[d]))
    set_("q703", f, "coldest_year", f["coldest_day"][:4]); set_("q703", f, "warmest_year", f["warmest_day"][:4])
    srt = m.sort_values()
    A["q703"]["sentence"] = (f"Christmas Day {f['coldest_year']}: {f['coldest_mean_f']:.0f}F on average across Texas's grid, the coldest of the "
                             f"{f['years_held']} held from 2018 to 2025 (the next, {srt.index[1][:4]}, {srt.iloc[1]:.0f}F); the warmest was "
                             f"{f['warmest_year']}, {f['warmest_mean_f']:.0f}F.")

    # ---------------- q704: the wind on last winter's coldest day (refused as asked)
    T = "eia930_all_generation"
    g = read(T, usecols=["ts_utc"])
    f = held("q704", "On last winter's coldest day, how much power did the lower 48's wind give, against the week before?",
             "Refused as asked: the table holds generation by fuel from 26 August 2026 only, so last winter is not in it.", [T])
    set_("q704", f, "first_ts", g.ts_utc.min()); set_("q704", f, "last_ts", g.ts_utc.max())
    A["q704"]["sentence"] = "Refused as asked: the table's generation by fuel begins on 26 August 2026, after last winter."

    # ---------------- q705: who sent the most power on Christmas Day 2025
    T = "eia930_ba_interchange_hourly_2025"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        parts.append(ch[(ch.ts_utc >= "2025-12-01") & (ch.variable == "interchange_mw")])
    x = pd.concat(parts); x["d"] = day_of(x.ts_utc, "America/New_York")
    x = x[(x.d >= "2025-12-01") & (x.d <= "2025-12-25")]
    x["ba"] = x.entity.str.split(":").str[1].str.split("-").str[0]
    nd = x.groupby(["ba", "d"]).value.sum().unstack()
    bas = sorted(nd.index)
    xm = nd["2025-12-25"]; od = nd[[f"2025-12-{k:02d}" for k in range(1, 20)]].mean(axis=1)
    top = xm.sort_values(ascending=False).index[:3].tolist(); bot = xm.idxmin()
    rows = [row(T, b, "net_interchange_mwh_eastern_day", "2025-12-25T05:00:00Z", xm[b], "x", b) for b in bas]
    rows += [row(T, b, "net_interchange_mwh_mean_eastern_day_1_19_dec", "2025-12-01T05:00:00Z", od[b], "o", b) for b in bas]
    f = answer("q705", "On Christmas Day 2025, which grid sent its neighbours the most power, against an ordinary December day?", "",
               [["argmax", "top_exporter", "x"], ["argmin", "top_importer", "x"], ["count", "bas", "x"]], rows, [T],
               "EIA-930's interchange between neighbouring balancing areas, hourly MW (positive: out of the first area). Each area's net is "
               "the sum of its own rows over the 24 hours of the Eastern day, MWh; an ordinary December day is the mean of 1 to 19 December "
               "2025. Rows: each area's Christmas net and its ordinary-day mean, computed from the table (route 2 recounts each from it). "
               "Interchange is metered flow, not sales.")
    set_("q705", f, "second_exporter", top[1])
    for b in top + [bot]:
        set_("q705", f, f"xmas_net_mwh_{b}", float(xm[b])); set_("q705", f, f"ordinary_net_mwh_{b}", float(od[b]))
    t0 = top[0]
    A["q705"]["sentence"] = (f"{t0}: {xm[t0] / 1000:,.0f} GWh sent out on balance on Christmas Day 2025, against {od[t0] / 1000:,.0f} GWh on an "
                             f"ordinary day of 1 to 19 December; {top[1]} came next ({xm[top[1]] / 1000:,.0f} GWh), and {bot} brought in the most "
                             f"({-xm[bot] / 1000:,.0f} GWh).")

    # ---------------- q706: New Year's Day 2026 at the airports (refused as asked)
    T = "noaa_isd_hourly"
    ni = read(T, usecols=["entity", "ts_utc"])
    f = held("q706", "Which weather station held was the coldest on New Year's Day 2026, and how cold?",
             "Refused as asked: the table holds eleven airports' hours in storm and heat windows, the last on 27 August 2025.", [T])
    set_("q706", f, "stations_held", int(ni.entity.nunique())); set_("q706", f, "last_ts", ni.ts_utc.max())
    A["q706"]["sentence"] = "Refused as asked: the airport table holds storm and heat windows only, the last ending on 27 August 2025."

    # ================= LB. Texas in winter
    # ---------------- q707: the dearest place on the coldest day (refused as asked)
    T = "ercot_rtm_node_prices"
    first = None
    for ch in read(T, usecols=["ts_utc"], chunks=True):
        v = ch.ts_utc.min(); first = v if first is None or v < first else first
    f = held("q707", "On the coldest day of last winter, which place on Texas's grid paid the most for power in real time, and how far above the hub?",
             "Refused as asked: the node prices are held from 28 September 2026 only, after last winter.", [T])
    set_("q707", f, "first_ts", first)
    A["q707"]["sentence"] = "Refused as asked: Texas's node prices are held from 28 September 2026 only."

    # ---------------- q708: a battery on the strained days of 2026 (refused as asked; what is held)
    T = "battery_stack_stress_daily"
    bs = read(T, usecols=["entity", "variable", "ts_utc", "value", "event"]); bs = bs[bs.entity == "ercot:HB_HUBAVG"]
    el = bs[(bs.event == "elliott_2022") & (bs.variable == "dayahead_2h_revenue_total_usd_per_mw")]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "el", r.ts_utc[:10]) for r in el.itertuples()]
    f = answer("q708", "On the grid's most strained days of 2026, how much did a modelled Texas battery earn, against an ordinary day?", "",
               [["argmax", "elliott_top_day", "el"], ["max", "elliott_top_usd_per_mw", "el"], ["count", "elliott_days", "el"], ["sum", "elliott_sum_usd_per_mw", "el"]],
               rows, [T],
               "Refused as asked: the table's Texas stress days are those of Winter Storm Uri (2021), Winter Storm Elliott (2022) and the "
               "summer heat of 2023; none is in 2026. What is held instead: the ERW's modelled 2-hour battery at ERCOT's hub average on the "
               "day-ahead schedule, US dollars a MW of power, each day of Elliott's window (19 to 29 December 2022).")
    set_("q708", f, "ercot_events", ",".join(sorted(bs.event.unique()))); set_("q708", f, "ercot_last_day", bs.ts_utc.max()[:10])
    td = bs[(bs.event == "elliott_2022") & (bs.ts_utc.str[:10] == "2022-12-24")]   # round Y36: the top day's reserves and energy
    for k in ("ancillary", "energy"):
        set_("q708", f, f"elliott_top_{k}_usd_per_mw", float(td[td.variable == f"dayahead_2h_revenue_{k}_usd_per_mw"].value.iloc[0]))
    A["q708"]["sentence"] = (f"Refused as asked: no Texas stress day of 2026 is in the table. In Winter Storm Elliott the modelled 2-hour battery "
                             f"would have earned ${f['elliott_top_usd_per_mw']:,.0f} a MW on its best day, {int(f['elliott_top_day'][8:])} December "
                             f"2022, and ${f['elliott_sum_usd_per_mw']:,.0f} over the window's {f['elliott_days']} days.")

    # ---------------- q709: batteries' offers on the coldest day of last winter
    tw, mw_, nw, _ = region_days([2025, 2026], lambda d: "2025-12-01" <= d <= "2026-02-28")
    cold = mw_.idxmin()
    T = "ercot_storage_dam_offers_daily"
    of = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    of = of[(of.ts_utc.str[:10] <= "2026-02-28") & of.variable.isin(["energy_offer_mwh", "as_offer_mwh", "resources"])]
    rows = [row("noaa_region_station_hourly_" + d[:4], "TEX stations (weighted)", "temperature_f_central_day_mean", d + "T06:00:00Z", mw_[d], "temp", d) for d in mw_.index]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, r.variable, r.ts_utc[:10]) for r in of.itertuples()]
    f = answer("q709", "How much battery power was offered a day ahead in Texas on the coldest day of last winter, against an ordinary winter day?", "",
               [["argmin", "coldest_day", "temp"], ["min", "coldest_day_mean_f", "temp"], ["count", "winter_days_with_temp", "temp"],
                ["count", "offer_days_held_winter", "energy_offer_mwh"]], rows, [T, "noaa_region_station_hourly_2025", "noaa_region_station_hourly_2026", "noaa_region_stations"],
               "The coldest day: the Central day of 1 December 2025 to 28 February 2026 with the lowest weighted mean temperature over Texas's "
               "21 stations (as q703). ERCOT's storage fleet's day-ahead offers, each Central day, MWh offered to sell energy, MWh offered "
               "for reserves, and the number of storage resources; held from 6 December 2025. An ordinary winter day: the median day held "
               "to 28 February. An offer is not a sale. Rows: each day's temperature, computed from the tables, and the offers as held.")
    for k in ("energy_offer_mwh", "as_offer_mwh", "resources"):
        s = of[of.variable == k].set_index(of[of.variable == k].ts_utc.str[:10]).value
        set_("q709", f, f"{k}_coldest", float(s[cold])); set_("q709", f, f"{k}_median_winter", float(s.median()))
    set_("q709", f, "first_offer_day", of.ts_utc.min()[:10])
    A["q709"]["sentence"] = (f"On {int(cold[8:])} {MONTH[int(cold[5:7]) - 1]} {cold[:4]}, last winter's coldest day in Texas ({f['coldest_day_mean_f']:.0f}F on average), "
                             f"the batteries offered {f['energy_offer_mwh_coldest'] / 1000:,.1f} GWh of energy a day ahead, against "
                             f"{f['energy_offer_mwh_median_winter'] / 1000:,.1f} GWh on the median winter day, from {f['resources_coldest']:.0f} resources "
                             f"against a median {f['resources_median_winter']:.0f}.")

    # ---------------- q710: real time against a day ahead, February 2026
    T1, T2 = "ercot_storage_rt_offers_monthly", "ercot_storage_dam_offers_daily"
    rt = read(T1, usecols=["entity", "variable", "ts_utc", "value"]); rt = rt[(rt.ts_utc.str[:7] == "2026-02") & rt.variable.str.endswith("_share_pct")]
    da = read(T2, usecols=["entity", "variable", "ts_utc", "value"])
    da = da[(da.ts_utc.str[:7] == "2026-02") & da.variable.str.startswith("energy_offer_mwh") & (da.variable != "energy_offer_mwh_at_clearing")]
    rows = [row(T1, r.entity, r.variable, r.ts_utc, r.value, "rt_" + r.variable, "February 2026") for r in rt.itertuples()]
    rows += [row(T2, r.entity, r.variable, r.ts_utc, r.value, "da_" + r.variable, r.ts_utc[:10]) for r in da.itertuples()]
    spec = [["count", "dam_days_feb", "da_energy_offer_mwh"], ["sum", "da_all", "da_energy_offer_mwh"]]
    for p in (0, 25, 50, 100, 250, 1000):
        spec += [["val", f"rt_share_le_{p}_feb", f"rt_offered_sell_le_{p}_share_pct"], ["sum", f"da_le_{p}", f"da_energy_offer_mwh_le_{p}"],
                 ["share", f"dam_share_le_{p}_feb", f"da_le_{p}", "da_all"]]
    f = answer("q710", "At what price do Texas's batteries offer their power in real time, against a day ahead, in winter?", "", spec, rows, [T1, T2],
               "February 2026, the one winter month both tables hold (real time is held from February to August 2026). Real time: the share of "
               "the fleet's offered MWh to sell at or below each price, from every SCED run's offer curve, as the table gives it. Day ahead: "
               "the MWh offered at or below each price over the MWh offered at any price, summed over February's days. Offers, not sales.")
    A["q710"]["sentence"] = (f"In February 2026 Texas's batteries offered {f['rt_share_le_100_feb']:.0f}% of their power in real time at $100 a MWh or "
                             f"less, against {f['dam_share_le_100_feb']:.0f}% a day ahead; at $1,000 or less, {f['rt_share_le_1000_feb']:.0f}% against "
                             f"{f['dam_share_le_1000_feb']:.0f}%.")

    # ---------------- q711: the evening premium by place in winter (refused as asked)
    T = "ercot_peak_premium_node_monthly"
    pp = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    nov = pp[(pp.ts_utc.str[:7] == "2026-11") & (pp.variable == "peak_minus_midday_median")]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "nov", r.entity) for r in nov.itertuples()]
    f = answer("q711", "Where in Texas does power cost the most more in the evening than at midday, place by place, in the winter months?", "",
               [["argmax", "nov_top_node", "nov"], ["max", "nov_top_usd", "nov"], ["count", "nov_nodes", "nov"]], rows, [T],
               "Refused as asked: the table holds October and November 2026 only, no winter month. What is held instead: November 2026, "
               "each node's median real-time price from 4 to 9 pm less its median from noon to 4 pm, USD/MWh, as the table gives it.")
    set_("q711", f, "months_held", ",".join(sorted(pp.ts_utc.str[:7].unique()))); set_("q711", f, "nov_median_node_usd", float(nov.value.median()))
    A["q711"]["sentence"] = (f"Refused as asked: no winter month is held. In November 2026 the widest evening premium was at {f['nov_top_node'][6:]}, "
                             f"${f['nov_top_usd']:.2f} a MWh, against ${f['nov_median_node_usd']:.2f} at the median of {f['nov_nodes']} places.")

    # ---------------- q712: congestion in December against July (2025)
    T = "price_congestion_hourly"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        parts.append(ch[ch.ts_utc.str[:7].isin(["2025-07", "2025-12"]) & ~ch.entity.str.contains("DLAP") & ch.variable.isin(["congestion_dam", "lmp_dam"])])
    c = pd.concat(parts); c["m"] = c.ts_utc.str[:7].str.replace("-", "")
    c["k"] = c.entity.str.split(":").str[1] + "_" + c.m
    rows = []
    for r in c.itertuples():
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, ("cg_" if r.variable == "congestion_dam" else "lmp_") + r.k, r.ts_utc))
    spec = []
    for k in sorted(c.k.unique()):
        spec += [["count", f"hours_{k}", f"cg_{k}"], ["mean", f"mean_cong_{k}", f"cg_{k}"], ["mean", f"mean_lmp_{k}", f"lmp_{k}"]]
    f = answer("q712", "How much of the price of power at the hubs was paid for crowded wires in December, against July?", "", spec, rows, [T],
               "The day-ahead price at the central plains' two hubs (SPP North and South) and California's three trading hubs (NP15, SP15, "
               "ZP26), with its congestion part, hourly, UTC months December 2025 (the newest whole December) and July 2025. The congestion "
               "part can be negative; its weight is the mean of its absolute value over the mean price.")
    for k in sorted(c.k.unique()):
        s = c[(c.k == k) & (c.variable == "congestion_dam")].value; l_ = c[(c.k == k) & (c.variable == "lmp_dam")].value
        set_("q712", f, f"mean_abs_cong_{k}", float(s.abs().mean())); set_("q712", f, f"abs_cong_pct_of_lmp_{k}", float(100 * s.abs().sum() / l_.sum()))
    A["q712"]["sentence"] = (f"At SPP's North hub congestion weighed {f['abs_cong_pct_of_lmp_SPPNORTH_HUB_202512']:.0f}% of the day-ahead price in December "
                             f"2025 against {f['abs_cong_pct_of_lmp_SPPNORTH_HUB_202507']:.0f}% in July; at California's SP15, "
                             f"{f['abs_cong_pct_of_lmp_TH_SP15_GEN-APND_202512']:.0f}% against {f['abs_cong_pct_of_lmp_TH_SP15_GEN-APND_202507']:.0f}%.")

    # ================= LC. Grids, wires and the year ahead
    # ---------------- q713: California's emergencies, winter against summer
    T = "caiso_grid_emergencies"
    ge = read(T, usecols=["event_date", "event_type"])
    ge["mo"] = ge.event_date.str[5:7].astype(int)
    ge["s"] = ge.mo.map(lambda m: "winter" if m in (12, 1, 2) else "summer" if m in (6, 7, 8, 9) else "other")
    ge["sys"] = ~ge.event_type.isin(["rmo", "transmission_emergency"])
    f = answer("q713", "Does California's grid declare more emergencies in winter or in summer?", "", [], [], [T],
               "CAISO's Grid Emergencies History Report, 1998 to 8 October 2026: days with any notice, counted once a day. Winter: December "
               "to February; summer: June to September. A system notice: every type but Restricted Maintenance Operations and transmission "
               "emergencies (Flex Alerts, alerts, warnings, Energy Emergency Alerts and their watch, the stages, load interruptions).")
    for (s, k), v in ge.groupby(["s", "sys"]).event_date.nunique().items():
        pass
    for s in ("winter", "summer", "other"):
        set_("q713", f, f"days_{s}_all", int(ge[ge.s == s].event_date.nunique()))
        set_("q713", f, f"days_{s}_system", int(ge[(ge.s == s) & ge.sys].event_date.nunique()))
    ws = ge[(ge.s == "winter") & ge.sys]; ss = ge[(ge.s == "summer") & ge.sys]
    set_("q713", f, "last_winter_system_day", ws.event_date.max())
    set_("q713", f, "winter_system_days_since_2010", int(ws[ws.event_date >= "2010"].event_date.nunique()))
    set_("q713", f, "summer_system_days_since_2010", int(ss[ss.event_date >= "2010"].event_date.nunique()))
    A["q713"]["sentence"] = (f"Summer, by far: since 2010 California's grid has issued a system notice on {f['summer_system_days_since_2010']} summer days "
                             f"and {f['winter_system_days_since_2010']} winter days; the last in winter was {f['last_winter_system_day']}.")

    # ---------------- q714: batteries waiting against gas, by grid
    T = "generator_pipeline_by_grid"
    gp = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_ba", "x_energy_source", "x_status"])
    gp = gp[(gp.variable == "planned_mw") & (gp.entity.str.count(":") == 5)]
    newest = gp.ts_utc.max(); gp = gp[gp.ts_utc == newest]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "bat" if r.x_energy_source == "MWH" else "gas", r.x_ba)
            for r in gp[gp.x_energy_source.isin(["MWH", "NG"])].itertuples()]
    f = answer("q714", "Which grid has the most batteries waiting to be built, against its gas plants?", "",
               [["sum", "us_battery_mw", "bat"], ["sum", "us_gas_mw", "gas"]], rows, [T],
               "EIA-860M's planned generators (statuses L, P, T, TS, U and V: from planned with no approval to under construction), as the "
               "ERW's pipeline table sums them by balancing area, state, energy source, status and year, for its newest month. Batteries are "
               "EIA's energy source MWH, gas NG. Planned plants are not built plants; some never are.")
    bat = gp[gp.x_energy_source == "MWH"].groupby("x_ba").value.sum(); gas = gp[gp.x_energy_source == "NG"].groupby("x_ba").value.sum()
    bas = sorted(set(gp.x_ba)); bat = bat.reindex(bas, fill_value=0.0); gas = gas.reindex(bas, fill_value=0.0)
    t_, g_ = bat.idxmax(), gas.idxmax()
    set_("q714", f, "newest", newest[:10]); set_("q714", f, "statuses", ",".join(sorted(gp.x_status.unique())))
    set_("q714", f, "top_battery_ba", t_); set_("q714", f, "top_battery_mw", float(bat[t_])); set_("q714", f, "top_battery_ba_gas_mw", float(gas[t_]))
    set_("q714", f, "top_gas_ba", g_); set_("q714", f, "top_gas_mw", float(gas[g_])); set_("q714", f, "top_gas_ba_battery_mw", float(bat[g_]))
    set_("q714", f, "bas_battery_over_gas", int((bat > gas).sum())); set_("q714", f, "bas", len(bas))
    for (e_, st_), v_ in gp[gp.x_energy_source.isin(["MWH", "NG"])].groupby(["x_energy_source", "x_status"]).value.sum().items():   # round Y36: by status
        set_("q714", f, f"us_{'battery' if e_ == 'MWH' else 'gas'}_mw_{st_}", float(v_))
    A["q714"]["sentence"] = (f"{t_}: {bat[t_] / 1000:,.1f} GW of batteries planned against {gas[t_] / 1000:,.1f} GW of gas; across the country "
                             f"{f['us_battery_mw'] / 1000:,.0f} GW of batteries against {f['us_gas_mw'] / 1000:,.0f} GW of gas, and batteries lead in "
                             f"{f['bas_battery_over_gas']} of {f['bas']} areas.")

    # ---------------- q715 and q716: the newest forecast and the first days of December, at La Guardia and Logan
    AIR = {"nws:KLGA": "725030-14732", "nws:KBOS": "725090-14739"}
    st = []
    for y in (2025, 2026):
        t = read(f"noaa_region_station_hourly_{y}", usecols=["entity", "variable", "ts_utc", "value"])
        st.append(t[t.entity.str[5:].isin(AIR.values()) & (t.variable == "temperature_f")])
    st = pd.concat(st); st["d"] = day_of(st.ts_utc, "America/New_York")
    sd = st.groupby([st.entity.str[5:], "d"]).value.agg(["mean", "count"]); sd = sd[sd["count"] == 24]["mean"]

    T = "weather_forecast_hourly"
    fc = read(T, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"]); fc = fc[fc.variable == "temperature_f"]
    newest = fc.retrieved_at.max(); fc = fc[fc.entity.isin(AIR)]
    fc = fc[fc.retrieved_at == fc.groupby("entity").retrieved_at.transform("max")].copy()   # each airport's own newest retrieval
    fc["d"] = day_of(fc.ts_utc, "America/New_York")
    cnt = fc.groupby(["d", "entity"]).value.count().unstack()
    full = sorted(d for d in cnt.index if all(cnt.loc[d].get(e, 0) == 24 for e in AIR))
    rows = []
    for e, s_ in AIR.items():
        for d in full:
            rows.append(row(T, e, "temperature_f_eastern_day_mean", d + "T05:00:00Z", fc[(fc.entity == e) & (fc.d == d)].value.mean(), "fc_" + e[4:], d))
            rows.append(row("noaa_region_station_hourly_2025", "noaa:" + s_, "temperature_f_eastern_day_mean", "2025" + d[4:] + "T05:00:00Z", sd[(s_, "2025" + d[4:])], "ob_" + e[4:], "2025" + d[4:]))
    f = answer("q715", "How cold does the newest forecast held say the days ahead will be where the grids measure their weather, against the same days of last year?", "",
               [x for e in AIR for x in (["mean", f"fc_mean_f_{e[4:]}", "fc_" + e[4:]], ["mean", f"obs2025_mean_f_{e[4:]}", "ob_" + e[4:]])],
               rows, [T, "noaa_region_station_hourly_2025", "noaa_region_station_hourly_2026"],
               "Answered in part: of the forecast's seven airports, only New York's La Guardia and Boston's Logan are held for 2025 (in the "
               "ERW's station table). The National Weather Service's hourly forecast as last retrieved; the whole Eastern days it covers at "
               "both; each day's mean, against the same dates of 2025 (observed). Rows: each day's mean, computed from the tables.")
    set_("q715", f, "newest_retrieved", newest); set_("q715", f, "days", ",".join(full))
    A["q715"]["sentence"] = (f"The forecast retrieved on {newest[:10]} gave La Guardia {f['fc_mean_f_KLGA']:.0f}F on average for {full[0][8:]} to {full[-1][8:]} "
                             f"December, against {f['obs2025_mean_f_KLGA']:.0f}F on the same days of 2025, and Logan {f['fc_mean_f_KBOS']:.0f}F against "
                             f"{f['obs2025_mean_f_KBOS']:.0f}F.")

    T = "weather_obs_hourly"
    ob = read(T, usecols=["entity", "variable", "ts_utc", "value"]); ob = ob[(ob.variable == "temperature_f") & ob.value.notna()].copy()
    ob["d"] = day_of(ob.ts_utc, "America/New_York"); ob = ob[(ob.d >= "2026-12-01") & (ob.d <= "2026-12-13")]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "o_" + r.entity[4:], r.d) for r in ob.itertuples()]
    days25 = [f"2025-12-{k:02d}" for k in range(1, 14)]
    for e, s_ in AIR.items():
        rows += [row("noaa_region_station_hourly_2025", "noaa:" + s_, "temperature_f_eastern_day_mean", d + "T05:00:00Z", sd[(s_, d)], "p_" + e[4:], d) for d in days25 if (s_, d) in sd.index]
    spec = [x for e in sorted(ob.entity.unique()) for x in (["mean", f"mean_2026_{e[4:]}", "o_" + e[4:]], ["count", f"obs_2026_{e[4:]}", "o_" + e[4:]])]
    spec += [x for e in AIR for x in (["mean", f"mean_2025_{e[4:]}", "p_" + e[4:]], ["count", f"days_2025_{e[4:]}", "p_" + e[4:]])]
    f = answer("q716", "How much colder was the first part of December 2026 than the same days of 2025 where the grids measure their weather?", "", spec, rows,
               [T, "noaa_region_station_hourly_2025"],
               "Answered in part: 1 to 13 December (Eastern days; the observations end on 14 December). 2026: the National Weather Service's "
               "hourly observations at seven airports, the mean of every hour held. 2025: only La Guardia and Logan are held (the ERW's station "
               "table, NOAA), the mean of each whole day. The two years come from two sources at the same two airports.")
    A["q716"]["sentence"] = (f"From 1 to 13 December 2026 La Guardia averaged {f['mean_2026_KLGA']:.0f}F, against {f['mean_2025_KLGA']:.0f}F on the same days "
                             f"of 2025, and Logan {f['mean_2026_KBOS']:.0f}F against {f['mean_2025_KBOS']:.0f}F; no 2025 is held for the other five airports.")

    # ---------------- q717: delivery-only customers (refused as asked; Texas)
    T = "eia861_delivery_only"
    do_ = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_state"]); y = do_.ts_utc.str[:4].max()
    z = do_[(do_.ts_utc.str[:4] == y) & do_.variable.isin(["residential_customers", "total_customers"])]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, r.variable, r.entity) for r in z.itertuples()]
    f = answer("q717", "In which states do the most customers buy their electricity from a company other than the one that delivers it?", "",
               [["sum", "residential_customers_newest", "residential_customers"], ["sum", "total_customers_newest", "total_customers"],
                ["count", "companies_newest", "total_customers"]], rows, [T],
               "Refused as asked: the table holds EIA-861's delivery companies of Texas only, so no state can be ranked. What is held instead: "
               "the customers of Texas's delivery companies in the newest year held, who buy their power from retail sellers.")
    set_("q717", f, "newest_year", y); set_("q717", f, "states", ",".join(sorted(do_.x_state.unique())))
    A["q717"]["sentence"] = (f"Refused as asked: the table holds Texas only. There, {f['companies_newest']} delivery companies carried power to "
                             f"{f['total_customers_newest'] / 1e6:.1f} million customers in {y}, {f['residential_customers_newest'] / 1e6:.1f} million of them homes.")

    # ---------------- q718: the gas liquids' pipelines
    T = "eia_hgl_pipelines"
    hg = read(T, usecols=["entity_id", "name", "x_length_km"])
    rows = [row(T, r.entity_id, "length_km", "", r.x_length_km, "km", r.name) for r in hg.itertuples()]
    f = answer("q718", "How many miles of pipeline carry propane and the other gas liquids that heat homes in winter, and where do they run?", "",
               [["count", "lines", "km"], ["sum", "total_km", "km"], ["scale", "total_miles", "total_km", 1 / 1.609344], ["max", "longest_km", "km"], ["argmax", "longest_name", "km"]],
               rows, [T],
               "Answered in part: EIA's HGL pipelines layer (interstate trunk lines and selected intrastate lines, updated January 2020), "
               "each line's length on a sphere as the ERW computed it. No state is held, only each line's midpoint, so where they run is not "
               "said here. The lines carry propane, ethane, butanes and other liquids, not only heating fuel.")
    A["q718"]["sentence"] = (f"{f['total_miles']:,.0f} miles in {f['lines']} lines in EIA's map of January 2020; the longest, {f['longest_name']}, "
                             f"runs {f['longest_km'] / 1.609344:,.0f} miles.")

    # ================= LD. Far from home
    # ---------------- q719: Europe's diversity index (refused as asked)
    T = "eurostat_supply_diversity_annual"
    eu = read(T, usecols=["entity", "variable", "ts_utc", "value", "geo"]); eu = eu[eu.ts_utc.str[:4] == "2024"]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "i", r.geo) for r in eu.itertuples()]
    f = answer("q719", "Which European country draws its energy from the fewest sources, and which from the most?", "",
               [["count", "areas_2024", "i"], ["argmin", "lowest", "i"], ["min", "lowest_index", "i"], ["argmax", "highest", "i"], ["max", "highest_index", "i"]],
               rows, [T],
               "Refused as asked: the file gives Eurostat's diversity index of energy supply (nrg_ind_di) without its method, and the ERW reads "
               "no direction into it, so neither fewest nor most can be said. What is held: each member's index for 2024, the newest year.")
    A["q719"]["sentence"] = (f"Refused as asked: the index's direction is not in the file. In 2024 it ran from {f['lowest_index']:.4f} ({f['lowest']}) to "
                             f"{f['highest_index']:.4f} ({f['highest']}) across {f['areas_2024']} members.")

    # ---------------- q720: Canada's unallocated electricity
    T = "statcan_power_disposition_annual"
    sc = read(T, usecols=["entity", "variable", "ts_utc", "value"]); sc = sc[(sc.entity == "statcan_pd:ca") & sc.ts_utc.str[:4].isin(["2015", "2025"])]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.variable}_{r.ts_utc[:4]}", r.ts_utc[:4]) for r in sc.itertuples()]
    spec = []
    for y in ("2015", "2025"):
        spec += [["val", f"available_mwh_{y}", f"total_electricity_available_for_use_within_specific_geographic_border_{y}"],
                 ["val", f"unallocated_mwh_{y}", f"unallocated_electricity_{y}"], ["share", f"unallocated_pct_{y}", f"unallocated_mwh_{y}", f"available_mwh_{y}"],
                 ["val", f"sales_mwh_{y}", f"total_sales_of_electricity_to_ultimate_customers_{y}"], ["val", f"used_by_producers_mwh_{y}", f"electricity_used_by_producers_{y}"]]
    f = answer("q720", "How much of Canada's electricity is lost on the way to its users, against ten years ago?", "", spec, rows, [T],
               "Answered in part: Statistics Canada's table 25-10-0021-01 holds no line for losses. Its unallocated electricity is the part "
               "of the electricity available in Canada that is neither sold to final customers nor used by the producers; the losses of the "
               "wires are in it, with what is not otherwise accounted for. Canada's total, 2015 and 2025 (the newest year).")
    for y in ("2015", "2025"):
        set_("q720", f, f"identity_gap_mwh_{y}", f[f"available_mwh_{y}"] - f[f"sales_mwh_{y}"] - f[f"used_by_producers_mwh_{y}"] - f[f"unallocated_mwh_{y}"])
    A["q720"]["sentence"] = (f"{f['unallocated_pct_2025']:.1f}% of the electricity available in Canada in 2025 was neither sold nor used by its producers "
                             f"({f['unallocated_mwh_2025'] / 1e6:.1f} TWh), against {f['unallocated_pct_2015']:.1f}% in 2015; the losses of the wires are in "
                             f"it, not split from it.")

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_al.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAL.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
