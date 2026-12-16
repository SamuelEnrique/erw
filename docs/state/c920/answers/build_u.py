"""Chain 920, Part U, route 1: answer the twenty questions of questions_u.md (q361 to q380) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q361.csv to q380.csv,
their .py and .do files, and answersU.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_u.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(361, 381)]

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


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
NAME = {"AK": "Alaska", "AL": "Alabama", "AR": "Arkansas", "AZ": "Arizona", "CA": "California", "CO": "Colorado", "CT": "Connecticut", "DC": "DC", "DE": "Delaware",
        "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "IA": "Iowa", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana",
        "MA": "Massachusetts", "MD": "Maryland", "ME": "Maine", "MI": "Michigan", "MN": "Minnesota", "MO": "Missouri", "MS": "Mississippi", "MT": "Montana",
        "NC": "North Carolina", "ND": "North Dakota", "NE": "Nebraska", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NV": "Nevada", "NY": "New York",
        "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee",
        "TX": "Texas", "UT": "Utah", "VA": "Virginia", "VT": "Vermont", "WA": "Washington", "WI": "Wisconsin", "WV": "West Virginia", "WY": "Wyoming"}


def median(v):
    v = sorted(v); n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def main():
    mm12 = lambda y: [f"{y}-{mm:02d}" for mm in range(1, 13)]
    T0 = "eia_retail_sales_monthly"
    rs = read(T0, usecols=["entity", "variable", "ts_utc", "value"])
    p_ = rs.entity.str.split(":", expand=True)
    rs = rs.assign(kind=p_[1], st=p_[2], sec=p_[3], m=rs.ts_utc.str[:7])
    CUS = {(r.st, r.sec, r.m): r for r in rs[rs.kind == "customers"].itertuples()}

    # ================= CA. Winter skies and the year's weather
    # ---------------- q361: sunlight in December against June
    T1 = "noaa_uscrn_solar_monthly"
    sr = read(T1, usecols=["entity", "variable", "ts_utc", "value", "x_station", "geo"])
    sr = sr[sr.variable == "solar_radiation"].drop_duplicates(["entity", "ts_utc"])
    rows = []; spec = []
    for r in sr.itertuples():
        mo = r.ts_utc[5:7]
        if mo in ("06", "12"):
            k = "d" if mo == "12" else "j"
            rows.append(row(T1, r.entity, "solar_radiation", r.ts_utc, r.value, f"{k}_{r.entity.split(':')[1]}", f"{r.x_station}; {r.ts_utc[:7]}"))
            rows.append(row(T1, r.entity, "solar_radiation", r.ts_utc, r.value, f"{k}_all", f"{r.x_station}; {r.ts_utc[:7]}"))
    stn = sorted(set(sr.entity.str.split(":").str[1]))
    for s_ in stn:
        spec += [["mean", f"dec_{s_}", f"d_{s_}"], ["mean", f"jun_{s_}", f"j_{s_}"], ["pct", f"dec_vs_jun_{s_}", f"dec_{s_}", f"jun_{s_}"]]
    spec += [["mean", "dec", "d_all"], ["mean", "jun", "j_all"], ["pct", "dec_vs_jun", "dec", "jun"]]
    f = answer("q361", "How much less sunlight reaches the ground in December than in June, and where is December darkest?", "", spec, rows, [T1],
               f"NOAA, U.S. Climate Reference Network: the month's average daily total of sunlight on the ground (global solar radiation, MJ a square meter a day) at the {len(stn)} stations "
               f"the table holds, four in California and four in Texas, near the two grids' solar farms, every December and June held ({sr.ts_utc.min()[:7]} to {sr.ts_utc.max()[:7]}). "
               "Refused in part: the table holds no other station, so the rest of the country is not answered.")
    g = A["q361"]["figures"]
    nm_ = {r.entity.split(":")[1]: r.x_station for r in sr.drop_duplicates("entity").itertuples()}
    dv = {s_: f[f"dec_vs_jun_{s_}"] for s_ in stn}
    dk = min(stn, key=lambda s_: f[f"dec_{s_}"]); br = max(stn, key=lambda s_: f[f"dec_{s_}"])
    g.update({"stations": nm_, "darkest_december": nm_[dk], "brightest_december": nm_[br], "dec_vs_jun_by_station": dv})
    A["q361"]["sentence"] = (f"About {abs(f['dec_vs_jun']):.0f}% less, at the eight stations held in California and Texas: {f['dec']:.1f} MJ a square meter a day in December against {f['jun']:.1f} in June. "
                             f"December is darkest at {nm_[dk].replace('_', ' ')} ({f[f'dec_{dk}']:.1f}, {f[f'dec_vs_jun_{dk}']:+.0f}% on June) and brightest at {nm_[br].replace('_', ' ')} ({f[f'dec_{br}']:.1f}).")

    # ---------------- q362: billion-dollar disasters
    T2 = "noaa_ncei_billion_disasters"
    bd = read(T2, usecols=["event_id", "event_date", "event_type", "x_name", "x_cost_cpi_adjusted_usd", "x_deaths"])
    bd = bd.assign(y=bd.event_date.str[:4])
    rows = []; spec = []
    for r in bd.itertuples():
        rows.append(row(T2, r.event_id, "cost_cpi_adjusted", r.event_date, float(r.x_cost_cpi_adjusted_usd), f"y{r.y}", f"{r.x_name}; {r.event_type}"))
        if "1980" <= r.y <= "1989":
            rows.append(row(T2, r.event_id, "cost_cpi_adjusted", r.event_date, float(r.x_cost_cpi_adjusted_usd), "d1980s", f"{r.x_name}; {r.event_type}"))
        if "2015" <= r.y <= "2024":
            rows.append(row(T2, r.event_id, "cost_cpi_adjusted", r.event_date, float(r.x_cost_cpi_adjusted_usd), "d2015_24", f"{r.x_name}; {r.event_type}"))
    for y in sorted(set(bd.y)):
        spec += [["count", f"n_{y}", f"y{y}"], ["sum", f"usd_{y}", f"y{y}"]]
    spec += [["count", "n_1980s", "d1980s"], ["sum", "usd_1980s", "d1980s"], ["count", "n_2015_24", "d2015_24"], ["sum", "usd_2015_24", "d2015_24"]]
    f = answer("q362", "How many billion-dollar weather disasters hit the US in 2025, against the 1980s?", "", spec, rows, [T2],
               "NOAA NCEI, U.S. Billion-Dollar Weather and Climate Disasters: events of a billion dollars or more, costs adjusted by NCEI to the consumer price index, 1980 to 2024. "
               "Refused in part: NCEI retired the product in 2025, so 2025 is not held; 2024 is the newest year.")
    g = A["q362"]["figures"]
    ny = {int(k[2:]): v for k, v in f.items() if k.startswith("n_") and k[2:].isdigit()}
    g.update({"n_by_year": ny, "max_year": max(ny, key=ny.get), "per_year_1980s": f["n_1980s"] / 10, "per_year_2015_24": f["n_2015_24"] / 10})
    A["q362"]["sentence"] = (f"2025 is not held: NOAA retired the count. In 2024 there were {ny[2024]}, against {g['per_year_1980s']:.1f} a year in the 1980s; "
                             f"{f['n_2015_24']:.0f} in the ten years 2015 to 2024 (${f['usd_2015_24'] / 1e9:,.0f} billion in 2024 dollars) against {f['n_1980s']:.0f} in the 1980s (${f['usd_1980s'] / 1e9:,.0f} billion).")

    # ---------------- q363: winter storm disaster declarations
    T3 = "fema_disaster_declarations"
    fd = read(T3, usecols=["event_id", "event_date", "event_type", "x_incident_type", "x_disaster_number", "x_state", "x_title"])
    ws = fd[fd.x_incident_type.isin(["Winter Storm", "Severe Ice Storm", "Snowstorm"])].sort_values("event_date").drop_duplicates("x_disaster_number")
    rows = []; spec = []
    for r in ws.itertuples():
        rows.append(row(T3, f"fema:{r.x_disaster_number}", "declaration", r.event_date, 1, f"y{r.event_date[:4]}", f"{r.x_state}; {r.x_incident_type}; {r.event_type}; {r.x_title}"))
    ys = sorted(set(ws.event_date.str[:4]))
    for y in range(2015, 2027):
        if str(y) in ys:
            spec += [["count", f"n_{y}", f"y{y}"]]
    f = answer("q363", "How many disasters were declared for winter storms in 2025, against the winters before?", "", spec, rows, [T3],
               "FEMA, OpenFEMA disaster declarations from 2015: each declaration (major disaster, emergency) whose incident type is winter storm, severe ice storm or snowstorm, counted once "
               f"however many counties it names, by the year it was declared. 2026 is held to {fd.event_date.max()}. A declaration follows a governor's request, so it counts storms that "
               "overwhelmed a state, not every storm.")
    g = A["q363"]["figures"]
    nb = {y: f.get(f"n_{y}", 0) for y in range(2015, 2027)}
    st26 = sorted(set(x["label"].split("; ")[0] for x in rows if x["role"] == "y2026"))
    g.update({"n_by_year": nb, "states_2026": st26, "n_states_2026": len(st26), "held_to": fd.event_date.max()})
    A["q363"]["sentence"] = (f"Few in 2025, a flood of them in 2026: {nb[2025]} winter-storm declarations in 2025, against {nb[2026]} in 2026 to {fd.event_date.max()} ({len(st26)} states and territories), "
                             f"the most of any year from 2015; the next most {max(v for y, v in nb.items() if y != 2026)} in {max((y for y in nb if y != 2026), key=nb.get)}.")

    # ---------------- q364: wildfire acres
    T4 = "wfigs_wildfires"
    wf = read(T4, usecols=["event_id", "event_date", "x_name", "x_state", "x_incident_size_acres", "x_final_acres"])
    rows = []; spec = []
    for r in wf.itertuples():
        if r.x_incident_size_acres == r.x_incident_size_acres:
            rows.append(row(T4, r.event_id, "incident_size_acres", r.event_date, float(r.x_incident_size_acres), f"y{r.event_date[:4]}", f"{r.x_name}; {r.x_state}"))
    for y in sorted(set(wf.event_date.str[:4])):
        spec += [["sum", f"acres_{y}", f"y{y}"], ["count", f"n_{y}", f"y{y}"], ["max", f"max_{y}", f"y{y}"], ["argmax", f"max_at_{y}", f"y{y}"]]
    f = answer("q364", "How many acres burned in American wildfires in 2025, against 2020?", "", spec, rows, [T4],
               "NIFC, WFIGS incident locations: wildfires of 1,000 acres or more discovered from 2015, each fire's incident size in acres as the record gives it, by the year discovered; 2026 is "
               f"held to {wf.event_date.max()}. Smaller fires are not in the table, and a fire's final size may differ. Refused in part: no table holds a state's area, so that comparison is not made.")
    g = A["q364"]["figures"]
    ac = {int(k[6:]): v for k, v in f.items() if k.startswith("acres_")}
    g.update({"acres_by_year": ac, "max_year": max(ac, key=ac.get), "min_year": min((y for y in ac if y < 2026), key=ac.get), "held_to": wf.event_date.max()})
    A["q364"]["sentence"] = (f"About {ac[2025] / 1e6:.1f} million acres in fires of 1,000 acres or more found in 2025, under half of 2020's {ac[2020] / 1e6:.1f} million; the most of the years held was "
                             f"{g['max_year']} ({ac[g['max_year']] / 1e6:.1f} million). 2026 has {ac[2026] / 1e6:.1f} million to {wf.event_date.max()}.")

    # ---------------- q365: El Nino or La Nina
    T5 = "noaa_cpc_oni_monthly"
    on = read(T5, usecols=["entity", "variable", "ts_utc", "value", "x_season"])
    on = on[on.variable == "oni_anomaly"].drop_duplicates("ts_utc").sort_values("ts_utc")
    last = on.iloc[-1]; ssn = last.x_season
    rows = []
    for r in on[on.x_season == ssn].itertuples():
        rows.append(row(T5, r.entity, "oni_anomaly", r.ts_utc, r.value, "same", f"{r.x_season} {r.ts_utc[:4]}"))
    rows.append(row(T5, last.entity, "oni_anomaly", last.ts_utc, last.value, "now", f"{ssn} {last.ts_utc[:4]}"))
    for r in on.itertuples():
        rows.append(row(T5, r.entity, "oni_anomaly", r.ts_utc, r.value, "all", f"{r.x_season}, centred on {r.ts_utc[:7]}"))
    dj = on[(on.x_season == "DJF") & (on.ts_utc.str[:4] == "2026")].iloc[0]
    rows.append(row(T5, dj.entity, "oni_anomaly", dj.ts_utc, dj.value, "last_winter", "DJF 2026"))
    spec = [["val", "now", "now"], ["rank", "rank_from_lowest", "same", f"{ssn} {last.ts_utc[:4]}"], ["count", "n_same_season", "same"], ["max", "max_same", "same"], ["argmax", "max_same_at", "same"],
            ["max", "max_all", "all"], ["argmax", "max_all_at", "all"], ["val", "last_winter", "last_winter"]]
    f = answer("q365", "Is this winter an El Nino or a La Nina one, and how strong?", "", spec, rows, [T5],
               f"NOAA Climate Prediction Center, the Oceanic Nino Index: the three-month mean of the sea's warmth in the Nino 3.4 region against normal, degrees C; the newest season held is "
               f"{ssn} {last.ts_utc[:4]} (July to September). CPC calls +0.5 or more El Nino and -0.5 or less La Nina; the season of December to February is not yet held, and CPC revises recent seasons.")
    g = A["q365"]["figures"]
    same_ = sorted([(x["label"], x["value"]) for x in rows if x["role"] == "same"], key=lambda t: -t[1])
    g.update({"season": ssn, "top5_same_season": same_[:5], "rank_from_highest": f["n_same_season"] + 1 - f["rank_from_lowest"]})
    A["q365"]["sentence"] = (f"El Nino, the warmest July to September since 1950: in {MON[int(last.ts_utc[5:7]) - 2]} to {MON[int(last.ts_utc[5:7])]} {last.ts_utc[:4]} the index stood at {last.value:+.2f} C, "
                             f"rank {g['rank_from_highest']:.0f} from the top of {f['n_same_season']:.0f} for those months since 1950 (next {same_[1][0][4:]}, {same_[1][1]:+.2f}). The highest of any season held: "
                             f"{f['max_all']:+.2f}, {f['max_all_at']}. Last winter's index (December to February) was {f['last_winter']:+.2f}.")

    # ---------------- q366: Atlantic hurricanes
    T6 = "nhc_hurdat2_track_points"
    hu = read(T6, usecols=["event_id", "event_date", "event_type", "x_storm_id", "x_storm_name", "x_basin", "x_record", "x_max_wind_kt"])
    hu = hu[hu.x_basin == "atlantic"].assign(y=lambda x: x.x_storm_id.str[-4:])
    rows = []; spec = []
    for sid, d_ in hu.groupby("x_storm_id"):
        y = sid[-4:]; nmx = d_.x_storm_name.iloc[0]
        if d_.event_type.isin(["tropical_storm", "hurricane", "subtropical_storm"]).any():
            rows.append(row(T6, f"nhc:{sid}", "max_wind_kt", d_.event_date.max(), float(d_.x_max_wind_kt.max()), f"named{y}", nmx))
        if (d_.event_type == "hurricane").any():
            rows.append(row(T6, f"nhc:{sid}", "max_wind_kt", d_.event_date.max(), float(d_.x_max_wind_kt.max()), f"hu{y}", nmx))
            if (d_.x_max_wind_kt >= 96).any():
                rows.append(row(T6, f"nhc:{sid}", "max_wind_kt", d_.event_date.max(), float(d_.x_max_wind_kt.max()), f"major{y}", nmx))
        lf = d_[(d_.x_record == "L") & (d_.event_type == "hurricane")]
        if len(lf):
            rows.append(row(T6, f"nhc:{sid}", "landfalls_as_hurricane", lf.event_date.min(), len(lf), f"lf{y}", nmx))
    for y in sorted(set(hu.y)):
        for k_ in ("named", "hu", "major", "lf"):
            if any(x["role"] == f"{k_}{y}" for x in rows):
                spec += [["count", f"{k_}_{y}", f"{k_}{y}"]]
    f = answer("q366", "How many Atlantic hurricanes were there in 2025, and how many reached the US?", "", spec, rows, [T6],
               f"NOAA NHC, HURDAT2 best tracks, the Atlantic, 2000 to 2025 (held to {hu.event_date.max()}): storms that reached tropical or subtropical storm strength at any fix, storms that "
               "reached hurricane strength, those with winds of 96 knots or more (category 3 and up), and storms with a landfall record at hurricane strength, anywhere. "
               "Refused in part: the table marks a landfall but does not name the country, so how many reached the US is not answered.")
    g = A["q366"]["figures"]
    hy = {int(y): f.get(f"hu_{y}", 0) for y in sorted(set(hu.y))}; ny_ = {int(y): f.get(f"named_{y}", 0) for y in sorted(set(hu.y))}
    g.update({"hurricanes_by_year": hy, "named_by_year": ny_, "median_hurricanes_2000_2024": median([hy[y] for y in range(2000, 2025)]),
              "median_named_2000_2024": median([ny_[y] for y in range(2000, 2025)]), "hurricanes_2025": sorted(x["label"] for x in rows if x["role"] == "hu2025")})
    A["q366"]["sentence"] = (f"{hy[2025]} hurricanes in 2025 of {ny_[2025]} named storms, against a middle year of {g['median_hurricanes_2000_2024']:.0f} hurricanes and {g['median_named_2000_2024']:.0f} named storms "
                             f"from 2000 to 2024; {f.get('major_2025', 0):.0f} reached category 3 or more, and {f.get('lf_2025', 0):.0f} made landfall as a hurricane somewhere. Whether it was the US the table does not say.")

    # ================= CB. Oil, gas and the atom
    # ---------------- q367: nuclear inspection findings
    T7 = "nrc_rop_findings"
    rp = read(T7, usecols=["event_id", "event_date", "event_type", "status", "parties"])
    rows = []; spec = []
    for r in rp[rp.event_date >= "2010"].itertuples():
        y = r.event_date[:4]
        rows.append(row(T7, r.event_id, "finding", r.event_date, 1, f"y{y}", f"{r.parties}; {r.status}"))
        if r.status != "green":
            rows.append(row(T7, r.event_id, "finding", r.event_date, 1, f"g{y}", f"{r.parties}; {r.status}"))
    for y in range(2010, 2026):
        spec += [["count", f"n_{y}", f"y{y}"]]
        if any(x["role"] == f"g{y}" for x in rows):
            spec += [["count", f"above_green_{y}", f"g{y}"]]
    f = answer("q367", "How many safety findings did inspectors give America's nuclear plants this year, against ten years ago?", "", spec, rows, [T7],
               f"NRC, Reactor Oversight Process findings and violations, by the date issued, 2010 to {rp.event_date.max()}; 2025 is held only to {rp.event_date.max()} and 2026 not at all. "
               "Green is the lowest safety significance; white, yellow and red higher. More findings may mean more problems or closer inspection; the table cannot tell.")
    g = A["q367"]["figures"]
    nb = {y: f[f"n_{y}"] for y in range(2010, 2026)}; ag = {y: f.get(f"above_green_{y}", 0) for y in range(2010, 2026)}
    g.update({"n_by_year": nb, "above_green_by_year": ag, "min_year_full": min(range(2010, 2025), key=nb.get), "held_to": rp.event_date.max()})
    A["q367"]["sentence"] = (f"Fewer: inspectors issued {nb[2024]} findings in 2024, the newest full year held, against {nb[2014]} in 2014 ({(nb[2024] / nb[2014] - 1) * 100:+.0f}%); the fewest was "
                             f"{g['min_year_full']} ({nb[g['min_year_full']]}). Above green, the lowest level: {ag[2024]} in 2024, {ag[2014]} in 2014.")

    # ---------------- q368: new reactor designs at the NRC
    T8 = "nrc_advanced_reactor_preapplicants"
    pa = read(T8, usecols=["entity_id", "name", "x_technology", "x_microreactor", "x_active"])
    rows = []; spec = []
    for r in pa.itertuples():
        if r.x_active == "yes":
            rows.append(row(T8, r.entity_id, "preapplicant", "", 1, "active", f"{r.name}; {r.x_technology}"))
            rows.append(row(T8, r.entity_id, "preapplicant", "", 1, "t_" + r.x_technology.split()[0].lower().strip("/"), r.name))
            if r.x_microreactor == "yes":
                rows.append(row(T8, r.entity_id, "preapplicant", "", 1, "micro", r.name))
    spec = [["count", "active", "active"], ["count", "micro", "micro"]] + [["count", k_, k_] for k_ in sorted(set(x["role"] for x in rows if x["role"].startswith("t_")))]
    f = answer("q368", "How many new kinds of reactor are talking to the government's nuclear regulator, and what do they run on?", "", spec, rows, [T8],
               "NRC, the applicants and vendors in pre-application engagement for advanced reactors, by the technology the NRC's table names, active only (2 inactive left out). "
               "A row is a company or design in talks, not an application filed. Refused in part: the fuel each design uses is not in the table; its technology is.")
    g = A["q368"]["figures"]
    tc = {x["label"].split("; ")[1] for x in rows if x["role"] == "active"}
    g["technologies"] = {t_: sum(1 for x in rows if x["role"] == "active" and x["label"].endswith("; " + t_)) for t_ in tc}
    tg = sorted(((k_.replace("Other Designs/ Not Specified", "other or unspecified designs"), v_) for k_, v_ in g["technologies"].items()), key=lambda t: -t[1])
    A["q368"]["sentence"] = (f"{f['active']:.0f} companies and designs are in talks with the NRC before applying: {tg[0][1]} {tg[0][0].lower()}, {tg[1][1]} {tg[1][0].lower()}, {tg[2][1]} {tg[2][0].lower()}; "
                             f"{f['micro']:.0f} are microreactors. The table gives their technology, not their fuel.")

    # ---------------- q369: gas wells
    T9, T10 = "eia_gas_wells_annual", "eia_gas_balance_annual"
    gw = read(T9, usecols=["entity", "variable", "ts_utc", "value"])
    gw = gw[gw.entity == "eia_gas_wells:XDG:NUS"].drop_duplicates("ts_utc")
    gb = read(T10, usecols=["entity", "variable", "ts_utc", "value"])
    gb = gb[(gb.entity == "eia_gas_balance:FPD:NUS") & (gb.variable == "dry_production")].drop_duplicates("ts_utc")
    rows = []; spec = []
    lw = gw.ts_utc.max()[:4]
    for y in ("2000", "2010", "2014", lw):
        w_ = gw[gw.ts_utc.str.startswith(y)]
        d_ = gb[gb.ts_utc.str.startswith(y)]
        if len(w_):
            rows.append(row(T9, w_.iloc[0].entity, "gas_wells", w_.iloc[0].ts_utc, w_.iloc[0].value, f"w{y}", y))
            spec += [["val", f"wells_{y}", f"w{y}"]]
        if len(d_):
            rows.append(row(T10, d_.iloc[0].entity, "dry_production", d_.iloc[0].ts_utc, d_.iloc[0].value, f"p{y}", y))
            spec += [["val", f"mmcf_{y}", f"p{y}"]]
            if len(w_):
                spec += [["ratio", f"mmcf_per_well_{y}", f"mmcf_{y}", f"wells_{y}"]]
    pk = gw.loc[gw.value.idxmax()]
    rows.append(row(T9, pk.entity, "gas_wells", pk.ts_utc, pk.value, "peak", pk.ts_utc[:4]))
    spec += [["val", "wells_peak", "peak"], ["pct", "wells_vs_2010", f"wells_{lw}", "wells_2010"], ["pct", "mmcf_vs_2010", f"mmcf_{lw}", "mmcf_2010"],
             ["pct", "per_well_vs_2010", f"mmcf_per_well_{lw}", "mmcf_per_well_2010"]]
    f = answer("q369", "How many gas wells are producing in the US, against 2010, and how much does each make?", "", spec, rows, [T9, T10],
               f"EIA, producing natural gas and gas condensate wells, the US, a year (held 1989 to {lw}: {lw} is the newest year, so not 2025); EIA's dry natural gas production, million cubic feet. "
               "Gas from oil wells is in the production but not in the well count, so gas a well is an upper bound, not a well's own output.")
    g = A["q369"]["figures"]; g["newest_year"] = lw; g["peak_year"] = pk.ts_utc[:4]
    A["q369"]["sentence"] = (f"Fewer wells, more gas: {f[f'wells_{lw}']:,.0f} gas wells were producing in {lw}, the newest year held, {f['wells_vs_2010']:+.0f}% on 2010 (peak {f['wells_peak']:,.0f} in {pk.ts_utc[:4]}); "
                             f"the country's dry gas was {f['mmcf_vs_2010']:+.0f}% on 2010, so gas for each gas well rose {f['per_well_vs_2010']:.0f}% (an upper bound: oil wells give gas too).")

    # ---------------- q370: federal revenue from oil, gas and coal
    T11 = "onrr_revenue_monthly"
    orv = read(T11, usecols=["entity", "variable", "ts_utc", "value", "x_land_class", "x_land_category", "x_commodity", "x_revenue_type"])
    orv = orv[orv.x_land_class == "Federal"].assign(y=lambda x: x.ts_utc.str[:4])
    rows = []; spec = []
    lmo = orv.ts_utc.max()[:7]; km = int(lmo[5:])
    for y in ("2024", "2025"):
        d_ = orv[orv.y == y].groupby(["x_commodity"]).value.sum()
        for c_, v in d_.items():
            rows.append(row(T11, f"onrr_federal:{c_}", "revenue_year", f"{y}-01-01T00:00:00Z", v, f"y{y}", c_))
            rows.append(row(T11, f"onrr_federal:{c_}", "revenue_year", f"{y}-01-01T00:00:00Z", v, f"c{y}_{c_.split()[0].lower()}", c_))
        spec += [["sum", f"usd_{y}", f"y{y}"]]
    for y in ("2025", "2026"):
        d_ = orv[(orv.y == y) & (orv.ts_utc.str[5:7].astype(int) <= km)].groupby("x_commodity").value.sum()
        for c_, v in d_.items():
            rows.append(row(T11, f"onrr_federal:{c_}", "revenue_ytd", f"{y}-01-01T00:00:00Z", v, f"ytd{y}", c_))
        spec += [["sum", f"ytd_{y}", f"ytd{y}"]]
    for y in ("2025", "2026"):
        d_ = orv[(orv.y == y) & (orv.ts_utc.str[5:7].astype(int) <= km)].groupby("x_revenue_type").value.sum()
        for t_, v in d_.items():
            rows.append(row(T11, f"onrr_federal_type:{t_}", "revenue_ytd", f"{y}-01-01T00:00:00Z", v, f"rt{y}_{t_.split()[0].lower()}", t_))
    for t_ in sorted(set(x["role"][7:] for x in rows if x["role"].startswith("rt2026_") or x["role"].startswith("rt2025_"))):
        for y in ("2025", "2026"):
            if any(x["role"] == f"rt{y}_{t_}" for x in rows):
                spec += [["sum", f"ytd_{y}_{t_}", f"rt{y}_{t_}"]]
    for c_ in sorted(set(x["role"][6:] for x in rows if x["role"].startswith("c2025_"))):
        spec += [["sum", f"usd_2025_{c_}", f"c2025_{c_}"]]
    spec += [["pct", "usd_2025_vs_2024", "usd_2025", "usd_2024"], ["pct", "ytd_2026_vs_2025", "ytd_2026", "ytd_2025"]]
    f = answer("q370", "How much did the federal government collect from oil, gas and coal on public land and offshore in 2025?", "", spec, rows, [T11],
               f"ONRR, revenue collected (royalties, rents, bonuses and the rest), federal onshore and offshore land, each commodity summed over the counties and offshore regions; Native American "
               f"land is left out (its revenue goes to the tribes and owners). Each month as ONRR publishes it, held to {lmo}; a correction can be negative.")
    g = A["q370"]["figures"]; g["held_to"] = lmo
    g["ytd_by_type"] = {k_[4:]: v_ for k_, v_ in f.items() if k_.startswith("ytd_20") and k_.count("_") >= 2 and "_vs_" not in k_}
    bon = (f.get("ytd_2026_bonus", 0), f.get("ytd_2025_bonus", 0))
    A["q370"]["sentence"] = (f"${f['usd_2025'] / 1e9:.1f} billion in 2025 from federal land and offshore, {f['usd_2025_vs_2024']:+.0f}% on 2024: oil ${f['usd_2025_oil'] / 1e9:.1f} billion, gas ${f['usd_2025_gas'] / 1e9:.1f} billion, "
                             f"coal ${f['usd_2025_coal'] / 1e9:.2f} billion. January to {MON[km - 1]} 2026 brought ${f['ytd_2026'] / 1e9:.1f} billion, {f['ytd_2026_vs_2025']:+.0f}% on those months of 2025"
                             + (f", of which bonuses (paid for new leases) ${bon[0] / 1e9:.1f} billion against ${bon[1] / 1e9:.1f} billion." if bon[0] else "."))

    # ---------------- q371: offshore incidents
    T12 = "bsee_offshore_incidents"
    bs = read(T12, usecols=["event_id", "event_date", "x_year", "x_fatalities", "x_injuries", "x_fire", "x_explosion", "x_loss_of_well_control", "x_gas_release"])
    rows = []; spec = []
    for r in bs.itertuples():
        y = str(r.x_year)
        rows.append(row(T12, r.event_id, "incident", r.event_date, 1, f"n{y}", y))
        if r.x_fire == "Y":
            rows.append(row(T12, r.event_id, "fire", r.event_date, 1, f"fire{y}", y))
        if float(r.x_injuries or 0) > 0:
            rows.append(row(T12, r.event_id, "injuries", r.event_date, float(r.x_injuries), f"inj{y}", y))
        if float(r.x_fatalities or 0) > 0:
            rows.append(row(T12, r.event_id, "fatalities", r.event_date, float(r.x_fatalities), f"fat{y}", y))
    yb = sorted(set(str(x) for x in bs.x_year))
    for y in yb:
        spec += [["count", f"n_{y}", f"n{y}"], ["count", f"fires_{y}", f"fire{y}"], ["sum", f"injuries_{y}", f"inj{y}"]]
        if any(x["role"] == f"fat{y}" for x in rows):
            spec += [["sum", f"deaths_{y}", f"fat{y}"]]
    f = answer("q371", "How many fires, injuries and spills were there on offshore oil and gas platforms in 2025, against 2010?", "", spec, rows, [T12],
               f"BSEE, offshore incidents for public use, the years the table holds ({', '.join(yb)}): incidents, fires, injuries and deaths as reported. Refused in part: 2010 and 2025 are not "
               "held, and the table has no spill volumes, so spills are not answered. More incidents may mean more reported, not more dangerous; the table cannot tell.")
    g = A["q371"]["figures"]; g["years_held"] = yb
    A["q371"]["sentence"] = (f"2010 and 2025 are not held. In {yb[-1]} operators reported {f[f'n_{yb[-1]}']:,.0f} incidents offshore, {f[f'fires_{yb[-1]}']:.0f} of them fires, and {f[f'injuries_{yb[-1]}']:.0f} people injured, "
                             f"against {f[f'n_{yb[0]}']:.0f} incidents, {f[f'fires_{yb[0]}']:.0f} fires and {f[f'injuries_{yb[0]}']:.0f} injured in {yb[0]}. Deaths in the six years held: {sum(f.get(f'deaths_{y}', 0) for y in yb):.0f}.")

    # ================= CC. Wind, sun and the home
    # ---------------- q372, q373: wind turbines
    T13 = "uswtdb_wind_turbines"
    wt = read(T13, usecols=["entity_id", "state", "project_year", "capacity_mw", "hub_height_m", "rotor_diameter_m", "total_height_m"])
    rows = []
    for r in wt.itertuples():
        rows.append(row(T13, r.entity_id, "capacity_mw", "", r.capacity_mw if r.capacity_mw == r.capacity_mw else 0.0, f"s_{r.state}", r.state))
        rows.append(row(T13, r.entity_id, "capacity_mw", "", r.capacity_mw if r.capacity_mw == r.capacity_mw else 0.0, "all", r.state))
    sts = sorted(set(wt.state.dropna()))
    spec = [["count", "n", "all"], ["sum", "mw", "all"]] + [["count", f"n_{s_}", f"s_{s_}"] for s_ in sts] + [["sum", f"mw_{s_}", f"s_{s_}"] for s_ in sts]
    f = answer("q372", "How many wind turbines stand in the US, and which state has the most?", "", spec, rows, [T13],
               "USGS U.S. Wind Turbine Database, every utility-scale turbine on land and offshore as the database lists them (installed turbines; small single turbines are not in it); "
               "a turbine with no capacity given counts in the number and as zero in the megawatts.")
    g = A["q372"]["figures"]
    cn = {s_: f[f"n_{s_}"] for s_ in sts}; rk = sorted(cn, key=lambda s_: -cn[s_])
    g.update({"rank": ",".join(rk), "top5": {s_: cn[s_] for s_ in rk[:5]}, "n_states": len(sts), "tx_share": cn["TX"] / f["n"] * 100})
    A["q372"]["sentence"] = (f"{f['n']:,.0f} turbines, {f['mw'] / 1e3:,.0f} GW, in {len(sts)} states and territories. Texas has the most by far, {cn['TX']:,.0f} ({g['tx_share']:.0f}%), then {NAME.get(rk[1], rk[1])} "
                             f"({cn[rk[1]]:,.0f}), {NAME.get(rk[2], rk[2])} ({cn[rk[2]]:,.0f}) and {NAME.get(rk[3], rk[3])} ({cn[rk[3]]:,.0f})"
                             + ("." if "CA" in rk[:4] else f"; California is {rk.index('CA') + 1}th ({cn['CA']:,.0f})."))
    rows = []
    for r in wt[wt.total_height_m.notna() & wt.project_year.notna()].itertuples():
        y = int(r.project_year)
        if y in (2005, 2015, 2025) or y == int(wt.project_year.max()):
            rows.append(row(T13, r.entity_id, "total_height_m", "", r.total_height_m, f"h{y}", r.state))
            rows.append(row(T13, r.entity_id, "rotor_diameter_m", "", r.rotor_diameter_m, f"r{y}", r.state))
    ly = int(wt.project_year.max())
    spec = []
    for y in sorted(set([2005, 2015, 2025, ly])):
        spec += [["mean", f"height_{y}", f"h{y}"], ["mean", f"rotor_{y}", f"r{y}"], ["count", f"n_{y}", f"h{y}"]]
    spec += [["pct", "height_2025_vs_2005", "height_2025", "height_2005"], ["diff", "height_gain_m", "height_2025", "height_2005"]]
    f = answer("q373", "How much taller is a wind turbine built in 2025 than one built in 2005?", "", spec, rows, [T13],
               "USGS U.S. Wind Turbine Database: each turbine's total height to the tip of the blade, meters, and rotor diameter, the mean over turbines by the project's year online, "
               "where the database gives a height. Refused in part: no table holds the Statue of Liberty's height, so that comparison is not made.")
    g = A["q373"]["figures"]; g["newest_project_year"] = ly
    A["q373"]["sentence"] = (f"About {f['height_gain_m']:.0f} meters taller: a turbine built in 2025 stood {f['height_2025']:.0f} meters to the tip of its blade on average ({f['n_2025']:,.0f} turbines), against "
                             f"{f['height_2005']:.0f} meters in 2005 ({f['height_2025_vs_2005']:+.0f}%); its rotor {f['rotor_2025']:.0f} meters across, against {f['rotor_2005']:.0f}.")

    # ---------------- q374: home solar price
    T14 = "lbnl_tracking_the_sun"
    ts_ = read(T14, usecols=["entity", "variable", "ts_utc", "value"])
    ts_ = ts_[ts_.entity.str.endswith("_res") & ~ts_.entity.str.endswith("_non_res")].assign(y=lambda x: x.ts_utc.str[:4], st=lambda x: x.entity.str[4:6].str.upper())
    pv = ts_.pivot_table(index=["st", "y"], columns="variable", values="value")
    rows = []; spec = []; both = []
    for s_ in sorted(set(ts_.st)):
        ok_ = all((s_, y) in pv.index and pv.loc[(s_, y)].get("systems_priced", 0) >= 100 and pv.loc[(s_, y)].get("price_median", float("nan")) == pv.loc[(s_, y)].get("price_median", float("nan")) for y in ("2010", "2023"))
        if ok_:
            both.append(s_)
            for y in ("2010", "2023"):
                e_ = ts_[(ts_.st == s_) & (ts_.y == y) & (ts_.variable == "price_median")].iloc[0]
                rows.append(row(T14, e_.entity, "price_median", e_.ts_utc, e_.value, f"p{y}_{s_}", f"{s_}; {y}"))
            spec += [["val", f"usd_kw_2010_{s_}", f"p2010_{s_}"], ["val", f"usd_kw_2023_{s_}", f"p2023_{s_}"], ["pct", f"chg_{s_}", f"usd_kw_2023_{s_}", f"usd_kw_2010_{s_}"]]
    f = answer("q374", "What does a home solar system cost a watt now, against 2010?", "", spec, rows, [T14],
               "Berkeley Lab, Tracking the Sun, the 2024 public data file: the median installed price of home systems over their DC size, dollars a kW (a thousand watts), by state and year installed, "
               "unscreened (not Berkeley Lab's own reported figure), in dollars of each year; 2023 is the last full year in the file (2024 holds few systems). States with 100 priced systems or more in "
               "both 2010 and 2023. The file holds 27 states; no national median can be made from state medians.")
    g = A["q374"]["figures"]
    ch = {s_: f[f"chg_{s_}"] for s_ in both}
    g.update({"states": both, "n_states": len(both), "median_change_pct": median(list(ch.values())), "range_change_pct": [min(ch.values()), max(ch.values())],
              "change_min": min(ch.values()), "change_max": max(ch.values()), "ca": [f.get("usd_kw_2010_CA"), f.get("usd_kw_2023_CA")]})
    A["q374"]["sentence"] = (f"About {abs(g['median_change_pct']):.0f}% less, in dollars of each year, homes only: in the middle one of {len(both)} states with enough systems, the median home system cost {abs(g['median_change_pct']):.0f}% less a watt in 2023 than in 2010 "
                             f"(from {min(ch.values()):+.0f}% to {max(ch.values()):+.0f}%). California: ${f['usd_kw_2023_CA'] / 1e3:.2f} a watt in 2023, against ${f['usd_kw_2010_CA'] / 1e3:.2f} in 2010.")

    # ---------------- q375: demand response for homes
    T15 = "eia861_demand_response"
    dr = read(T15, usecols=["entity", "variable", "ts_utc", "value", "x_state"])
    dr = dr.assign(y=dr.ts_utc.str[:4])
    rows = []; spec = []
    for y in ("2015", "2025"):
        for v in ("customers_enrolled_residential", "potential_peak_savings_residential", "actual_peak_savings_residential", "customer_incentives_residential"):
            for r in dr[(dr.y == y) & (dr.variable == v)].itertuples():
                rows.append(row(T15, r.entity, v, r.ts_utc, r.value, f"{v.split('_')[0]}{y}", r.x_state))
        for m_ in mm12(y):
            r = CUS[("US", "RES", m_)]; rows.append(row(T0, r.entity, "customers", r.ts_utc, r.value, f"h{y}", m_))
        spec += [["sum", f"enrolled_{y}", f"customers{y}"], ["sum", f"potential_mw_{y}", f"potential{y}"], ["sum", f"actual_mw_{y}", f"actual{y}"], ["sum", f"incentives_{y}", f"customer{y}"],
                 ["mean", f"homes_{y}", f"h{y}"], ["share", f"share_{y}", f"enrolled_{y}", f"homes_{y}"], ["ratio", f"usd_per_enrolled_{y}", f"incentives_{y}", f"enrolled_{y}"]]
    f = answer("q375", "How many American homes let the utility switch something off on a hot day, and what do they save the grid?", "", spec, rows, [T15, T0],
               "EIA-861, demand response programs: homes enrolled, the peak savings they could give and gave (MW), and the incentives paid, summed over utilities, 2015 and 2025; against the year's "
               "average home accounts (EIA-861M). A home in two programs may count twice; what is switched off (air conditioner, water heater, thermostat) is not in the table.")
    g = A["q375"]["figures"]
    A["q375"]["sentence"] = (f"About one home in {100 / f['share_2025']:.0f}: {f['enrolled_2025'] / 1e6:.1f} million homes were enrolled in 2025 ({f['share_2025']:.1f}% of home accounts), against {f['enrolled_2015'] / 1e6:.1f} million in 2015. "
                             f"Together they could cut {f['potential_mw_2025'] / 1e3:.1f} GW at the peak and did cut {f['actual_mw_2025'] / 1e3:.1f} GW; they were paid ${f['incentives_2025'] / 1e6:.0f} million, about ${f['usd_per_enrolled_2025']:.0f} a home.")

    # ---------------- q376: smart meters
    T16 = "eia_meters_state_annual"
    me = read(T16, usecols=["entity", "variable", "ts_utc", "value"])
    p3 = me.entity.str.split(":", expand=True)
    me = me.assign(st=p3[1], tech=p3[2], sec=p3[3], y=me.ts_utc.str[:4])
    me = me[(me.sec == "RES") & me.st.isin(STATES) & me.tech.isin(["advanced_meter_infrastructure", "all_meters"])]
    lyr = me[me.tech == "advanced_meter_infrastructure"].y.max()
    rows = []; spec = []
    for y in ("2013", lyr):
        for r in me[me.y == y].itertuples():
            k_ = "ami" if r.tech == "advanced_meter_infrastructure" else "all"
            rows.append(row(T16, r.entity, "meters", r.ts_utc, r.value, f"{k_}{y}", r.st))
            if y == lyr:
                rows.append(row(T16, r.entity, "meters", r.ts_utc, r.value, f"{k_}_{r.st}", r.st))
        spec += [["sum", f"ami_{y}", f"ami{y}"], ["sum", f"all_{y}", f"all{y}"], ["share", f"share_{y}", f"ami_{y}", f"all_{y}"]]
    sm = sorted(set(me[(me.y == lyr) & (me.tech == "advanced_meter_infrastructure")].st) & set(me[(me.y == lyr) & (me.tech == "all_meters")].st))
    for s_ in sm:
        spec += [["sum", f"ami_{s_}", f"ami_{s_}"], ["sum", f"all_{s_}", f"all_{s_}"], ["share", f"sh_{s_}", f"ami_{s_}", f"all_{s_}"]]
    f = answer("q376", "How many American homes have a smart meter, state by state?", "", spec, rows, [T16],
               f"EIA, state electricity profiles: homes' meters by technology, {lyr} and 2013. The table gives meters by technology only to {lyr}, and all meters to {me.y.max()}, so {lyr} is the newest year answered. A smart meter here is advanced metering infrastructure (AMI), which sends "
               "readings both ways; automatic meter reading, read by a passing van, is not counted. The states summed, DC included.")
    g = A["q376"]["figures"]
    sh = {s_: f[f"sh_{s_}"] for s_ in sm}; rk = sorted(sh, key=lambda s_: -sh[s_])
    g.update({"rank": ",".join(rk), "bottom5": {s_: sh[s_] for s_ in rk[-5:]}, "n_over_90": sum(1 for v in sh.values() if v > 90), "n_under_50": sum(1 for v in sh.values() if v < 50), "year": lyr})
    A["q376"]["sentence"] = (f"Most: {f[f'ami_{lyr}'] / 1e6:.0f} million of the {f[f'all_{lyr}'] / 1e6:.0f} million home meters in {lyr} were smart meters ({f[f'share_{lyr}']:.0f}%), against {f['share_2013']:.0f}% in 2013. "
                             f"Over 90% in {g['n_over_90']} states; under half in {g['n_under_50']}, the fewest in {NAME[rk[-1]]} ({sh[rk[-1]]:.0f}%) and {NAME[rk[-2]]} ({sh[rk[-2]]:.0f}%).")

    # ================= CD. Money and the world
    # ---------------- q377: energy tax credits
    T17 = "irs_soi_energy_credits_annual"
    ir = read(T17, usecols=["entity", "variable", "ts_utc", "value"])
    irs = ir[ir.ts_utc.str.startswith("2023") & ir.entity.str[8:].isin(STATES)]
    ir = ir[ir.entity == "irs_soi:US"]
    rows = [row(T17, r.entity, r.variable, r.ts_utc, r.value, f"{r.variable}_{r.ts_utc[:4]}", r.ts_utc[:4]) for r in ir.itertuples()]
    spec = [["val", k_, k_] for k_ in sorted(set(x["role"] for x in rows))]
    for r in irs.itertuples():
        s_ = r.entity[8:]
        if r.variable.endswith("_amount"):
            rows.append(row(T17, r.entity, r.variable, r.ts_utc, r.value, f"samt_{s_}", s_))
        elif r.variable.startswith("energy_efficient"):
            rows.append(row(T17, r.entity, r.variable, r.ts_utc, r.value, f"shi_{s_}", s_))
        else:
            rows.append(row(T17, r.entity, r.variable, r.ts_utc, r.value, f"sce_{s_}", s_))
    for s_ in STATES + ["US"]:
        for m_ in mm12("2023"):
            c_ = CUS[(s_, "RES", m_)]; rows.append(row(T0, c_.entity, "customers", c_.ts_utc, c_.value, f"sh_{s_}", m_))
    for s_ in STATES:
        spec += [["sum", f"amt_{s_}", f"samt_{s_}"], ["sum", f"hi_{s_}", f"shi_{s_}"], ["sum", f"ce_{s_}", f"sce_{s_}"], ["mean", f"homes_{s_}", f"sh_{s_}"],
                 ["ratio", f"usd_home_{s_}", f"amt_{s_}", f"homes_{s_}"], ["share", f"hi100_{s_}", f"hi_{s_}", f"homes_{s_}"], ["share", f"ce100_{s_}", f"ce_{s_}", f"homes_{s_}"]]
    spec += [["mean", "homes_US", "sh_US"]]
    spec += [["ratio", "usd_per_return_hi_2023", "energy_efficient_home_improvement_credit_amount_2023", "energy_efficient_home_improvement_credit_returns_2023"],
             ["ratio", "usd_per_return_ce_2023", "residential_clean_energy_credit_amount_2023", "residential_clean_energy_credit_returns_2023"],
             ["ratio", "usd_per_return_2022", "residential_energy_credit_amount_2022", "residential_energy_credit_returns_2022"]]
    f = answer("q377", "How many Americans claimed an energy tax credit on their tax return, and for how much?", "", spec, rows, [T17],
               "IRS Statistics of Income, Historic Table 2, the US row: returns claiming the residential energy credits and the amounts, tax years 2015 to 2023 (2023 the newest; from 2023 the "
               "credit is split into the home improvement credit and the clean energy credit, and a return may claim both, so the returns are not summed). Refused in part: the table holds no "
               "count of all returns, so the share of filers is not given.")
    g = A["q377"]["figures"]
    hi_n = f["energy_efficient_home_improvement_credit_returns_2023"]; ce_n = f["residential_clean_energy_credit_returns_2023"]
    hi_a = f["energy_efficient_home_improvement_credit_amount_2023"]; ce_a = f["residential_clean_energy_credit_amount_2023"]
    g.update({"usd_2023_both": hi_a + ce_a, "usd_2015": f["residential_energy_credit_amount_2015"], "usd_2021": f["residential_energy_credit_amount_2021"],
              "usd_home_US_2023": (hi_a + ce_a) / f["homes_US"], "hi100_US_2023": hi_n / f["homes_US"] * 100, "ce100_US_2023": ce_n / f["homes_US"] * 100})
    uh = {s_: f[f"usd_home_{s_}"] for s_ in STATES}; rk_ = sorted(uh, key=lambda s_: -uh[s_])
    g.update({"usd_home_rank": ",".join(rk_), "usd_home_top5": {s_: uh[s_] for s_ in rk_[:5]}, "usd_home_bottom5": {s_: uh[s_] for s_ in rk_[-5:]},
              "hi100_top5": dict(sorted(((s_, f[f"hi100_{s_}"]) for s_ in STATES), key=lambda t: -t[1])[:5]), "ce100_top5": dict(sorted(((s_, f[f"ce100_{s_}"]) for s_ in STATES), key=lambda t: -t[1])[:5])})
    A["q377"]["sentence"] = (f"In tax year 2023, {hi_n / 1e6:.1f} million returns claimed the home improvement credit (${hi_a / 1e9:.1f} billion, about ${f['usd_per_return_hi_2023']:,.0f} each) and {ce_n / 1e6:.1f} million "
                             f"the clean energy credit for panels, batteries and the like (${ce_a / 1e9:.1f} billion, about ${f['usd_per_return_ce_2023']:,.0f} each): ${(hi_a + ce_a) / 1e9:.1f} billion together, "
                             f"against ${f['residential_energy_credit_amount_2015'] / 1e9:.1f} billion in 2015.")

    # ---------------- q378: world prices of oil, gas and coal
    T18 = "wb_commodity_prices_monthly"
    wb = read(T18, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    lmw = wb.ts_utc.max()[:7]; kw = int(lmw[5:])
    SER = ["crude_oil_average", "natural_gas_us", "natural_gas_europe", "liquefied_natural_gas_japan", "coal_australian"]
    rows = []; spec = []
    for s_ in SER:
        for y in ("2022", "2025", "2026"):
            for r in wb[(wb.entity == f"wb_pink:{s_}") & wb.ts_utc.str.startswith(y)].itertuples():
                if int(r.ts_utc[5:7]) <= kw:
                    rows.append(row(T18, r.entity, "price", r.ts_utc, r.value, f"{s_}_{y}", f"{r.ts_utc[:7]}; {r.unit}"))
            spec += [["mean", f"{s_}_{y}", f"{s_}_{y}"]]
        spec += [["pct", f"{s_}_vs_2025", f"{s_}_2026", f"{s_}_2025"], ["pct", f"{s_}_vs_2022", f"{s_}_2026", f"{s_}_2022"]]
    f = answer("q378", "Did the world prices of oil, natural gas and coal fall in 2026?", "", spec, rows, [T18],
               f"World Bank, the Pink Sheet, monthly prices in dollars of each month: crude oil (the average of Brent, Dubai and WTI), natural gas in the US and in Europe, LNG in Japan, and "
               f"Australian coal; January to {MON[kw - 1]} of 2026 against the same months of 2025 and of 2022, the mean of the months.")
    g = A["q378"]["figures"]; g["months"] = f"January to {MON[kw - 1]}"
    ups = [k_ for k_ in SER if f[f"{k_}_vs_2025"] > 0]
    lead = "No, every one rose" if len(ups) == len(SER) else ("Yes, every one fell" if not ups else "Some rose, some fell")
    A["q378"]["sentence"] = (f"{lead}: January to {MON[kw - 1]} 2026 against those months of 2025, oil {f['crude_oil_average_vs_2025']:+.0f}% (${f['crude_oil_average_2026']:.0f} a barrel), "
                             f"Europe's gas {f['natural_gas_europe_vs_2025']:+.0f}%, Japan's LNG {f['liquefied_natural_gas_japan_vs_2025']:+.0f}%, Australian coal {f['coal_australian_vs_2025']:+.0f}%, US gas {f['natural_gas_us_vs_2025']:+.0f}%. "
                             + ("Against 2022 every one is lower: " if all(f[f"{k_}_vs_2022"] < 0 for k_ in SER) else "Against 2022: ") + f"oil {f['crude_oil_average_vs_2022']:+.0f}%, Europe's gas {f['natural_gas_europe_vs_2022']:+.0f}%, US gas {f['natural_gas_us_vs_2022']:+.0f}%.")

    # ---------------- q379: Britain's coal
    T19 = "desnz_uk_fuel_used_generation_annual"
    uk = read(T19, usecols=["entity", "variable", "ts_utc", "value"])
    uk = uk[uk.variable == "fuel_used"]
    rows = []; spec = []
    for r in uk[uk.entity.isin(["desnz_fuel:all:coal", "desnz_fuel:all:gas"])].itertuples():
        rows.append(row(T19, r.entity, "fuel_used", r.ts_utc, r.value, f"{r.entity.split(':')[-1]}{r.ts_utc[:4]}", r.ts_utc[:4]))
        if r.entity.endswith(":coal"):
            rows.append(row(T19, r.entity, "fuel_used", r.ts_utc, r.value, "coal_all", r.ts_utc[:4]))
    for y in ("2012", "2024", "2025"):
        for r in uk[(uk.entity == "desnz_fuel:all:total") & uk.ts_utc.str.startswith(y)].itertuples():
            rows.append(row(T19, r.entity, "fuel_used", r.ts_utc, r.value, f"tot{y}", "DESNZ's total, all fuels"))
        spec += [["val", f"coal_{y}", f"coal{y}"], ["val", f"all_{y}", f"tot{y}"], ["share", f"coal_share_{y}", f"coal_{y}", f"all_{y}"]]
    spec += [["max", "coal_max", "coal_all"], ["argmax", "coal_max_year", "coal_all"], ["val", "gas_2025", "gas2025"], ["val", "gas_2012", "gas2012"]]
    f = answer("q379", "Did Britain burn any coal to make electricity in 2025?", "", spec, rows, [T19],
               "DESNZ, Digest of UK Energy Statistics 2026, table 5.3: the fuel used to make electricity in the UK by all generating companies, MWh of fuel (DESNZ's tonnes of oil equivalent), "
               "1996 to 2025; coal's share is over DESNZ's own total for all fuels. Fuel burned, not electricity made (nuclear's fuel is its heat); the UK, not Britain alone (Northern Ireland is in it).")
    g = A["q379"]["figures"]
    zero = sorted(int(x["label"]) for x in rows if x["role"] == "coal_all" and float(x["value"]) == 0)
    g["zero_years"] = zero
    A["q379"]["sentence"] = (f"No: in 2025 the UK's power stations burned no coal at all, {'the first year of the ' + str(len(set(x['label'] for x in rows if x['role'] == 'coal_all'))) + ' held (from 1996)' if zero == [2025] else 'as in ' + str(zero)}. "
                             f"In 2012 coal was {f['coal_share_2012']:.0f}% of the fuel burned for power, and {f['coal_share_2024']:.1f}% in 2024; the most was {f['coal_max_year']} ({f['coal_max'] / 1e6:.0f} TWh of fuel).")

    # ---------------- q380: Germany's wind and sun against the US
    T20, T21 = "smard_germany_monthly", "eia_state_generation_monthly"
    sd = read(T20, usecols=["entity", "variable", "ts_utc", "value"])
    sd = sd[sd.variable.str.startswith("generation_")]
    lmd = sd.ts_utc.max()[:7]; kd = int(lmd[5:])
    gn = read(T21, usecols=["entity", "variable", "ts_utc", "value"])
    gn = gn[gn.entity.isin([f"eia:generation:US:{c_}" for c_ in ("ALL", "WND", "SUN", "DPV")])]
    lmu = gn[gn.entity == "eia:generation:US:ALL"].ts_utc.max()[:7]; ku = min(kd, int(lmu[5:]))
    rows = []; spec = []
    for y in ("2015", "2025", "2026"):
        for r in sd[sd.ts_utc.str.startswith(y)].itertuples():
            if int(r.ts_utc[5:7]) <= ku:
                v_ = r.variable.replace("generation_", "")
                rows.append(row(T20, r.entity, r.variable, r.ts_utc, r.value, f"de{y}", v_))
                if v_ in ("wind_onshore", "wind_offshore", "photovoltaics"):
                    rows.append(row(T20, r.entity, r.variable, r.ts_utc, r.value, f"dews{y}", v_))
        for r in gn[gn.ts_utc.str.startswith(y)].itertuples():
            if int(r.ts_utc[5:7]) <= ku:
                c_ = r.entity.split(":")[-1]
                if c_ in ("ALL", "DPV"):
                    rows.append(row(T21, r.entity, "net_generation", r.ts_utc, r.value, f"us{y}", c_))
                if c_ in ("WND", "SUN", "DPV"):
                    rows.append(row(T21, r.entity, "net_generation", r.ts_utc, r.value, f"usws{y}", c_))
        spec += [["sum", f"de_{y}", f"de{y}"], ["sum", f"de_ws_{y}", f"dews{y}"], ["share", f"de_share_{y}", f"de_ws_{y}", f"de_{y}"],
                 ["sum", f"us_{y}", f"us{y}"], ["sum", f"us_ws_{y}", f"usws{y}"], ["share", f"us_share_{y}", f"us_ws_{y}", f"us_{y}"]]
    f = answer("q380", "How much of Germany's electricity came from wind and sun in 2026, against the US?", "", spec, rows, [T20, T21],
               f"January to {MON[ku - 1]} of each year. Germany: SMARD (Bundesnetzagentur), actual generation by source, wind on land and at sea and solar over all sources. The US: EIA-923, "
               "net generation, wind, utility-scale solar and EIA's estimate of rooftop solar, over all utility-scale generation plus that rooftop estimate. Two agencies' measures, not one; "
               "Germany's grid is about a tenth the size of the US's.")
    g = A["q380"]["figures"]; g["months"] = f"January to {MON[ku - 1]}"
    A["q380"]["sentence"] = (f"Germany got {f['de_share_2026']:.0f}% of its electricity from wind and sun from January to {MON[ku - 1]} 2026, the US {f['us_share_2026']:.0f}%; in those months of 2015, "
                             f"Germany {f['de_share_2015']:.0f}% and the US {f['us_share_2015']:.0f}%.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_u.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersU.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
