"""Chain 920, Part AR, route 2: the headline figures of q821 to q840 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAR.json).

Written from questions_ar.md and the tables' shapes and parts (runs/c920/shapes_ar1.txt and shapes_ar2.txt, read after the questions
were committed) before route 1's code was written, as rounds Y19 to Y41 asked:
- Each figure is defined on its own; every series is matched to the header's own name for it; no total row is summed with its parts.
- A superlative is taken over the whole table; part of a year is set only against the same part of other years.
- Every part column of a table was listed whole before a figure was defined, and the months each year holds before a span of years.
- A comparison of months gives the figure per day beside the total when they differ in length.
- Since round Y41: "this December" is set against the same calendar days of December 2025, and the last day held is named.
Answered in part, each by name, where the table does not hold what the question asks:
- q823: the weekly table holds no distillate series: exports of all petroleum products (EIA's WRPEXUS2), the weeks ending in
  November 2026 against those ending in November 2025.
- q824: eia930_all_demand holds 26 August to 15 December 2026 only: no December 2025. The first fifteen days of December 2026
  are set against the first fifteen days of November 2026, hour for hour (UTC).
- q825: the table holds no floor (reserve) price: the settlement price, the allowances offered and sold, at the current
  auction of November 2026 against that of November 2025.
- q826: the credits' volume is the series CARB names credit_volume, beside the Type 1 weekly average price, both from
  21 October 2019; 2026 is the weeks dated 1 January to 9 November, against the same span of 2025.
- q827: the IMF table holds no US gas price: Europe's (Natural gas, EU) and Asia's (LNG, Asia), November 2026 against
  November 2025.
- q828: the monthly table holds two grids, CAISO and SPP.
- q829: balancing authorities only (x_level ba); a pair counts in a November when both its sides reported at least 95% of the
  month's hours (x_hours_both).
- q831: CAISO's evening is 16:00 to 21:00 Pacific; a battery's discharge is the positive part of batteries_mw (five-minute MW),
  in MWh; 1 to 15 December Pacific, each year.
- q832: EIA-930's battery series is held for ERCOT, ISO New England, MISO, SPP and the lower 48 only (no California).
  1 to 14 December UTC, the hours held in both years only; discharge is the sum of the positive hours. SPP's series begins
  after December 2025.
- q834: CAISO's generation rows miss days in 2026 (its curtailment rows do not): the share of output curtailed is taken over
  the days holding both, each year (round Y42's investors found the share could not be right as first counted).
- q835: the outage table holds CAISO and SPP: SPP's own footprint (spp:SPP) is compared, its western part (spp:SWPW, from
  April 2026) given apart. 1 to 14 December UTC, each year.
- q836: the seven ISO grids, balancing-authority level, unscreened hours; the miss is the mean of |forecast less demand| over
  demand, 1 to 14 December UTC, each year.
- q837: carbon_intensity_hourly ends 29 November 2026: no December. 1 to 29 November UTC, 2026 against 2025, the intensity of
  the power used (intensity_demand).
- q838: ERCOT replaced its ORDC price adders with real-time co-optimisation on 5 December 2025: in 2025 the adder in the
  energy price is RTORPA plus RTORDPA (to 4 December) or RTRDPA (from 5 December); in 2026 RTRDPA alone. Hour by hour,
  1 January to the last hour held (Central), against the same span of 2025.
- q839: CAISO's expanded system region (AS_CAISO_EXP), which carries the prices (the system region AS_CAISO is 0 in nearly
  every hour, as the method note says), day-ahead, 1 January to 15 December Pacific, each year.
- q840: weather_obs_hourly begins 21 September 2026: no December 2025. 1 to 15 December 2026 against 1 to 15 November 2026.

Usage: python count_csv_ar.py [--only q821,q825,...]   Writes count_check_ar.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last run's cache (runs/c920/count_ar_cache.json).
"""
import collections, csv, datetime, json, os, statistics, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_ar_cache.json"
csv.field_size_limit(10 ** 9)
R2 = {}
CT = ZoneInfo("America/Chicago")
PT = ZoneInfo("America/Los_Angeles")
ISO7 = ["CISO", "ERCO", "ISNE", "MISO", "NYIS", "PJM", "SWPP"]


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def utc(s):
    return datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)


# ---------------- AR1
def q821():
    v = {}
    for r in rows("eia_product_spot_prices"):
        if r["entity"] == "eia:EER_EPJK_PF4_RGC_DPG" and r["value"] != "":
            v[r["ts_utc"][:10]] = float(r["value"])
    last = max(v); md = last[5:]
    put("q821", "last_day", last)
    put("q821", "first_day", min(v))
    ys = sorted({int(d[:4]) for d in v})
    mean = {}
    for y in ys:
        ds = [d for d in v if d[:4] == str(y) and "12-01" <= d[5:] <= md]
        if ds:
            mean[y] = statistics.mean(v[d] for d in ds)
            put("q821", f"mean_{y}", mean[y]); put("q821", f"days_{y}", len(ds))
    put("q821", "change_pct_2026_vs_2025", 100 * (mean[2026] / mean[2025] - 1))
    put("q821", "rank_2026_dearest", sorted(mean, key=lambda y: -mean[y]).index(2026) + 1); put("q821", "years", len(mean))
    put("q821", "second_dearest_year", sorted(mean, key=lambda y: -mean[y])[1])
    put("q821", "last_price", v[last])


def q822():
    v = {}
    for r in rows("cftc_cot_positions"):
        if r["entity"] == "cftc:023651" and r["value"] != "":
            v[(r["variable"], r["ts_utc"][:10])] = float(r["value"])
    ds = sorted({d for _, d in v})
    put("q822", "last_report", ds[-1])
    for y in range(2015, 2027):
        dec = [d for d in ds if d[:7] == f"{y}-12"]
        if not dec:
            continue
        d = dec[0]
        put("q822", f"first_dec_report_{y}", d)
        for k in ("managed_money_net", "managed_money_long", "managed_money_short", "open_interest"):
            put("q822", f"{k}_{y}", v[(k, d)])
        put("q822", f"net_pct_oi_{y}", 100 * v[("managed_money_net", d)] / v[("open_interest", d)])
    ys = [y for y in range(2015, 2027) if f"managed_money_net_{y}" in R2["q822"]]
    put("q822", "years", len(ys))
    od = sorted(ys, key=lambda y: -R2["q822"][f"managed_money_net_{y}"])
    put("q822", "rank_2026_most_long", od.index(2026) + 1)
    put("q822", "years_net_long", sum(R2["q822"][f"managed_money_net_{y}"] > 0 for y in ys))


def q823():
    v = collections.defaultdict(list)
    for r in rows("eia_petroleum_trade_weekly"):
        if r["entity"] in ("eia:WRPEXUS2", "eia:WTTEXUS2", "eia:WCREXUS2") and r["value"] != "" and r["ts_utc"][5:7] == "11":
            v[(r["entity"].split(":")[1], r["ts_utc"][:4])].append(float(r["value"]))
    for e in ("WRPEXUS2", "WTTEXUS2", "WCREXUS2"):
        for y in ("2025", "2026"):
            put("q823", f"{e}_nov_{y}_kbd", statistics.mean(v[(e, y)])); put("q823", f"{e}_nov_{y}_weeks", len(v[(e, y)]))
    put("q823", "products_change_pct", 100 * (R2["q823"]["WRPEXUS2_nov_2026_kbd"] / R2["q823"]["WRPEXUS2_nov_2025_kbd"] - 1))
    ys = sorted({y for e, y in v if e == "WRPEXUS2"})
    m = {y: statistics.mean(v[("WRPEXUS2", y)]) for y in ys}
    put("q823", "products_top_nov_year", max(ys, key=lambda y: (m[y], y))); put("q823", "products_nov_years", len(ys))


def q824():
    v = collections.defaultdict(dict)
    for r in rows("eia930_all_demand"):
        if r["variable"] == "demand_mw" and r["value"] != "":
            v[r["entity"].split(":")[1]][r["ts_utc"]] = float(r["value"])
    put("q824", "last_hour", max(max(x) for x in v.values()))
    for b in sorted(v):
        dec = [v[b][t] for t in v[b] if "2026-12-01" <= t[:10] <= "2026-12-15"]
        nov = [v[b][t] for t in v[b] if "2026-11-01" <= t[:10] <= "2026-11-15"]
        put("q824", f"{b}_dec_hours", len(dec)); put("q824", f"{b}_nov_hours", len(nov))
        put("q824", f"{b}_dec_mean_mw", statistics.mean(dec)); put("q824", f"{b}_nov_mean_mw", statistics.mean(nov))
        put("q824", f"{b}_change_pct", 100 * (statistics.mean(dec) / statistics.mean(nov) - 1))
        put("q824", f"{b}_dec_peak_mw", max(dec))
    iso = [b for b in v if b != "US48"]
    put("q824", "top_rise", max(iso, key=lambda b: (R2["q824"][f"{b}_change_pct"], b)))
    put("q824", "least_rise", min(iso, key=lambda b: (R2["q824"][f"{b}_change_pct"], b)))


def q825():
    v = {}; node = {}
    for r in rows("carb_auction_allowance_prices"):
        if r["entity"] == "carb:current_auction" and r["value"] != "":
            v[(r["variable"], r["ts_utc"][:7])] = float(r["value"]); node[r["ts_utc"][:7]] = r["node"]
    ms = sorted({m for _, m in v})
    put("q825", "last_auction", ms[-1]); put("q825", "last_auction_name", node[ms[-1]]); put("q825", "auctions", len(ms))
    for m in ("2025-11", "2026-11"):
        for k in ("settlement_price", "allowances_offered", "allowances_sold"):
            put("q825", f"{k}_{m}", v[(k, m)])
        put("q825", f"sold_pct_{m}", 100 * v[("allowances_sold", m)] / v[("allowances_offered", m)])
    hi = max(ms, key=lambda m: (v[("settlement_price", m)], m))
    put("q825", "top_price_auction", hi); put("q825", "top_price", v[("settlement_price", hi)])
    put("q825", "auctions_undersold", sum(v[("allowances_sold", m)] < v[("allowances_offered", m)] for m in ms))


def q826():
    v = collections.defaultdict(dict)
    for r in rows("carb_lcfs_credit_prices"):
        if r["value"] != "":
            v[r["variable"]][r["ts_utc"][:10]] = float(r["value"])
    last = max(v["credit_volume"]); md = last[5:]
    put("q826", "last_week", last)
    for y in range(2020, 2027):
        ws = [d for d in v["credit_volume"] if d[:4] == str(y) and d[5:] <= md]
        vol = sum(v["credit_volume"][d] for d in ws)
        pw = [d for d in ws if d in v["credit_price_type1_weekly_avg"]]
        put("q826", f"volume_{y}", vol); put("q826", f"weeks_{y}", len(ws))
        put("q826", f"vw_price_{y}", sum(v["credit_price_type1_weekly_avg"][d] * v["credit_volume"][d] for d in pw)
            / sum(v["credit_volume"][d] for d in pw))
    put("q826", "volume_change_pct", 100 * (R2["q826"]["volume_2026"] / R2["q826"]["volume_2025"] - 1))
    put("q826", "price_change_pct", 100 * (R2["q826"]["vw_price_2026"] / R2["q826"]["vw_price_2025"] - 1))


def q827():
    v = {}
    for r in rows("imf_commodity_prices"):
        if r["entity"] in ("imf:PCPS:PNGASEU", "imf:PCPS:PNGASJP") and r["value"] != "":
            v[(r["entity"].split(":")[2], r["ts_utc"][:7])] = float(r["value"])
    put("q827", "last_month", max(m for _, m in v))
    for e in ("PNGASEU", "PNGASJP"):
        for m in ("2025-11", "2026-11"):
            put("q827", f"{e}_{m}", v[(e, m)])
        put("q827", f"{e}_change_pct", 100 * (v[(e, "2026-11")] / v[(e, "2025-11")] - 1))
        lo = min((m for x, m in v if x == e), key=lambda m: (v[(e, m)], m)); put("q827", f"{e}_low_month", lo)
        hi = max((m for x, m in v if x == e), key=lambda m: (v[(e, m)], m)); put("q827", f"{e}_top_month", hi); put("q827", f"{e}_top", v[(e, hi)])
        put("q827", f"{e}_rank_2026_11", sorted((m for x, m in v if x == e), key=lambda m: -v[(e, m)]).index("2026-11") + 1)
    put("q827", "asia_over_eu_2026_11", v[("PNGASJP", "2026-11")] - v[("PNGASEU", "2026-11")])


# ---------------- AR2
def q828():
    v = {}
    for r in rows("iso_curtailment_monthly"):
        if r["variable"] in ("curtailed_wind_mwh", "curtailed_solar_mwh") and r["value"] != "":
            v[(r["entity"], r["variable"], r["ts_utc"][:7])] = float(r["value"])
    for e in ("caiso:ISO", "spp:SPP"):
        k = e.split(":")[0]
        for y in (2025, 2026):
            ms = [f"{y}-{m:02d}" for m in range(1, 12)]
            put("q828", f"{k}_months_{y}", sum((e, "curtailed_wind_mwh", m) in v and (e, "curtailed_solar_mwh", m) in v for m in ms))
            for fu in ("wind", "solar"):
                put("q828", f"{k}_{fu}_{y}_mwh", sum(v.get((e, f"curtailed_{fu}_mwh", m), 0.0) for m in ms))
            put("q828", f"{k}_both_{y}_mwh", R2["q828"][f"{k}_wind_{y}_mwh"] + R2["q828"][f"{k}_solar_{y}_mwh"])
        put("q828", f"{k}_change_pct", 100 * (R2["q828"][f"{k}_both_2026_mwh"] / R2["q828"][f"{k}_both_2025_mwh"] - 1))
    put("q828", "top_2026", max(("caiso", "spp"), key=lambda k: R2["q828"][f"{k}_both_2026_mwh"]))


def q829():
    v = {}; dr = {}
    for r in rows("interchange_pair_monthly"):
        if r["x_level"] == "ba" and r["ts_utc"][:7] in ("2025-11", "2026-11") and r["value"] != "" and int(r["x_hours_both"] or 0) >= 684:
            v[(r["entity"].split(":")[1], r["ts_utc"][:4])] = float(r["value"]); dr[(r["entity"].split(":")[1], r["ts_utc"][:4])] = r["x_direction"]
    for y in ("2025", "2026"):
        ps = [p for p, yy in v if yy == y]
        put("q829", f"pairs_{y}", len(ps))
        top = max(ps, key=lambda p: (abs(v[(p, y)]), p))
        put("q829", f"top_{y}", top); put("q829", f"top_{y}_mwh", v[(top, y)])
        od = sorted(ps, key=lambda p: (-abs(v[(p, y)]), p))
        put("q829", f"second_{y}", od[1]); put("q829", f"second_{y}_mwh", v[(od[1], y)])
    t = R2["q829"]["top_2026"]
    put("q829", "top_2026_in_2025_mwh", v.get((t, "2025"), 0.0))
    put("q829", "top_2026_direction", dr[(t, "2026")])


def q830():
    s = collections.defaultdict(float); n = collections.Counter(); mo = collections.defaultdict(float)
    for r in rows("ercot_zone_load_hourly"):
        if r["value"] == "" or r["ts_utc"][:4] not in ("2024", "2025", "2026"):
            continue
        lt = utc(r["ts_utc"]).astimezone(CT)
        if lt.year in (2025, 2026) and lt.month <= 11:
            k = (r["entity"].split(":")[1], lt.year); s[k] += float(r["value"]); n[k] += 1
            mo[(r["entity"].split(":")[1], lt.year, lt.month)] += float(r["value"])
    zs = sorted({z for z, _ in s})
    for z in zs:
        put("q830", f"{z}_hours_2025", n[(z, 2025)]); put("q830", f"{z}_hours_2026", n[(z, 2026)])
        put("q830", f"{z}_twh_2025", s[(z, 2025)] / 1e6); put("q830", f"{z}_twh_2026", s[(z, 2026)] / 1e6)
        put("q830", f"{z}_change_twh", (s[(z, 2026)] - s[(z, 2025)]) / 1e6)
        put("q830", f"{z}_change_pct", 100 * (s[(z, 2026)] / s[(z, 2025)] - 1))
    zz = [z for z in zs if z != "system"]
    put("q830", "top_twh", max(zz, key=lambda z: (R2["q830"][f"{z}_change_twh"], z)))
    put("q830", "top_pct", max(zz, key=lambda z: (R2["q830"][f"{z}_change_pct"], z)))
    put("q830", "zones_down", sum(R2["q830"][f"{z}_change_twh"] < 0 for z in zz))
    put("q830", "top_twh_share_of_system_growth_pct", 100 * R2["q830"][f"{R2['q830']['top_twh']}_change_twh"] / R2["q830"]["system_change_twh"])
    # round Y42 (Y34's charts): each zone's month, 2026 against 2025, Central time
    for z in zs:
        for m in range(1, 12):
            put("q830", f"{z}_m{m:02d}_twh_2025", mo[(z, 2025, m)] / 1e6); put("q830", f"{z}_m{m:02d}_twh_2026", mo[(z, 2026, m)] / 1e6)
            put("q830", f"{z}_m{m:02d}_change_pct", 100 * (mo[(z, 2026, m)] / mo[(z, 2025, m)] - 1))


# ---------------- AR3
def q831():
    dis = collections.defaultdict(float); mx = collections.defaultdict(float); n = collections.Counter(); last = ""
    for r in rows("caiso_battery_storage"):
        if r["variable"] != "batteries_mw" or r["value"] == "":
            continue
        last = max(last, r["ts_utc"])
        if r["ts_utc"][5:7] != "12":
            continue
        lt = utc(r["ts_utc"]).astimezone(PT)
        if lt.month == 12 and 1 <= lt.day <= 15 and 16 <= lt.hour < 21:
            x = float(r["value"]); y = lt.year
            dis[y] += max(x, 0.0) * 5 / 60; mx[y] = max(mx[y], x); n[y] += 1
    put("q831", "last_interval", last)
    for y in (2025, 2026):
        put("q831", f"evening_discharge_mwh_{y}", dis[y]); put("q831", f"evening_max_mw_{y}", mx[y]); put("q831", f"intervals_{y}", n[y])
    put("q831", "change_pct", 100 * (dis[2026] / dis[2025] - 1))


def q832():
    d = collections.defaultdict(float); net = collections.defaultdict(float); n = collections.Counter(); h = {}
    for r in rows("eia930_all_storage"):
        if r["value"] != "" and r["ts_utc"][5:10] >= "12-01" and r["ts_utc"][5:10] <= "12-14" and r["ts_utc"][:4] in ("2025", "2026"):
            h[(r["entity"].split(":")[1], r["ts_utc"][:4], r["ts_utc"][5:13])] = float(r["value"])
    for (b, y, t), x in h.items():
        if (b, "2025", t) in h and (b, "2026", t) in h:
            k = (b, y); d[k] += max(x, 0.0); net[k] += x; n[k] += 1
        put("q832", f"{b}_negative_hours_{y}", R2.get("q832", {}).get(f"{b}_negative_hours_{y}", 0) + (x < 0))
    bs = sorted({b for b, _ in d})
    put("q832", "grids_in_both", ",".join(bs))
    for b in bs:
        for y in ("2025", "2026"):
            put("q832", f"{b}_discharge_mwh_{y}", d[(b, y)]); put("q832", f"{b}_net_mwh_{y}", net[(b, y)]); put("q832", f"{b}_hours_{y}", n[(b, y)])
        put("q832", f"{b}_change_pct", 100 * (d[(b, "2026")] / d[(b, "2025")] - 1))
    g = [b for b in bs if b != "US48"]
    put("q832", "top_2026", max(g, key=lambda b: (d[(b, "2026")], b)))
    put("q832", "top_2026_share_us48_pct", 100 * d[(R2["q832"]["top_2026"], "2026")] / d[("US48", "2026")])


def q833():
    v = {}
    for r in rows("spp_curtailment_daily"):
        if r["value"] != "" and r["ts_utc"][5:7] == "12" and "01" <= r["ts_utc"][8:10] <= "15":
            v[(r["entity"].split(":")[1], r["variable"], r["ts_utc"][:10])] = float(r["value"])
    for e in ("SPP", "SWPW"):
        for y in ("2025", "2026"):
            ds = sorted({d for x, k, d in v if x == e and d[:4] == y and k == "curtailed_wind_mwh"})
            put("q833", f"{e}_days_{y}", len(ds))
            for fu in ("wind", "solar"):
                put("q833", f"{e}_{fu}_{y}_mwh", sum(v[(e, f"curtailed_{fu}_mwh", d)] for d in ds))
    put("q833", "SPP_wind_change_pct", 100 * (R2["q833"]["SPP_wind_2026_mwh"] / R2["q833"]["SPP_wind_2025_mwh"] - 1))
    # round Y42 (Y33's charts): each day's wind curtailed, 1 to 15 December, 2025 and 2026
    for (e, k, d), x in v.items():
        if e == "SPP" and k == "curtailed_wind_mwh":
            put("q833", f"SPP_wind_day_{d}", x)
    yrs = {}
    for r in rows("spp_curtailment_daily"):
        if r["entity"] == "spp:SPP" and r["variable"] == "curtailed_wind_mwh" and r["value"] != "" and r["ts_utc"][5:7] == "12" and "01" <= r["ts_utc"][8:10] <= "15":
            yrs[r["ts_utc"][:4]] = yrs.get(r["ts_utc"][:4], 0.0) + float(r["value"])
    put("q833", "years", len(yrs)); put("q833", "top_year", max(yrs, key=lambda y: (yrs[y], y)))
    for y in yrs:
        put("q833", f"SPP_wind_1_to_15_dec_{y}_mwh", yrs[y])
    put("q833", "rank_2026", sorted(yrs, key=lambda y: -yrs[y]).index("2026") + 1)


def q834():
    v = collections.defaultdict(dict)
    for r in rows("caiso_curtailment_daily"):
        if r["value"] != "" and r["variable"] in ("curtailed_solar_mwh", "curtailed_wind_mwh", "solar_generation_mwh", "wind_generation_mwh"):
            v[r["variable"]][r["ts_utc"][:10]] = float(r["value"])
    last = max(v["curtailed_solar_mwh"]); md = last[5:]
    put("q834", "last_day", last)
    for y in ("2025", "2026"):
        for span, lo in (("ytd", "01-01"), ("dec", "12-01")):
            ds = [d for d in v["curtailed_solar_mwh"] if d[:4] == y and lo <= d[5:] <= md]
            put("q834", f"days_{span}_{y}", len(ds))
            c = sum(v["curtailed_solar_mwh"][d] + v["curtailed_wind_mwh"].get(d, 0.0) for d in ds)
            put("q834", f"curtailed_{span}_{y}_mwh", c)
            if span == "ytd":
                # round Y42: 2026's generation rows miss 89 of the days its curtailment holds; the share is taken over the days
                # that hold both curtailment and generation (solar and wind), each year
                db = [d for d in ds if d in v["solar_generation_mwh"] and d in v["wind_generation_mwh"] and d in v["curtailed_wind_mwh"]]
                cb = sum(v["curtailed_solar_mwh"][d] + v["curtailed_wind_mwh"][d] for d in db)
                g = sum(v["solar_generation_mwh"][d] + v["wind_generation_mwh"][d] for d in db)
                put("q834", f"days_with_generation_ytd_{y}", len(db))
                put("q834", f"share_of_output_ytd_{y}_pct", 100 * cb / (cb + g))
    put("q834", "ytd_change_pct", 100 * (R2["q834"]["curtailed_ytd_2026_mwh"] / R2["q834"]["curtailed_ytd_2025_mwh"] - 1))
    put("q834", "dec_share_of_ytd_2026_pct", 100 * R2["q834"]["curtailed_dec_2026_mwh"] / R2["q834"]["curtailed_ytd_2026_mwh"])


def q835():
    v = collections.defaultdict(list); f = collections.defaultdict(float)
    for r in rows("generation_outages_hourly"):
        if r["value"] == "" or r["ts_utc"][5:7] != "12" or not ("01" <= r["ts_utc"][8:10] <= "14") or r["ts_utc"][:4] not in ("2025", "2026"):
            continue
        e = r["entity"].split(":")[1]
        if r["variable"] == "outage_mw_total":
            v[(e, r["ts_utc"][:4])].append(float(r["value"]))
        elif e == "SPP" and r["variable"] not in ("outage_mw_forced", "outage_mw_planned"):
            f[(r["variable"][10:], r["ts_utc"][:4])] += float(r["value"])
    for e in ("ISO", "SPP", "SWPW"):
        for y in ("2025", "2026"):
            if v[(e, y)]:
                put("q835", f"{e}_mean_mw_{y}", statistics.mean(v[(e, y)])); put("q835", f"{e}_max_mw_{y}", max(v[(e, y)]))
                put("q835", f"{e}_hours_{y}", len(v[(e, y)]))
    for e in ("ISO", "SPP"):
        put("q835", f"{e}_change_pct", 100 * (statistics.mean(v[(e, "2026")]) / statistics.mean(v[(e, "2025")]) - 1))
    fu = sorted({k for k, _ in f})
    put("q835", "SPP_top_fuel_2026", max(fu, key=lambda k: (f[(k, "2026")], k)))
    for k in fu:
        put("q835", f"SPP_{k}_mean_mw_2026", f[(k, "2026")] / len(v[("SPP", "2026")]))
        put("q835", f"SPP_{k}_mean_mw_2025", f[(k, "2025")] / len(v[("SPP", "2025")]))


def q836():
    e = collections.defaultdict(list)
    for r in rows("eia930_forecast_error_hourly"):
        if r["x_level"] != "ba" or r["x_screened"] != "0" or r["ts_utc"][5:7] != "12" or r["ts_utc"][:4] not in ("2025", "2026"):
            continue
        if not ("01" <= r["ts_utc"][8:10] <= "14"):
            continue
        b = r["entity"].split(":")[1]
        if b in ISO7 and float(r["x_demand_mw"]) > 0:
            e[(b, r["ts_utc"][:4])].append(abs(float(r["value"])) / float(r["x_demand_mw"]))
    for b in ISO7:
        for y in ("2025", "2026"):
            put("q836", f"{b}_mape_{y}", 100 * statistics.mean(e[(b, y)])); put("q836", f"{b}_hours_{y}", len(e[(b, y)]))
    put("q836", "top_2026", max(ISO7, key=lambda b: (R2["q836"][f"{b}_mape_2026"], b)))
    put("q836", "least_2026", min(ISO7, key=lambda b: (R2["q836"][f"{b}_mape_2026"], b)))
    put("q836", "worse_than_2025", sum(R2["q836"][f"{b}_mape_2026"] > R2["q836"][f"{b}_mape_2025"] for b in ISO7))


def q837():
    v = collections.defaultdict(list); last = ""
    for r in rows("carbon_intensity_hourly"):
        if r["variable"] != "intensity_demand" or r["value"] == "":
            continue
        last = max(last, r["ts_utc"])
        if r["ts_utc"][5:7] == "11" and r["ts_utc"][8:10] <= "29" and r["ts_utc"][:4] in ("2025", "2026"):
            v[(r["entity"].split(":")[1], r["ts_utc"][:4])].append(float(r["value"]))
    put("q837", "last_hour", last)
    bs = sorted({b for b, _ in v})
    for b in bs:
        for y in ("2025", "2026"):
            put("q837", f"{b}_kg_{y}", statistics.mean(v[(b, y)])); put("q837", f"{b}_hours_{y}", len(v[(b, y)]))
        put("q837", f"{b}_change_pct", 100 * (statistics.mean(v[(b, "2026")]) / statistics.mean(v[(b, "2025")]) - 1))
    g = [b for b in bs if b != "US48"]
    put("q837", "cleanest_2026", min(g, key=lambda b: (R2["q837"][f"{b}_kg_2026"], b)))
    put("q837", "dirtiest_2026", max(g, key=lambda b: (R2["q837"][f"{b}_kg_2026"], b)))


def q838():
    a = collections.defaultdict(float); n = {}; last = ""
    for r in rows("ercot_rtm_price_adders"):
        if r["variable"] not in ("rtorpa_mean", "rtordpa_mean", "rtrdpa_mean") or r["value"] == "":
            continue
        if r["ts_utc"][:4] not in ("2024", "2025", "2026"):
            continue
        lt = utc(r["ts_utc"]).astimezone(CT)
        k = (lt.year, lt.strftime("%m-%d %H"), lt.fold)
        a[k] += float(r["value"])
        if lt.year == 2026:
            last = max(last, lt.strftime("%m-%d %H"))
    put("q838", "last_hour_central_2026", last)
    for y in (2025, 2026):
        hs = [k for k in a if k[0] == y and k[1] <= last]
        put("q838", f"hours_{y}", len(hs)); put("q838", f"mean_adder_{y}", statistics.mean(a[k] for k in hs))
        put("q838", f"hours_above_zero_{y}", sum(a[k] > 0 for k in hs)); put("q838", f"max_adder_{y}", max(a[k] for k in hs))
        put("q838", f"hours_at_or_above_100_{y}", sum(a[k] >= 100 for k in hs))
    hs = [k for k in a if k[0] == 2025 and k[1] < "12-05"]
    put("q838", "mean_adder_2025_to_4_december", statistics.mean(a[k] for k in hs))


def q839():
    v = collections.defaultdict(list)
    for r in rows("caiso_as_prices"):
        if r["entity"] != "caiso:AS_CAISO_EXP" or r["value"] == "" or r["ts_utc"][:4] not in ("2024", "2025", "2026"):
            continue
        lt = utc(r["ts_utc"]).astimezone(PT)
        if lt.year in (2025, 2026) and lt.strftime("%m-%d") <= "12-15":
            v[(r["variable"][-2:], lt.year)].append(float(r["value"]))
    for k in ("ru", "rd", "sr", "nr"):
        for y in (2025, 2026):
            put("q839", f"{k}_mean_{y}", statistics.mean(v[(k, y)])); put("q839", f"{k}_hours_{y}", len(v[(k, y)]))
        if statistics.mean(v[(k, 2025)]) > 0:
            put("q839", f"{k}_change_pct", 100 * (statistics.mean(v[(k, 2026)]) / statistics.mean(v[(k, 2025)]) - 1))


def q840():
    v = collections.defaultdict(list)
    for r in rows("weather_obs_hourly"):
        if r["variable"] == "temperature_f" and r["value"] != "":
            d = r["ts_utc"][:10]
            if "2026-12-01" <= d <= "2026-12-15":
                v[(r["entity"].split(":")[1], r["node"], "dec")].append((float(r["value"]), r["ts_utc"]))
            elif "2026-11-01" <= d <= "2026-11-15":
                v[(r["entity"].split(":")[1], r["node"], "nov")].append((float(r["value"]), r["ts_utc"]))
    ss = sorted({(s, g) for s, g, _ in v})
    for s, g in ss:
        lo = min(v[(s, g, "dec")]); put("q840", f"{s}_grid", g)
        put("q840", f"{s}_dec_min_f", lo[0]); put("q840", f"{s}_dec_min_hour", min(t for x, t in v[(s, g, "dec")] if x == lo[0]))
        put("q840", f"{s}_nov_min_f", min(v[(s, g, "nov")])[0])
        put("q840", f"{s}_dec_hours", len(v[(s, g, "dec")]))
    put("q840", "coldest_station", min((s for s, _ in ss), key=lambda s: (R2["q840"][f"{s}_dec_min_f"], s)))
    put("q840", "mildest_station", max((s for s, _ in ss), key=lambda s: (R2["q840"][f"{s}_dec_min_f"], s)))


ALL = {f"q{k}": globals()[f"q{k}"] for k in range(821, 841)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))   # after each question, so a failure keeps the ones before it

    p = os.path.join(HERE, "answersAR.json")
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
    open(os.path.join(HERE, "count_check_ar.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
