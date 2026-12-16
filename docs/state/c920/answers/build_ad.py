"""Chain 920, Part AD, route 1: answer the twenty questions of questions_ad.md (q541 to q560) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q541.csv to q560.csv,
their .py and .do files, and answersAD.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_ad.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(541, 561)]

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
STNAME = {"AK": "Alaska", "AL": "Alabama", "AR": "Arkansas", "AZ": "Arizona", "CA": "California", "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware",
          "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "IA": "Iowa", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "KS": "Kansas", "KY": "Kentucky",
          "LA": "Louisiana", "MA": "Massachusetts", "MD": "Maryland", "ME": "Maine", "MI": "Michigan", "MN": "Minnesota", "MO": "Missouri", "MS": "Mississippi",
          "MT": "Montana", "NC": "North Carolina", "ND": "North Dakota", "NE": "Nebraska", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico",
          "NV": "Nevada", "NY": "New York", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina",
          "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VA": "Virginia", "VT": "Vermont", "WA": "Washington", "WI": "Wisconsin",
          "WV": "West Virginia", "WY": "Wyoming", "PR": "Puerto Rico", "DC": "the District of Columbia"}


def main():
    import collections
    import pandas as pd

    def num(s):
        return pd.to_numeric(s, errors="coerce")

    # ================= FA. Winter at home
    # ---------------- q541: the state that sends the most gas to the others
    T = "eia_gas_interstate_annual"
    gi = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    gi = gi[gi.entity.str.match(r"^eia_gas_interstate:MIN:S[A-Z]{2}-Z0S$") & gi.ts_utc.str[:4].isin(["2024", "2014"]) & gi.value.notna()]
    assert set(gi.unit) == {"MMcf"}
    rows = []; spec = []
    for y in ("2024", "2014"):
        s = gi[gi.ts_utc.str[:4] == y]
        # the net sent is minus the net receipts: rows keep EIA's own sign, the spec takes the least (most negative) receipts
        rows += [row(T, r.entity, "net_receipts", r.ts_utc, r.value, f"net_{y}", r.entity.split(":")[2][1:3]) for r in s.itertuples()]
        spec += [["argmin", f"top_sender_{y}", f"net_{y}"], ["min", f"top_net_recv_{y}", f"net_{y}"], ["scale", f"top_net_sent_mmcf_{y}", f"top_net_recv_{y}", -1]]
        for st in ("PA", "TX"):
            p = s[s.entity == f"eia_gas_interstate:MIN:S{st}-Z0S"]; assert len(p) == 1
            rows.append(row(T, p.entity.iloc[0], "net_receipts", p.ts_utc.iloc[0], p.value.iloc[0], f"{st.lower()}_{y}", st))
            spec += [["val", f"{st.lower()}_net_recv_{y}", f"{st.lower()}_{y}"], ["scale", f"{st.lower()}_net_sent_mmcf_{y}", f"{st.lower()}_net_recv_{y}", -1]]
    assert gi.ts_utc.str[:4].max() == "2024"
    f = answer("q541", "Which state sends the most natural gas to the other states, against ten years ago?", "", spec, rows, [T],
               "EIA, natural gas interstate movements by state, MMcf: each state's net interstate receipts (EIA's MIN series, the state against all others), "
               "2024 (the newest year held) and 2014. The net sent is minus the net receipts. Gross deliveries are not used: they count gas that only passes "
               "through a state on its way elsewhere. International flows are not in these series.")
    assert f["top_sender_2024"] == "PA" and f["top_sender_2014"] == "PA"
    A["q541"]["sentence"] = (f"Pennsylvania sent the other states {f['top_net_sent_mmcf_2024'] / 1e6:.2f} trillion cubic feet of natural gas more than it took from them in "
                             f"2024, the most of any state, against {f['top_net_sent_mmcf_2014'] / 1e6:.2f} trillion in 2014; Texas sent "
                             f"{f['tx_net_sent_mmcf_2024'] / 1e6:.2f} trillion on balance in 2024.")

    # ---------------- q542: transport's energy (refused as asked)
    T = "eia_sector_energy_consumption_monthly"
    ec = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    ec = ec[ec.entity.isin(["eia:TEICBUS", "eia:TECCBUS"]) & ec.ts_utc.str[:4].isin(["2025", "2019"]) & ec.value.notna()]
    assert set(ec.unit) == {"TBtu"} and len(ec) == 48
    rows = []; spec = []
    for k, nm in (("eia:TEICBUS", "industrial"), ("eia:TECCBUS", "commercial")):
        for y in ("2025", "2019"):
            s = ec[(ec.entity == k) & (ec.ts_utc.str[:4] == y)]
            rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{nm}_{y}", r.ts_utc[:7]) for r in s.itertuples()]
            spec.append(["sum", f"{nm}_tbtu_{y}", f"{nm}_{y}"])
        spec.append(["pct", f"{nm}_change_pct", f"{nm}_tbtu_2025", f"{nm}_tbtu_2019"])
    f = answer("q542", "How much energy did America's cars, trucks and planes use in 2025, against before the pandemic?", "", spec, rows, [T],
               "Refused as asked: transport's energy is not in the table read (EIA's Monthly Energy Review rows held here are the industrial and commercial "
               "sectors only). Held: those two sectors' total energy consumption (TEICBUS, TECCBUS), TBtu, the twelve months of 2025 against 2019.")
    assert abs(f["industrial_change_pct"]) < 0.5 and f["commercial_change_pct"] > 0
    A["q542"]["sentence"] = (f"Refused as asked: transport's energy is not held. Held: America's industry used as much energy in 2025 as in 2019 "
                             f"({abs(f['industrial_change_pct']):.2f}% {'less' if f['industrial_change_pct'] < 0 else 'more'}), and its shops and offices "
                             f"{f['commercial_change_pct']:.1f}% more.")

    # ---------------- q543: what power plants paid for gas in December
    T = "eia_power_plant_fuel_costs"
    pc = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    pc = pc[pc.entity.isin(["eia:plant_fuel_cost:US:NG", "eia:plant_fuel_cost:US:COW"]) & (pc.variable == "cost_per_mmbtu") & pc.value.notna()]
    rows = []; spec = []
    for e_, k in (("eia:plant_fuel_cost:US:NG", "ng"), ("eia:plant_fuel_cost:US:COW", "ow")):
        for m in ("2025-12", "2024-12"):
            s = pc[(pc.entity == e_) & (pc.ts_utc.str[:7] == m)]; assert len(s) == 1
            rows.append(row(T, e_, s.variable.iloc[0], s.ts_utc.iloc[0], s.value.iloc[0], f"{k}_{m}", m)); spec.append(["val", f"{k}_usd_mmbtu_{m}", f"{k}_{m}"])
    spec.append(["pct", "ng_change_pct", "ng_usd_mmbtu_2025-12", "ng_usd_mmbtu_2024-12"])
    newest = pc[pc.entity == "eia:plant_fuel_cost:US:NG"].ts_utc.max()[:7]
    f = answer("q543", "What did power plants pay for natural gas last December, against the December before?", "", spec, rows, [T],
               f"EIA-923, the average cost of natural gas (and coal) delivered to the electric power sector, the US, dollars a million Btu, December 2025 and "
               f"December 2024; the newest month held is {newest}. Delivered cost, before inflation.")
    f["ng_newest_month"] = float(newest.replace("-", "")); A["q543"]["figures"]["ng_newest_month"] = f["ng_newest_month"]
    A["q543"]["sentence"] = (f"Power plants paid ${f['ng_usd_mmbtu_2025-12']:.2f} a million Btu for natural gas in December 2025, {f['ng_change_pct']:.0f}% more than the "
                             f"${f['ng_usd_mmbtu_2024-12']:.2f} of December 2024; coal cost them ${f['ow_usd_mmbtu_2025-12']:.2f}.")

    # ---------------- q544: coal set to close by 2030 (corrected after round Y28, 16 December 10:08 UTC: the dropped_capacity sheet was missed)
    T = "epa_needs_units"
    DROP = "Dropped - Retired/Planned Retirement by 06/2028"
    nd = read(T, usecols=["entity_id", "capacity_mw", "x_needs_sheet", "x_plant_type", "x_retirement_year", "x_drop_reason", "name"])
    nd = nd[(nd.x_plant_type == "Coal Steam") & num(nd.capacity_mw).notna()]
    nd = nd.assign(y=num(nd.x_retirement_year), mw=num(nd.capacity_mw))
    rows = []
    def put_(r, role, lab=None):
        rows.append(row(T, r.entity_id, "capacity_mw", "2025-01-01T00:00:00Z", float(r.mw), role, lab or r.name))
    for r in nd.itertuples():
        yy = int(r.y) if pd.notna(r.y) else None
        plan = yy is not None and 2026 <= yy <= 2030
        if r.x_needs_sheet == "retired_by_2028":
            put_(r, "r28")
            if plan:
                put_(r, "r28_p", f"{r.name} ({yy})")
        elif r.x_needs_sheet == "active":
            put_(r, "active")
            if plan:
                put_(r, "active_ret", f"{r.name} ({yy})")
        elif r.x_needs_sheet == "dropped_capacity" and r.x_drop_reason == DROP and yy is not None:
            if plan:
                put_(r, "drop_p", f"{r.name} ({yy})")
            elif yy == 2025:
                put_(r, "drop_25", f"{r.name} ({yy})")
    spec = [["sum", "coal_mw_retired_by_2028_sheet", "r28"], ["sum", "coal_mw_active", "active"], ["sum", "coal_mw_active_retiring_by_2030", "active_ret"],
            ["sum", "coal_mw_retired_sheet_2026_2030", "r28_p"], ["sum", "coal_mw_dropped_planned_2026_2030", "drop_p"], ["sum", "coal_mw_dropped_planned_2025", "drop_25"]]
    f = answer("q544", "How much of America's coal power is set to close by 2030?", "", spec, rows, [T],
               "EPA, NEEDS for the 2025 reference case (the plant list behind EPA's power sector model), coal steam units, MW, planned to close from 2026 to "
               "2030 on any of three sheets: units EPA dropped from the model with its reason 'Retired/Planned Retirement by 06/2028' and a year 2026 to 2028; "
               "the sheet of units retired by 2028, years 2026 to 2028; active units with a year 2026 to 2030. Against the coal still running into 2026: every "
               "active unit and those two sheets' units of 2026 or later. A planned retirement can be put off; EPA's list is as of its file. Corrected after "
               "round Y28 (16 December 2026, 10:08 UTC): the first answer missed the dropped sheet and counted units already closed in 2024 and 2025 "
               "(18.1 GW, 11% of 159 GW). EIA's monthly generator survey (eia860m_operating_generators, October 2026) is another measure and gives more.")
    for k_, v_ in (("coal_mw_closing_by_2030", f["coal_mw_dropped_planned_2026_2030"] + f["coal_mw_retired_sheet_2026_2030"] + f["coal_mw_active_retiring_by_2030"]),
                   ("coal_mw_running_into_2026", f["coal_mw_active"] + f["coal_mw_retired_sheet_2026_2030"] + f["coal_mw_dropped_planned_2026_2030"])):
        f[k_] = v_; A["q544"]["figures"][k_] = v_
    f["share_closing_pct"] = 100 * f["coal_mw_closing_by_2030"] / f["coal_mw_running_into_2026"]; A["q544"]["figures"]["share_closing_pct"] = f["share_closing_pct"]
    A["q544"]["sentence"] = (f"On EPA's list for its 2025 model, {f['coal_mw_closing_by_2030'] / 1000:.1f} GW of coal power is planned to close from 2026 to 2030: "
                             f"{f['share_closing_pct']:.0f}% of the {f['coal_mw_running_into_2026'] / 1000:.0f} GW still running into 2026.")

    # ---------------- q545: plants that run on oil
    T = "egrid_power_plants"
    eg = read(T, usecols=["entity_id", "name", "state", "capacity_mw", "net_generation_mwh", "primary_fuel_category"])
    eg = eg.assign(mw=num(eg.capacity_mw).fillna(0.0), g=num(eg.net_generation_mwh).fillna(0.0))
    rows = []
    for r in eg.itertuples():
        rows.append(row(T, r.entity_id, "capacity_mw", "2023-01-01T00:00:00Z", r.mw, "all_mw", r.state))
        rows.append(row(T, r.entity_id, "net_generation_mwh", "2023-01-01T00:00:00Z", r.g, "all_gen", r.state))
        if r.primary_fuel_category == "OIL":
            rows.append(row(T, r.entity_id, "capacity_mw", "2023-01-01T00:00:00Z", r.mw, "oil_mw", r.state))
            rows.append(row(T, r.entity_id, "net_generation_mwh", "2023-01-01T00:00:00Z", r.g, "oil_gen", r.state))
    spec = [["count", "oil_plants", "oil_mw"], ["sum", "oil_mw", "oil_mw"], ["sum", "oil_gen_mwh", "oil_gen"], ["sum", "all_mw", "all_mw"], ["sum", "all_gen", "all_gen"],
            ["share", "oil_share_of_mw_pct", "oil_mw", "all_mw"], ["share", "oil_share_of_gen_pct", "oil_gen_mwh", "all_gen"]]
    f = answer("q545", "How many power plants still run mainly on oil, and where are they?", "", spec, rows, [T],
               "EPA eGRID2023 (data year 2023, the newest eGRID held): plants whose primary fuel category is oil, their nameplate MW and net generation, against "
               "every plant. Puerto Rico is among eGRID's areas and is counted with the states. A plant's primary fuel is the one it burned most that year; "
               "plants that keep oil as a second fuel are not counted.")
    oil = eg[eg.primary_fuel_category == "OIL"]
    bc = oil.groupby("state").size(); bm = oil.groupby("state").mw.sum()
    for k_, v_ in (("top_state_by_count", bc.idxmax()), ("top_state_count", float(bc.max())), ("top_state_by_mw", bm.idxmax()), ("top_state_mw", float(bm.max()))):
        f[k_] = v_; A["q545"]["figures"][k_] = v_
    A["q545"]["sentence"] = (f"In 2023, {f['oil_plants']:.0f} American power plants ran mainly on oil, with {f['oil_mw'] / 1000:.1f} GW: "
                             f"{f['oil_share_of_mw_pct']:.1f}% of the country's capacity, but {f['oil_share_of_gen_pct']:.1f}% of its power. "
                             f"{STNAME[f['top_state_by_count']]} has the most ({f['top_state_count']:.0f}), {STNAME[f['top_state_by_mw']]} the most capacity "
                             f"({f['top_state_mw'] / 1000:.1f} GW).")

    # ================= FB. Abroad in winter
    # ---------------- q546: Germany's coal in December (refused as asked)
    T = "destatis_de_electricity_monthly"
    de = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    de = de[(de.variable == "net_generation") & de.value.notna()]
    assert set(de.ts_utc.str[:7]) == {"2026-07"}
    rows = []
    for e_, k in (("destatis:de:braunkohlen_insgesamt", "lignite"), ("destatis:de:steinkohlen_insgesamt", "hard"), ("destatis:de", "total")):
        s = de[de.entity == e_]; assert len(s) == 1
        rows.append(row(T, e_, "net_generation", s.ts_utc.iloc[0], s.value.iloc[0], k, e_.split(":")[-1]))
    spec = [["val", "lignite_mwh", "lignite"], ["val", "hard_coal_mwh", "hard"], ["val", "total_mwh", "total"], ["sum", "_coal", "lignite"], ["sum", "_h", "hard"]]
    f = answer("q546", "How much of Germany's electricity came from coal last December, against ten years before?", "", spec, rows, [T],
               "Refused as asked: December is not held. Destatis's monthly report held here has one month, July 2026 (provisional), and covers plants for "
               "general supply only: wind and solar are not in that survey, nor industrial plants, so coal's share of these plants is not coal's share of "
               "Germany's electricity. Held: lignite and hard coal (each source's total row) against all general supply plants, net generation, MWh.")
    v_ = 100 * (f["lignite_mwh"] + f["hard_coal_mwh"]) / f["total_mwh"]
    f["coal_share_pct"] = v_; A["q546"]["figures"]["coal_share_pct"] = v_
    A["q546"]["sentence"] = (f"Refused as asked: December is not held, nor wind and solar. Held: in July 2026 coal made {v_:.0f}% of the power of Germany's general "
                             f"supply plants (lignite {f['lignite_mwh'] / 1e6:.1f} TWh, hard coal {f['hard_coal_mwh'] / 1e6:.1f} TWh), which leave out wind and sun.")

    # ---------------- q547: Italy's sun
    T = "energy_charts_italy_power"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "freq"], chunks=True):
        y_ = ch.ts_utc.str[:4]; mo_ = ch.ts_utc.str[5:7].astype(int)
        parts.append(ch[ch.variable.isin(["solar", "load"]) & y_.isin(["2026", "2021"]) & (mo_ >= 6) & (mo_ <= 8) & ch.value.notna()])
    itl = pd.concat(parts); assert set(itl.unit) == {"MW"}
    rows = []; spec = []
    for y, h in (("2026", 0.25), ("2021", 1.0)):
        assert set(itl[itl.ts_utc.str[:4] == y].freq) == {"PT15M" if h == 0.25 else "PT1H"}
        for v in ("solar", "load"):
            s = itl[(itl.ts_utc.str[:4] == y) & (itl.variable == v)]
            rows += [row(T, r.entity, v, r.ts_utc, r.value, f"{v}_{y}", "") for r in s.itertuples()]
            spec += [["sum", f"_{v}_mw_{y}", f"{v}_{y}"], ["scale", f"{v}_mwh_jja_{y}", f"_{v}_mw_{y}", h]]
        spec.append(["share", f"solar_share_pct_jja_{y}", f"solar_mwh_jja_{y}", f"load_mwh_jja_{y}"])
    f = answer("q547", "How much of Italy's electricity comes from the sun, against five years ago?", "", spec, rows, [T],
               "Energy-Charts (Fraunhofer ISE), Italy's public net solar production and its load, MW in each interval (an hour to 2025, a quarter hour in 2026), "
               "times the interval's hours, summed over June to August of 2026 and of 2021. The share is of load (what was used), not of production; solar on "
               "rooftops that is used where it is made may not be in the public figures. A null interval has no row (one of 8,832 in 2026's solar).")
    A["q547"]["sentence"] = (f"From June to August 2026 the sun made {f['solar_share_pct_jja_2026']:.0f}% of the electricity Italy used, against "
                             f"{f['solar_share_pct_jja_2021']:.0f}% in the same months of 2021.")

    # ---------------- q548: Canadians' gasoline
    T = "statcan_petroleum_products_monthly"
    gp_ = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    gp_ = gp_[(gp_.entity == "statcan_pp:ca:finished_motor_gasoline") & (gp_.variable == "products_supplied") & gp_.value.notna()]
    rows = []; spec = []
    for y in ("2025", "2024", "2019"):
        s = gp_[gp_.ts_utc.str[:4] == y]; assert len(s) == 12 and set(s.unit) == {"m3"}
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"g{y}", r.ts_utc[:7]) for r in s.itertuples()]
        spec.append(["sum", f"gasoline_m3_{y}", f"g{y}"])
    spec.append(["pct", "change_25_19_pct", "gasoline_m3_2025", "gasoline_m3_2019"])
    f = answer("q548", "Do Canadians buy more or less gasoline than before the pandemic?", "", spec, rows, [T],
               "Statistics Canada 25-10-0081-01, finished motor gasoline, products supplied (the disposition item for what is sold for use), Canada, cubic "
               "metres, the twelve months of 2025, 2024 and 2019. 2019 is the first year the table holds. The table does not split cars from trucks.")
    assert abs(f["change_25_19_pct"]) < 0.1
    A["q548"]["sentence"] = (f"Canada was supplied {f['gasoline_m3_2025'] / 1e6:.1f} million cubic metres of motor gasoline in 2025, as much as in 2019 (within "
                             f"{abs(f['change_25_19_pct']):.2f}%), after {f['gasoline_m3_2024'] / 1e6:.1f} million in 2024.")

    # ---------------- q549: Austria's dams, winter and summer
    T = "statat_austria_electricity_monthly"
    au = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    au = au[(au.variable == "net_production") & au.entity.isin(["statat_mele:at:hydro", "statat_mele:at"]) & (au.ts_utc.str[:4] == "2025") & au.value.notna()]
    assert len(au) == 24
    rows = []; spec = []
    for r in au.itertuples():
        k = "h" if r.entity.endswith(":hydro") else "t"; m = int(r.ts_utc[5:7])
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}_all", MONTH[m]))
        if m in (1, 2, 12):
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}_winter", MONTH[m]))
        if m in (6, 7, 8):
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}_summer", MONTH[m]))
    for nm in ("winter", "summer", "all"):
        spec += [["sum", f"_h_{nm}", f"h_{nm}"], ["sum", f"_t_{nm}", f"t_{nm}"]]
    spec += [["share", "hydro_share_pct_winter", "_h_winter", "_t_winter"], ["share", "hydro_share_pct_summer", "_h_summer", "_t_summer"],
             ["share", "hydro_share_pct_year", "_h_all", "_t_all"], ["ratio", "hydro_gwh_summer_over_winter", "_h_summer", "_h_winter"]]
    f = answer("q549", "How much of Austria's electricity comes from its dams in winter, against summer?", "", spec, rows, [T],
               "Statistics Austria, monthly electricity statistics: hydro (its total row: run of river and storage) against Austria's net production, MWh, "
               "2025: winter is January, February and December 2025; summer June to August. Share of production, not of use: Austria buys and sells across its "
               "borders.")
    h = au[au.entity.str.endswith(":hydro")].set_index(au[au.entity.str.endswith(":hydro")].ts_utc.str[5:7].astype(int)).value
    t = au[au.entity == "statat_mele:at"].set_index(au[au.entity == "statat_mele:at"].ts_utc.str[5:7].astype(int)).value
    shm = h / t
    for k_, v_ in (("best_month", float(shm.idxmax())), ("worst_month", float(shm.idxmin()))):
        f[k_] = v_; A["q549"]["figures"][k_] = v_
    A["q549"]["sentence"] = (f"Austria's dams made {f['hydro_share_pct_winter']:.0f}% of its electricity in the winter months of 2025 (January, February, December) "
                             f"against {f['hydro_share_pct_summer']:.0f}% from June to August, when they made {f['hydro_gwh_summer_over_winter']:.1f} times as much; "
                             f"{MONTH[int(f['best_month'])]} was their best month and {MONTH[int(f['worst_month'])]} their least.")

    # ---------------- q550: Malaysia's electricity (refused in part)
    T = "dosm_malaysia_electricity_monthly"
    my = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    my = my[my.variable.isin(["consumption_local", "consumption_local_commercial", "consumption_local_domestic"]) & my.ts_utc.str[:4].isin(["2025", "2022", "2019"])]
    rows = []; spec = []
    for v in ("consumption_local", "consumption_local_commercial", "consumption_local_domestic"):
        for y in ("2025", "2022", "2019"):
            s = my[(my.variable == v) & (my.ts_utc.str[:4] == y)]; assert len(s) == 12
            rows += [row(T, r.entity, v, r.ts_utc, r.value, f"{v}_{y}", r.ts_utc[:7]) for r in s.itertuples()]
            spec.append(["sum", f"{v}_{y}", f"{v}_{y}"])
        spec += [["pct", f"{v}_change_25_19_pct", f"{v}_2025", f"{v}_2019"], ["pct", f"{v}_change_25_22_pct", f"{v}_2025", f"{v}_2022"]]
    f = answer("q550", "How fast is Malaysia's electricity use growing, with the data centres built there?", "", spec, rows, [T],
               "Refused in part: data centres are not a sector of DOSM's file. Held: Malaysia's own consumption and its commercial (with industry and mining) and "
               "domestic parts, MWh, 2025 against 2022 and 2019. DOSM's newest six months are provisional; 2025's months are not among them.")
    A["q550"]["sentence"] = (f"Refused in part: data centres are not a sector of the table. Held: Malaysia used {f['consumption_local_change_25_22_pct']:.0f}% more "
                             f"electricity in 2025 than in 2022 and {f['consumption_local_change_25_19_pct']:.0f}% more than in 2019; its businesses and industry "
                             f"{f['consumption_local_commercial_change_25_22_pct']:.0f}% more than in 2022.")

    # ================= FC. The plants and the lines
    # ---------------- q551: how many hours a battery runs
    T = "eia860_storage_generators"
    sg = read(T)
    sg = sg[(sg.x_sheet == "Operable") & (sg.x_technology == "Batteries") & num(sg.x_nameplate_energy_capacity_mwh).notna() & num(sg.x_maximum_discharge_rate_mw).notna()]
    sg = sg.assign(y=sg.x_operating_year.astype(str).str[:4])
    rows = []; spec = []
    for r in sg.itertuples():
        for k in ("all",) + ((r.y,) if r.y in ("2025", "2020") else ()):
            rows.append(row(T, r.entity_id, "nameplate_energy_capacity_mwh", f"{r.y}-01-01T00:00:00Z", float(r.x_nameplate_energy_capacity_mwh), f"e_{k}", r.name))
            rows.append(row(T, r.entity_id, "maximum_discharge_rate_mw", f"{r.y}-01-01T00:00:00Z", float(r.x_maximum_discharge_rate_mw), f"p_{k}", r.name))
    for k in ("all", "2025", "2020"):
        spec += [["sum", f"mwh_{k}", f"e_{k}"], ["sum", f"mw_{k}", f"p_{k}"], ["ratio", f"hours_{k}", f"mwh_{k}", f"mw_{k}"], ["count", f"n_{k}", f"e_{k}"]]
    f = answer("q551", "How many hours can America's big batteries run at full power?", "", spec, rows, [T],
               "EIA-860 data year 2025, energy storage, sheet Operable, technology Batteries: the nameplate energy (MWh) over the maximum discharge rate (MW), "
               "summed over the batteries that give both; all of them, and those that began in 2025 and in 2020. Hours at full power from full, by the "
               "nameplate; a battery is seldom run from full to empty.")
    A["q551"]["sentence"] = (f"America's working grid batteries can run {f['hours_all']:.1f} hours at full power, taken together ({f['mwh_all'] / 1000:,.0f} GWh "
                             f"over {f['mw_all'] / 1000:,.1f} GW); those switched on in 2025, {f['hours_2025']:.1f} hours, against {f['hours_2020']:.1f} for those of 2020.")

    # ---------------- q552: old wind turbines
    T = "eia860_wind_generators"
    wg = read(T)
    wg = wg[wg.x_sheet == "Operable"]
    wg = wg.assign(y=num(wg.x_operating_year).astype(int), mw=num(wg.capacity_mw).fillna(0.0), tu=num(wg.x_number_of_turbines).fillna(0.0))
    rows = []
    for r in wg.itertuples():
        for k in ("all",) + (("old",) if r.y <= 2005 else ()):
            rows.append(row(T, r.entity_id, "capacity_mw", f"{r.y}-01-01T00:00:00Z", r.mw, f"{k}_mw", r.name))
            rows.append(row(T, r.entity_id, "number_of_turbines", f"{r.y}-01-01T00:00:00Z", r.tu, f"{k}_tu", r.name))
    spec = []
    for k in ("all", "old"):
        spec += [["count", f"{k}_gen", f"{k}_mw"], ["sum", f"{k}_mw", f"{k}_mw"], ["sum", f"{k}_turbines", f"{k}_tu"]]
    spec += [["share", "old_share_of_mw_pct", "old_mw", "all_mw"], ["share", "old_share_of_turbines_pct", "old_turbines", "all_turbines"]]
    f = answer("q552", "How many of America's wind turbines are more than twenty years old?", "", spec, rows, [T],
               "EIA-860 data year 2025, wind, sheet Operable: generators that began operating in 2005 or before (more than twenty years old in 2026), their "
               "nameplate MW and turbines, against all operable. A generator id may cover many turbines; a repowered farm may keep its first year.")
    A["q552"]["sentence"] = (f"{f['old_turbines']:,.0f} of America's {f['all_turbines']:,.0f} working wind turbines ({f['old_share_of_turbines_pct']:.0f}%) began "
                             f"turning in 2005 or before; they hold {f['old_mw'] / 1000:.1f} GW, {f['old_share_of_mw_pct']:.1f}% of the wind capacity.")

    # ---------------- q553: Texas's queue
    T = "ercot_interconnection_queue"
    eq = read(T)
    eq = eq[eq.status == "active"]
    eq = eq.assign(mw=num(eq.capacity_mw).fillna(0.0))
    def kind(ft):
        return "battery" if "Battery" in ft else "solar" if ft.startswith("Solar") else "wind" if ft.startswith("Wind") else "gas" if ft.startswith("Gas") else "other"
    rows = []
    for r in eq.itertuples():
        rows.append(row(T, r.entity_id, "capacity_mw", "2026-12-14T00:00:00Z", r.mw, kind(r.fuel_technology), r.fuel_technology))
        rows.append(row(T, r.entity_id, "capacity_mw", "2026-12-14T00:00:00Z", r.mw, "all", r.fuel_technology))
    spec = [["sum", f"{k}_mw", k] for k in ("battery", "solar", "wind", "gas", "other", "all")]
    spec += [["share", f"{k}_share_pct", f"{k}_mw", "all_mw"] for k in ("battery", "solar", "wind", "gas")] + [["count", f"{k}_positions", k] for k in ("battery", "solar", "wind", "gas")]
    f = answer("q553", "What is waiting to connect to Texas's grid: batteries, solar, wind or gas?", "", spec, rows, [T],
               "ERCOT's interconnection queue as the ERW last read it (rebuilt as of 14 December 2026), active positions, MW by fuel and technology: gas is every "
               "gas technology. A position in the queue is a request, not a plant: most requests are withdrawn before they are built (round Y26's control).")
    A["q553"]["sentence"] = (f"Of the {f['all_mw'] / 1000:.0f} GW waiting in ERCOT's queue, batteries are {f['battery_mw'] / 1000:.0f} GW ({f['battery_share_pct']:.0f}%), "
                             f"solar {f['solar_mw'] / 1000:.0f} GW, gas {f['gas_mw'] / 1000:.0f} GW and wind {f['wind_mw'] / 1000:.0f} GW.")

    # ---------------- q554: Canada's pipeline to the Pacific (refused as asked)
    T = "cer_pipeline_throughput"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"], chunks=True):
        parts.append(ch[ch.entity.str.startswith("cer_pipe:keystone_pipeline:international_boundary") & (ch.variable == "throughput") & ch.ts_utc.str[:4].isin(["2025", "2015"]) & ch.value.notna()])
    ks = pd.concat(parts); assert set(ks.unit) == {"m3/d"}
    rows = []; spec = []
    for y in ("2025", "2015"):
        s = ks[ks.ts_utc.str[:4] == y]; assert s.ts_utc.str[:7].nunique() == 12
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"k{y}", r.entity.split(":")[3]) for r in s.itertuples()]
        spec += [["sum", f"_k{y}", f"k{y}"], ["scale", f"keystone_m3d_{y}", f"_k{y}", 1 / 12], ["scale", f"keystone_bpd_{y}", f"keystone_m3d_{y}", 6.2898]]
    spec.append(["pct", "keystone_change_pct", "keystone_m3d_2025", "keystone_m3d_2015"])
    f = answer("q554", "How much oil does Canada's pipeline to the Pacific carry now, against before it was expanded?", "", spec, rows, [T],
               "Refused as asked: Trans Mountain is not in the CER table held, which has only the nine pipelines that cross the US border. Held: Keystone's crude "
               "at the border (its heavy and light export streams), the CER's monthly m3 a day, averaged over the twelve months of 2025 and of 2015; barrels at "
               "6.2898 a cubic metre.")
    A["q554"]["sentence"] = (f"Refused as asked: Canada's pipeline to the Pacific is not held. Held: Keystone carried {f['keystone_bpd_2025'] / 1e3:,.0f} thousand barrels "
                             f"a day of Canadian crude into the US in 2025, {f['keystone_change_pct']:.0f}% more than in 2015.")

    # ---------------- q555: the state that processes the most gas
    T = "eia_gas_plant_processing_annual"
    pp = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "geo", "node"])
    pp = pp[(pp.variable == "gas_processed") & pp.geo.str.startswith("US-") & pp.node.str.endswith("Natural Gas Processed (Million Cubic Feet)")
            & ~pp.node.str.contains("Offshore") & ~pp.node.str.contains("Onshore") & pp.value.notna()]
    cnt = pp.groupby(pp.ts_utc.str[:4]).size()
    newest = max(y for y in cnt.index if cnt[y] >= 15); old = str(int(newest) - 10)
    rows = []; spec = []
    for y in (newest, old):
        s = pp[pp.ts_utc.str[:4] == y]; assert s.geo.is_unique
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"p{y}", r.geo[3:]) for r in s.itertuples()]
        tx = s[s.geo == "US-TX"]; assert len(tx) == 1
        rows.append(row(T, tx.entity.iloc[0], "gas_processed", tx.ts_utc.iloc[0], tx.value.iloc[0], f"tx{y}", "TX"))
        spec += [["argmax", f"top_state_{y}", f"p{y}"], ["max", f"top_mmcf_{y}", f"p{y}"], ["sum", f"states_sum_mmcf_{y}", f"p{y}"], ["val", f"_tx{y}", f"tx{y}"],
                 ["share", f"tx_share_pct_{y}", f"_tx{y}", f"states_sum_mmcf_{y}"]]
    f = answer("q555", "Which state processes the most natural gas, and how has it changed?", "", spec, rows, [T],
               f"EIA, natural gas processed at plants, MMcf, each state's own row (its onshore and offshore parts not added again), {newest} (the newest year with "
               f"most states' rows) and {old}. Alaska's processing feeds the North Slope's oil fields, where most of it is put back underground.")
    f["newest_year"] = float(newest); A["q555"]["figures"]["newest_year"] = float(newest)
    A["q555"]["sentence"] = (f"Texas processed {f[f'top_mmcf_{newest}'] / 1e6:.1f} trillion cubic feet of natural gas in {newest}, the most of any state: "
                             f"{f[f'tx_share_pct_{newest}']:.0f}% of the states' total, against {f[f'tx_share_pct_{old}']:.0f}% in {old}.")

    # ================= FD. Fuel and money
    # ---------------- q556: the cheapest coal
    T = "eia_coal_price_rank_annual"
    cp = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "geo", "node"])
    cp = cp[(cp.ts_utc.str[:4] == "2024") & cp.entity.str.endswith(":TOT") & cp.value.notna()]
    assert set(cp.unit) == {"USD/short_ton"}
    st_ = cp[cp.geo.str.startswith("US-")]; us = cp[cp.entity == "eia_coal_price_rank:US:TOT"]; assert len(us) == 1
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "st", r.geo[3:]) for r in st_.itertuples()]
    rows.append(row(T, us.entity.iloc[0], "price", us.ts_utc.iloc[0], us.value.iloc[0], "us", "US"))
    spec = [["argmin", "cheapest_state", "st"], ["min", "cheapest_usd_ton", "st"], ["argmax", "dearest_state", "st"], ["max", "dearest_usd_ton", "st"],
            ["val", "us_usd_ton", "us"], ["count", "states", "st"]]
    f = answer("q556", "What is the cheapest coal America mines, and where does it come from?", "", spec, rows, [T],
               "EIA, the average sales price of coal by state, all ranks, dollars a short ton, 2024 (the newest year held). A ton, not a unit of heat: "
               "Wyoming's subbituminous coal gives less heat a ton than Appalachia's bituminous, and much of the dearest coal is sold to make steel. "
               "EIA withholds some states' prices.")
    A["q556"]["sentence"] = (f"{STNAME[f['cheapest_state']]}'s coal sold for ${f['cheapest_usd_ton']:.2f} a short ton in 2024, the cheapest of any state, against "
                             f"${f['dearest_usd_ton']:.2f} for {STNAME[f['dearest_state']]}'s and ${f['us_usd_ton']:.2f} for the country's average.")

    # ---------------- q557: crude oil sent abroad each week
    T = "eia_petroleum_trade_weekly"
    wk = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    wk = wk[(wk.entity == "eia:WCREXUS2") & wk.value.notna()]; assert set(wk.unit) == {"kbbl/d"}
    newest = wk.ts_utc.max()[:10]; md = newest[5:]
    rows = []; spec = []
    for y in ("2026", "2016"):
        s = wk[(wk.ts_utc.str[:4] == y) & (wk.ts_utc.str[5:10] <= md)]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"w{y}", r.ts_utc[:10]) for r in s.itertuples()]
        spec += [["mean", f"avg_kbd_{y}", f"w{y}"], ["count", f"weeks_{y}", f"w{y}"]]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "allw", r.ts_utc[:10]) for r in wk.itertuples()]
    spec += [["ratio", "ratio_26_16", "avg_kbd_2026", "avg_kbd_2016"], ["max", "max_week_kbd", "allw"], ["argmax", "_max_week", "allw"]]
    f = answer("q557", "How much crude oil does America ship abroad each week, against ten years ago?", "", spec, rows, [T],
               f"EIA, weekly US crude oil exports (WCREXUS2), thousand barrels a day: the mean of the weeks ending 1 January to {newest[5:]} of 2026 (the newest "
               f"week held ends {newest}) and of the same span of 2016. The weekly figures are EIA's estimates; its monthly figures differ.")
    f["max_week"] = float(f["_max_week"].replace("-", "")); A["q557"]["figures"]["max_week"] = f["max_week"]
    nw = wk[wk.ts_utc.str[:10] == newest].value.iloc[0]
    for k_, v_ in (("newest_week", float(newest.replace("-", ""))), ("newest_kbd", float(nw))):
        f[k_] = v_; A["q557"]["figures"][k_] = v_
    A["q557"]["sentence"] = (f"America exported {f['avg_kbd_2026'] / 1000:.1f} million barrels of crude oil a day in the weeks of 2026 to {newest[8:].lstrip('0')} "
                             f"{MONTH[int(newest[5:7])]}, {f['ratio_26_16']:.1f} times the {f['avg_kbd_2016']:,.0f} thousand of the same weeks of 2016.")

    # ---------------- q558: renewable fuel credits
    T = "epa_rfs_rins_monthly"
    rf = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    rf = rf[(rf.variable == "rins_generated") & rf.ts_utc.str[:4].isin(["2025", "2020"]) & rf.value.notna()]
    rows = []; spec = []
    for y in ("2025", "2020"):
        s = rf[rf.ts_utc.str[:4] == y]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"r{y}", r.entity[-2:]) for r in s.itertuples()]
        spec.append(["sum", f"rins_{y}", f"r{y}"])
        for d in ("d3", "d4", "d5", "d6", "d7"):
            sd = s[s.entity == f"epa_rfs:{d}"]
            rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{d}_{y}", r.ts_utc[:7]) for r in sd.itertuples()]
            spec += [["sum", f"rins_{d}_{y}", f"{d}_{y}"], ["share", f"share_{d}_{y}", f"rins_{d}_{y}", f"rins_{y}"]]
    spec.append(["pct", "change_pct", "rins_2025", "rins_2020"])
    f = answer("q558", "How many renewable fuel credits were made last year, and for which fuels?", "", spec, rows, [T],
               "EPA, Renewable Fuel Standard, RINs generated by month and D code, 2025 and 2020. D6 is renewable fuel (mostly corn ethanol), D4 biomass-based "
               "diesel, D5 advanced biofuel, D3 cellulosic biofuel (mostly biogas), D7 cellulosic diesel. A gallon of biodiesel earns more than one RIN, so RINs "
               "are not gallons. EPA corrects its figures when reports are corrected.")
    A["q558"]["sentence"] = (f"{f['rins_2025'] / 1e9:.1f} billion renewable fuel credits were made in 2025, {f['change_pct']:.0f}% more than in 2020; ethanol's kind "
                             f"(D6) earned {f['share_d6_2025']:.0f}%, against {f['share_d6_2020']:.0f}% in 2020, and biomass-based diesel {f['share_d4_2025']:.0f}%.")

    # ---------------- q559: oil from federal land and waters
    T = "onrr_production_annual"
    on = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_land_class", "x_land_category", "x_product"])
    on = on[on.x_product.str.startswith("Oil") & (on.x_land_class == "Federal") & on.ts_utc.str[:4].isin(["2025", "2015"]) & on.value.notna()]
    assert set(on.unit) == {"bbl"}
    rows = []; spec = []
    for y in ("2025", "2015"):
        for cat in ("onshore", "offshore"):
            s = on[(on.ts_utc.str[:4] == y) & (on.x_land_category.str.lower() == cat)]
            rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{cat}_{y}", r.entity.split(":")[3]) for r in s.itertuples()]
            spec.append(["sum", f"{cat}_bbl_{y}", f"{cat}_{y}"])
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"fed_{y}", r.entity.split(":")[3]) for r in on[on.ts_utc.str[:4] == y].itertuples()]
        spec.append(["sum", f"federal_bbl_{y}", f"fed_{y}"])
    spec += [["pct", "change_pct", "federal_bbl_2025", "federal_bbl_2015"], ["pct", "onshore_change_pct", "onshore_bbl_2025", "onshore_bbl_2015"]]
    f = answer("q559", "How much oil comes from federal land and waters, against ten years ago?", "", spec, rows, [T],
               "ONRR, production on federal lands and waters reported to ONRR, oil, barrels, calendar 2025 and 2015, land class Federal (onshore and offshore). "
               "Native American lands and mixed exploratory units are other classes and not counted. The country's own production is not in this table, so "
               "no share of it is given here.")
    A["q559"]["sentence"] = (f"{f['federal_bbl_2025'] / 1e6:,.0f} million barrels of oil came from federal land and waters in 2025, {f['change_pct']:.0f}% more than in "
                             f"2015; on land the rise was {f['onshore_change_pct']:.0f}% ({f['onshore_bbl_2015'] / 1e6:.0f} to {f['onshore_bbl_2025'] / 1e6:.0f} million), "
                             f"offshore {f['offshore_bbl_2015'] / 1e6:.0f} to {f['offshore_bbl_2025'] / 1e6:.0f} million.")

    # ---------------- q560: the Texas county with the most oil (refused as asked)
    T = "rrc_lease_production_monthly"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"], chunks=True):
        parts.append(ch[ch.variable.isin(["oil_bbl", "condensate_bbl"]) & ch.ts_utc.str[:4].isin(["2026", "2025"]) & (ch.ts_utc.str[5:7].astype(int) <= 7) & ch.value.notna()])
    rr = pd.concat(parts)
    rows = []
    for y in ("2026", "2025"):
        s = rr[rr.ts_utc.str[:4] == y]; assert s.ts_utc.str[:7].nunique() == 7
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"m{y}", "") for r in s.itertuples()]
    spec = [["sum", "martin_bbl_jj_2026", "m2026"], ["sum", "martin_bbl_jj_2025", "m2025"], ["pct", "martin_change_pct", "martin_bbl_jj_2026", "martin_bbl_jj_2025"],
            ["scale", "martin_bpd_jj_2026", "martin_bbl_jj_2026", 1 / 212]]
    f = answer("q560", "Which Texas county produced the most oil this year?", "", spec, rows, [T],
               "Refused as asked: the Railroad Commission's lease table held covers one county, Martin (the ERW's pilot), so no county can be ranked from rows. "
               "Held: Martin County's oil (oil leases' oil and gas leases' condensate), barrels, January to July 2026 against January to July 2025; a day is "
               "over the 212 days of January to July 2026. Recent months may still be revised by late reports.")
    A["q560"]["sentence"] = (f"Refused as asked: only Martin County is held, so no county can be ranked. Held: Martin County produced {f['martin_bpd_jj_2026'] / 1e3:,.0f} "
                             f"thousand barrels of oil a day from January to July 2026, {abs(f['martin_change_pct']):.0f}% "
                             f"{'more' if f['martin_change_pct'] > 0 else 'less'} than in the same months of 2025.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_ad.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAD.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
