"""Chain 920, Part AT, route 1: answer the twenty questions of questions_at.md (q861 to q880) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q861.csv to q880.csv,
their .py and .do files, and answersAT.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_at.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(861, 881)]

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
YRS = ("2025", "2026")
REGION = {"CAL": "California", "CAR": "the Carolinas", "CENT": "the central plains", "FLA": "Florida", "MIDA": "the Mid-Atlantic",
          "MIDW": "the Midwest", "NE": "New England", "NW": "the Northwest", "NY": "New York", "SE": "the Southeast", "SW": "the Southwest",
          "TEN": "Tennessee", "TEX": "Texas", "CAN": "Canada", "MEX": "Mexico"}


def main():
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def chunks(T, cols, keep):
        return pd.concat([keep(ch) for ch in read(T, usecols=cols, chunks=True)])

    def pc(a, b):
        return float(100 * (a / b - 1))

    def dec(s, last):
        return s.str[:4].isin(YRS) & (s.str[5:10] >= "12-01") & (s.str[5:10] <= last)

    # ================= AT1. The grid this December
    # ---------------- q861
    T = "caiso_reliability_daily"
    c = read(T, usecols=["entity", "variable", "ts_utc", "value"]); c = c[c.value.notna()]
    rows = []
    f = answer("q861", "How close did California's grid come to running short of power in the first half of December 2026, against the same days of 2025?",
               "", [], rows, [T],
               "In part: caiso_reliability_daily holds no reserve margin. CAISO's grid notices (none since 8 October 2026), its daily peak demand and its "
               "evening peak (EIA-930's CISO, MW), and the batteries' share of the evening peak (CAISO's own), 1 to 13 December of each year.")
    no = c[c.variable.str.startswith("notices_")]
    set_("q861", f, "last_notice_day", no.ts_utc.str[:10].max())
    nd = no[dec(no.ts_utc, "12-13")]
    V = ("peak_demand_mw", "evening_peak_mw", "battery_share_pct", "battery_mw_evening_peak")
    x = c[c.variable.isin(V) & dec(c.ts_utc, "12-13")].copy(); x["y"] = x.ts_utc.str[:4]
    for y in YRS:
        set_("q861", f, f"notices_{y}", float(nd[nd.ts_utc.str[:4] == y].value.sum()))
        for k in V:
            z = x[(x.variable == k) & (x.y == y)].value
            set_("q861", f, f"{k}_max_{y}", float(z.max())); set_("q861", f, f"{k}_mean_{y}", float(z.mean())); set_("q861", f, f"{k}_days_{y}", int(len(z)))
    for _, r in x.iterrows():
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "day", f"{r.variable} {r.y}"))
    set_("q861", f, "peak_change_pct", pc(f["peak_demand_mw_max_2026"], f["peak_demand_mw_max_2025"]))
    A["q861"]["sentence"] = (f"In part (the table holds no reserve margin): California's grid issued no grid notice from 1 to 13 December 2026, as in 2025 (the last was "
                             f"on 8 October 2026); its highest daily peak was {f['peak_demand_mw_max_2026']:,.0f} MW, {f['peak_change_pct']:.1f}% above 2025's "
                             f"{f['peak_demand_mw_max_2025']:,.0f} MW, and batteries met {f['battery_share_pct_mean_2026']:.1f}% of the evening peak on an average day, "
                             f"against {f['battery_share_pct_mean_2025']:.1f}%.")
    assert f["notices_2026"] == 0 and f["notices_2025"] == 0 and f["last_notice_day"] == "2026-10-08"

    # ---------------- q862
    T = "eia930_ba_supply_hourly"
    s = chunks(T, ["entity", "variable", "ts_utc", "value"],
               lambda ch: ch[ch.entity.isin([f"eia930:{b}" for b in ISO7]) & ch.value.notna() & dec(ch.ts_utc, "12-14")])
    s["b"] = s.entity.str[7:]
    w = s.pivot_table(index=["b", "ts_utc"], columns="variable", values="value", aggfunc="last").dropna().reset_index()
    w["t"] = w.ts_utc.str[4:]; w["y"] = w.ts_utc.str[:4]
    rows = []
    f = answer("q862", "Which big grid leaned most on power from outside its own plants in the first half of December 2026, against the same days of 2025?",
               "", [], rows, [T],
               "EIA-930's net generation and total interchange of the seven ISO grids, hourly MW taken as MWh: the share of demand (generation less "
               "interchange) met by net imports (minus interchange), 1 to 14 December (UTC), the hours holding both in both years.")
    for b in ISO7:
        z = w[w.b == b]
        both = set(z[z.y == "2026"].t) & set(z[z.y == "2025"].t)
        for y in YRS:
            zz = z[(z.y == y) & z.t.isin(both)]
            g = float(zz.net_generation_mw.sum()); ti = float(zz.total_interchange_mw.sum())
            set_("q862", f, f"{b}_hours_{y}", int(len(zz))); set_("q862", f, f"{b}_gen_mwh_{y}", g); set_("q862", f, f"{b}_interchange_mwh_{y}", ti)
            set_("q862", f, f"{b}_import_share_pct_{y}", 100 * -ti / (g - ti))
            rows.append(row(T, f"eia930:{b}", "net_import_share_pct", f"{y}-12-01T00:00:00Z", 100 * -ti / (g - ti), "share", f"{b} {y}"))
    for y in YRS:
        set_("q862", f, f"top_importer_{y}", max(ISO7, key=lambda b: (f[f"{b}_import_share_pct_{y}"], b)))
    A["q862"]["sentence"] = (f"California leaned most on outside power of the seven big grids from 1 to 14 December 2026: net imports met "
                             f"{f['CISO_import_share_pct_2026']:.1f}% of its demand, against {f['CISO_import_share_pct_2025']:.1f}% in the same hours of 2025; "
                             f"New York's share was {f['NYIS_import_share_pct_2026']:.1f}% and New England's {f['ISNE_import_share_pct_2026']:.1f}%.")
    assert f["top_importer_2026"] == "CISO" and f["top_importer_2025"] == "CISO"

    # ---------------- q863
    T = "eia930_forecast_error_daily"
    e = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_level"])
    e = e[e.entity.isin([f"eia930:{b}" for b in ISO7]) & (e.x_level == "ba") & e.value.notna() & dec(e.ts_utc, "12-13")].copy()
    e["b"] = e.entity.str[7:]; e["d"] = e.ts_utc.str[:10]
    e = e.drop_duplicates(["b", "d"], keep="last"); e["t"] = e.d.str[4:]; e["y"] = e.d.str[:4]
    rows = []
    f = answer("q863", "Which grid's next-day forecast of its demand was furthest off in the first half of December 2026, against the same days of 2025?",
               "", [], rows, [T],
               "EIA-930's day-ahead demand forecast against the demand reported, the seven ISO grids: the mean of each day's absolute percentage miss "
               "(demand_forecast_ape_pct), 1 to 13 December, the days held in both years.")
    for b in ISO7:
        z = e[e.b == b]; both = set(z[z.y == "2026"].t) & set(z[z.y == "2025"].t)
        for y in YRS:
            zz = z[(z.y == y) & z.t.isin(both)].value
            set_("q863", f, f"{b}_ape_{y}", float(zz.mean())); set_("q863", f, f"{b}_days_{y}", int(len(zz))); set_("q863", f, f"{b}_worst_day_ape_{y}", float(zz.max()))
            rows.append(row(T, f"eia930:{b}", "demand_forecast_ape_pct_mean", f"{y}-12-01T00:00:00Z", float(zz.mean()), "mean", f"{b} {y}"))
    set_("q863", f, "worst_2026", max(ISO7, key=lambda b: (f[f"{b}_ape_2026"], b))); set_("q863", f, "worst_2025", max(ISO7, key=lambda b: (f[f"{b}_ape_2025"], b)))
    set_("q863", f, "best_2026", min(ISO7, key=lambda b: (f[f"{b}_ape_2026"], b)))
    A["q863"]["sentence"] = (f"California's next-day forecast of its demand was furthest off of the seven big grids from 1 to 13 December 2026, {f['CISO_ape_2026']:.1f}% "
                             f"on an average day against {f['CISO_ape_2025']:.1f}% in 2025; the central plains (SPP), worst in 2025 at {f['SWPP_ape_2025']:.1f}%, "
                             f"missed by {f['SWPP_ape_2026']:.1f}%, and Texas by {f['ERCO_ape_2026']:.1f}% (over the {f['ERCO_days_2026']} days held in both years).")
    assert f["worst_2026"] == "CISO" and f["worst_2025"] == "SWPP" and f["best_2026"] == "ERCO"

    # ---------------- q864
    T = "eia930_region_pair_hourly"
    p = read(T, usecols=["entity", "ts_utc", "value"]); p = p[p.value.notna() & dec(p.ts_utc, "12-13")].copy()
    p["p"] = p.entity.str[7:]; p = p.drop_duplicates(["p", "ts_utc"], keep="last"); p["t"] = p.ts_utc.str[4:]; p["y"] = p.ts_utc.str[:4]
    rows = []
    f = answer("q864", "Which pair of regions traded the most power with each other in the first half of December 2026, against the same days of 2025?",
               "", [], rows, [T],
               "EIA-930's hourly interchange between its 13 regions and Canada and Mexico (25 pairs): power traded is the sum of the flow's size in "
               "either direction (|MW| each hour taken as MWh), 1 to 13 December (UTC), over the hours held in both years.")
    ps = sorted(p.p.unique()); tr = {}
    for q_ in ps:
        z = p[p.p == q_]; both = set(z[z.y == "2026"].t) & set(z[z.y == "2025"].t)
        for y in YRS:
            zz = z[(z.y == y) & z.t.isin(both)].value
            tr[(q_, y)] = float(zz.abs().sum())
            set_("q864", f, f"{q_}_traded_mwh_{y}", tr[(q_, y)]); set_("q864", f, f"{q_}_net_mwh_{y}", float(zz.sum()))
            rows.append(row(T, f"eia930:{q_}", "traded_mwh", f"{y}-12-01T00:00:00Z", tr[(q_, y)], "pair", f"{q_} {y}"))
        set_("q864", f, f"{q_}_hours", int(len(both)))
    set_("q864", f, "pairs", int(len(ps)))
    set_("q864", f, "top_2026", max(ps, key=lambda q_: (tr[(q_, "2026")], q_))); set_("q864", f, "top_2025", max(ps, key=lambda q_: (tr[(q_, "2025")], q_)))
    set_("q864", f, "top_rise", max((q_ for q_ in ps if tr[(q_, "2025")] > 0), key=lambda q_: (tr[(q_, "2026")] - tr[(q_, "2025")], q_)))
    A["q864"]["sentence"] = (f"California and the Southwest traded the most power of the 25 pairs of regions from 1 to 13 December 2026, "
                             f"{f['CAL-SW_traded_mwh_2026'] / 1e6:.2f} million MWh over the {f['CAL-SW_hours']} hours held in both years, against "
                             f"{f['CAL-SW_traded_mwh_2025'] / 1e6:.2f} million in 2025, when California and the Northwest led with "
                             f"{f['CAL-NW_traded_mwh_2025'] / 1e6:.2f} million (now {f['CAL-NW_traded_mwh_2026'] / 1e6:.2f} million).")
    assert f["top_2026"] == "CAL-SW" and f["top_2025"] == "CAL-NW"

    # ---------------- q865
    T = "node_basis_daily"
    n = chunks(T, ["entity", "variable", "ts_utc", "value", "x_class"],
               lambda ch: ch[(ch.variable == "rtm_basis") & ch.value.notna() & (ch.ts_utc.str[:10] >= "2026-12-01") & (ch.ts_utc.str[:10] <= "2026-12-15")])
    m = n.groupby("entity").value.agg(["mean", "size"]); cl = n.groupby("entity").x_class.last()
    rows = []
    f = answer("q865", "Where did the price at a power plant's own node fall furthest below its hub in the first half of December 2026?",
               "", [], rows, [T],
               "In part: day-ahead basis ends 20 October 2026, so real-time only. Each ERCOT node's real-time price less ERCOT's hub average "
               "(rtm_basis, USD/MWh, wholesale), the mean of 1 to 15 December 2026, every node held; the typical node's beside the lowest.")
    es = sorted(m.index)
    lo = min(es, key=lambda z: (m.loc[z, "mean"], z)); hi = max(es, key=lambda z: (m.loc[z, "mean"], z))
    set_("q865", f, "nodes", int(len(es))); set_("q865", f, "lowest", lo); set_("q865", f, "lowest_basis", float(m.loc[lo, "mean"]))
    set_("q865", f, "lowest_class", cl[lo]); set_("q865", f, "lowest_days", int(m.loc[lo, "size"]))
    set_("q865", f, "highest", hi); set_("q865", f, "highest_basis", float(m.loc[hi, "mean"])); set_("q865", f, "median_basis", float(m["mean"].median()))
    for k in sorted(cl.unique()):
        z = m.loc[cl[cl == k].index, "mean"]
        set_("q865", f, f"{k}_nodes", int(len(z))); set_("q865", f, f"{k}_median_basis", float(z.median()))
        rows.append(row(T, f"class:{k}", "rtm_basis_median_of_node_means", "2026-12-01T00:00:00Z", float(z.median()), "class", k))
    set_("q865", f, "nodes_below_minus10", int((m["mean"] < -10).sum()))
    for z in sorted(es, key=lambda z: (m.loc[z, "mean"], z))[:10]:
        rows.append(row(T, z, "rtm_basis_mean", "2026-12-01T00:00:00Z", float(m.loc[z, "mean"]), "lowest", z.split(":")[1]))
    A["q865"]["sentence"] = (f"From 1 to 15 December 2026 the wholesale real-time price at {lo.split(':')[1]} averaged ${-f['lowest_basis']:.2f} per MWh below "
                             f"ERCOT's hub average, the furthest of {f['nodes']} Texas nodes; the typical node sat ${-f['median_basis']:.2f} below and the "
                             f"typical wind node ${-f['wind_median_basis']:.2f} below (no day-ahead basis after 20 October).")
    assert lo == "ercot:CDRVLE_U1_RN" and f["nodes"] == 885

    # ---------------- q866
    T = "nrc_reactor_status"
    r_ = read(T, usecols=["node", "ts_utc", "value"]); r_ = r_[r_.value.notna() & r_.ts_utc.str[:10].isin(["2025-12-16", "2026-12-16"])].copy()
    r_["y"] = r_.ts_utc.str[:4]; r_ = r_.drop_duplicates(["node", "y"], keep="last")
    rows = []
    f = answer("q866", "How many of America's reactors were running below full power on the latest day held, against the same day of 2025, and which were down?",
               "", [], rows, [T],
               "NRC's daily power reactor status: the power level (percent) of each reactor reported, 16 December 2026 (the latest day held) against "
               "16 December 2025. Below full power is below 100%; down is 0%.")
    for y in YRS:
        z = r_[r_.y == y].value
        set_("q866", f, f"reactors_{y}", int(len(z))); set_("q866", f, f"below_100_{y}", int((z < 100).sum()))
        set_("q866", f, f"at_0_{y}", int((z == 0).sum())); set_("q866", f, f"mean_power_pct_{y}", float(z.mean()))
    v = {(a, y): b for a, y, b in zip(r_.node, r_.y, r_.value)}
    down = sorted(k for (k, y), b in v.items() if y == "2026" and b == 0)
    set_("q866", f, "down_2026", "; ".join(down)); set_("q866", f, "down_both", "; ".join(k for k in down if v.get((k, "2025")) == 0))
    for (k, y), b in sorted(v.items()):
        if b < 100:
            rows.append(row(T, f"nrc:{k}", "power_pct", f"{y}-12-16T00:00:00Z", b, "below_full", f"{k} {y}"))
    A["q866"]["sentence"] = (f"On 16 December 2026, {f['below_100_2026']} of the {f['reactors_2026']} reactors NRC reports ran below full power, as many as on "
                             f"the same day of 2025, but {f['at_0_2026']} were shut down ({', '.join(down)}) against {f['at_0_2025']}; the average power level "
                             f"was {f['mean_power_pct_2026']:.1f}%, against {f['mean_power_pct_2025']:.1f}%.")
    assert f["below_100_2026"] == f["below_100_2025"] == 9 and f["at_0_2026"] == 4

    # ---------------- q867
    T = "eia930_daily_interchange"
    d = read(T, usecols=["entity", "ts_utc", "value"]); d = d[d.value.notna()].copy(); d["d"] = d.ts_utc.str[:10]
    d = d[d.d.str[:4].isin(["2024", "2025", "2026"]) & (d.d.str[5:] >= "12-01") & (d.d.str[5:] <= "12-13")].copy()
    d["p"] = d.entity.str[7:]; d = d.drop_duplicates(["p", "d"], keep="last"); d["y"] = d.d.str[:4]; d["t"] = d.d.str[4:]
    rows = []
    f = answer("q867", "Which grid sent the most power to one neighbour in the first half of December 2026, against the same days of 2025?",
               "", [], rows, [T],
               "In part: the table holds only 11 to 13 December of 1 to 13 December 2025 (a gap from 5 November 2025), so the same days of 2025 are "
               "refused and 2024 stands in. EIA-930's daily interchange from one balancing authority to another (the table's pairs of regions left "
               "out): a pair's flow from the first to the second is its positive daily values, MWh, 1 to 13 December, the pairs holding every day in "
               "2026 and 2024.")
    for y in ("2024", "2025", "2026"):
        set_("q867", f, f"days_held_{y}", int(d[d.y == y].d.nunique()))
    REG = {"CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX"}
    isreg = d.p.map(lambda z: bool(REG & set(z.split("-"))))
    set_("q867", f, "region_pairs", int(d[isreg].p.nunique()))
    b_ = d[~isreg]; set_("q867", f, "pairs", int(b_.p.nunique()))
    c6, c4 = b_[b_.y == "2026"], b_[b_.y == "2024"]
    k6 = c6.groupby("p").t.apply(set); k4 = c4.groupby("p").t.apply(set)
    ps = sorted(z for z in k6.index if z in k4.index and len(k6[z] & k4[z]) == 13)
    set_("q867", f, "pairs_whole", int(len(ps)))
    s6 = c6[c6.p.isin(ps)].assign(v=lambda z: z.value.clip(lower=0)).groupby("p").v.sum()
    s4 = c4[c4.p.isin(ps)].assign(v=lambda z: z.value.clip(lower=0)).groupby("p").v.sum()
    top = max(ps, key=lambda z: (s6[z], z)); t24 = max(ps, key=lambda z: (s4[z], z)); rise = max(ps, key=lambda z: (s6[z] - s4[z], z))
    set_("q867", f, "top_2026", top); set_("q867", f, "top_sent_2026", float(s6[top])); set_("q867", f, "top_sent_2024", float(s4[top]))
    set_("q867", f, "top_2024", t24); set_("q867", f, "top2024_sent_2024", float(s4[t24])); set_("q867", f, "top2024_sent_2026", float(s6[t24]))
    set_("q867", f, "top_rise", rise); set_("q867", f, "top_rise_2026", float(s6[rise])); set_("q867", f, "top_rise_2024", float(s4[rise]))
    for z in sorted(ps, key=lambda z: (-s6[z], z))[:10]:
        for y, s_ in (("2024", s4), ("2026", s6)):
            rows.append(row(T, f"eia930:{z}", "interchange_mwh_sent", f"{y}-12-01T00:00:00Z", float(s_[z]), "pair", f"{z} {y}"))
    A["q867"]["sentence"] = (f"In part (only 3 of the days of 1 to 13 December 2025 are held, so 2024 stands in): Salt River Project sent Arizona Public "
                             f"Service {f['top_sent_2026'] / 1e6:.2f} million MWh from 1 to 13 December 2026, the most of {f['pairs_whole']} pairs of grids, "
                             f"against {f['top_sent_2024'] / 1e6:.2f} million in 2024, when PJM to New York led with {f['top2024_sent_2024'] / 1e6:.2f} million "
                             f"(now {f['top2024_sent_2026'] / 1e6:.2f} million).")
    assert top == "SRP-AZPS" and t24 == "PJM-NYIS" and f["days_held_2025"] == 3

    # ---------------- q868
    T = "eia_fuel_spot_prices"
    h = read(T, usecols=["entity", "ts_utc", "value"]); h = h[(h.entity == "eia:henry_hub") & h.value.notna()].copy(); h["d"] = h.ts_utc.str[:10]
    h = h.drop_duplicates("d", keep="last")
    last = h.d.max()
    rows = []
    f = answer("q868", "What did natural gas cost at Henry Hub in the first days of December 2026, against the same days of 2025?",
               "", [], rows, [T],
               f"EIA's Henry Hub natural gas spot price, USD per MMBtu (wholesale): the mean of the trading days of 1 to {int(last[8:])} December (the "
               "last day held), each year held from 1997.")
    set_("q868", f, "last_day", last)
    z = h[(h.d.str[5:] >= "12-01") & (h.d.str[5:] <= last[5:])].copy(); z["y"] = z.d.str[:4]
    g = z.groupby("y").value.agg(["mean", "size"])
    for y in g.index:
        set_("q868", f, f"mean_{y}", float(g.loc[y, "mean"])); set_("q868", f, f"days_{y}", int(g.loc[y, "size"]))
        rows.append(row(T, "eia:henry_hub", "price_mean_1_to_8_december", f"{y}-12-01T00:00:00Z", float(g.loc[y, "mean"]), "year", y))
    set_("q868", f, "change_pct", pc(g.loc["2026", "mean"], g.loc["2025", "mean"])); set_("q868", f, "years", int(len(g)))
    set_("q868", f, "rank_2026_dearest", sorted(g.index, key=lambda y: -g.loc[y, "mean"]).index("2026") + 1)
    A["q868"]["sentence"] = (f"Gas at Henry Hub averaged ${f['mean_2026']:.2f} per MMBtu over the trading days of 1 to 8 December 2026, "
                             f"{-f['change_pct']:.0f}% below the ${f['mean_2025']:.2f} of the same days of 2025; {f['rank_2026_dearest'] - 1} of the "
                             f"{f['years']} years held since 1997 were dearer.")
    assert last == "2026-12-08" and f["change_pct"] < -40

    # ================= AT2. November in its run of years
    # ---------------- q869
    T = "ercot_peak_premium_monthly"
    k = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    k = k[(k.entity == "ercot:HB_HUBAVG") & k.variable.isin(["peak_minus_midday_median", "peak_median", "midday_median"]) & k.value.notna()
          & k.ts_utc.str[5:7].isin(["10", "11"])].copy()
    k["m"] = k.ts_utc.str[:7]; v = {(a, b): c_ for a, b, c_ in zip(k.variable, k.m, k.value)}
    rows = []
    f = answer("q869", "How large was Texas's evening price premium in November 2026, against every November held?",
               "", [], rows, [T],
               "The ERW's ERCOT peak premium at the hub average (HB_HUBAVG): the median real-time price of the evening hours less the median of the "
               "midday hours (peak_minus_midday_median, USD/MWh, wholesale), each November 2015 to 2026, and each October beside it.")
    ys = sorted({m_[:4] for _, m_ in v if m_[5:] == "11"})
    for y in ys:
        for k_ in ("peak_minus_midday_median", "peak_median", "midday_median"):
            set_("q869", f, f"{k_}_{y}-11", float(v[(k_, y + "-11")]))
        set_("q869", f, f"premium_{y}-10", float(v[("peak_minus_midday_median", y + "-10")]))
        rows.append(row(T, "ercot:HB_HUBAVG", "peak_minus_midday_median", f"{y}-11-01T00:00:00Z", v[("peak_minus_midday_median", y + "-11")], "november", y))
    nov = {y: v[("peak_minus_midday_median", y + "-11")] for y in ys}
    set_("q869", f, "years", int(len(ys))); set_("q869", f, "rank_2026_largest", sorted(ys, key=lambda y: -nov[y]).index("2026") + 1)
    set_("q869", f, "top_year", max(ys, key=lambda y: (nov[y], y))); set_("q869", f, "nov_median_of_years", float(pd.Series(list(nov.values())).median()))
    set_("q869", f, "years_nov_above_oct", int(sum(nov[y] > v[("peak_minus_midday_median", y + "-10")] for y in ys)))
    A["q869"]["sentence"] = (f"In November 2026 Texas's evening power (wholesale, at the hub average) cost ${f['peak_minus_midday_median_2026-11']:.2f} per MWh more "
                             f"than midday power by the medians, the second largest premium of the {f['years']} Novembers held after 2025's "
                             f"${f['peak_minus_midday_median_2025-11']:.2f}; in 2015 it was ${f['peak_minus_midday_median_2015-11']:.2f}.")
    assert f["rank_2026_largest"] == 2 and f["top_year"] == "2025"

    # ---------------- q870
    T = "shoulder_hours_monthly"
    sh = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    sh = sh[sh.entity.isin(["iso:caiso", "iso:caiso_own", "iso:ercot"]) & sh.variable.isin(["shoulder_hours", "days_held", "shoulder_start_hour", "evening_peak_mw"])
            & sh.value.notna() & (sh.ts_utc.str[5:7] == "11")].copy()
    v = {(a.split(":")[1], b, c_[:4]): x_ for a, b, c_, x_ in zip(sh.entity, sh.variable, sh.ts_utc, sh.value)}
    rows = []
    f = answer("q870", "How many hours of November 2026 were \"shoulder\" hours, against every November held?",
               "", [], rows, [T],
               "In part for California: the ERW's evening shoulder hours (shoulder_hours, hours a day, by the ERW's method), each November: ERCOT "
               "(iso:ercot) 2019 to 2026; CAISO's run (iso:caiso) ends in 2025 and its own-data series (iso:caiso_own) holds 2025 and 2026, given apart.")
    for iso in ("caiso", "caiso_own", "ercot"):
        ys = sorted({y for i, k_, y in v if i == iso and k_ == "shoulder_hours"})
        for y in ys:
            for k_ in ("shoulder_hours", "days_held", "shoulder_start_hour", "evening_peak_mw"):
                if (iso, k_, y) in v:
                    set_("q870", f, f"{iso}_{k_}_{y}", float(v[(iso, k_, y)]))
            rows.append(row(T, f"iso:{iso}", "shoulder_hours", f"{y}-11-01T00:00:00Z", v[(iso, "shoulder_hours", y)], "november", f"{iso} {y}"))
        set_("q870", f, f"{iso}_years", int(len(ys))); set_("q870", f, f"{iso}_top_year", max(ys, key=lambda y: (v[(iso, "shoulder_hours", y)], y)))
        if "2026" in ys:
            set_("q870", f, f"{iso}_rank_2026", sorted(ys, key=lambda y: -v[(iso, "shoulder_hours", y)]).index("2026") + 1)
    A["q870"]["sentence"] = (f"Texas's grid had {f['ercot_shoulder_hours_2026']:.0f} evening shoulder hours a day in November 2026 by the ERW's measure, the most "
                             f"of the {f['ercot_years']} Novembers held, against {f['ercot_shoulder_hours_2019']:.0f} in 2019 and "
                             f"{f['ercot_shoulder_hours_2025']:.0f} in 2025; California (CAISO's own data) had {f['caiso_own_shoulder_hours_2026']:.0f}, as in 2025.")
    assert f["ercot_rank_2026"] == 1 and f["ercot_top_year"] == "2026"

    # ---------------- q871
    T = "constraints_binding_monthly"
    cb = chunks(T, ["entity", "variable", "ts_utc", "value"], lambda ch: ch[(ch.variable == "hours_bound") & ch.value.notna() & (ch.ts_utc.str[5:7] == "11")])
    cb["mk"] = cb.entity.str.split(":").str[0]; cb["y"] = cb.ts_utc.str[:4]
    g = cb.groupby(["mk", "y"]).value.agg(["sum", "size"])
    rows = []
    f = answer("q871", "How many hours did transmission limits bind in November 2026, against every November held?",
               "", [], rows, [T],
               "The ERW's binding constraints: the hours each transmission limit bound in the month (hours_bound), summed over every limit, CAISO and "
               "SPP, each November held (CAISO from 2015, SPP from 2014). A sum over limits counts an hour once for each limit binding in it.")
    for mk in ("caiso", "spp"):
        ys = sorted(g.loc[mk].index)
        for y in ys:
            set_("q871", f, f"{mk}_hours_bound_{y}", float(g.loc[(mk, y), "sum"])); set_("q871", f, f"{mk}_limits_{y}", int(g.loc[(mk, y), "size"]))
            rows.append(row(T, f"{mk}:all_limits", "hours_bound_sum", f"{y}-11-01T00:00:00Z", float(g.loc[(mk, y), "sum"]), "november", f"{mk} {y}"))
        set_("q871", f, f"{mk}_years", int(len(ys))); set_("q871", f, f"{mk}_top_year", max(ys, key=lambda y: (g.loc[(mk, y), "sum"], y)))
        set_("q871", f, f"{mk}_rank_2026", sorted(ys, key=lambda y: -g.loc[(mk, y), "sum"]).index("2026") + 1)
        set_("q871", f, f"{mk}_change_pct", pc(g.loc[(mk, "2026"), "sum"], g.loc[(mk, "2025"), "sum"]))
    A["q871"]["sentence"] = (f"Transmission limits in California's market bound for {f['caiso_hours_bound_2026']:,.0f} limit-hours in November 2026, the most of the "
                             f"{f['caiso_years']} Novembers held and {f['caiso_change_pct']:.0f}% more than in 2025 ({f['caiso_hours_bound_2025']:,.0f}); in 2015 "
                             f"they bound {f['caiso_hours_bound_2015']:,.0f}. In SPP's market they bound {f['spp_hours_bound_2026']:,.0f}, about as in 2025.")
    assert f["caiso_rank_2026"] == 1 and abs(f["spp_change_pct"]) < 1

    # ---------------- q872
    T = "battery_stack_monthly"
    MO = {"ercot": "10", "caiso": "11"}
    bs = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_duration_hours"])
    bs = bs[(bs.x_duration_hours.astype(str).str.replace(".0", "", regex=False) == "4")
            & bs.variable.isin(["dayahead_4h_revenue_total_usd_per_mw", "foresight_4h_revenue_total_usd_per_mw"]) & bs.value.notna()].copy()
    bs["mk"] = bs.entity.str.split(":").str[0]; bs = bs[bs.ts_utc.str[5:7] == bs.mk.map(MO)]
    v = {(a, b.split("_")[0], c_[:4]): x_ for a, b, c_, x_ in zip(bs.mk, bs.variable, bs.ts_utc, bs.value)}
    rows = []
    f = answer("q872", "What could a battery have earned in November 2026, against every November held?",
               "", [], rows, [T],
               "In part for Texas: the ERW's battery revenue stack, a 4-hour battery, USD per MW of battery in the month, by the day-ahead strategy and "
               "with perfect foresight: CAISO's SP15 each November held (from 2023); ERCOT's hub average ends October 2026, so each October held.")
    for mk in ("ercot", "caiso"):
        for st in ("dayahead", "foresight"):
            ys = sorted({y for m_, s_, y in v if m_ == mk and s_ == st})
            for y in ys:
                set_("q872", f, f"{mk}_{st}_{y}", float(v[(mk, st, y)]))
                rows.append(row(T, {"ercot": "ercot:HB_HUBAVG", "caiso": "caiso:TH_SP15_GEN-APND"}[mk], f"{st}_4h_revenue_total_usd_per_mw",
                                f"{y}-{MO[mk]}-01T00:00:00Z", v[(mk, st, y)], st, f"{mk} {y}"))
            set_("q872", f, f"{mk}_{st}_years", int(len(ys))); set_("q872", f, f"{mk}_{st}_rank_2026", sorted(ys, key=lambda y: -v[(mk, st, y)]).index("2026") + 1)
            set_("q872", f, f"{mk}_{st}_top_year", max(ys, key=lambda y: (v[(mk, st, y)], y)))
    # round Y44: the day-ahead total's parts, ERCOT's Octobers, and the days held
    bw = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    bw = bw[(bw.entity == "ercot:HB_HUBAVG") & (bw.ts_utc.str[5:7] == "10") & bw.value.notna()
            & bw.variable.isin(["dayahead_4h_revenue_energy_usd_per_mw", "dayahead_4h_revenue_ancillary_usd_per_mw", "dayahead_4h_days_held"])]
    for k_, t_, x_ in sorted(zip(bw.variable, bw.ts_utc, bw.value)):
        part = k_.split("_4h_")[1].replace("revenue_", "").replace("_usd_per_mw", "")
        set_("q872", f, f"ercot_dayahead_{part}_{t_[:4]}", float(x_))
        if part in ("energy", "ancillary"):
            rows.append(row(T, "ercot:HB_HUBAVG", k_, t_, x_, f"part_{part}", f"{part} {t_[:4]}"))
    oc = {y: v[("ercot", "dayahead", y)] for y in {y for m_, s_, y in v if m_ == "ercot" and s_ == "dayahead"}}
    set_("q872", f, "ercot_dayahead_median_2018_2025", float(pd.Series([oc[y] for y in oc if "2018" <= y <= "2025"]).median()))
    set_("q872", f, "ercot_dayahead_min_2018_2023", float(min(oc[y] for y in oc if "2018" <= y <= "2023")))
    A["q872"]["sentence"] = (f"A four-hour battery trading California's day-ahead market at SP15 could have earned ${f['caiso_dayahead_2026']:,.0f} per MW in "
                             f"November 2026, against ${f['caiso_dayahead_2025']:,.0f} in 2025 and ${f['caiso_dayahead_2023']:,.0f} in 2023; in Texas (October, "
                             f"the last month held) ${f['ercot_dayahead_2026']:,.0f}, the least of {f['ercot_dayahead_years']} Octobers, against "
                             f"${f['ercot_dayahead_2021']:,.0f} in 2021.")
    assert f["ercot_dayahead_rank_2026"] == f["ercot_dayahead_years"] and f["caiso_dayahead_top_year"] == "2023"

    # ---------------- q873
    T = "eia930_more_emissions"
    co = chunks(T, ["entity", "variable", "ts_utc", "value"],
                lambda ch: ch[(ch.variable == "co2_emissions_generated") & ch.value.notna() & (ch.ts_utc.str[5:7] == "11") & ch.ts_utc.str[:4].isin(YRS)])
    co["e"] = co.entity.str[7:]; co = co.drop_duplicates(["e", "ts_utc"], keep="last"); co["t"] = co.ts_utc.str[4:]; co["y"] = co.ts_utc.str[:4]
    rows = []
    f = answer("q873", "Which grid's power plants gave off the most carbon dioxide for each MWh in November 2026, against November 2025?",
               "", [], rows, [T],
               "In part: eia930_more_emissions holds tonnes of carbon dioxide, not MWh, so no rate per MWh. EIA-930's carbon dioxide given off by each "
               "area's plants (co2_emissions_generated, tCO2 an hour), November 2026 against November 2025, the hours held in both; the 13 regions "
               "named, and the balancing authorities beside them.")
    ch_ = {}; es = sorted(co.e.unique())
    for e_ in es:
        z = co[co.e == e_]; both = set(z[z.y == "2026"].t) & set(z[z.y == "2025"].t)
        a, b = float(z[(z.y == "2026") & z.t.isin(both)].value.sum()), float(z[(z.y == "2025") & z.t.isin(both)].value.sum())
        set_("q873", f, f"{e_}_t_2026", a); set_("q873", f, f"{e_}_t_2025", b); set_("q873", f, f"{e_}_hours", int(len(both)))
        if b > 0:
            ch_[e_] = pc(a, b); set_("q873", f, f"{e_}_change_pct", ch_[e_])
        if e_ in REGION:
            for y, x_ in (("2025", b), ("2026", a)):
                rows.append(row(T, f"eia930:{e_}", "co2_emissions_generated_t", f"{y}-11-01T00:00:00Z", x_, "region", f"{e_} {y}"))
    rg = [e_ for e_ in ("CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX") if e_ in es]
    set_("q873", f, "regions", int(len(rg)))
    set_("q873", f, "top_region_2026", max(rg, key=lambda e_: (f[f"{e_}_t_2026"], e_)))
    set_("q873", f, "top_rise_region", max((e_ for e_ in rg if e_ in ch_), key=lambda e_: (ch_[e_], e_)))
    set_("q873", f, "top_fall_region", min((e_ for e_ in rg if e_ in ch_), key=lambda e_: (ch_[e_], e_)))
    A["q873"]["sentence"] = (f"In part (the table holds tonnes, not MWh, so no rate): the Midwest's power plants gave off the most carbon dioxide of the 13 regions in "
                             f"November 2026, {f['MIDW_t_2026'] / 1e6:.1f} million tonnes, {-f['MIDW_change_pct']:.1f}% less than in November 2025; Texas's "
                             f"rose most, {f['TEX_change_pct']:.1f}% to {f['TEX_t_2026'] / 1e6:.1f} million, and California's fell most, "
                             f"{-f['CAL_change_pct']:.1f}%.")
    assert f["top_region_2026"] == "MIDW" and f["top_rise_region"] == "TEX" and f["top_fall_region"] == "CAL" and f["MIDW_change_pct"] < 0

    # ---------------- q874
    T = "attention_index_weekly"
    at = read(T, usecols=["entity", "variable", "ts_utc", "value"]); at = at[at.value.notna()].copy(); at["d"] = at.ts_utc.str[:10]
    wk_ = at[(at.entity == "attention:corpus:all") & (at.variable == "stories_week")].drop_duplicates("d", keep="last").set_index("d").value
    ix = at[at.entity.str.startswith("attention:energy") & (at.variable == "attention_index")].drop_duplicates(["entity", "d"], keep="last")
    rows = []
    f = answer("q874", "Did attention to electricity prices rise in the weeks before Thanksgiving 2026, against the same weeks of 2025?",
               "", [], rows, [T],
               "In part: the table measures news attention by topic and place (energy, datacenters, gas and others), not to electricity prices, and its "
               "index begins 5 October 2026, so no 2025. The weekly count of stories in the ERW's news corpus (stories_week, a count of what the ERW "
               "collected, which grew), the six weeks before Thanksgiving week (from Monday 24 November 2025 and 23 November 2026), and the US energy "
               "attention index's weeks held.")
    import datetime as dt
    for y, tw in (("2025", "2025-11-24"), ("2026", "2026-11-23")):
        t0 = dt.date.fromisoformat(tw); wk = [(t0 - dt.timedelta(days=7 * i)).isoformat() for i in range(1, 7)]
        set_("q874", f, f"weeks_held_{y}", int(sum(z in wk_.index for z in wk))); set_("q874", f, f"stories_6wk_{y}", float(sum(wk_.get(z, 0.0) for z in wk)))
        for z in wk:
            if z in wk_.index:
                rows.append(row(T, "attention:corpus:all", "stories_week", f"{z}T00:00:00Z", float(wk_[z]), "week", y))
    set_("q874", f, "stories_change_pct", pc(f["stories_6wk_2026"], f["stories_6wk_2025"]))
    es = sorted(ix.entity.unique()); set_("q874", f, "energy_entities", int(len(es)))
    us = "attention:energy:US" if "attention:energy:US" in es else es[0]; z = ix[ix.entity == us].sort_values("d")
    set_("q874", f, "index_entity", us); set_("q874", f, "index_first_week", z.d.iloc[0]); set_("q874", f, "index_last_week", z.d.iloc[-1])
    set_("q874", f, "index_first", float(z.value.iloc[0])); set_("q874", f, "index_last", float(z.value.iloc[-1]))
    A["q874"]["sentence"] = (f"In part (no index for electricity prices, and none before October 2026): the US energy attention index rose from "
                             f"{f['index_first']:.1f} in the week of 5 October 2026 to {f['index_last']:.1f} in the week of 2 November; the ERW's news corpus "
                             f"held {f['stories_6wk_2026']:,.0f} stories in the {f['weeks_held_2026']} weeks held of the six before Thanksgiving week 2026, against "
                             f"{f['stories_6wk_2025']:,.0f} in the six of 2025, "
                             f"a measure of what the ERW collects, not of attention.")
    assert us == "attention:energy:US" and f["index_last_week"] == "2026-11-02"

    # ================= AT3. What 2027 holds
    # ---------------- q875
    T = "eia_steo_forecasts"
    st_ = read(T, usecols=["entity", "ts_utc", "value", "vintage", "freq"])
    st_ = st_[(st_.vintage.astype(str) == "2026-11-10T00:00:00Z") & (st_.freq == "P1M")]
    K = ("NGHHUUS", "ESRCU_US", "NGEPSHR_US", "SOEPSHR_US")
    st_ = st_[st_.entity.isin([f"eia_steo:{k_}" for k_ in K]) & st_.value.notna() & st_.ts_utc.str[:4].isin(["2025", "2026", "2027"])].copy()
    st_["k"] = st_.entity.str[9:]; st_["y"] = st_.ts_utc.str[:4]
    g = st_.groupby(["k", "y"]).value.agg(["mean", "size"])
    rows = []
    f = answer("q875", "What does EIA expect natural gas and power to cost in 2027, against 2026?",
               "", [], rows, [T],
               "EIA's Short-Term Energy Outlook of 10 November 2026 (the table keeps October's release too, left out), monthly rows: the mean of the monthly Henry Hub spot price (USD/MMBtu, wholesale) and of the US "
               "residential retail price of electricity (USD/kWh), and the gas and solar shares of US generation, 2027 against 2026 (2026's last "
               "months are EIA's forecast too).")
    for k_ in K:
        for y in ("2025", "2026", "2027"):
            set_("q875", f, f"{k_}_{y}", float(g.loc[(k_, y), "mean"])); set_("q875", f, f"{k_}_{y}_months", int(g.loc[(k_, y), "size"]))
        set_("q875", f, f"{k_}_change_pct_2027", pc(f[f"{k_}_2027"], f[f"{k_}_2026"]))
    for _, r in st_[st_.k.isin(["NGHHUUS", "ESRCU_US"])].iterrows():
        rows.append(row(T, r.entity, "monthly", r.ts_utc, r.value, "month", r.k))
    A["q875"]["sentence"] = (f"EIA's November 2026 outlook expects gas at Henry Hub to average ${f['NGHHUUS_2027']:.2f} per MMBtu in 2027, "
                             f"{-f['NGHHUUS_change_pct_2027']:.1f}% below 2026's ${f['NGHHUUS_2026']:.2f}, while homes pay "
                             f"{100 * f['ESRCU_US_2027']:.1f} cents per kWh for electricity, {f['ESRCU_US_change_pct_2027']:.1f}% more than 2026's "
                             f"{100 * f['ESRCU_US_2026']:.1f} cents.")
    assert f["NGHHUUS_change_pct_2027"] < 0 < f["ESRCU_US_change_pct_2027"]

    # ---------------- q876
    T = "eia411_capacity_margins_annual"
    cm = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    cm = cm[cm.value.notna() & cm.ts_utc.str[:7].isin(["2026-10", "2027-06", "2025-10", "2026-06"]) & cm.variable.isin(["winter_capacity_margin", "summer_capacity_margin"])].copy()
    v = {(a.split(":")[1], b, c_[:7]): x_ for a, b, c_, x_ in zip(cm.entity, cm.variable, cm.ts_utc, cm.value)}
    rows = []
    f = answer("q876", "Which region's reserve margin is forecast thinnest for the coming year?",
               "", [], rows, [T],
               "EIA-411's projected capacity margins (percent: capacity less peak demand, over capacity), each NERC region and the contiguous US: "
               "winter 2026/27 (dated October 2026) and summer 2027.")
    es = sorted({e_ for e_, _, _ in v if e_ != "contiguous_u_s"})
    for e_ in es + ["contiguous_u_s"]:
        for k_, m_ in (("winter_capacity_margin", "2026-10"), ("summer_capacity_margin", "2027-06"), ("winter_capacity_margin", "2025-10")):
            if (e_, k_, m_) in v:
                set_("q876", f, f"{e_}_{k_}_{m_}", float(v[(e_, k_, m_)]))
                if m_ != "2025-10":
                    rows.append(row(T, f"eia411:{e_}", k_, f"{m_}-01T00:00:00Z", v[(e_, k_, m_)], k_.split("_")[0], e_))
    wn = [e_ for e_ in es if (e_, "winter_capacity_margin", "2026-10") in v]; sm = [e_ for e_ in es if (e_, "summer_capacity_margin", "2027-06") in v]
    set_("q876", f, "regions_winter", int(len(wn))); set_("q876", f, "regions_summer", int(len(sm)))
    set_("q876", f, "thinnest_winter_2026", min(wn, key=lambda e_: (v[(e_, "winter_capacity_margin", "2026-10")], e_)))
    set_("q876", f, "thinnest_summer_2027", min(sm, key=lambda e_: (v[(e_, "summer_capacity_margin", "2027-06")], e_)))
    A["q876"]["sentence"] = (f"The West (WECC) has the thinnest projected capacity margin of the {f['regions_winter']} regions: "
                             f"{f['wecc_winter_capacity_margin_2026-10']:.1f}% for winter 2026/27 and {f['wecc_summer_capacity_margin_2027-06']:.1f}% for "
                             f"summer 2027, against {f['contiguous_u_s_winter_capacity_margin_2026-10']:.1f}% and "
                             f"{f['contiguous_u_s_summer_capacity_margin_2027-06']:.1f}% for the contiguous US (EIA-411).")
    assert f["thinnest_winter_2026"] == "wecc" and f["thinnest_summer_2027"] == "wecc"

    # ---------------- q877
    T = "ercot_transmission_projects"
    tp = read(T, usecols=["event_date", "status", "x_new_circuit_miles", "x_upgraded_circuit_miles", "x_kv"])
    tp = tp[tp.status != "cancelled"].copy(); tp["y"] = tp.event_date.astype(str).str[:4]
    tp["mi"] = pd.to_numeric(tp.x_new_circuit_miles, errors="coerce").fillna(0.0); tp["up"] = pd.to_numeric(tp.x_upgraded_circuit_miles, errors="coerce").fillna(0.0)
    tp["ehv"] = tp.x_kv.astype(str).str.replace(".0", "", regex=False).isin(["345", "765"])
    rows = []
    f = answer("q877", "How many miles of new transmission does ERCOT expect to finish in 2027, against 2026?",
               "", [], rows, [T],
               "ERCOT's transmission project list: new and upgraded circuit miles of projects not cancelled, by the year of their in-service date "
               "(actual if finished, else projected), 2025 to 2028, and the new miles at 345 or 765 kV.")
    for y in ("2025", "2026", "2027", "2028"):
        z = tp[tp.y == y]
        set_("q877", f, f"new_miles_{y}", float(z.mi.sum())); set_("q877", f, f"upgraded_miles_{y}", float(z.up.sum())); set_("q877", f, f"projects_{y}", int(len(z)))
        set_("q877", f, f"new_miles_345_765kv_{y}", float(z[z.ehv].mi.sum()))
        rows.append(row(T, "ercot:transmission", "new_circuit_miles", f"{y}-01-01T00:00:00Z", float(z.mi.sum()), "new", y))
        rows.append(row(T, "ercot:transmission", "upgraded_circuit_miles", f"{y}-01-01T00:00:00Z", float(z.up.sum()), "upgraded", y))
    set_("q877", f, "new_change_pct_2027", pc(f["new_miles_2027"], f["new_miles_2026"]))
    A["q877"]["sentence"] = (f"ERCOT's project list expects {f['new_miles_2027']:,.0f} miles of new circuits to enter service in 2027, "
                             f"{-f['new_change_pct_2027']:.0f}% fewer than 2026's {f['new_miles_2026']:,.0f}, then {f['new_miles_2028']:,.0f} in 2028; "
                             f"{f['upgraded_miles_2027']:,.0f} miles of old circuits are to be upgraded in 2027.")
    assert f["new_change_pct_2027"] < 0 < f["new_miles_2028"] - f["new_miles_2027"]

    # ---------------- q878
    T = "eia_gas_pipeline_projects"
    gp = read(T, usecols=["status", "x_year_in_service", "x_capacity_mmcfd", "x_demand_served"])
    gp = gp[~gp.status.isin(["cancelled", "denied", "cancelled/on hold"])].copy()
    gp["y"] = gp.x_year_in_service.astype(str).str.replace(".0", "", regex=False); gp["c"] = pd.to_numeric(gp.x_capacity_mmcfd, errors="coerce").fillna(0.0)
    gp["lng"] = gp.x_demand_served.astype(str).str.contains("LNG", regex=False)
    rows = []
    f = answer("q878", "How much new natural gas pipeline capacity is due to enter service in 2027, against 2026?",
               "", [], rows, [T],
               "EIA's natural gas pipeline projects: capacity (million cubic feet a day) of projects not cancelled or denied, by their year in service, "
               "2025 to 2028, and the part serving LNG export.")
    for y in ("2025", "2026", "2027", "2028"):
        z = gp[gp.y == y]
        set_("q878", f, f"capacity_mmcfd_{y}", float(z.c.sum())); set_("q878", f, f"projects_{y}", int(len(z))); set_("q878", f, f"lng_mmcfd_{y}", float(z[z.lng].c.sum()))
        rows.append(row(T, "eia:gas_pipelines", "capacity_mmcfd", f"{y}-01-01T00:00:00Z", float(z.c.sum()), "all", y))
        rows.append(row(T, "eia:gas_pipelines", "lng_capacity_mmcfd", f"{y}-01-01T00:00:00Z", float(z[z.lng].c.sum()), "lng", y))
    set_("q878", f, "change_pct_2027", pc(f["capacity_mmcfd_2027"], f["capacity_mmcfd_2026"]))
    yy = gp[gp.y.str.fullmatch(r"\d{4}") & (gp.y >= "2005") & (gp.y <= "2031")].groupby("y").c.sum()   # round Y44: every year in service, 2005 to 2031
    for y in range(2005, 2032):
        x_ = float(yy.get(str(y), 0.0)); set_("q878", f, f"year_mmcfd_{y}", x_)
        rows.append(row(T, "eia:gas_pipelines", "capacity_mmcfd_by_year_in_service", f"{y}-01-01T00:00:00Z", x_, "year", str(y)))
    set_("q878", f, "most_before_2027_at_least_2027", max(y for y in range(2005, 2027) if f[f"year_mmcfd_{y}"] >= f["year_mmcfd_2027"]))
    gs = gp[gp.y.isin(["2026", "2027"])].groupby(["y", "status"]).c.sum()   # round Y44: capacity by EIA's status
    for (y, st), x_ in gs.items():
        set_("q878", f, f"capacity_mmcfd_{y}_{st.replace(' ', '_')}", float(x_))
        rows.append(row(T, "eia:gas_pipelines", "capacity_mmcfd_by_status", f"{y}-01-01T00:00:00Z", float(x_), "status", f"{st} {y}"))
    A["q878"]["sentence"] = (f"Gas pipeline projects due in 2027 would add {f['capacity_mmcfd_2027'] / 1e3:.1f} billion cubic feet a day of capacity, "
                             f"{f['change_pct_2027']:.0f}% more than 2026's {f['capacity_mmcfd_2026'] / 1e3:.1f} billion; {f['lng_mmcfd_2027'] / 1e3:.1f} billion "
                             f"of it serves LNG export (EIA's list, projects not cancelled).")
    assert f["change_pct_2027"] > 50

    # ---------------- q879
    T = "frb_treasury_yields"
    ty = read(T, usecols=["entity", "ts_utc", "value"]); ty = ty[ty.value.notna()].copy(); ty["k"] = ty.entity.str.split(":").str[1]; ty["d"] = ty.ts_utc.str[:10]
    ty = ty.drop_duplicates(["k", "d"], keep="last"); v = {(a, b): c_ for a, b, c_ in zip(ty.k, ty.d, ty.value)}
    t10 = ty[ty.k == "tcm_10y"]
    last = t10.d.max(); same = t10[t10.d <= "2025" + last[4:]].d.max(); ye = t10[t10.d <= "2025-12-31"].d.max()
    rows = []
    f = answer("q879", "What does it cost to borrow for ten years at the end of 2026, the rate that power projects are priced against, against the end of 2025?",
               "", [], rows, [T],
               "The Federal Reserve's 10-year Treasury constant-maturity yield (percent), and the 2-year and 30-year beside it: the last day held, the "
               "last day held on or before the same date of 2025, and the last day of 2025.")
    set_("q879", f, "last_day", last); set_("q879", f, "same_day_2025", same); set_("q879", f, "year_end_2025_day", ye)
    for k_ in ("tcm_10y", "tcm_2y", "tcm_30y"):
        set_("q879", f, f"{k_}_last", float(v[(k_, last)])); set_("q879", f, f"{k_}_same_2025", float(v[(k_, same)])); set_("q879", f, f"{k_}_end_2025", float(v[(k_, ye)]))
    set_("q879", f, "tcm_10y_change_pts", float(v[("tcm_10y", last)] - v[("tcm_10y", same)]))
    mx = t10.sort_values(["value", "d"]).iloc[-1]
    set_("q879", f, "tcm_10y_max_since_2019", float(mx.value)); set_("q879", f, "tcm_10y_max_day", mx.d)
    for _, r in t10[t10.d >= "2025-01-01"].iterrows():
        rows.append(row(T, r.entity, "tcm_10y", r.ts_utc, r.value, "day", "10-year"))
    A["q879"]["sentence"] = (f"Ten-year US Treasuries yielded {f['tcm_10y_last']:.2f}% on 14 December 2026, {f['tcm_10y_change_pts']:.2f} points above the "
                             f"{f['tcm_10y_same_2025']:.2f}% of 12 December 2025 and the {f['tcm_10y_end_2025']:.2f}% at the end of 2025; the two-year yield "
                             f"rose from {f['tcm_2y_same_2025']:.2f}% to {f['tcm_2y_last']:.2f}%.")
    assert last == "2026-12-14" and same == "2025-12-12"

    # ---------------- q880
    T = "equity_fundamentals_quarterly"
    eq = read(T, usecols=["entity", "variable", "value", "vintage", "x_ticker", "x_period_start"])
    eq = eq[(eq.variable == "capex_3m_usd") & eq.value.notna() & eq.x_period_start.isin(["2025-07-01", "2026-07-01"])].copy()
    eq["y"] = eq.x_period_start.str[:4]; eq["vintage"] = eq.vintage.fillna("").astype(str)
    eq = eq[eq.vintage == eq.groupby(["entity", "y"]).vintage.transform("max")].drop_duplicates(["entity", "y"], keep="first")
    pv = eq.pivot(index="entity", columns="y", values="value").dropna(); tk = eq.drop_duplicates("entity", keep="last").set_index("entity").x_ticker
    rows = []
    f = answer("q880", "How much did the listed utilities spend on new plant and wires in the latest quarter held, against the same quarter a year before?",
               "", [], rows, [T],
               "In part: the table holds 237 listed energy companies, not only utilities, with no sector column, and few report a quarter beginning on "
               "the same day. SEC filings' capital spending in the quarter (capex_3m_usd, USD) beginning 1 July 2026 against the quarter beginning "
               "1 July 2025, the companies reporting both (the latest filing of each).")
    a, b = float(pv["2026"].sum()), float(pv["2025"].sum())
    set_("q880", f, "companies", int(len(pv))); set_("q880", f, "capex_q3_2026_usd", a); set_("q880", f, "capex_q3_2025_usd", b); set_("q880", f, "change_pct", pc(a, b))
    es = sorted(pv.index); top = max(es, key=lambda e_: (pv.loc[e_, "2026"], e_)); rise = max(es, key=lambda e_: (pv.loc[e_, "2026"] - pv.loc[e_, "2025"], e_))
    set_("q880", f, "top_ticker", tk[top]); set_("q880", f, "top_capex_2026", float(pv.loc[top, "2026"])); set_("q880", f, "top_capex_2025", float(pv.loc[top, "2025"]))
    set_("q880", f, "companies_up", int((pv["2026"] > pv["2025"]).sum()))
    set_("q880", f, "top_rise_ticker", tk[rise]); set_("q880", f, "top_rise_usd", float(pv.loc[rise, "2026"] - pv.loc[rise, "2025"]))
    for e_ in es:
        for y in ("2025", "2026"):
            rows.append(row(T, e_, "capex_3m_usd", f"{y}-07-01T00:00:00Z", pv.loc[e_, y], "company", f"{tk[e_]} {y}"))
    A["q880"]["sentence"] = (f"In part (the table holds listed energy companies, not only utilities, and only {f['companies']} report quarters beginning 1 July in both "
                             f"years): those {f['companies']} spent ${a / 1e9:.2f} billion on new plant in the quarter from 1 July 2026, {f['change_pct']:.0f}% "
                             f"more than the ${b / 1e9:.2f} billion of a year before; {f['top_ticker']} spent the most, ${f['top_capex_2026'] / 1e9:.2f} billion.")
    assert f["top_ticker"] == "DVN" and f["companies"] == 7

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_at.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAT.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
