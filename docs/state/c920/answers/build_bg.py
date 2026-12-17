"""Chain 920, Part BG, route 1: answer the twenty questions of questions_bg.md (q1121 to q1140) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1121.csv to q1140.csv,
their .py and .do files, and answersBG.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bg.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1121, 1141)]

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

    def S(d, cols):
        """the columns as strings, missing as ''."""
        for c in cols:
            d[c] = d[c].astype(str).replace("nan", "")
        return d

    def num(s):
        return pd.to_numeric(s, errors="coerce")

    def ordn(n):
        return f"{n}" + ("th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th"))

    def ct(s):
        return pd.to_datetime(s, utc=True).dt.tz_convert("America/Chicago").dt.strftime("%Y-%m-%d %H:%M")

    def first_max(dct):
        """the key with the highest value, ties to the earliest key, as route 2 takes them."""
        return sorted(dct, key=lambda k: (-dct[k], k))[0]

    MONTH = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    ISO_BA = {"CISO": "CAISO", "ERCO": "ERCOT", "PJM": "PJM", "MISO": "MISO", "NYIS": "NYISO", "ISNE": "ISO-NE", "SWPP": "SPP"}
    COOL = {"RI": "tower", "RN": "tower", "RF": "tower", "ON": "once_through", "OC": "once_through", "RC": "pond", "DC": "dry",
            "HRI": "hybrid", "HT": "hybrid", "OT": "other"}
    EIA860 = ("Answered for EIA-860's data year 2025 (the annual read in October 2026), not a list of October 2026: "
              "EIA-860's lists held are its annual for 2025. ")

    # ================= BG1. The grid in winter's hours
    # ---------------- q1121
    T = "ercot_grid_notices"
    d = S(read(T, usecols=["event_date", "event_type", "x_counts"]), ["event_date", "event_type", "x_counts"])
    d = d[(d.x_counts == "yes") & (d.event_date.str[:10] >= "2011-02-01") & (d.event_date.str[:10] <= "2026-10-14")].copy()
    d["day"] = d.event_date.str[:10]; d["mm"] = d.day.str[5:7]
    dm = d.groupby("mm").day.nunique()
    rows = []
    f = answer("q1121", "In which months of the year has Texas's grid called on its customers to save power, or declared an emergency, in the notices held from February 2011 to 14 October 2026: winter or summer?", "", [], rows, [T],
               "ERCOT's grid notices as the ERW reads them from ERCOT's news releases (2010 on) and the control room's messages (the last six months): the notices that are a system-wide call "
               "on supply or demand (energy emergency levels, rotating outages, conservation appeals and notices, Power and Weather Watches, an operating condition notice for extreme weather, "
               "and the update ending an emergency). A day is counted once however many notices it holds; months of the year. The releases name only the notices ERCOT announced to the press, "
               "so the earlier years hold fewer of the control room's notices than 2026.")
    set_("q1121", f, "days", int(d.day.nunique())); set_("q1121", f, "notice_rows", int(len(d)))
    for i in range(1, 13):
        m = f"{i:02d}"
        set_("q1121", f, f"days_month_{m}", int(dm.get(m, 0)))
        rows.append(row(T, "ercot:notices", "days with a notice", f"2011-{m}-01T00:00:00Z", dm.get(m, 0), "days with a notice, by month of the year, February 2011 to 14 October 2026", MONTH[i - 1]))
    set_("q1121", f, "days_winter_dec_feb", int(sum(dm.get(m, 0) for m in ("12", "01", "02"))))
    set_("q1121", f, "days_summer_jun_sep", int(sum(dm.get(m, 0) for m in ("06", "07", "08", "09"))))
    set_("q1121", f, "top_month", first_max({m: int(v) for m, v in dm.items()}))
    set_("q1121", f, "years_with_days", int(d.day.str[:4].nunique()))
    set_("q1121", f, "days_2021", int(d[d.day.str[:4] == "2021"].day.nunique())); set_("q1121", f, "days_2026", int(d[d.day.str[:4] == "2026"].day.nunique()))
    for k, v in d.event_type.value_counts().items():
        set_("q1121", f, f"rows_{k}", int(v))
    A["q1121"]["sentence"] = (f"Texas's grid called on its customers or declared an emergency on {f['days']} days in the notices held from February 2011 to 14 October 2026: "
                              f"{f['days_summer_jun_sep']} in June to September ({f['days_month_08']} in August, the most of any month) and {f['days_winter_dec_feb']} in December to February "
                              f"({f['days_month_02']} in February, {f['days_month_01']} in January).")
    assert f["top_month"] == "08"

    # ---------------- q1122
    T = "caiso_grid_emergencies"
    d = S(read(T, usecols=["event_date", "event_type"]), ["event_date", "event_type"])
    d = d[d.event_date.str[:10] <= "2026-10-07"].copy(); d["day"] = d.event_date.str[:10]; d["mm"] = d.day.str[5:7]
    rows = []
    f = answer("q1122", "Which kind of notice has California's grid operator issued most often from 1998 to 7 October 2026, and in which months of the year do its notices fall?", "", [], rows, [T],
               "CAISO's Grid Emergencies History report (1998 to the present) as the ERW reads it: one row a notice and the day it covers. Kinds as CAISO names them: RMO is a Restricted "
               "Maintenance Operations notice (no routine maintenance that would cut supply), Alert and Warning the steps before an emergency, Stages 1 to 3 the emergencies of the years to "
               "2020, EEA Watch and EEA 1 to 3 their successors, Flex Alert the call on the public to save power. Days counted once.")
    kc = d.event_type.value_counts(); kd = d.groupby("event_type").day.nunique(); md = d.groupby("mm").day.nunique()
    set_("q1122", f, "rows", int(len(d))); set_("q1122", f, "days", int(d.day.nunique())); set_("q1122", f, "kinds", int(len(kc)))
    for k in kc.index:
        set_("q1122", f, f"rows_{k}", int(kc[k])); set_("q1122", f, f"days_{k}", int(kd[k]))
        rows.append(row(T, "caiso:grid_emergencies", "notice-days", "1998-05-30T00:00:00Z", kc[k], "notice-days, by kind, 1998 to 7 October 2026", k))
    set_("q1122", f, "top_kind", first_max({k: int(v) for k, v in kc.items()}))
    for i in range(1, 13):
        m = f"{i:02d}"
        set_("q1122", f, f"days_month_{m}", int(md.get(m, 0)))
        rows.append(row(T, "caiso:grid_emergencies", "days with a notice", f"1998-{m}-01T00:00:00Z", md.get(m, 0), "days with a notice, by month of the year", MONTH[i - 1]))
    set_("q1122", f, "top_month", first_max({m: int(v) for m, v in md.items()}))
    set_("q1122", f, "days_dec", int(md.get("12", 0))); set_("q1122", f, "days_jul_sep", int(sum(md.get(m, 0) for m in ("07", "08", "09"))))
    set_("q1122", f, "first_date", d.day.min()); set_("q1122", f, "last_date", d.day.max())
    set_("q1122", f, "flex_alert_years", ";".join(sorted(d[d.event_type == "flex_alert"].day.str[:4].unique())))
    set_("q1122", f, "years_with_days", int(d.day.str[:4].nunique())); set_("q1122", f, "days_2001", int(d[d.day.str[:4] == "2001"].day.nunique()))
    A["q1122"]["sentence"] = (f"California's grid operator issued Restricted Maintenance Operations notices most often: {f['rows_rmo']} of the {f['rows']} notice-days from 1998 to 7 October 2026 "
                              f"(Warnings {f['rows_warning']}, Alerts {f['rows_alert']}, Flex Alerts {f['rows_flex_alert']}); its notices fell on {f['days_month_07']} July days and "
                              f"{f['days_month_08']} August days, against {f['days_dec']} in December.")
    assert f["top_kind"] == "rmo" and f["top_month"] == "07"

    # ---------------- q1123
    T = "spp_as_quantities"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d.entity == "spp:SPP") & (d.variable == "quantity_mw_dam_regup") & d.value.notna()].copy()
    d["c"] = ct(d.ts_utc); d = d[(d.c.str[5:7] == "09") & d.c.str[:4].isin(["2025", "2026"])].copy(); d["y"] = d.c.str[:4]; d["h"] = d.c.str[11:13]
    rows = []
    f = answer("q1123", "In which hour of the day did the central plains' grid (SPP) buy the most regulation-up reserve on average in September 2026, against September 2025?", "", [], rows, [T],
               "SPP's day-ahead market clearing, regulation-up cleared (MW), region SPP (its second region SWPW apart); each hour of September by Central time (the hour beginning), "
               "the mean over the month's days.")
    for y in ("2025", "2026"):
        z = d[d.y == y]; m = z.groupby("h").value.mean()
        mm = {h: float(v) for h, v in m.items()}
        top = first_max(mm); low = sorted(mm, key=lambda k: (mm[k], k))[0]
        set_("q1123", f, f"hours_{y}", int(len(z))); set_("q1123", f, f"top_hour_{y}", top); set_("q1123", f, f"top_mw_{y}", mm[top])
        set_("q1123", f, f"low_hour_{y}", low); set_("q1123", f, f"low_mw_{y}", mm[low]); set_("q1123", f, f"mean_mw_{y}", float(z.value.mean()))
        for h in sorted(mm):
            set_("q1123", f, f"mw_{y}_h{h}", mm[h])
            rows.append(row(T, "spp:SPP", "quantity_mw_dam_regup", f"{y}-09-01T00:00:00Z", mm[h], f"regulation-up cleared, mean of September {y}'s days at this Central hour (MW)", f"{y} {h}:00"))
    A["q1123"]["sentence"] = (f"SPP bought the most regulation-up reserve a day ahead in the hour from {int(f['top_hour_2026'])}:00 (noon) Central in September 2026, {f['top_mw_2026']:.0f} MW on average "
                              f"(the least, {f['low_mw_2026']:.0f} MW, from {int(f['low_hour_2026'])}:00); in September 2025 the most was {f['top_mw_2025']:.0f} MW, from {int(f['top_hour_2025'])}:00. "
                              f"Over the month it bought {f['mean_mw_2026']:.0f} MW an hour against {f['mean_mw_2025']:.0f}.")

    assert f["top_hour_2026"] == "12"

    # ---------------- q1124
    T = "ercot_sced_esr_hourly"
    d = read(T, usecols=["ts_utc", "value"]); d = d[d.value.notna()].copy()
    d["c"] = ct(d.ts_utc); d = d[(d.c.str[:10] >= "2026-02-01") & (d.c.str[:10] <= "2026-08-27")]
    g = d.groupby("ts_utc").value.agg(["sum", "count"])
    tot = {t: float(v) for t, v in g["sum"].items()}
    lo = sorted(tot, key=lambda t: (tot[t], t))[0]; hi = first_max(tot)
    cmap = dict(zip(d.ts_utc, d.c))
    rows = []
    f = answer("q1124", "What was the most power Texas's batteries drew to charge in a single hour from 1 February to 27 August 2026, and when?", "", [], rows, [T],
               "ERCOT's 60-day SCED disclosure for energy storage resources (NP3-965-ER), each resource's net output in the hour (MWh: below zero it charges), summed over the resources "
               "each hour; Central days 1 February to 27 August 2026. The fleet's net is what the batteries drew less what some of them gave in the same hour.")
    set_("q1124", f, "hours", len(tot)); set_("q1124", f, "min_net_mwh", tot[lo]); set_("q1124", f, "min_ts", lo); set_("q1124", f, "min_central", cmap[lo])
    set_("q1124", f, "min_resources", int(g.loc[lo, "count"]))
    set_("q1124", f, "max_net_mwh", tot[hi]); set_("q1124", f, "max_ts", hi); set_("q1124", f, "max_central", cmap[hi])
    set_("q1124", f, "hours_net_charging", sum(1 for t in tot if tot[t] < 0))
    ng = d[d.value < 0].groupby("ts_utc").value.sum(); ps = d[d.value >= 0].groupby("ts_utc").value.sum()
    set_("q1124", f, "rt_drawn_mwh", float(-ng.sum())); set_("q1124", f, "rt_given_mwh", float(ps.sum()))
    set_("q1124", f, "min_hour_drawn_mwh", float(-ng.get(lo, 0.0))); set_("q1124", f, "min_hour_given_mwh", float(ps.get(lo, 0.0)))
    set_("q1124", f, "max_hour_drawn_mwh", float(-ng.get(hi, 0.0))); set_("q1124", f, "max_hour_given_mwh", float(ps.get(hi, 0.0)))
    rows.append(row(T, "ercot:esr", "energy drawn, real time", "2026-02-01T06:00:00Z", -ng.sum(), "energy drawn to charge, the resources' hours below zero, 1 February to 27 August 2026 (MWh)", "drawn"))
    rows.append(row(T, "ercot:esr", "energy given, real time", "2026-02-01T06:00:00Z", ps.sum(), "energy given back, the resources' hours above zero, 1 February to 27 August 2026 (MWh)", "given"))
    wk = sorted(t for t in tot if "2026-08-16" <= cmap[t][:10] <= "2026-08-23")
    set_("q1124", f, "week_hours", len(wk))
    for t in wk:
        set_("q1124", f, f"week_{t}", tot[t])
        rows.append(row(T, "ercot:esr", "net_output_mwh", t, tot[t], "the fleet's net output in the hour, 16 to 23 August 2026 (MWh)", cmap[t]))
    ngm = ng.groupby(ng.index.map(lambda t: cmap[t][:7])).sum(); psm = ps.groupby(ps.index.map(lambda t: cmap[t][:7])).sum()
    for k in sorted(ngm.index):
        set_("q1124", f, f"rt_drawn_mwh_{k}", float(-ngm[k])); set_("q1124", f, f"rt_given_mwh_{k}", float(psm.get(k, 0.0)))
        rows.append(row(T, "ercot:esr", "energy drawn, real time", f"{k}-01T00:00:00Z", -ngm[k], "energy drawn to charge in the month, real time (MWh; August to the 27th)", k))
        rows.append(row(T, "ercot:esr", "energy given, real time", f"{k}-01T00:00:00Z", psm.get(k, 0.0), "energy given back in the month, real time (MWh; August to the 27th)", k))
    s = pd.Series(tot); mo = s.groupby(s.index.map(lambda t: cmap[t][:7])).min()
    for k, v in mo.items():
        set_("q1124", f, f"min_net_mwh_{k}", min(0.0, float(v)))
        rows.append(row(T, "ercot:esr", "net_output_mwh, the month's lowest hour", f"{k}-01T00:00:00Z", min(0.0, float(v)), "the fleet's net output in the month's hour of most charging (MWh)", k))
    rows.append(row(T, "ercot:esr", "net_output_mwh", lo, tot[lo], "the fleet's net output in the hour of most charging (MWh)", cmap[lo]))
    rows.append(row(T, "ercot:esr", "net_output_mwh", hi, tot[hi], "the fleet's net output in the hour of most discharging (MWh)", cmap[hi]))
    A["q1124"]["sentence"] = (f"Texas's batteries drew the most in the hour from {int(f['min_central'][11:13]) % 12 or 12} am Central on {int(f['min_central'][8:10])} August 2026: "
                              f"{-f['min_net_mwh']:,.0f} MWh net, against the most they gave in one hour, {f['max_net_mwh']:,.0f} MWh from 7 pm on {int(f['max_central'][8:10])} August; "
                              f"the fleet charged more than it gave in {f['hours_net_charging']:,} of the {f['hours']:,} hours.")
    assert f["min_central"] == "2026-08-16 09:00" and f["max_central"][11:] == "19:00"

    # ---------------- q1125
    T = "ercot_dam_esr_awards"
    d = read(T, usecols=["ts_utc", "x_energy_award_mw"]); d["v"] = num(d.x_energy_award_mw); d = d[d.v.notna()].copy()
    d["c"] = ct(d.ts_utc); d = d[(d.c.str[:10] >= "2025-12-06") & (d.c.str[:10] <= "2026-09-02")].copy(); d["ym"] = d.c.str[:7]
    b = d[d.v < 0]; s_ = d[d.v > 0]
    rows = []
    f = answer("q1125", "How much energy did Texas's batteries agree a day ahead to buy for charging from 6 December 2025 to 2 September 2026, against what they agreed to sell?", "", [], rows, [T],
               "ERCOT's 60-day day-ahead disclosure for energy storage resources (NP3-966-ER): each resource's energy award in each hour (MW over the hour, so MWh): below zero it bought "
               "energy to charge, above zero it sold. Central days 6 December 2025 to 2 September 2026. Day-ahead awards are commitments; what the batteries did in real time differs.")
    set_("q1125", f, "buy_mwh", float(-b.v.sum())); set_("q1125", f, "sell_mwh", float(s_.v.sum())); set_("q1125", f, "buy_over_sell_pct", float(100 * -b.v.sum() / s_.v.sum()))
    set_("q1125", f, "award_rows_buy", int(len(b))); set_("q1125", f, "award_rows_sell", int(len(s_))); set_("q1125", f, "hours", int(d.ts_utc.nunique()))
    z = d[(d.c.str[:10] >= "2026-02-01") & (d.c.str[:10] <= "2026-08-27")]
    set_("q1125", f, "feb_aug_buy_mwh", float(-z[z.v < 0].v.sum())); set_("q1125", f, "feb_aug_sell_mwh", float(z[z.v > 0].v.sum()))
    rows.append(row(T, "ercot:esr", "energy bought a day ahead", "2026-02-01T06:00:00Z", -z[z.v < 0].v.sum(), "energy awarded to buy, 1 February to 27 August 2026 (MWh)", "Feb to Aug"))
    rows.append(row(T, "ercot:esr", "energy sold a day ahead", "2026-02-01T06:00:00Z", z[z.v > 0].v.sum(), "energy awarded to sell, 1 February to 27 August 2026 (MWh)", "Feb to Aug"))
    zb = -z[z.v < 0].groupby("ym").v.sum(); zs = z[z.v > 0].groupby("ym").v.sum()
    for k in sorted(zb.index):
        set_("q1125", f, f"fa_buy_mwh_{k}", float(zb[k])); set_("q1125", f, f"fa_sell_mwh_{k}", float(zs.get(k, 0.0)))
        rows.append(row(T, "ercot:esr", "energy bought a day ahead", f"{k}-01T00:00:00Z", zb[k], "energy awarded to buy in the month, days 1 February to 27 August 2026 (MWh)", k + " (Feb-Aug span)"))
    bm = -b.groupby("ym").v.sum(); sm = s_.groupby("ym").v.sum()
    for k in sorted(set(bm.index) | set(sm.index)):
        set_("q1125", f, f"buy_mwh_{k}", float(bm.get(k, 0.0))); set_("q1125", f, f"sell_mwh_{k}", float(sm.get(k, 0.0)))
        rows.append(row(T, "ercot:esr", "energy bought a day ahead", f"{k}-01T00:00:00Z", bm.get(k, 0.0), "energy awarded to buy, the month (MWh)", k))
        rows.append(row(T, "ercot:esr", "energy sold a day ahead", f"{k}-01T00:00:00Z", sm.get(k, 0.0), "energy awarded to sell, the month (MWh)", k))
    A["q1125"]["sentence"] = (f"Texas's batteries agreed a day ahead to buy {f['buy_mwh'] / 1e6:.2f} TWh to charge from 6 December 2025 to 2 September 2026, and to sell {f['sell_mwh'] / 1e6:.2f} TWh: "
                              f"they bought {f['buy_over_sell_pct']:.0f} MWh for every 100 they sold, the rest of their charging left to real time.")

    # ================= BG2. Reactors and uranium
    # ---------------- q1126
    T = "nrc_event_notifications"
    d = S(read(T, usecols=["event_date", "event_type", "x_en_number", "x_state", "x_facility"]), ["event_date", "event_type", "x_en_number", "x_state", "x_facility"])
    d = d[(d.event_date.str[:10] >= "2025-05-07") & (d.event_date.str[:10] <= "2026-10-16")].copy()
    rows = []
    f = answer("q1126", "Which state's nuclear plants reported the most events to the NRC from 7 May 2025 to 16 October 2026?", "", [], rows, [T],
               "The NRC's event notification reports for power reactors as the ERW holds them: the reports of the months it has read (named below), not every report of the span. "
               "A report about two units is counted once, by its event number.")
    ev = d.groupby("x_state").x_en_number.nunique(); fc = d.groupby("x_facility").x_en_number.nunique()
    set_("q1126", f, "reports", int(d.x_en_number.nunique())); set_("q1126", f, "states", int(len(ev)))
    set_("q1126", f, "months_held", ";".join(sorted(d.event_date.str[:7].unique())))
    top = first_max({k: int(v) for k, v in ev.items()}); set_("q1126", f, "top_state", top); set_("q1126", f, "top_state_reports", int(ev[top]))
    set_("q1126", f, "states_tied_top", int((ev == ev[top]).sum()))
    for k, v in ev.items():
        set_("q1126", f, f"reports_{k}", int(v))
        rows.append(row(T, "nrc:events", "reports", "2025-05-07T00:00:00Z", v, "event reports held, by state", k))
    set_("q1126", f, "scram_reports", int(d[d.event_type == "reactor_scram"].x_en_number.nunique()))
    tf = first_max({k: int(v) for k, v in fc.items()}); set_("q1126", f, "top_facility", tf); set_("q1126", f, "top_facility_reports", int(fc[tf]))
    A["q1126"]["sentence"] = (f"Answered in part: the table holds the NRC's reports of {len(f['months_held'].split(';'))} months of the span only. In them, no state stands out: "
                              f"{f['states_tied_top']} states (Alabama, Louisiana, Michigan, Minnesota, Tennessee) reported 2 events each, of {f['reports']} reports from {f['states']} states; "
                              f"{f['scram_reports']} were a reactor shutting down.")
    set_("q1126", f, "refused_in_part", "the table holds the reports of some months of the span only")
    assert f["states_tied_top"] == 5 and f["top_state_reports"] == 2

    # ---------------- q1127
    T = "nrc_license_actions"
    d = S(read(T, usecols=["event_date", "event_type", "status", "x_plant"]), ["event_date", "event_type", "status", "x_plant"])
    d = d[d.event_type == "license_renewal"]; iss = d[d.status == "issued"].copy(); iss["y"] = iss.event_date.str[:4]
    yr = {k: int(v) for k, v in iss.y.value_counts().items()}
    rows = []
    f = answer("q1127", "In which year did the NRC renew the most reactor operating licences, and how many renewals did it issue from 1977 to April 2026?", "", [], rows, [T],
               "The NRC's table of completed initial licence renewal applications (the first renewal of each plant; later renewals, to 80 years, are not in it): one row a plant's application (it may cover two or three units), by the date the renewed licence was issued. "
               "The first renewal was issued in 2000, so nothing is counted from 1977 to 1999. Withdrawn applications apart.")
    set_("q1127", f, "renewals_issued", int(len(iss))); set_("q1127", f, "withdrawn", int((d.status != "issued").sum()))
    top = first_max(yr); set_("q1127", f, "top_year", top); set_("q1127", f, "top_year_renewals", yr[top]); set_("q1127", f, "years_tied_top", sum(1 for y in yr if yr[y] == yr[top]))
    for y in sorted(yr):
        set_("q1127", f, f"renewals_{y}", yr[y])
        rows.append(row(T, "nrc:license_renewals", "renewals issued", f"{y}-01-01T00:00:00Z", yr[y], "licence renewals issued in the year", y))
    set_("q1127", f, "first_year", min(yr)); set_("q1127", f, "last_year", max(yr)); set_("q1127", f, "renewals_2026", yr.get("2026", 0))
    set_("q1127", f, "renewals_2000s", sum(v for y, v in yr.items() if "2000" <= y <= "2009")); set_("q1127", f, "renewals_2010s", sum(v for y, v in yr.items() if "2010" <= y <= "2019"))
    set_("q1127", f, "renewals_2020s", sum(v for y, v in yr.items() if y >= "2020"))
    z = sorted(zip(iss.event_date.str[:10], iss.x_plant))
    set_("q1127", f, "last_renewal_date", z[-1][0]); set_("q1127", f, "last_renewal_plant", z[-1][1]); set_("q1127", f, "first_renewal_date", z[0][0]); set_("q1127", f, "first_renewal_plant", z[0][1])
    assert z[-1] == ("2026-04-02", "Diablo Canyon 1 & 2")
    A["q1127"]["sentence"] = (f"The NRC issued the most first renewals of reactor licences in {f['top_year']}: {f['top_year_renewals']} plants' applications. It issued {f['renewals_issued']} first renewals from the first, in 2000, "
                              f"to April 2026: {f['renewals_2000s']} in the 2000s, {f['renewals_2010s']} in the 2010s and {f['renewals_2020s']} since 2020, the last Diablo Canyon's on 2 April 2026.")
    assert f["top_year"] == "2003"

    # ---------------- q1128
    T = "nrc_new_reactor_applications"
    d = S(read(T), ["event_id", "event_date", "event_type", "x_reactor_type", "x_power_level", "x_state", "mw", "parties", "x_project"])
    rows = []
    f = answer("q1128", "What kinds of reactor, and how many units, do the applications to build new reactors received from March 2025 to May 2026 propose?", "", [], rows, [T],
               "The NRC's pages of advanced reactor application projects as the ERW holds them (read October 2026): each application, its kind, reactor type and power as the NRC's page "
               "writes them. Pages that name no reactor type or power leave those blank; the number of units is the page's words where it gives one.")
    set_("q1128", f, "applications", int(len(d)))
    for _, r in d.iterrows():
        k = r.event_id.split(":", 1)[1]
        set_("q1128", f, f"type_{k}", r.event_type); set_("q1128", f, f"reactor_{k}", r.x_reactor_type); set_("q1128", f, f"power_{k}", r.x_power_level)
        set_("q1128", f, f"date_{k}", r.event_date[:10]); set_("q1128", f, f"state_{k}", r.x_state)
    set_("q1128", f, "construction_permit_applications", int((d.event_type == "construction_permit_application").sum()))
    set_("q1128", f, "htgr_applications", int(d.x_reactor_type.str.lower().str.contains("gas-cooled").sum()))
    set_("q1128", f, "mwe_stated", float(num(d.mw).fillna(0).sum()))
    rows.append(row(T, "nrc:new_reactor_applications", "applications", "2025-03-31T00:00:00Z", len(d), "applications held, March 2025 to May 2026", "all"))
    rows.append(row(T, "nrc:new_reactor_applications", "mw", "2025-03-31T00:00:00Z", f["mwe_stated"], "MWe stated (Long Mott's four-module Xe-100 plant)", "Long Mott"))
    A["q1128"]["sentence"] = (f"Six applications were received from March 2025 to May 2026: {f['construction_permit_applications']} for construction permits, one for an early site permit (Duke Energy's Belews Creek) "
                              f"and one for a limited work authorization (Pioneer Units 1 and 2). Two name a high-temperature gas-cooled reactor (Long Mott's four-module 320 MWe Xe-100 plant in Texas "
                              f"and Illinois's 45 MWth KRONOS research reactor), one a 2 MWth pool-type isotope reactor in New Mexico; three pages name no type.")
    assert f["applications"] == 6 and f["construction_permit_applications"] == 4 and f["htgr_applications"] == 2

    # ---------------- q1129
    T = "nrc_advanced_reactor_preapplicants"
    d = S(read(T, usecols=["name", "x_technology", "x_microreactor", "x_active"]), ["name", "x_technology", "x_microreactor", "x_active"])
    rows = []
    f = answer("q1129", "How many of the companies in pre-application talks with the NRC in October 2026 propose microreactors, and how many of the projects are inactive?", "", [], rows, [T],
               "The NRC's table of pre-application activities for advanced reactors (read October 2026): one row a company or project, its technology column, the table's mark for a "
               "microreactor and its list of inactive projects.")
    set_("q1129", f, "entries", int(len(d))); set_("q1129", f, "micro", int((d.x_microreactor == "yes").sum()))
    set_("q1129", f, "inactive", int((d.x_active == "no").sum())); set_("q1129", f, "active", int((d.x_active == "yes").sum()))
    set_("q1129", f, "micro_active", int(((d.x_microreactor == "yes") & (d.x_active == "yes")).sum())); set_("q1129", f, "companies", int(d.name.nunique()))
    for k, v in d[d.x_active == "yes"].x_technology.value_counts().items():
        set_("q1129", f, "active_tech_" + (k or "blank"), int(v))
        rows.append(row(T, "nrc:preapplicants", "active entries", "2026-10-01T00:00:00Z", v, "active pre-application entries, by technology", k or "blank"))
    for k, v in d[(d.x_active == "yes") & (d.x_microreactor == "yes")].x_technology.value_counts().items():
        set_("q1129", f, "micro_active_tech_" + (k or "blank"), int(v))
        rows.append(row(T, "nrc:preapplicants", "active microreactor entries", "2026-10-01T00:00:00Z", v, "active microreactor entries, by technology", k or "blank"))
    A["q1129"]["sentence"] = (f"Of the {f['entries']} companies and projects in pre-application talks with the NRC in October 2026, {f['micro']} propose microreactors ({f['micro_active']} of them active), "
                              f"and {f['inactive']} projects are inactive; high-temperature gas reactors lead the active ones ({f['active_tech_High Temperature Gas Reactors']}), "
                              f"light water reactors next ({f['active_tech_Light Water Reactors']}).")

    # ---------------- q1130
    T = "eia_uranium_facilities"
    d = S(read(T), ["name", "geo", "x_kind", "x_capacity_unit", "x_status_second_quarter_2026"]); d["cap"] = num(d.x_capacity); d["st"] = d.geo.str[3:]
    isr = d[d.x_kind == "isr"]; mill = d[d.x_kind != "isr"]
    rows = []
    f = answer("q1130", "Which state holds the most uranium mill and in-situ recovery capacity in EIA's list of 2026, and how much of it is operating?", "", [], rows, [T],
               "EIA's Domestic Uranium Production Report, its tables of in-situ recovery plants (capacity in pounds of U3O8 a year) and of mills (short tons of ore a day), status at the end "
               "of the second quarter of 2026. The two units cannot be added, so the in-situ plants are counted by state and the mills named apart.")
    cap = isr.groupby("st").cap.sum().fillna(0); op = isr[isr.x_status_second_quarter_2026 == "operating"].groupby("st").cap.sum(); n = isr.groupby("st").size()
    set_("q1130", f, "isr_lb_per_year", float(cap.sum())); set_("q1130", f, "isr_operating_lb_per_year", float(op.sum()))
    set_("q1130", f, "isr_facilities", int(len(isr))); set_("q1130", f, "isr_operating", int((isr.x_status_second_quarter_2026 == "operating").sum()))
    set_("q1130", f, "top_state", first_max({k: float(v) for k, v in cap.items()}))
    for s in cap.index:
        set_("q1130", f, f"isr_lb_{s}", float(cap[s])); set_("q1130", f, f"isr_operating_lb_{s}", float(op.get(s, 0.0))); set_("q1130", f, f"isr_n_{s}", int(n[s]))
        rows.append(row(T, "eia:uranium_isr", "capacity, pounds U3O8 a year", "2026-04-01T00:00:00Z", cap[s], "in-situ recovery capacity, all statuses", s))
        rows.append(row(T, "eia:uranium_isr", "capacity, pounds U3O8 a year, operating", "2026-04-01T00:00:00Z", op.get(s, 0.0), "in-situ recovery capacity, operating, second quarter 2026", s))
    set_("q1130", f, "mills", int(len(mill))); set_("q1130", f, "mills_operating", int((mill.x_status_second_quarter_2026 == "operating").sum()))
    for _, r in mill.iterrows():
        set_("q1130", f, "mill_" + r["name"], f"{r.st};{float(r.cap) if pd.notna(r.cap) else None};{r.x_capacity_unit};{r.x_status_second_quarter_2026}")
    A["q1130"]["sentence"] = (f"Wyoming holds the most in-situ uranium recovery capacity, {f['isr_lb_WY'] / 1e6:.1f} million pounds of U3O8 a year of America's {f['isr_lb_per_year'] / 1e6:.1f} million "
                              f"({f['isr_n_WY']} of {f['isr_facilities']} plants), {f['isr_operating_lb_WY'] / 1e6:.1f} million of it operating in the second quarter of 2026; Texas {f['isr_lb_TX'] / 1e6:.1f} million, "
                              f"{f['isr_operating_lb_TX'] / 1e6:.1f} operating. Of the {f['mills']} mills, {f['mills_operating']} was operating.")
    assert f["top_state"] == "WY"

    # ================= BG3. Plants, utilities, land and pellets
    # ---------------- q1131
    T = "eia860_cooling_systems"
    d = S(read(T, usecols=["x_cooling_status", "x_inservice_year", "x_cooling_type_1"]), ["x_cooling_status", "x_cooling_type_1"])
    nop = int((d.x_cooling_status == "OP").sum())
    d["y"] = num(d.x_inservice_year); d = d[(d.x_cooling_status == "OP") & d.y.notna()].copy()
    d["k"] = d.x_cooling_type_1.map(lambda c: COOL.get(c, "blank"))
    rows = []
    f = answer("q1131", "What kind of cooling did the cooling systems that entered service since 2010 use, against those from before 1980, in EIA's list of October 2026?", "", [], rows, [T],
               EIA860 + "EIA-860's cooling systems in operation, by the year each entered service and its first cooling type, grouped: towers (recirculating, induced, natural or forced draft), "
               "once-through (with or without a pond), recirculating pond, dry (air) cooling, hybrid. Counted as systems, not by the water or the power they serve.")
    set_("q1131", f, "refused_in_part", "EIA-860's lists held are data year 2025, read October 2026")
    for p, z in (("new", d[d.y >= 2010]), ("old", d[d.y < 1980])):
        c = z.k.value_counts(); set_("q1131", f, f"{p}_systems", int(c.sum()))
        for k, v in c.items():
            set_("q1131", f, f"{p}_{k}", int(v)); set_("q1131", f, f"{p}_{k}_pct", float(100 * v / c.sum()))
            rows.append(row(T, "eia860:cooling", "systems", "2025-01-01T00:00:00Z", v, f"operating cooling systems, in service {'2010 on' if p == 'new' else 'before 1980'}", k))
    set_("q1131", f, "operating_systems", nop)
    A["q1131"]["sentence"] = (f"Of the cooling systems in operation that entered service since 2010, {f['new_dry_pct']:.0f}% cool with air ({f['new_dry']} of {f['new_systems']}) and {f['new_once_through_pct']:.0f}% "
                              f"pass water through once; of those from before 1980, {f['old_once_through_pct']:.0f}% pass water through once and {f['old_dry']} of {f['old_systems']} cools with air. "
                              f"Towers serve {f['new_tower_pct']:.0f}% of the new and {f['old_tower_pct']:.0f}% of the old.")

    # ---------------- q1132
    T = "eia860_plants_annual"
    d = S(read(T, usecols=["x_balancing_authority_code"]), ["x_balancing_authority_code"]); d["m"] = d.x_balancing_authority_code.map(lambda c: ISO_BA.get(c, "none"))
    c = d.m.value_counts()
    rows = []
    f = answer("q1132", "How many of America's power plants are in each grid operator's market, in EIA's list of October 2026, and how many in none?", "", [], rows, [T],
               EIA860 + "EIA-860's plants (every plant reported, operating or not, as its plant file lists them), by balancing authority: a plant is in a grid operator's market when its "
               "balancing authority is CAISO (CISO), ERCOT (ERCO), PJM, MISO, NYISO (NYIS), ISO New England (ISNE) or SPP (SWPP). Counted as plants, not capacity; a plant in SPP's or "
               "MISO's footprint whose balancing authority is a utility of its own is counted as in none.")
    set_("q1132", f, "refused_in_part", "EIA-860's lists held are data year 2025, read October 2026")
    set_("q1132", f, "plants", int(c.sum())); inm = int(c.sum() - c.get("none", 0)); set_("q1132", f, "in_market", inm); set_("q1132", f, "in_market_pct", float(100 * inm / c.sum()))
    for k, v in c.items():
        set_("q1132", f, f"plants_{k}", int(v))
        rows.append(row(T, "eia860:plants", "plants", "2025-01-01T00:00:00Z", v, "plants, by grid operator's market", k))
    set_("q1132", f, "top_market", first_max({k: int(v) for k, v in c.items() if k != "none"}))
    set_("q1132", f, "no_ba", int((d.x_balancing_authority_code == "").sum()))
    A["q1132"]["sentence"] = (f"{f['in_market']:,} of America's {f['plants']:,} power plants ({f['in_market_pct']:.0f}%) are in one of the seven grid operators' markets, MISO's the most ({f['plants_MISO']:,}); "
                              f"{f['plants_none']:,} are in none, {f['no_ba']} of them with no balancing authority named.")

    # ---------------- q1133
    T = "eia861_utility_data"
    d = S(read(T, usecols=["x_year", "x_ownership", "x_transmission"]), ["x_year", "x_ownership", "x_transmission"]); d = d[d.x_year.isin(["2015", "2025"])]
    rows = []
    f = answer("q1133", "How many of America's utilities own or operate transmission, by kind of owner, in EIA's list of October 2026?", "", [], rows, [T],
               "EIA-861's utility data, data year 2025 (read October 2026) and 2015: each utility's row (EIA lists a utility once a year under one state), its ownership, and its mark "
               "for transmission among its activities. EIA's activity is owning or operating transmission; the form does not split the two.")
    set_("q1133", f, "refused_in_part", "EIA-861's list held is data year 2025, read October 2026")
    for y, z in d.groupby("x_year"):
        set_("q1133", f, f"{y}_all", int(len(z)))
        for o, v in z.x_ownership.value_counts().items():
            set_("q1133", f, f"{y}_all_{o}", int(v))
        t = z[z.x_transmission == "Y"]; set_("q1133", f, f"{y}_tx", int(len(t)))
        for o, v in t.x_ownership.value_counts().items():
            set_("q1133", f, f"{y}_tx_{o}", int(v))
            rows.append(row(T, "eia861:utilities", "utilities with transmission", f"{y}-01-01T00:00:00Z", v, f"utilities marking transmission, data year {y}", o))
    set_("q1133", f, "tx_pct_2025", float(100 * f["2025_tx"] / f["2025_all"]))
    own = {k[8:]: v for k, v in f.items() if k.startswith("2025_tx_")}
    set_("q1133", f, "top_owner_2025", first_max(own))
    A["q1133"]["sentence"] = (f"{f['2025_tx']} of the {f['2025_all']:,} utilities in EIA's list for 2025 own or operate transmission ({f['tx_pct_2025']:.0f}%): {f['2025_tx_Investor Owned']} investor-owned, "
                              f"{f['2025_tx_Cooperative']} co-ops and {f['2025_tx_Municipal']} municipal utilities, against {f['2015_tx']} of {f['2015_all']:,} in 2015.")

    # ---------------- q1134
    T = "blm_ca_renewable_rows"
    d = S(read(T, usecols=["x_disposition", "x_commodity", "x_blm_acres", "x_project_acres"]), ["x_disposition", "x_commodity"])
    d["k"] = d.x_disposition.str.lower() + "_" + d.x_commodity.str.lower().map(lambda c: "solar" if "solar" in c else "wind")
    d["ba"] = num(d.x_blm_acres); d["pa"] = num(d.x_project_acres)
    rows = []
    f = answer("q1134", "How many acres of federal land in California are authorized for solar, against wind, in BLM's list of October 2026, and how many acres are pending?", "", [], rows, [T],
               "BLM California's renewable energy projects layer (verified and preliminary), rights of way for solar and wind: the BLM acres of each, by disposition (authorized, pending, "
               "closed). The project acres include land not BLM's; three rows give no BLM acres.")
    for k, z in d.groupby("k"):
        set_("q1134", f, f"blm_acres_{k}", float(z.ba.fillna(0).sum())); set_("q1134", f, f"project_acres_{k}", float(z.pa.fillna(0).sum())); set_("q1134", f, f"rows_{k}", int(len(z)))
        rows.append(row(T, "blm:ca_rows", "blm_acres", "2026-10-01T00:00:00Z", z.ba.fillna(0).sum(), "BLM acres of the rights of way", k))
    set_("q1134", f, "rows", int(len(d))); set_("q1134", f, "blank_blm_acres", int(d.ba.isna().sum()))
    A["q1134"]["sentence"] = (f"BLM's California list of October 2026 holds {f['blm_acres_authorized_wind']:,.0f} acres of federal land authorized for wind against {f['blm_acres_authorized_solar']:,.0f} "
                              f"for solar; {f['blm_acres_pending_wind']:,.0f} acres are pending for wind and {f['blm_acres_pending_solar']:,.0f} for solar.")

    # ---------------- q1135
    T = "eia_wood_pellets_monthly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d.entity == "eia_wood_pellets:capacity:US-TOTAL") & (d.ts_utc.str[5:7] == "05") & d.value.notna()].copy(); d["y"] = d.ts_utc.str[:4]
    fac = {r.y: float(r.value) for r in d[d.variable == "facilities"].itertuples()}; fte = {r.y: float(r.value) for r in d[d.variable == "fte_employees"].itertuples()}
    rows = []
    f = answer("q1135", "How many wood pellet mills did America have in May 2026, against May of each year since 2016, and how many people did they employ?", "", [], rows, [T],
               "EIA's Monthly Densified Biomass Fuel Report: the number of facilities reporting and their full-time-equivalent employees, the US total, each May. EIA gives May 2019's "
               "employees as 0, which is not a count of people.")
    for y in sorted(fac):
        set_("q1135", f, f"facilities_{y}", fac[y]); rows.append(row(T, "eia_wood_pellets:capacity:US-TOTAL", "facilities", f"{y}-05-01T00:00:00Z", fac[y], "facilities, May", y))
    for y in sorted(fte):
        set_("q1135", f, f"fte_{y}", fte[y]); rows.append(row(T, "eia_wood_pellets:capacity:US-TOTAL", "fte_employees", f"{y}-05-01T00:00:00Z", fte[y], "full-time-equivalent employees, May", y))
    set_("q1135", f, "facilities_rank_2026", rank(fac, "2026")[0]); set_("q1135", f, "facilities_top_year", rank(fac, "2026")[1])
    set_("q1135", f, "fte_rank_2026", rank(fte, "2026")[0]); set_("q1135", f, "fte_top_year", rank(fte, "2026")[1])
    set_("q1135", f, "years", len(fac)); set_("q1135", f, "first_year", min(fac))
    set_("q1135", f, "facilities_change_pct", pc(fac["2026"], fac["2025"])); set_("q1135", f, "fte_change_pct", pc(fte["2026"], fte["2025"]))
    A["q1135"]["sentence"] = (f"America had {f['facilities_2026']:.0f} wood pellet mills in May 2026, the fewest of any May since 2016 (the most, {f['facilities_2017']:.0f}, in 2017), yet they employed "
                              f"{f['fte_2026']:,.0f} people, full-time equivalent, the most of any May held, against {f['fte_2016']:,.0f} in 2016.")
    assert f["facilities_rank_2026"] == 11 and f["fte_rank_2026"] == 1

    # ================= BG4. Abroad
    # ---------------- q1136
    T = "destatis_de_electricity_monthly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_label"]); d = d[(d.ts_utc.str[:7] == "2026-07") & d.value.notna()]
    chp = {r.entity: float(r.value) for r in d[d.variable == "net_generation_chp"].itertuples()}; net = {r.entity: float(r.value) for r in d[d.variable == "net_generation"].itertuples()}
    rows = []
    f = answer("q1136", "How much of Germany's net electricity in July 2026 came from combined heat and power plants, and from which fuels?", "", [], rows, [T],
               "Destatis' monthly report on electricity and heat generation, general supply (allgemeine Versorgung: the plants that supply the public, not industry's own), July 2026, "
               "provisional: net generation and its part made in combined heat and power (CHP), by energy source. The parts fall short of the total by the cells Destatis withholds.")
    set_("q1136", f, "net_mwh", net["destatis:de"]); set_("q1136", f, "chp_mwh", chp["destatis:de"]); set_("q1136", f, "chp_pct", 100 * chp["destatis:de"] / net["destatis:de"])
    parts = {k: v for k, v in chp.items() if k != "destatis:de"}
    set_("q1136", f, "chp_parts_sum_mwh", sum(parts.values()))
    top = first_max(parts); set_("q1136", f, "chp_top", top); set_("q1136", f, "chp_top_mwh", parts[top]); set_("q1136", f, "chp_top_share_pct", 100 * parts[top] / chp["destatis:de"])
    for k, v in parts.items():
        set_("q1136", f, "chp_" + k.split(":")[-1], v)
        if v:
            rows.append(row(T, k, "net_generation_chp", "2026-07-01T00:00:00Z", v, "net generation in CHP, July 2026 (MWh)", k.split(":")[-1]))
    rows.append(row(T, "destatis:de", "net_generation", "2026-07-01T00:00:00Z", net["destatis:de"], "net generation, general supply, July 2026 (MWh)", "all"))
    rows.append(row(T, "destatis:de", "net_generation_chp", "2026-07-01T00:00:00Z", chp["destatis:de"], "net generation in CHP, general supply, July 2026 (MWh)", "all"))
    for k in ("erdgas_erdoelgas", "braunkohlen_insgesamt", "steinkohlen_insgesamt", "kernenergie"):
        if f"destatis:de:{k}" in net:
            set_("q1136", f, "net_" + k, net[f"destatis:de:{k}"])
    A["q1136"]["sentence"] = (f"{f['chp_pct']:.1f}% of the net electricity of Germany's general supply in July 2026 came from combined heat and power plants ({f['chp_mwh'] / 1e6:.2f} of {f['net_mwh'] / 1e6:.2f} TWh), "
                              f"{f['chp_top_share_pct']:.0f}% of it from natural gas; biogas and solid biomass gave most of the rest.")
    assert top == "destatis:de:erdgas_erdoelgas"

    def ym_var(T, var, mm, data):
        z = data[(data.variable == var)]
        return ym9(z.groupby("ym").value.sum(), mm)

    # ---------------- q1137
    T = "statsbots_botswana_electricity_monthly"
    d = read(T, usecols=["variable", "ts_utc", "value", "freq"]); d = d[d.value.notna() & (d.freq == "P1M")].copy(); d["ym"] = d.ts_utc.str[:7]
    dist = d[d.variable == "distribution"].set_index("ym").value
    dd = {y: float(sum(dist[f"{y}-{k:02d}"] for k in range(3, 7))) for y in sorted({k[:4] for k in dist.index}) if all(f"{y}-{k:02d}" in dist.index for k in range(3, 7))}
    gen = ym_var(T, "generation", 6, d); imp = ym_var(T, "imports", 6, d); sup = {y: gen[y] + imp[y] for y in gen if y in imp}
    rows = []
    f = answer("q1137", "How much electricity did Botswana distribute from January to June 2026, against the same months of each year since 2016?", "", [], rows, [T],
               "Statistics Botswana's quarterly Electricity Generation and Distribution brief, monthly tables (MWh): distribution, local generation and imports. February 2026's distribution "
               "is not held (the ERW's reader does not take a month that fails the brief's own sum), so distribution is given for March to June of each year, and supply (generation and "
               "imports) for January to June.")
    set_("q1137", f, "refused_in_part", "February 2026's distribution is not held")
    set_("q1137", f, "distribution_2026_02_held", "2026-02" in dist.index)
    for y in sorted(dd):
        set_("q1137", f, f"distribution_mar_jun_mwh_{y}", dd[y]); rows.append(row(T, "statsbots_bw:BW", "distribution", f"{y}-03-01T00:00:00Z", dd[y], "distribution, March to June (MWh)", y))
    set_("q1137", f, "years", len(dd)); set_("q1137", f, "first_year", min(dd)); set_("q1137", f, "rank_2026", rank(dd, "2026")[0]); set_("q1137", f, "top_year", rank(dd, "2026")[1])
    set_("q1137", f, "change_pct", pc(dd["2026"], dd["2025"]))
    for y in sorted(sup):
        set_("q1137", f, f"supply_jan_jun_mwh_{y}", sup[y]); rows.append(row(T, "statsbots_bw:BW", "generation + imports", f"{y}-01-01T00:00:00Z", sup[y], "supply, January to June (MWh)", y))
    set_("q1137", f, "supply_rank_2026", rank(sup, "2026")[0]); set_("q1137", f, "supply_change_pct", pc(sup["2026"], sup["2025"]))
    for y in ("2025", "2026"):
        set_("q1137", f, f"generation_mwh_{y}", gen[y]); set_("q1137", f, f"imports_mwh_{y}", imp[y])
        rows.append(row(T, "statsbots_bw:BW", "generation", f"{y}-01-01T00:00:00Z", gen[y], "local generation, January to June (MWh)", y))
        rows.append(row(T, "statsbots_bw:BW", "imports", f"{y}-01-01T00:00:00Z", imp[y], "imports, January to June (MWh)", y))
    A["q1137"]["sentence"] = (f"Answered in part (February 2026's distribution is not held): Botswana distributed {f['distribution_mar_jun_mwh_2026'] / 1e3:,.0f} GWh from March to June 2026, "
                              f"{f['change_pct']:.1f}% more than in 2025 and the most of any year since 2016 but 2024. From January to June it made {f['generation_mwh_2026'] / 1e3:,.0f} GWh itself "
                              f"against {f['generation_mwh_2025'] / 1e3:,.0f} in 2025, and imported {f['imports_mwh_2026'] / 1e3:,.0f} GWh against {f['imports_mwh_2025'] / 1e3:,.0f}.")
    assert f["rank_2026"] == 2 and f["top_year"] == "2024"

    def series_(q, f, dct, key):
        for y in sorted(dct):
            set_(q, f, f"{key}_{y}", dct[y])
        set_(q, f, "years", len(dct)); set_(q, f, "first_year", min(dct)); set_(q, f, "rank_2026", rank(dct, "2026")[0]); set_(q, f, "top_year", rank(dct, "2026")[1])
        set_(q, f, "change_pct", pc(dct["2026"], dct["2025"]))

    # ---------------- q1138
    T = "statfi_finland_electricity_monthly"
    d = read(T, usecols=["variable", "ts_utc", "value"]); d = d[d.value.notna()].copy(); d["ym"] = d.ts_utc.str[:7]
    w = ym_var(T, "wind_power", 6, d); t = ym_var(T, "total_electricity_generation", 6, d); n = ym_var(T, "nuclear_power", 6, d)
    rows = []
    f = answer("q1138", "How much electricity did Finland's wind turbines make from January to June 2026, against the same months of each year held?", "", [], rows, [T],
               "Statistics Finland's monthly electricity supply (table 12su), wind power and total generation (MWh), January to June of each year from 1992.")
    series_("q1138", f, w, "wind_mwh")
    for y in sorted(w):
        rows.append(row(T, "statfi:fi", "wind_power", f"{y}-01-01T00:00:00Z", w[y], "wind power, January to June (MWh)", y))
    set_("q1138", f, "wind_share_pct_2026", 100 * w["2026"] / t["2026"]); set_("q1138", f, "wind_share_pct_2025", 100 * w["2025"] / t["2025"]); set_("q1138", f, "nuclear_mwh_2026", n["2026"])
    A["q1138"]["sentence"] = (f"Finland's wind turbines made {f['wind_mwh_2026'] / 1e6:.2f} TWh from January to June 2026, {-f['change_pct']:.1f}% less than in 2025, the first fall since 2021 and "
                              f"the second most of any year held; wind gave {f['wind_share_pct_2026']:.1f}% of Finland's electricity, against {f['wind_share_pct_2025']:.1f}% in 2025.")
    assert f["rank_2026"] == 2 and f["top_year"] == "2025" and w["2021"] < w["2020"] and all(w[str(y)] > w[str(y - 1)] for y in range(2022, 2026))

    # ---------------- q1139
    T = "scb_sweden_electricity_monthly"
    d = read(T, usecols=["variable", "ts_utc", "value"]); d = d[d.value.notna()].copy(); d["ym"] = d.ts_utc.str[:7]
    w = ym_var(T, "wind", 8, d); h = ym_var(T, "hydro_power", 8, d); n = ym_var(T, "nuclear_power", 8, d)
    rows = []
    f = answer("q1139", "How much electricity did Sweden's wind turbines make from January to August 2026, against the same months of each year held?", "", [], rows, [T],
               "Statistics Sweden's monthly electricity supply (TAB1011), wind, hydro and nuclear power, net (MWh), January to August of each year that holds all eight months "
               "(wind from 1997).")
    series_("q1139", f, w, "wind_mwh")
    for y in sorted(w):
        rows.append(row(T, "scb:se", "wind", f"{y}-01-01T00:00:00Z", w[y], "wind power, January to August (MWh)", y))
    set_("q1139", f, "hydro_mwh_2026", h["2026"]); set_("q1139", f, "nuclear_mwh_2026", n["2026"]); set_("q1139", f, "wind_over_nuclear_pct_2026", 100 * w["2026"] / n["2026"])
    A["q1139"]["sentence"] = (f"Sweden's wind turbines made {f['wind_mwh_2026'] / 1e6:.1f} TWh from January to August 2026, {f['change_pct']:.1f}% more than in 2025 and the most of any year held; "
                              f"that is {f['wind_over_nuclear_pct_2026']:.0f}% of what its nuclear plants made ({f['nuclear_mwh_2026'] / 1e6:.1f} TWh).")
    assert f["rank_2026"] == 1

    # ---------------- q1140
    T = "ssb_norway_electricity_monthly"
    d = read(T, usecols=["variable", "ts_utc", "value"]); d = d[d.value.notna()].copy(); d["ym"] = d.ts_utc.str[:7]
    x = ym_var(T, "export", 9, d); i = ym_var(T, "import", 9, d); g = ym_var(T, "total_electricity_generation", 9, d)
    net = {y: x[y] - i[y] for y in x if y in i}
    rows = []
    f = answer("q1140", "How much electricity did Norway sell abroad, net of what it bought, from January to September 2026, against the same months of each year held?", "", [], rows, [T],
               "Statistics Norway's monthly electricity balance (table 14091): exports less imports (MWh), January to September of each year from 1993. A physical flow, not a sale "
               "price: the balance counts electricity crossing the border.")
    series_("q1140", f, net, "net_export_mwh")
    for y in sorted(net):
        rows.append(row(T, "ssb:norway", "export - import", f"{y}-01-01T00:00:00Z", net[y], "net exports, January to September (MWh)", y))
    for y in ("2025", "2026"):
        set_("q1140", f, f"export_mwh_{y}", x[y]); set_("q1140", f, f"import_mwh_{y}", i[y])
        rows.append(row(T, "ssb:norway", "export", f"{y}-01-01T00:00:00Z", x[y], "exports, January to September (MWh)", y))
        rows.append(row(T, "ssb:norway", "import", f"{y}-01-01T00:00:00Z", i[y], "imports, January to September (MWh)", y))
    set_("q1140", f, "net_export_share_of_generation_pct_2026", 100 * net["2026"] / g["2026"]); set_("q1140", f, "years_net_importer", sum(1 for y in net if net[y] < 0))
    for v in ("hydro_power_generation", "gross_electricity_consumption", "total_electricity_generation"):
        z = ym_var(T, v, 9, d)
        set_("q1140", f, f"{v}_mwh_2026", z["2026"]); set_("q1140", f, f"{v}_mwh_2025", z["2025"]); set_("q1140", f, f"{v}_change_pct", pc(z["2026"], z["2025"]))
        for y in ("2025", "2026"):
            rows.append(row(T, "ssb:norway", v, f"{y}-01-01T00:00:00Z", z[y], f"{v}, January to September (MWh)", y))
    A["q1140"]["sentence"] = (f"Norway sold {f['net_export_mwh_2026'] / 1e6:.1f} TWh more electricity abroad than it bought from January to September 2026, against {f['net_export_mwh_2025'] / 1e6:.1f} TWh "
                              f"in the same months of 2025, the most of any year held: {-f['change_pct']:.0f}% less. Its exports fell to {f['export_mwh_2026'] / 1e6:.1f} TWh from {f['export_mwh_2025'] / 1e6:.1f}, "
                              f"and its imports rose to {f['import_mwh_2026'] / 1e6:.1f} TWh from {f['import_mwh_2025'] / 1e6:.1f}.")
    assert f["top_year"] == "2025"
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bg.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBG.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
