"""Chain 920, Part P, route 1: answer the twenty questions of questions_p.md (q261 to q280) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q261.csv to q280.csv,
their .py and .do files, and answersP.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_p.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(261, 281)]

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


CT = "America/Chicago"
DIM = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}


def days_in(m_):
    y, mm = int(m_[:4]), int(m_[5:7])
    return 29 if mm == 2 and (y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)) else DIM[mm]


def median(v):
    v = sorted(v); n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def wavg(pairs):
    """A price weighted by sales: sum(sales * price) / sum(sales)."""
    return sum(a * b for a, b in pairs) / sum(a for a, b in pairs)


def main():
    # ================= shared reads: retail sales, customers and prices (EIA-861M)
    T1, T8 = "eia_retail_sales_monthly", "eia_retail_electricity_prices"
    rs = read(T1, usecols=["entity", "variable", "ts_utc", "value"])
    p_ = rs.entity.str.split(":", expand=True)
    rs = rs.assign(kind=p_[1], st=p_[2], sec=p_[3], m=rs.ts_utc.str[:7])
    ep = read(T8, usecols=["entity", "variable", "ts_utc", "value"])
    q_ = ep.entity.str.split(":", expand=True)
    ep = ep.assign(st=q_[2], sec=q_[3], m=ep.ts_utc.str[:7])
    SAL = {(r.st, r.sec, r.m): r for r in rs[rs.kind == "retail_sales"].itertuples()}
    CUS = {(r.st, r.sec, r.m): r for r in rs[rs.kind == "customers"].itertuples()}
    PRI = {(r.st, r.sec, r.m): r for r in ep.itertuples()}
    lme = max(int(m_[5:7]) for (s_, c_, m_) in PRI if s_ == "US" and c_ == "RES" and m_[:4] == "2026")

    # ================= BE. The holidays, and the winter
    T10 = "eia930_daily_demand"
    dd = read(T10, usecols=["entity", "variable", "ts_utc", "value"])
    du = dd[(dd.entity == "eia930:US48") & (dd.variable == "demand_mwh")].assign(d=lambda x: x.ts_utc.str[:10]).drop_duplicates("d").set_index("d").sort_index()

    # ---------------- q261: the week between Christmas and New Year, against every seven days of the year
    rows = []; spec = []; quiet = {}
    yrs1 = list(range(2019, 2026))
    for y in yrs1:
        days = pd.date_range(f"{y}-01-01", f"{y}-12-31").strftime("%Y-%m-%d").tolist()
        assert all(d_ in du.index for d_ in days), y
        v = [float(du.loc[d_].value) for d_ in days]
        wk = [sum(v[i:i + 7]) / 7 for i in range(len(v) - 6)]
        ix = days.index(f"{y}-12-25")
        iq = min(range(len(wk)), key=lambda i: wk[i])
        quiet[y] = {"from": days[iq], "to": days[iq + 6], "rank": 1 + sum(1 for w in wk if w < wk[ix]), "n": len(wk)}
        for i, d_ in enumerate(days):
            r = du.loc[d_]
            rows.append(row(T10, "eia930:US48", "demand_mwh", r.ts_utc, r.value, f"all{y}", d_))
            if ix <= i < ix + 7:
                rows.append(row(T10, "eia930:US48", "demand_mwh", r.ts_utc, r.value, f"xw{y}", d_))
            if iq <= i < iq + 7:
                rows.append(row(T10, "eia930:US48", "demand_mwh", r.ts_utc, r.value, f"qw{y}", d_))
        spec += [["mean", f"year_{y}", f"all{y}"], ["mean", f"xmas_week_{y}", f"xw{y}"], ["mean", f"quiet_week_{y}", f"qw{y}"],
                 ["pct", f"xmas_vs_year_{y}", f"xmas_week_{y}", f"year_{y}"], ["pct", f"xmas_vs_quiet_{y}", f"xmas_week_{y}", f"quiet_week_{y}"]]
    f = answer("q261", "Is the week between Christmas and New Year the quietest week of the year on the grid?", "", spec, rows, [T10],
               "EIA-930 daily demand of the lower 48 states (EIA's US48 total, Eastern-time days), MWh, each year 2019 to 2025. The holiday week is 25 to 31 December; it is set against every run of seven days "
               "in the same year, each starting on a different day (359 in a year of 365 days). Demand is what the grid served, which follows the weather as much as the calendar.")
    g = A["q261"]["figures"]
    for y in yrs1:
        g.update({f"quiet_from_{y}": quiet[y]["from"], f"quiet_to_{y}": quiet[y]["to"], f"xmas_rank_{y}": quiet[y]["rank"], f"runs_{y}": quiet[y]["n"]})
    qm = sorted(set(MON[int(quiet[y]["from"][5:7]) - 1] for y in yrs1), key=MON.index)
    nq = sum(1 for y in yrs1 if quiet[y]["rank"] == 1)
    A["q261"]["sentence"] = (("Yes" if nq == len(yrs1) else "No" if nq == 0 else f"In {nq} of {len(yrs1)} years") +
                             f": in 2025 the quietest seven days on the lower 48's grid were {quiet[2025]['from'][5:]} to {quiet[2025]['to'][5:]} ({f['quiet_week_2025'] / 1e6:.1f} million MWh a day); "
                             f"25 to 31 December used {f['xmas_week_2025'] / 1e6:.1f} million a day, {f['xmas_vs_quiet_2025']:+.0f}% on the quietest week and {f['xmas_vs_year_2025']:+.0f}% on the year's average day, "
                             f"ranking {quiet[2025]['rank']} of {quiet[2025]['n']} runs of seven days from the quietest. From 2019 to 2025 the quietest week began in {', '.join(qm)}.")

    # ---------------- q262: New Year's Eve against Christmas Eve
    rows = []; spec = []
    for y in yrs1:
        for d_, k in ((f"{y}-12-24", "eve"), (f"{y}-12-31", "nye")):
            r = du.loc[d_]
            rows.append(row(T10, "eia930:US48", "demand_mwh", r.ts_utc, r.value, f"{k}{y}", d_))
        spec += [["val", f"eve_{y}", f"eve{y}"], ["val", f"nye_{y}", f"nye{y}"], ["pct", f"nye_vs_eve_{y}", f"nye_{y}", f"eve_{y}"]]
    f = answer("q262", "Does the country use more electricity on New Year's Eve than on Christmas Eve?", "", spec, rows, [T10],
               "EIA-930 daily demand of the lower 48 states (US48, Eastern-time days), MWh, 24 and 31 December of each year 2019 to 2025. A whole day's use, not the evening alone; "
               "the two days fall on the same weekday each year, so the weekday does not separate them, but the weather a week apart can.")
    more = [y for y in yrs1 if f[f"nye_{y}"] > f[f"eve_{y}"]]
    A["q262"]["figures"].update({"years_nye_more": ",".join(map(str, more)), "n_years": len(yrs1),
                                 "weekday_2025": pd.Timestamp("2025-12-31").day_name()})
    A["q262"]["sentence"] = ((f"Yes, in {len(more)} of {len(yrs1)} years" if more else "No, in none of the years") +
                             f": on New Year's Eve 2025 the lower 48 used {f['nye_2025'] / 1e6:.2f} million MWh, against {f['eve_2025'] / 1e6:.2f} million on Christmas Eve ({f['nye_vs_eve_2025']:+.1f}%). "
                             f"From 2019 to 2025 the gap ran from {min(f[f'nye_vs_eve_{y}'] for y in yrs1):+.1f}% to {max(f[f'nye_vs_eve_{y}'] for y in yrs1):+.1f}%.")

    # ---------------- q263: the most gas drawn from storage in one week
    T3 = "eia_gas_storage_weekly"
    E3 = "eia:NW2_EPG0_SWO_R48_BCF"
    sw = read(T3, usecols=["entity", "variable", "ts_utc", "value"])
    sw = sw[sw.entity == E3].drop_duplicates("ts_utc").sort_values("ts_utc").reset_index(drop=True)
    tt = pd.to_datetime(sw.ts_utc)
    ch3 = [(i, float(sw.value[i] - sw.value[i - 1])) for i in range(1, len(sw)) if (tt[i] - tt[i - 1]).days == 7]
    irec = min(ch3, key=lambda x: x[1])[0]
    rows = [row(T3, E3, "working_gas", r.ts_utc, r.value, "w", r.ts_utc[:10]) for r in sw.itertuples()]
    rows += [row(T3, E3, "working_gas", sw.ts_utc[irec - 1], sw.value[irec - 1], "rec0", sw.ts_utc[irec - 1][:10]),
             row(T3, E3, "working_gas", sw.ts_utc[irec], sw.value[irec], "rec1", sw.ts_utc[irec][:10])]
    spec = [["val", "rec_before", "rec0"], ["val", "rec_after", "rec1"], ["diff", "record_change", "rec_after", "rec_before"], ["count", "weeks", "w"]]
    f = answer("q263", "What is the most natural gas the country has ever drawn out of storage in one week, and when was it?", "", spec, rows, [T3],
               f"EIA's weekly working gas in underground storage, lower 48 states, Bcf, the weeks from {sw.ts_utc.iloc[0][:10]} to {sw.ts_utc.iloc[-1][:10]} (the table starts in 2010, so 'ever' is since 2010). "
               "A week's draw is the change from the week before, each week named by the day EIA's week ends; EIA's own reported net change can differ by a reclassification. "
               "Winter weeks are those ending in December, January or February.")
    win = sorted(c for i, c in ch3 if sw.ts_utc[i][5:7] in ("12", "01", "02"))
    top = sorted(ch3, key=lambda x: x[1])[:5]
    g = A["q263"]["figures"]
    g.update({"record_week_end": sw.ts_utc[irec][:10], "winter_weeks": len(win), "winter_median": median(win),
              "top5": [f"{sw.ts_utc[i][:10]} {c:.0f}" for i, c in top], "latest_week": sw.ts_utc.iloc[-1][:10], "latest": float(sw.value.iloc[-1])})
    ties = [sw.ts_utc[i][:10] for i, c in ch3 if c == f["record_change"]]
    g.update({"record_weeks": ",".join(ties), "n_record_weeks": len(ties)})
    A["q263"]["sentence"] = (f"{-f['record_change']:.0f} billion cubic feet, " + (f"in the week to {ties[0]}" if len(ties) == 1 else "twice: in the weeks to " + " and to ".join(ties)) +
                             f" (in the first, the lower 48's stored gas fell from {f['rec_before']:,.0f} to {f['rec_after']:,.0f} Bcf). "
                             f"The median winter week since 2010 took out {-g['winter_median']:.0f} Bcf. The next largest draws: " + "; ".join(f"{sw.ts_utc[i][:10]}, {-c:.0f}" for i, c in top if c != f["record_change"]) + " Bcf.")

    # ---------------- q264: the windiest day of 2026 in the lower 48
    T4 = "eia930_region_fuel_hourly"
    parts = []
    for ch in read(T4, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        parts.append(ch[(ch.ts_utc >= "2026-01-01T05:00:00Z") & ch.variable.str.startswith("net_generation_")])
    w4 = pd.concat(parts).drop_duplicates(["entity", "variable", "ts_utc"])
    w4["day"] = pd.to_datetime(w4.ts_utc, utc=True).dt.tz_convert(ET).dt.strftime("%Y-%m-%d")
    print("q264 variables", sorted(w4.variable.unique()), "regions", w4.entity.nunique())
    nreg = w4.entity.nunique()
    hrs = {d_: int((pd.Timestamp(d_, tz=ET) + pd.Timedelta(days=1)).tz_convert("UTC").tz_localize(None).__sub__(pd.Timestamp(d_, tz=ET).tz_convert("UTC").tz_localize(None)).total_seconds() // 3600)
           for d_ in w4.day.unique()}
    rh = w4.groupby(["day", "entity"]).ts_utc.nunique().unstack()
    full4 = [d_ for d_ in rh.index if rh.loc[d_].notna().sum() == nreg and (rh.loc[d_] == hrs[d_]).all()]
    w4 = w4[w4.day.isin(full4)]
    dw = w4[w4.variable == "net_generation_wind_mw"].groupby("day").value.sum()
    da = w4.groupby("day").value.sum()
    share = (dw / da * 100)
    dmax, dmin = share.idxmax(), share.idxmin()
    rows = []
    for d_ in full4:
        rows.append(row(T4, f"eia930:{nreg} regions", "day_sum_net_generation_wind_mwh", d_ + "T00:00:00Z", dw.get(d_, 0.0), "dwind", d_))
        rows.append(row(T4, f"eia930:{nreg} regions", "day_sum_net_generation_mwh", d_ + "T00:00:00Z", da[d_], "dall", d_))
    for r in w4[w4.day == dmax].itertuples():
        rows.append(row(T4, r.entity, r.variable, r.ts_utc, r.value, "max_all", r.day))
        if r.variable == "net_generation_wind_mw":
            rows.append(row(T4, r.entity, r.variable, r.ts_utc, r.value, "max_wind", r.day))
    spec = [["sum", "max_wind_mwh", "max_wind"], ["sum", "max_all_mwh", "max_all"], ["share", "max_share_pct", "max_wind_mwh", "max_all_mwh"],
            ["sum", "year_wind_mwh", "dwind"], ["sum", "year_all_mwh", "dall"], ["share", "year_share_pct", "year_wind_mwh", "year_all_mwh"], ["count", "days", "dall"]]
    f = answer("q264", "On the windiest day of 2026, how much of the lower 48's electricity came from the wind?", "", spec, rows, [T4],
               f"EIA-930 hourly net generation by fuel, the {nreg} regions of the lower 48, MWh, Eastern-time days of 2026 from 1 January to {full4[-1]}, only days on which every region reports every hour "
               f"({len(full4)} days). The day's rows are the sums of its hours (each region's every hour is in the table); the windiest day's hours are written in full. Storage's net generation is in the total. "
               "'Windiest' is the largest share of the day's electricity made by wind farms.")
    g = A["q264"]["figures"]
    g.update({"windiest_day": dmax, "least_day": dmin, "least_share_pct": float(share[dmin]), "median_share_pct": float(share.median()),
              "max_wind_day_rank_mwh": int(1 + (dw > dw[dmax]).sum()), "most_wind_mwh_day": dw.idxmax(), "most_wind_mwh": float(dw.max())})
    A["q264"]["sentence"] = (f"Of the {int(f['days'])} days of 2026 on which all {nreg} regions reported every hour, the windiest was {f['max_share_pct']:.0f}%: on {int(dmax[8:])} {MON[int(dmax[5:7]) - 1]} 2026 wind farms made {f['max_wind_mwh'] / 1e6:.2f} million of the lower 48's "
                             f"{f['max_all_mwh'] / 1e6:.1f} million MWh. On the median day of 2026 wind made {g['median_share_pct']:.0f}%, over the year {f['year_share_pct']:.1f}%, "
                             f"and on the calmest day, {dmin}, {g['least_share_pct']:.1f}%. The other days lack an hour of some region (the Northwest is missing on whole days), so a windier day may be among them.")

    # ---------------- q265: Texas's dearest hour against its cheapest, December and July
    T9 = "ercot_all_hub_prices_history"
    keep = []
    for ch in read(T9, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        a_ = ch[(ch.entity == "ercot:HB_HUBAVG") & (ch.variable == "spp_dam") &
                (((ch.ts_utc >= "2025-07-01T05") & (ch.ts_utc < "2025-08-01T05")) | ((ch.ts_utc >= "2025-12-01T06") & (ch.ts_utc < "2026-01-01T06")) |
                 ((ch.ts_utc >= "2026-12-01T06") & (ch.ts_utc < "2026-12-15T06")))]
        if len(a_):
            keep.append(a_)
    hp = pd.concat(keep).drop_duplicates(["ts_utc"]).sort_values("ts_utc")
    hp = hp.assign(day=pd.to_datetime(hp.ts_utc, utc=True).dt.tz_convert(CT).dt.strftime("%Y-%m-%d"))
    nh = hp.groupby("day").ts_utc.count()
    assert nh.min() >= 23, nh[nh < 23]
    rows = []; spec = []
    per = {"jul25": [], "dec25": [], "dec26": []}
    for r in hp.itertuples():
        k = "jul25" if r.day[:7] == "2025-07" else "dec25" if r.day[:7] == "2025-12" else "dec26"
        rows.append(row(T9, r.entity, "spp_dam", r.ts_utc, r.value, f"h{r.day}", r.ts_utc[:13]))
    for d_ in sorted(nh.index):
        k = "jul25" if d_[:7] == "2025-07" else "dec25" if d_[:7] == "2025-12" else "dec26"
        per[k].append(d_)
        spec += [["max", f"hi_{d_}", f"h{d_}"], ["min", f"lo_{d_}", f"h{d_}"], ["diff", f"gap_{d_}", f"hi_{d_}", f"lo_{d_}"]]
    f = answer("q265", "On a December day in Texas, how much dearer is wholesale power at its dearest hour than at its cheapest?", "", spec, rows, [T9],
               "ERCOT day-ahead settlement point prices at the hub average (HB_HUBAVG), USD/MWh, hourly, Central-time days: July 2025, December 2025 and 1 to 14 December 2026. "
               "Each day's dearest hour less its cheapest, then the mean over the month's days. Wholesale prices, not a retail plan's; a time-of-use plan follows them only in part.")
    g = A["q265"]["figures"]
    for k, ds in per.items():
        g.update({f"{k}_days": len(ds), f"{k}_gap": sum(f[f"gap_{d_}"] for d_ in ds) / len(ds), f"{k}_hi": sum(f[f"hi_{d_}"] for d_ in ds) / len(ds),
                  f"{k}_lo": sum(f[f"lo_{d_}"] for d_ in ds) / len(ds), f"{k}_widest": max(ds, key=lambda d_: f[f"gap_{d_}"])})
        g[f"{k}_widest_gap"] = f[f"gap_{g[k + '_widest']}"]
        g[f"{k}_hi_over_lo"] = g[f"{k}_hi"] / g[f"{k}_lo"]
    A["q265"]["sentence"] = (f"On an average December 2025 day the dearest hour at Texas's hub cost ${g['dec25_hi']:.0f} a MWh and the cheapest ${g['dec25_lo']:.0f}, a gap of ${g['dec25_gap']:.0f} "
                             f"({g['dec25_hi_over_lo']:.1f} times); the widest, {g['dec25_widest']}, ${g['dec25_widest_gap']:.0f}. July 2025: ${g['jul25_hi']:.0f} against ${g['jul25_lo']:.0f}, a gap of ${g['jul25_gap']:.0f}. "
                             f"1 to 14 December 2026: ${g['dec26_hi']:.0f} against ${g['dec26_lo']:.0f}.")

    # ================= BF. The bill
    yrsb = [y for y in range(2020, 2026)]
    mm12 = lambda y: [f"{y}-{mm:02d}" for mm in range(1, 13)]
    mm26 = [f"2026-{mm:02d}" for mm in range(1, lme + 1)]

    # ---------------- q266: states above 20 cents, each year from 2020
    rows = []; spec = []; price = {}
    for y, ms in [(y, mm12(y)) for y in yrsb] + [(2026, mm26)]:
        for st in STATES:
            if not all((st, "RES", m_) in SAL and (st, "RES", m_) in PRI for m_ in ms):
                continue
            pr = []
            for m_ in ms:
                a_, p0 = SAL[(st, "RES", m_)], PRI[(st, "RES", m_)]
                rows += [row(T1, a_.entity, "retail_sales", a_.ts_utc, a_.value, f"s_{st}_{y}", m_), row(T8, p0.entity, "retail_price", p0.ts_utc, p0.value, f"p_{st}_{y}", m_)]
                pr.append((a_.value, p0.value))
            price[(st, y)] = wavg(pr) / 10   # the table's price is USD/MWh; cents per kWh is a tenth
    f = answer("q266", "In how many states do homes now pay more than 20 cents for a kilowatt-hour, against 2020?", "", spec, rows, [T1, T8],
               f"EIA-861M, residential, the 50 states and DC: each year's price is the twelve months' prices weighted by the month's sales (cents per kWh, the price on the bill, not adjusted for inflation); "
               f"2026 is January to {MON[lme - 1]}, so it carries less winter heating and more summer cooling than a whole year.")
    g = A["q266"]["figures"]
    over = {}
    for y in yrsb + [2026]:
        sts = sorted(st for st in STATES if (st, y) in price and price[(st, y)] > 20)
        over[y] = sts
        g.update({f"n_over20_{y}": len(sts), f"over20_{y}": ",".join(sts), f"states_{y}": sum(1 for st in STATES if (st, y) in price)})
    for (st, y), v in price.items():
        g[f"price_{st}_{y}"] = v
    A["q266"]["sentence"] = (f"{len(over[2025])} in 2025 ({', '.join(over[2025])}), against {len(over[2020])} in 2020 ({', '.join(over[2020])}). "
                             f"From January to {MON[lme - 1]} 2026: {len(over[2026])}. Year by year: " + ", ".join(f"{y} {len(over[y])}" for y in yrsb) + ".")

    # ---------------- q267: monthly bills over $200
    rows = []; spec = []; bill = {}
    for ms in (mm12(2025), mm26):
        for st in STATES + ["US"]:
            for m_ in ms:
                if not ((st, "RES", m_) in SAL and (st, "RES", m_) in CUS and (st, "RES", m_) in PRI and CUS[(st, "RES", m_)].value > 0):
                    continue
                a_, c_, p0 = SAL[(st, "RES", m_)], CUS[(st, "RES", m_)], PRI[(st, "RES", m_)]
                rows += [row(T1, a_.entity, "retail_sales", a_.ts_utc, a_.value, f"s_{st}_{m_}", m_), row(T1, c_.entity, "customers", c_.ts_utc, c_.value, f"c_{st}_{m_}", m_),
                         row(T8, p0.entity, "retail_price", p0.ts_utc, p0.value, f"p_{st}_{m_}", m_)]
                spec += [["val", f"sales_{st}_{m_}", f"s_{st}_{m_}"], ["val", f"cust_{st}_{m_}", f"c_{st}_{m_}"], ["ratio", f"mwh_{st}_{m_}", f"sales_{st}_{m_}", f"cust_{st}_{m_}"]]
                bill[(st, m_)] = a_.value / c_.value * p0.value   # MWh an account times USD/MWh
    f = answer("q267", "In which states did a home's electricity bill pass $200 in a single month of 2025, and in which month?", "", spec, rows, [T1, T8],
               f"EIA-861M, residential: a month's bill is the month's sales over its customers (kWh an account) times the month's average price (USD/MWh in the table, which carries the fixed charges spread over the kWh). "
               f"The average account of each state, not any one home; 2025, and 2026 to {MON[lme - 1]}. Electricity alone, no gas or other fuel.")
    g = A["q267"]["figures"]
    for (st, m_), v in bill.items():
        g[f"bill_{st}_{m_}"] = v
    o25 = sorted([(st, m_) for (st, m_) in bill if st != "US" and m_[:4] == "2025" and bill[(st, m_)] > 200], key=lambda x: (x[0], x[1]))
    o26 = sorted([(st, m_) for (st, m_) in bill if st != "US" and m_[:4] == "2026" and bill[(st, m_)] > 200], key=lambda x: (x[0], x[1]))
    s25 = sorted(set(st for st, m_ in o25)); s26 = sorted(set(st for st, m_ in o26))
    top = max(((st, m_) for (st, m_) in bill if st != "US" and m_[:4] == "2025"), key=lambda k: bill[k])
    usmax = max(mm12(2025), key=lambda m_: bill[("US", m_)])
    g.update({"states_over200_2025": ",".join(s25), "n_states_over200_2025": len(s25), "months_over200_2025": len(o25),
              "over200_2025": [f"{st} {m_} {bill[(st, m_)]:.0f}" for st, m_ in o25], "states_over200_2026": ",".join(s26), "n_states_over200_2026": len(s26),
              "top_2025": f"{top[0]} {top[1]}", "top_bill_2025": bill[top], "us_max_month_2025": usmax, "us_max_bill_2025": bill[("US", usmax)]})
    bym = {}
    for st, m_ in o25:
        bym.setdefault(st, []).append(MON[int(m_[5:7]) - 1][:3])
    A["q267"]["sentence"] = (f"{len(s25)} states: " + "; ".join(f"{st} ({', '.join(bym[st])})" for st in s25) + ". "
                             f"The highest was {top[0]} in {MON[int(top[1][5:7]) - 1]}, ${bill[top]:.0f}; the US's dearest month was {MON[int(usmax[5:7]) - 1]}, ${bill[('US', usmax)]:.0f}. "
                             f"January to {MON[lme - 1]} 2026: {len(s26)} states.")

    # ---------------- q268 and q270: what a home spends on each fuel (SEDS), by state
    T6 = "eia_seds_residential_annual"
    sd = read(T6, usecols=["entity", "variable", "ts_utc", "value"])
    sp6 = sd.entity.str.split(":", expand=True)
    sd = sd.assign(code=sp6[1], st=sp6[2], y=sd.ts_utc.str[:4]).drop_duplicates(["code", "st", "y"])
    SD = {(r.code, r.st, r.y): r for r in sd.itertuples()}
    ly6 = max(y for (c_, s_, y) in SD if c_ == "ESRCV" and s_ == "US")
    codes = {"ESRCV": "electricity", "NGRCV": "natural gas", "PARCV": "petroleum (oil, propane, kerosene)", "WDRCV": "wood", "TERCV": "all"}
    rows = []; spec = []
    for st in STATES + ["US"]:
        for c_ in codes:
            r = SD.get((c_, st, ly6))
            if r is not None:
                rows.append(row(T6, r.entity, r.variable, r.ts_utc, r.value, f"{c_}_{st}", f"{st} {codes[c_]}"))
        spec += [["share", f"el_share_{st}", f"ESRCV_{st}", f"TERCV_{st}"], ["share", f"ng_share_{st}", f"NGRCV_{st}", f"TERCV_{st}"],
                 ["share", f"pa_share_{st}", f"PARCV_{st}", f"TERCV_{st}"]]
    spec = [s_ for s_ in spec if all(any(x["role"] == s_[k] for x in rows) for k in (2, 3))]
    spec = [["val", r_, r_] for r_ in sorted(set(x["role"] for x in rows))] + spec
    sm = {(c_, st): SD[(c_, st, ly6)].value for c_ in codes for st in STATES + ["US"] if (c_, st, ly6) in SD}
    print("q268 parts over total, US:", (sm[("ESRCV", "US")] + sm[("NGRCV", "US")] + sm[("PARCV", "US")] + sm.get(("WDRCV", "US"), 0)) / sm[("TERCV", "US")])
    f = answer("q268", "Of what a home spends on energy, how much goes to electricity, against gas, oil and propane, state by state?", "", spec, rows, [T6],
               f"EIA State Energy Data System, residential sector expenditures, USD, {ly6} (the newest year held): electricity (ESRCV), natural gas (NGRCV), all petroleum products (PARCV: heating oil, propane, kerosene), "
               "wood (WDRCV) and the total (TERCV). Spending, not energy used: a kWh costs more than a unit of heat from gas. Gasoline for cars is not in the residential sector.")
    sts = [st for st in STATES if f"el_share_{st}" in f]
    lo6, hi6 = min(sts, key=lambda s_: f[f"el_share_{s_}"]), max(sts, key=lambda s_: f[f"el_share_{s_}"])
    half = [st for st in sts if f[f"el_share_{st}"] > 50]
    ng_more = sorted(st for st in sts if f.get(f"ng_share_{st}", 0) > f[f"el_share_{st}"])
    pa_top = max(sts, key=lambda s_: f.get(f"pa_share_{s_}", 0))
    A["q268"]["figures"].update({"year": ly6, "lowest": lo6, "highest": hi6, "n_over_half": len(half), "n_states": len(sts), "gas_more_than_el": ",".join(ng_more), "pa_top": pa_top})
    A["q268"]["sentence"] = (f"In {ly6} electricity took {f['el_share_US']:.0f}% of what American homes spent on energy, natural gas {f['ng_share_US']:.0f}% and oil, propane and kerosene {f['pa_share_US']:.0f}%. "
                             f"It was more than half in {len(half)} of {len(sts)} states; least in {lo6} ({f[f'el_share_{lo6}']:.0f}%), most in {hi6} ({f[f'el_share_{hi6}']:.0f}%). "
                             f"Oil and propane's largest share: {pa_top} ({f[f'pa_share_{pa_top}']:.0f}%).")

    rows = []; spec = []; yrs7 = sorted(set(y for (c_, s_, y) in SD if c_ == "NGRCV" and s_ == "US"))
    for y in yrs7:
        for st in STATES + ["US"]:
            a_, b_ = SD.get(("NGRCV", st, y)), SD.get(("ESRCV", st, y))
            if a_ is None or b_ is None:
                continue
            rows += [row(T6, a_.entity, a_.variable, a_.ts_utc, a_.value, f"ng_{st}_{y}", f"{st} {y}"), row(T6, b_.entity, b_.variable, b_.ts_utc, b_.value, f"el_{st}_{y}", f"{st} {y}")]
            spec += [["val", f"ng_{st}_{y}", f"ng_{st}_{y}"], ["val", f"el_{st}_{y}", f"el_{st}_{y}"], ["ratio", f"ng_over_el_{st}_{y}", f"ng_{st}_{y}", f"el_{st}_{y}"]]
    f = answer("q270", "In how many states does a home spend more on natural gas than on electricity over a year?", "", spec, rows, [T6],
               f"EIA State Energy Data System, residential expenditures, USD, natural gas (NGRCV) against electricity (ESRCV), the 50 states and DC, each year {yrs7[0]} to {yrs7[-1]}. "
               "All homes of a state together, those without gas too: a home that heats with gas can spend more on gas than these totals show.")
    cnt = {y: sorted(st for st in STATES if f.get(f"ng_over_el_{st}_{y}", 0) > 1) for y in yrs7}
    peak7 = max(yrs7, key=lambda y: len(cnt[y]))
    closest = max(STATES, key=lambda s_: f.get(f"ng_over_el_{s_}_{ly6}", 0))
    A["q270"]["figures"].update({f"n_{y}": len(cnt[y]) for y in yrs7})
    A["q270"]["figures"].update({"states_last": ",".join(cnt[ly6]), "peak_year": peak7, "peak_states": ",".join(cnt[peak7]), "closest_last": closest})
    A["q270"]["sentence"] = ((f"In {len(cnt[ly6])} ({', '.join(cnt[ly6])})" if cnt[ly6] else "In none") + f" in {ly6}: homes spent more on electricity than on natural gas in every other state. "
                             f"Nearest: {closest}, where gas was {f[f'ng_over_el_{closest}_{ly6}'] * 100:.0f}% of the electricity bill. The most states were in {peak7}: {len(cnt[peak7])} ({', '.join(cnt[peak7])}).")

    # ---------------- q269: homes against businesses, since 2020
    rows = []; spec = []; pz = {}
    for sec in ("RES", "COM", "IND"):
        for y, ms in ((2020, mm12(2020)), (2025, mm12(2025)), ("20s", [f"2020-{mm:02d}" for mm in range(1, lme + 1)]), (2026, mm26)):
            pr = []
            for m_ in ms:
                a_, p0 = SAL[("US", sec, m_)], PRI[("US", sec, m_)]
                rows += [row(T1, a_.entity, "retail_sales", a_.ts_utc, a_.value, f"s_{sec}_{y}", m_), row(T8, p0.entity, "retail_price", p0.ts_utc, p0.value, f"p_{sec}_{y}", m_)]
                pr.append((a_.value, p0.value))
            pz[(sec, y)] = wavg(pr) / 10   # cents per kWh
    f = answer("q269", "Since 2020, has the price of electricity risen faster for homes or for businesses?", "", spec, rows, [T1, T8],
               f"EIA-861M, US, residential, commercial and industrial: each year's price is the months' prices weighted by the months' sales, cents per kWh, not adjusted for inflation; 2020 and 2025 whole, "
               f"and January to {MON[lme - 1]} of 2020 against the same months of 2026. Commercial is shops, offices and the like; industrial is factories and mines.")
    g = A["q269"]["figures"]
    for (sec, y), v in pz.items():
        g[f"price_{sec}_{y}"] = v
    for sec in ("RES", "COM", "IND"):
        g[f"pct_{sec}_25_20"] = (pz[(sec, 2025)] / pz[(sec, 2020)] - 1) * 100
        g[f"pct_{sec}_26_20"] = (pz[(sec, 2026)] / pz[(sec, "20s")] - 1) * 100
    rows2 = []; nmore = []
    for st in STATES:
        ok = all((st, sec, m_) in SAL and (st, sec, m_) in PRI for sec in ("RES", "COM") for m_ in mm12(2020) + mm12(2025))
        if not ok:
            continue
        pc = {}
        for sec in ("RES", "COM"):
            for y in (2020, 2025):
                pc[(sec, y)] = wavg([(SAL[(st, sec, m_)].value, PRI[(st, sec, m_)].value) for m_ in mm12(y)])
                for m_ in mm12(y):
                    rows2 += [row(T1, SAL[(st, sec, m_)].entity, "retail_sales", SAL[(st, sec, m_)].ts_utc, SAL[(st, sec, m_)].value, f"s_{st}_{sec}_{y}", m_),
                              row(T8, PRI[(st, sec, m_)].entity, "retail_price", PRI[(st, sec, m_)].ts_utc, PRI[(st, sec, m_)].value, f"p_{st}_{sec}_{y}", m_)]
        r_, c_ = pc[("RES", 2025)] / pc[("RES", 2020)], pc[("COM", 2025)] / pc[("COM", 2020)]
        g[f"pct_{st}_RES"] = (r_ - 1) * 100; g[f"pct_{st}_COM"] = (c_ - 1) * 100
        if r_ > c_:
            nmore.append(st)
    CSVROWS["q269"] = CSVROWS["q269"] + rows2
    g.update({"n_states_res_faster": len(nmore), "states_res_faster": ",".join(nmore), "n_states": sum(1 for st in STATES if f"pct_{st}_RES" in g)})
    A["q269"]["sentence"] = (("Homes'" if g["pct_RES_25_20"] > g["pct_COM_25_20"] else "Businesses'") +
                             f": from 2020 to 2025 the household price rose {g['pct_RES_25_20']:.0f}% ({pz[('RES', 2020)]:.1f} to {pz[('RES', 2025)]:.1f} cents a kWh), "
                             f"shops' and offices' {g['pct_COM_25_20']:.0f}% ({pz[('COM', 2020)]:.1f} to {pz[('COM', 2025)]:.1f}) and factories' {g['pct_IND_25_20']:.0f}% ({pz[('IND', 2020)]:.1f} to {pz[('IND', 2025)]:.1f}). "
                             f"January to {MON[lme - 1]}, 2020 to 2026: homes {g['pct_RES_26_20']:+.0f}%, shops and offices {g['pct_COM_26_20']:+.0f}%, factories {g['pct_IND_26_20']:+.0f}%. "
                             f"Homes' price rose faster than shops' and offices' in {len(nmore)} of {g['n_states']} states.")

    # ================= BG. Fuels
    T7 = "eia_product_supplied_monthly"
    ps = read(T7, usecols=["entity", "variable", "ts_utc", "value"])
    ps = ps.assign(m=ps.ts_utc.str[:7]).drop_duplicates(["entity", "m"])
    GAS, ETH = "eia_product_supplied:MGFUPUS1", "eia_product_supplied:M_EPOOXE_VPP_NUS_MBBL"
    PSM = {(r.entity, r.m): r for r in ps[ps.entity.isin([GAS, ETH])].itertuples()}
    lm7 = max(int(m_[5:7]) for (e_, m_) in PSM if e_ == GAS and m_[:4] == "2026")

    # ---------------- q271: gasoline for each American
    T2 = "census_county_population"
    cp = read(T2, usecols=["entity", "variable", "ts_utc", "value"])
    cp = cp[(cp.variable == "population_estimate") & ~cp.entity.str.startswith("census:county:72")].assign(y=lambda x: x.ts_utc.str[:4]).drop_duplicates(["entity", "y"])
    yrs8 = [y for y in range(2018, 2026) if str(y) in set(cp.y) and all((GAS, m_) in PSM for m_ in mm12(y))]
    rows = []; spec = []
    for y in yrs8:
        for m_ in mm12(y):
            r = PSM[(GAS, m_)]; rows.append(row(T7, GAS, "product_supplied", r.ts_utc, r.value, f"g{y}", m_))
        for r in cp[cp.y == str(y)].itertuples():
            rows.append(row(T2, r.entity, r.variable, r.ts_utc, r.value, f"pop{y}", r.entity[14:]))
        spec += [["sum", f"kbbl_{y}", f"g{y}"], ["sum", f"pop_{y}", f"pop{y}"], ["count", f"counties_{y}", f"pop{y}"], ["scale", f"gal_{y}", f"kbbl_{y}", 42000],
                 ["ratio", f"gal_pp_{y}", f"gal_{y}", f"pop_{y}"]]
    f = answer("q271", "How many gallons of gasoline does each American burn in a year, against the most ever?", "", spec, rows, [T7, T2],
               f"EIA product supplied of finished motor gasoline, US, thousand barrels a month (42 gallons a barrel), {yrs8[0]} to {yrs8[-1]}, over the Census Bureau's estimate of the population on 1 July "
               "(the 50 states and DC, the sum of their counties). Product supplied is what leaves refineries, terminals and importers for use, ethanol blended in included; it is every use of gasoline, "
               f"not only private cars. The warehouse holds it from 2017, and the population from 2018, so 'the most ever' is the most of {yrs8[0]} to {yrs8[-1]}.")
    pk8 = max(yrs8, key=lambda y: f[f"gal_pp_{y}"])
    A["q271"]["figures"].update({"peak_year": pk8, "years": yrs8})
    A["q271"]["sentence"] = (f"{f['gal_pp_2025']:.0f} gallons for each American in 2025, {f['gal_2025'] / 1e9:.0f} billion in all. Of the years held, {yrs8[0]} to {yrs8[-1]}, the most was {pk8}'s {f[f'gal_pp_{pk8}']:.0f}; "
                             f"the least was 2020's {f['gal_pp_2020']:.0f}.")

    # ---------------- q272: crude oil bought abroad against sold abroad
    T11 = "eia_net_imports_monthly"
    ni = read(T11, usecols=["entity", "variable", "ts_utc", "value"])
    ni = ni.assign(m=ni.ts_utc.str[:7]).drop_duplicates(["entity", "m"])
    CR, TT = "eia_net_imports:MCRNTUS2", "eia_net_imports:MTTNTUS2"
    NIM = {(r.entity, r.m): r for r in ni[ni.entity.isin([CR, TT])].itertuples()}
    lm11 = max(int(m_[5:7]) for (e_, m_) in NIM if e_ == CR and m_[:4] == "2026")
    yrs9 = [y for y in range(2015, 2026) if all((CR, m_) in NIM and (TT, m_) in NIM for m_ in mm12(y))]
    rows = []; net = {}
    for y, ms in [(y, mm12(y)) for y in yrs9] + [(2026, [f"2026-{mm:02d}" for mm in range(1, lm11 + 1)])]:
        for e_, k in ((CR, "cr"), (TT, "tt")):
            for m_ in ms:
                r = NIM[(e_, m_)]; rows.append(row(T11, e_, r.variable, r.ts_utc, r.value, f"{k}{y}", m_))
            net[(k, y)] = sum(NIM[(e_, m_)].value * days_in(m_) for m_ in ms) / sum(days_in(m_) for m_ in ms)
    f = answer("q272", "Does the US still buy more crude oil abroad than it sells abroad?", "", [], rows, [T11],
               f"EIA net imports, US, thousand barrels a day: crude oil (MCRNTUS2) and crude oil with petroleum products (MTTNTUS2); each year's figure is the months' figures weighted by their days, "
               f"{yrs9[0]} to {yrs9[-1]} and January to {MON[lm11 - 1]} 2026. Net imports are imports less exports: above zero, the country buys more than it sells.")
    g = A["q272"]["figures"]
    for (k, y), v in net.items():
        g[f"net_{k}_{y}"] = v
    tt_exp = [y for y in yrs9 + [2026] if net[("tt", y)] < 0]
    A["q272"]["sentence"] = (("Yes" if net[("cr", 2026)] > 0 else "No") + f": from January to {MON[lm11 - 1]} 2026 the US bought {net[('cr', 2026)] / 1e3:.1f} million barrels a day more crude oil abroad than it sold, "
                             f"against {net[('cr', 2015)] / 1e3:.1f} million in 2015 and {net[('cr', 2025)] / 1e3:.1f} million in 2025. Counting fuels made from oil too, it sold more than it bought: "
                             f"{-net[('tt', 2026)] / 1e3:.1f} million barrels a day net in 2026" + (f"; it has in every year from {tt_exp[0]}." if tt_exp and all(net[('tt', y)] < 0 for y in range(tt_exp[0], 2027) if ('tt', y) in net) else "."))

    # ---------------- q273: ethanol in the country's gasoline: refused
    assert sum(r.value for (e_, m_), r in PSM.items() if e_ == ETH) == 0
    refuse("q273", "How much of a gallon of the country's gasoline is ethanol, made from corn?",
           "Refused: no table of the warehouse holds the fuel ethanol blended into gasoline. eia_product_supplied_monthly's fuel ethanol (M_EPOOXE_VPP_NUS_MBBL) is 0 in every month from 2017, "
           "since EIA counts the ethanol blended in inside finished motor gasoline; eia_oxygenate_production_monthly holds the fuel ethanol plants make, part of which is exported, so it cannot stand for what is blended.",
           [T7, "eia_oxygenate_production_monthly"])

    # ---------------- q274: homes' natural gas for each American
    T12 = "eia_gas_consumption_state_monthly"
    gc = read(T12, usecols=["entity", "variable", "ts_utc", "value"])
    sp12 = gc.entity.str.split(":", expand=True)
    gc = gc.assign(proc=sp12[1], st=sp12[2], m=gc.ts_utc.str[:7]).drop_duplicates(["proc", "st", "m"])
    GC = {(r.proc, r.st, r.m): r for r in gc.itertuples()}
    yrs11 = [y for y in range(2001, 2026) if all(("VRS", "NUS", m_) in GC for m_ in mm12(y)) and ("TPOPP", "US", str(y)) in SD]
    rows = []; spec = []
    for y in yrs11:
        for m_ in mm12(y):
            r = GC[("VRS", "NUS", m_)]; rows.append(row(T12, r.entity, "consumption_residential", r.ts_utc, r.value, f"g{y}", m_))
        r = SD[("TPOPP", "US", str(y))]; rows.append(row(T6, r.entity, r.variable, r.ts_utc, r.value, f"pop{y}", str(y)))
        spec += [["sum", f"mmcf_{y}", f"g{y}"], ["val", f"pop_{y}", f"pop{y}"], ["scale", f"cf_{y}", f"mmcf_{y}", 1e6], ["ratio", f"cf_pp_{y}", f"cf_{y}", f"pop_{y}"]]
    y0, y1 = yrs11[0], yrs11[-1]
    spec += [["pct", "cf_pp_pct", f"cf_pp_{y1}", f"cf_pp_{y0}"], ["pct", "mmcf_pct", f"mmcf_{y1}", f"mmcf_{y0}"], ["pct", "pop_pct", f"pop_{y1}", f"pop_{y0}"]]
    f = answer("q274", "How much natural gas do American homes burn for each American, against 2001?", "", spec, rows, [T12, T6],
               f"EIA natural gas delivered to residential consumers, US, MMcf, each year {y0} to {y1} (twelve months), over EIA's resident population of the State Energy Data System (TPOPP, held to {y1}). "
               "Homes' gas heats rooms and water and cooks; a cold winter raises it, so a single year against another carries the weather.")
    pk11 = max(yrs11, key=lambda y: f[f"cf_pp_{y}"]); lo11 = min(yrs11, key=lambda y: f[f"cf_pp_{y}"])
    A["q274"]["figures"].update({"peak_year": pk11, "low_year": lo11})
    A["q274"]["sentence"] = (f"{f[f'cf_pp_{y1}']:,.0f} cubic feet for each American in {y1}, against {f[f'cf_pp_{y0}']:,.0f} in {y0} ({f['cf_pp_pct']:+.0f}%): homes burned {f['mmcf_pct']:+.0f}% "
                             f"while the population grew {f['pop_pct']:.0f}%. The most for each American was in {pk11} ({f[f'cf_pp_{pk11}']:,.0f}), the least in {lo11} ({f[f'cf_pp_{lo11}']:,.0f}).")

    # ---------------- q275: power plants' natural gas by state, against 2010
    sts12 = sorted(set(s_[1:] for (p_, s_, m_) in GC if p_ == "VEU" and s_ != "NUS" and len(s_) == 3))
    rows = []; spec = []; ok12 = []
    for st in sts12:
        if not all(("VEU", "S" + st, m_) in GC for m_ in mm12(2010) + mm12(2025)):
            continue
        ok12.append(st)
        for y in (2010, 2025):
            for m_ in mm12(y):
                r = GC[("VEU", "S" + st, m_)]; rows.append(row(T12, r.entity, "consumption_electric_power", r.ts_utc, r.value, f"{st}{y}", m_))
        spec += [["sum", f"{st}_2010", f"{st}2010"], ["sum", f"{st}_2025", f"{st}2025"], ["diff", f"{st}_more", f"{st}_2025", f"{st}_2010"]]
    for y in (2010, 2025):
        for m_ in mm12(y):
            r = GC[("VEU", "NUS", m_)]; rows.append(row(T12, r.entity, "consumption_electric_power", r.ts_utc, r.value, f"US{y}", m_))
    spec += [["sum", "US_2010", "US2010"], ["sum", "US_2025", "US2025"], ["pct", "US_pct", "US_2025", "US_2010"]]
    f = answer("q275", "Which state's power plants burn the most natural gas, and how much more than in 2010?", "", spec, rows, [T12],
               "EIA natural gas delivered to the electric power sector, by state, MMcf, 2010 and 2025 (twelve months each). Power plants only; a state's gas burned in factories and homes is apart. "
               f"{len(ok12)} states and DC have every month of both years.")
    rk = sorted(ok12, key=lambda s_: -f[f"{s_}_2025"])
    g = A["q275"]["figures"]
    for st in ok12:
        g[f"{st}_pct"] = (f[f"{st}_2025"] / f[f"{st}_2010"] - 1) * 100 if f[f"{st}_2010"] > 0 else None
    fell = sorted(st for st in ok12 if f[f"{st}_2025"] < f[f"{st}_2010"])
    gain = max(ok12, key=lambda s_: f[f"{s_}_more"])
    g.update({"first": rk[0], "second": rk[1], "third": rk[2], "share_first_pct": f[f"{rk[0]}_2025"] / f["US_2025"] * 100, "n_fell": len(fell), "fell": ",".join(fell), "most_added": gain})
    A["q275"]["sentence"] = (f"{rk[0]}: its power plants burned {f[f'{rk[0]}_2025'] / 1e6:.2f} trillion cubic feet in 2025, {g['share_first_pct']:.0f}% of the country's, {g[f'{rk[0]}_pct']:+.0f}% on 2010. "
                             f"Next: {rk[1]} ({f[f'{rk[1]}_2025'] / 1e6:.2f}, {g[f'{rk[1]}_pct']:+.0f}%) and {rk[2]} ({f[f'{rk[2]}_2025'] / 1e6:.2f}, {g[f'{rk[2]}_pct']:+.0f}%). "
                             f"The country: {f['US_pct']:+.0f}%. The most added since 2010: {gain} (+{f[f'{gain}_more'] / 1e6:.2f} trillion). Power plants burned less gas than in 2010 in {len(fell)} states.")

    # ================= BH. The plants, and next year
    T13 = "eia_state_generation_monthly"
    sg = read(T13, usecols=["entity", "variable", "ts_utc", "value"])
    sp13 = sg.entity.str.split(":", expand=True)
    sg = sg.assign(st=sp13[2], fu=sp13[3], m=sg.ts_utc.str[:7]).drop_duplicates(["st", "fu", "m"])
    sg25 = sg[sg.m.str[:4] == "2025"]
    FU = ["COW", "NG", "NUC", "HYC", "WND", "SUN", "PET", "BIO", "GEO", "OOG", "OTH", "HPS"]
    FN = {"COW": "coal", "NG": "natural gas", "NUC": "nuclear", "HYC": "hydro", "WND": "wind", "SUN": "solar", "PET": "oil", "BIO": "biomass", "GEO": "geothermal", "OOG": "other gases", "OTH": "other", "HPS": "pumped storage"}
    print("q276 months of 2025, US ALL:", (sg25[(sg25.st == "US") & (sg25.fu == "ALL")].m.nunique()))

    # ---------------- q276 and q280: shares of each state's electricity
    rows = []; spec = []
    for r in sg25[sg25.st.isin(STATES + ["US"]) & sg25.fu.isin(FU + ["ALL"])].itertuples():
        rows.append(row(T13, r.entity, "net_generation", r.ts_utc, r.value, f"{r.fu}_{r.st}", r.m))
    have = set(x["role"] for x in rows)
    for st in STATES + ["US"]:
        if f"ALL_{st}" not in have:
            continue
        spec += [["sum", f"all_{st}", f"ALL_{st}"], ["count", f"months_{st}", f"ALL_{st}"]]
        for fu in FU:
            if f"{fu}_{st}" in have:
                spec += [["sum", f"{fu}_{st}", f"{fu}_{st}"], ["share", f"{fu}_share_{st}", f"{fu}_{st}", f"all_{st}"]]
    f = answer("q276", "In which state does natural gas make the largest share of the electricity?", "", spec, rows, [T13],
               "EIA net generation by state and fuel, utility-scale plants (EIA's all-sources total, which leaves out rooftop solar), MWh, the twelve months of 2025; the 50 states and DC. "
               "Where EIA withholds a state's month for one fuel, that month is missing from its sum.")
    sts13 = [st for st in STATES if f"NG_share_{st}" in f]
    rk13 = sorted(sts13, key=lambda s_: -f[f"NG_share_{s_}"])
    over80 = [st for st in sts13 if f[f"NG_share_{st}"] > 80]
    A["q276"]["figures"].update({"first": rk13[0], "second": rk13[1], "third": rk13[2], "n_over80": len(over80), "over80": ",".join(over80),
                                 "TX_rank": 1 + rk13.index("TX") if "TX" in rk13 else None})
    A["q276"]["sentence"] = (f"{rk13[0]}: natural gas made {f[f'NG_share_{rk13[0]}']:.0f}% of its electricity in 2025, then {rk13[1]} ({f[f'NG_share_{rk13[1]}']:.0f}%) and {rk13[2]} ({f[f'NG_share_{rk13[2]}']:.0f}%); "
                             f"the US, {f['NG_share_US']:.0f}%. Texas ranked {A['q276']['figures']['TX_rank']} ({f['NG_share_TX']:.0f}%). Gas made more than 80% in {len(over80)} states.")

    rows80 = []; spec80 = []
    for x in rows:
        rows80.append(dict(x))
    f = answer("q280", "In how many states does one kind of power plant make more than half the electricity, and which kinds?", "", spec, rows80, [T13],
               "EIA net generation by state and fuel, utility-scale plants (rooftop solar left out), MWh, the twelve months of 2025; the 50 states and DC. 'One kind' is one of EIA's fuels: coal, natural gas, "
               "nuclear, hydro, wind, utility solar, oil, biomass, geothermal, other gases, other, pumped storage.")
    sts80 = [st for st in STATES if f"all_{st}" in f]
    lead = {st: max([fu for fu in FU if f"{fu}_share_{st}" in f], key=lambda fu: f[f"{fu}_share_{st}"]) for st in sts80}
    maj = {st: lead[st] for st in sts80 if f[f"{lead[st]}_share_{st}"] > 50}
    byf = {}
    for st, fu in sorted(maj.items()):
        byf.setdefault(fu, []).append(st)
    usl = max([fu for fu in FU if f"{fu}_share_US" in f], key=lambda fu: f[f"{fu}_share_US"])
    g = A["q280"]["figures"]
    g.update({"n_states": len(sts80), "n_majority": len(maj), "us_lead": usl, "us_lead_share": f[f"{usl}_share_US"]})
    for fu, ss in byf.items():
        g[f"majority_{fu}"] = ",".join(ss)
    A["q280"]["sentence"] = (f"{len(maj)} of {len(sts80)} in 2025: " + "; ".join(f"{FN[fu]} in {len(ss)} ({', '.join(ss)})" for fu, ss in sorted(byf.items(), key=lambda kv: -len(kv[1]))) + ". "
                             f"In the country as a whole no kind made half: {FN[usl]} led with {f[f'{usl}_share_US']:.0f}%.")

    # ---------------- shared: the generator inventory (EIA-860M)
    T14, T15, T16 = "eia860m_planned_generators", "eia860m_operating_generators", "eia860m_retired_generators"
    pl = read(T14)
    og = read(T15)
    rt = read(T16)
    vint = og.vintage.iloc[0]
    assert set(pl.vintage) == {vint} and set(rt.vintage) == {vint}, (set(pl.vintage), set(rt.vintage))

    # ---------------- q277: the largest plant planned for 2027
    p27 = pl[pl.planned_operation_date.fillna("").str.startswith("2027")]
    rows = [row(T14, r.entity_id, "nameplate_mw", r.planned_operation_date[:7] + "-01T00:00:00Z", r.nameplate_mw, f"p27_{r.plant_id}", f"{r.name}; {r.state}; {r.technology}; {r.eia_status}")
            for r in p27.itertuples()]
    by27 = p27.groupby("plant_id").nameplate_mw.sum().sort_values(ascending=False)
    a26 = og[og.operating_year == 2026]
    rows += [row(T15, r.entity_id, "nameplate_mw", f"2026-{int(r.operating_month):02d}-01T00:00:00Z", r.nameplate_mw, f"a26_{r.plant_id}", f"{r.name}; {r.state}; {r.technology}; {r.eia_status}")
             for r in a26.itertuples()]
    by26 = a26.groupby("plant_id").nameplate_mw.sum().sort_values(ascending=False)
    top27 = list(by27.index[:5]); top26 = by26.index[0]
    spec = [["sum", f"mw27_{p_}", f"p27_{p_}"] for p_ in top27] + [["count", f"units27_{p_}", f"p27_{p_}"] for p_ in top27] + [["sum", f"mw26_{top26}", f"a26_{top26}"]]
    f = answer("q277", "What is the largest power plant planned to switch on in 2027, and what will it run on?", "", spec, rows, [T14, T15],
               f"EIA-860M ({vint} edition): the generators with a planned operation date in 2027, summed by plant (nameplate MW), whatever their stage; a plant whose other units come in other years counts only its 2027 units. "
               "A planned date is the owner's, and plans slip. Against: the generators of the operating sheet that began operating in 2026, by plant.")
    def desc(df, p_):
        d0 = df[df.plant_id == p_]
        return {"name": d0.name.iloc[0], "state": d0.state.iloc[0], "tech": "; ".join(sorted(set(d0.technology))), "status": ", ".join(sorted(set(d0.eia_status)))}
    D27 = [desc(p27, p_) for p_ in top27]; D26 = desc(a26, top26)
    g = A["q277"]["figures"]
    g.update({f"plant27_{i + 1}": f"{d0['name']}; {d0['state']}; {d0['tech']}; status {d0['status']}" for i, d0 in enumerate(D27)})
    g.update({"plant26": f"{D26['name']}; {D26['state']}; {D26['tech']}", "units27": len(p27), "plants27": int(p27.plant_id.nunique())})
    A["q277"]["sentence"] = (f"{D27[0]['name']} in {D27[0]['state']}: {f[f'mw27_{top27[0]}']:,.0f} MW of {D27[0]['tech'].lower()} (EIA status {D27[0]['status']}). Next: "
                             + "; ".join(f"{d0['name']}, {d0['state']} ({f[f'mw27_{p_}']:,.0f} MW, {d0['tech'].lower()})" for d0, p_ in zip(D27[1:3], top27[1:3])) +
                             f". The largest new plant of 2026 so far: {D26['name']}, {D26['state']} ({f[f'mw26_{top26}']:,.0f} MW, {D26['tech'].lower()}).")

    # ---------------- q278: plants 50 years old or more that closed in 2026
    r26 = rt[rt.retirement_date.fillna("").str[:4] == "2026"]
    old = r26[(2026 - r26.operating_year) >= 50]
    rows = [row(T16, r.entity_id, "nameplate_mw", r.retirement_date[:7] + "-01T00:00:00Z", r.nameplate_mw, "ret_old", f"{r.name}; {r.state}; {r.technology_group}; from {int(r.operating_year)}") for r in old.itertuples()]
    rows += [row(T16, r.entity_id, "nameplate_mw", r.retirement_date[:7] + "-01T00:00:00Z", r.nameplate_mw, "ret_all", f"{r.name}; {r.state}; {r.technology_group}; from {int(r.operating_year)}") for r in r26.itertuples()]
    run_old = og[(og.eia_status == "OP") & ((2026 - og.operating_year) >= 50)]
    rows += [row(T15, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, "run_old", f"{r.name}; {r.state}; {r.technology_group}; from {int(r.operating_year)}") for r in run_old.itertuples()]
    grp = sorted(set(old.technology_group))
    for tg in grp:
        rows += [dict(x, role=f"ret_old_{tg}") for x in rows if x["role"] == "ret_old" and x["label"].split("; ")[2] == tg]
    spec = [["count", "units_old", "ret_old"], ["sum", "mw_old", "ret_old"], ["count", "units_all", "ret_all"], ["sum", "mw_all", "ret_all"], ["share", "old_share_mw", "mw_old", "mw_all"],
            ["count", "units_run_old", "run_old"], ["sum", "mw_run_old", "run_old"]] + [x for tg in grp for x in (["count", f"units_{tg}", f"ret_old_{tg}"], ["sum", f"mw_{tg}", f"ret_old_{tg}"])]
    f = answer("q278", "How many power plants 50 years old or more closed in 2026, and what did they burn?", "", spec, rows, [T16, T15],
               f"EIA-860M ({vint} edition): generators retired in 2026 (January to October, the Retired sheet) that began operating in 1976 or before, so 50 years or more by 2026; a plant can close "
               "unit by unit, so units and plants are counted apart. Against: running generators (status OP) that began in 1976 or before. Nameplate MW.")
    g = A["q278"]["figures"]
    g.update({"plants_old": int(old.plant_id.nunique()), "plants_all": int(r26.plant_id.nunique()), "plants_run_old": int(run_old.plant_id.nunique()),
              "months": f"{r26.retirement_date.min()[:7]} to {r26.retirement_date.max()[:7]}", "names_old": "; ".join(sorted(set(f"{r.name} ({r.state})" for r in old.itertuples())))})
    A["q278"]["sentence"] = (f"{int(f['units_old'])} generators at {g['plants_old']} plants, {f['mw_old'] / 1e3:.1f} GW, closed in 2026 at 50 years or more, {f['old_share_mw']:.0f}% of the {f['mw_all'] / 1e3:.1f} GW that closed: "
                             + ", ".join(f"{tg.replace('_', ' ')} " + (f"{f[f'mw_{tg}'] / 1e3:.1f} GW" if f[f'mw_{tg}'] >= 100 else f"{f[f'mw_{tg}']:.0f} MW") for tg in sorted(grp, key=lambda t: -f[f'mw_{t}'])) +
                             f". Still running at 50 or more: {int(f['units_run_old']):,} generators at {g['plants_run_old']:,} plants, {f['mw_run_old'] / 1e3:.0f} GW.")

    # ---------------- q279: batteries planned for 2027, against those running
    pb = pl[(pl.technology == "Batteries") & pl.planned_operation_date.fillna("").str.startswith("2027")]
    pb26 = pl[(pl.technology == "Batteries") & pl.planned_operation_date.fillna("").str.startswith("2026")]
    ob = og[(og.technology == "Batteries") & (og.eia_status == "OP")]
    ab = og[(og.technology == "Batteries") & (og.operating_year == 2026)]
    rows = [row(T14, r.entity_id, "nameplate_mw", r.planned_operation_date[:7] + "-01T00:00:00Z", r.nameplate_mw, "p27", f"{r.name}; {r.state}; {r.eia_status}") for r in pb.itertuples()]
    assert pb.energy_capacity_mwh.isna().all()   # the planned sheet holds no battery MWh: MW only
    rows += [row(T14, r.entity_id, "nameplate_mw", r.planned_operation_date[:7] + "-01T00:00:00Z", r.nameplate_mw, "p26", f"{r.name}; {r.state}; {r.eia_status}") for r in pb26.itertuples()]
    rows += [row(T15, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, "run", f"{r.name}; {r.state}") for r in ob.itertuples()]
    rows += [row(T15, r.entity_id, "nameplate_mw", f"2026-{int(r.operating_month):02d}-01T00:00:00Z", r.nameplate_mw, "a26", f"{r.name}; {r.state}") for r in ab.itertuples()]
    spec = [["sum", "mw27", "p27"], ["count", "units27", "p27"], ["sum", "mw_run", "run"], ["count", "units_run", "run"], ["share", "p27_of_run_pct", "mw27", "mw_run"],
            ["sum", "mw_added26", "a26"], ["sum", "mw_rest26", "p26"], ["ratio", "p27_over_added26", "mw27", "mw_added26"]]
    f = answer("q279", "How much battery capacity is planned to switch on in 2027, against all the batteries running now?", "", spec, rows, [T14, T15],
               f"EIA-860M ({vint} edition), technology Batteries, nameplate MW: generators with a planned operation date in 2027, whatever their stage; against those running (status OP) and those that "
               "began operating in 2026 (January to October). Planned batteries slip as other plans do. A battery's MW is how fast it can deliver, not how much it holds; the planned sheet gives no MWh.")
    tx27 = pb.groupby("state").nameplate_mw.sum().sort_values(ascending=False)
    A["q279"]["figures"].update({"top_state": tx27.index[0], "top_state_mw": float(tx27.iloc[0]), "second_state": tx27.index[1], "second_state_mw": float(tx27.iloc[1]),
                                 "uc_mw27": float(pb[pb.eia_status.isin(["U", "V", "TS"])].nameplate_mw.sum())})
    g = A["q279"]["figures"]
    A["q279"]["sentence"] = (f"{f['mw27'] / 1e3:.1f} GW in {int(f['units27'])} batteries is planned for 2027, {f['p27_of_run_pct']:.0f}% of the {f['mw_run'] / 1e3:.1f} GW running now "
                             f"({g['uc_mw27'] / 1e3:.1f} GW of it under construction); {f['mw_added26'] / 1e3:.1f} GW switched on from January to October 2026. "
                             f"Most of 2027's is planned in {g['top_state']} ({g['top_state_mw'] / 1e3:.1f} GW) and {g['second_state']} ({g['second_state_mw'] / 1e3:.1f} GW).")

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_p.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersP.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
