"""Research answer: how many MW of battery storage were operating in a state or the US, in the latest month EIA-860M gives.

Chain 840 (part D2, the twenty's p05). EIA's Preliminary Monthly Electric Generator Inventory (Form EIA-860M), as the warehouse
holds it (eia860m_operating_generators): one row per operating generator EIA-860M lists, with its state, technology,
nameplate capacity (MW) and, for storage, its energy capacity (MWh), as of the month of the file (the rows' vintage). The
question names the state (the US when it names none). Batteries are the generators EIA lists with the technology
"Batteries"; flywheels and other storage are not counted. EIA-860M is meant for generators of 1 MW or more, but the file lists
some smaller (chain 840, window 2's row BW34: 73 battery rows under 1 MW), so the count is of the rows it lists. The month is the file's
own; an earlier month is not held in this table, so a question naming one is not answered here.

Chain 840 (part D2, the sixty's d09): a question asking what was added (or came online, or began operating) in a year
reads the batteries of the latest month whose operating year is that year: those still operating, said so (a battery
that began that year and has retired since is not in the table). A year-end total ("operating at the end of 2025") is
not read: it needs that month's own file, which this table does not hold.
"""

import os
import re

import pandas as pd

from engine_places import ALL_STATES
from q_generation_mix import CODES, place_name, states_in
from research_common import NoData, callout, do_file, fmt, latest_month_check, month_taken_out, read_table, table_line

NAME = "battery_capacity"
TITLE = "BATTERY STORAGE OPERATING"
ASKS = "How many MW of battery storage were operating in a state or the US in the latest month EIA-860M gives, and how many MWh?"
MATCH = [("batter", "battery storage", "energy storage"), ("mw", "megawatt", "capacity", "operating", "installed", "how much", "how many")]
AVOID = ("earn", "revenue", "premium", "spread", "price", "charge", "carbon", "co2", "hour", "planned", "retire", "queue", " gas", "how many states", "number of states",
         "which state", "what state", "top state", "by state", "leading state", "states with", "states have", "states had", "states added", "states hold",
         "state has the most", "state had the most")      # chain 840 (BW34): a ranking of states is battery_states'      # chain 840: a count of states is neither answer's
PLACES = set(ALL_STATES) | {"district of columbia", "washington dc", "washington d c", "puerto rico"}      # chain 840 (BW62)
# chain 910 (session 23099, the eleventh thirty's md02, "Which grid added more battery MW during 2025, ERCOT or CAISO?", refused as a place
# this answer did not cover): a grid's balancing area is read by the balancing authority EIA-860M lists for each generator (ERCO, CISO,
# SWPP), so it holds the plants that area balances in whichever state (CAISO's holds some in Arizona and Nevada); the card names the states
BAS = {"ERCO": ((" ercot ",), "ERCOT's balancing area"), "CISO": ((" caiso ",), "CAISO's balancing area"),
       "SWPP": ((" spp ", " southwest power pool "), "the Southwest Power Pool's balancing area")}
PLACES = PLACES | {"ercot", "caiso", "spp", "southwest power pool"}
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
ADDED = (" added", " new ", " came online", " come online", " began operating", " begun operating", " commissioned", " brought online", " built")
ANY_MONTH = True      # chain 840 (BW71): EIA-860M's own latest month, named, is read; any other month is refused
TABLES = ["eia860m_operating_generators"]
CSV_NAME = "erw_2026_research_battery_capacity.csv"


# chain 870 (row BW74 of window 2, 11 December 2026): a word that turns the question round, or a part of a state, is
# refused by name; "not operating in Texas", "outside Texas" and "in West Texas" were given Texas's own sentence
TURNS = (" not ", " outside ", " except ", " excluding ", " exclude ", " other than ", " besides ", " apart from ", " beyond ")
PARTS = ("west", "east", "north", "south", "central", "western", "eastern", "northern", "southern", "upstate", "downstate")


def read_question(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    turn = next((w.strip() for w in TURNS if w in q), None)
    if turn:
        raise NoData(f'the question says "{turn}"; this answer reads the batteries operating in one state or the US, not the rest')
    states = states_in(q)      # chain 840 (BW62)
    bas = [code for code, (ws, _) in BAS.items() if any(w in q for w in ws)]      # session 23099
    if bas:
        if len(bas) > 1:
            raise NoData("the question names more than one grid; this answer reads one balancing area, one state or the US")
        if states:
            raise NoData("the question names a grid and a state; this answer reads one balancing area (by the balancing authority EIA-860M "
                         "lists for each generator), one state or the US")
        return "BA:" + bas[0]
    part = next((f"{d} {st}" for st in states for d in PARTS if f" {d} {st} " in q and f"{d} {st}" not in PLACES), None)
    if part:
        raise NoData(f'the question asks for part of a state ("{part}"); EIA-860M is read here by whole state')
    if "west virginia" in states and "virginia" in states and q.count(" virginia ") == q.count(" west virginia "):
        states.remove("virginia")
    if len(states) > 1:
        raise NoData("the question names more than one state; this answer reads one")
    return CODES[states[0]] if states else "US"


def compute(in_dir=None, question=None):
    question, month_named = month_taken_out(question)      # chain 840 (BW71)
    place = read_question(question)
    q = " " + re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower()) + " "
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads the batteries added in one")
    if years and not any(w in q for w in ADDED):
        raise NoData(f"the MW operating at a time in {years[0]} is not held (this table is EIA-860M's latest month only); "
                     "the batteries that began operating in a year are"
                     # session 23036 (the fifth thirty's gb06): the neighbour that holds a year-end is named, with what it does not hold
                     + ("; the MW operating at each year's end is held for this balancing area (storage_buildout_monthly): ask for the end "
                        "of each year" if place.startswith("BA:") else
                        "; the MW operating at each year's end is held for the United States and for the balancing areas of ERCOT, CAISO and "
                        "the Southwest Power Pool, not by state (storage_buildout_monthly)" if place != "US" else
                        "; the MW operating at each year's end is held (storage_buildout_monthly): ask for the end of each year"))
    if place.startswith("BA:"):      # session 23099: a grid's balancing area
        d = read_table("eia860m_operating_generators", in_dir, keep=lambda c: (c["technology"] == "Batteries") & (c["balancing_authority"] == place[3:]))
    else:
        d = read_table("eia860m_operating_generators", in_dir, keep=lambda c: (c["technology"] == "Batteries") & ((c["state"] == place) | (place == "US")))
    if years:
        d = d[d["operating_year"].astype(str).str[:4] == years[0]]
    if d.empty:
        raise NoData(f"no operating batteries are listed for {BAS[place[3:]][1] if place.startswith('BA:') else place}"
                     + (f" that began operating in {years[0]}" if years else ""))
    vint = sorted(d["vintage"].unique())
    if len(vint) != 1:
        raise NoData(f"the table holds more than one month ({', '.join(vint)})")
    latest_month_check(month_named, str(vint[0])[:7])
    rows = [{"entity": r["entity_id"], "name": r["name"], "state": r["state"], "balancing_authority": r["balancing_authority"],
             "nameplate_mw": float(r["nameplate_mw"]), "energy_mwh": float(r["energy_capacity_mwh"]) if str(r["energy_capacity_mwh"]).strip() else None,
             "operating_year": r["operating_year"], "month": vint[0], "table": TABLES[0], "read": r["retrieved_at"]} for _, r in d.iterrows()]
    where = BAS[place[3:]][1] if place.startswith("BA:") else place_name(place)
    label = pd.Period(vint[0], "M").strftime("%B %Y")
    added = years[0] if years else None
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "where": where, "label": label, "added": added,
                  "asks": (f"How many MW of battery storage that began operating in {added} were operating in {where} in {label} (EIA-860M's latest month held)?"
                           if added else f"How many MW of battery storage were operating in {where} in {label} (EIA-860M's latest month held), and how many MWh?")}


def numbers(rows):
    mw = sum(r["nameplate_mw"] for r in rows)
    e = [r["energy_mwh"] for r in rows if r["energy_mwh"] is not None]
    years = {}
    for r in rows:
        years[r["operating_year"]] = years.get(r["operating_year"], 0.0) + r["nameplate_mw"]
    return {"month": rows[0]["month"], "generators": len(rows), "nameplate_mw": round(mw, 6), "energy_mwh": round(sum(e), 6),
            "with_energy": len(e), "hours": round(sum(e) / mw, 6) if mw and len(e) == len(rows) else None,
            "largest_mw": max(r["nameplate_mw"] for r in rows)}


def card(rows, meta, n):
    hours = f", {fmt(n['hours'], 2)} hours at full power" if n["hours"] is not None else ""
    energy = (f"{fmt(n['energy_mwh'], 0)} MWh of energy" if n["with_energy"] == n["generators"]
              else f"{fmt(n['energy_mwh'], 0)} MWh for the {n['with_energy']} that state it")
    sub = (f"In {meta['label']}, {fmt(n['nameplate_mw'], 0)} MW of battery storage was operating in {meta['where']} "
           f"({fmt(n['generators'], 0)} battery generators EIA-860M lists), {energy}{hours}")
    if meta.get("added"):
        sub = (f"{fmt(n['nameplate_mw'], 0)} MW of battery storage in {meta['where']} began operating in {meta['added']} and was still operating in "
               f"{meta['label']} ({fmt(n['generators'], 0)} battery generators EIA-860M lists), {energy}{hours}")
    why = ("EIA's Preliminary Monthly Electric Generator Inventory (EIA-860M), the operating generators of its latest month held, technology "
           "\"Batteries\": nameplate MW summed, and the energy capacity EIA lists for each. Flywheels and other storage are not in it."
           + (f" Only those whose operating year is {meta['added']}: a battery that began operating that year and has retired since is not in this "
              "month's list, so the figure is what was added and still runs." if meta.get("added") else ""))
    if meta["where"] in [w for _, w in BAS.values()]:      # session 23099
        st = sorted({r["state"] for r in rows})
        why += (f" {meta['where'][0].upper() + meta['where'][1:]} is read by the balancing authority EIA-860M lists for each generator, so it holds "
                f"the batteries that area balances in whichever state: here in {', '.join(st[:-1]) + ' and ' + st[-1] if len(st) > 1 else st[0]}.")
    by = {}
    for r in rows:
        by[r["operating_year"]] = by.get(r["operating_year"], 0.0) + r["nameplate_mw"]
    ys = sorted(by)
    chart = {"kind": "bars_free", "x": ys, "x_label": f"Year each battery began operating, {meta['where']}",
             "series": [{"name": "Nameplate MW still operating", "type": "bar", "unit": "MW", "values": [round(by[y], 1) for y in ys]}],
             "y_left_label": "MW", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Battery storage operating", meta["label"], f"{fmt(n['nameplate_mw'], 0)} MW", "energy", f"{fmt(n['energy_mwh'], 0)} MWh")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, battery_capacity). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
print("generators=%%d" %% len(d))
print("nameplate_mw=%%.3f" %% d["nameplate_mw"].sum())
print("energy_mwh=%%.3f" %% d["energy_mwh"].sum())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, battery_capacity: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring nameplate_mw energy_mwh, replace force",
        'display "generators=" _N',
        "egen mw = total(nameplate_mw)",
        "egen mwh = total(energy_mwh)",
        'display "nameplate_mw=" %14.3f mw[1]',
        'display "energy_mwh=" %14.3f mwh[1]',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (the sixth twenty): a median, or a size threshold, is not the card's figure
AVOID = tuple(globals().get("AVOID", ())) + (" or more", " or larger", "at least ", "larger than", "bigger than", "greater than", "smaller than", "less than")


# chain 840 (window 2's row BW41): a ranking of states is battery_states', not one total
AVOID = tuple(globals().get("AVOID", ())) + ("rank the states", "states ranked", "ranking of states", "the states by ", "each state", "every state", "state by state")


# chain 910 (session 23014): side by side (engine.side_by_side). The states are this answer's interchangeable entities
# (Washington is left out: the word is also the District's, which this answer reads from two words). The one number the
# states are compared on is the nameplate MW; the MWh only when the question asks for MWh and not MW, and then only when
# EIA lists an energy capacity for every battery counted (a partial MWh is not set against another)
SIDES = tuple(sorted(ALL_STATES - {"washington"})) + (("ercot",), ("caiso",), ("spp", "southwest power pool"))      # session 23099: the grids too


def SIDE_NUMBER(question, meta, n):      # noqa: N802
    q = (question or "").lower()
    what = (f"Battery storage that began operating in {meta['added']} and was still operating in {meta['label']}" if meta.get("added")
            else f"Battery storage operating in {meta['label']}")
    if re.search(r"\bmwh\b|megawatt[- ]hours|energy capacity", q) and not re.search(r"\bmw\b|megawatts?\b(?![- ]hours)", q):
        if n["with_energy"] != n["generators"]:
            raise NoData("EIA-860M lists no energy capacity for some of the batteries counted, so a side's MWh is not whole and is not set against another's")
        return ("energy_mwh", what + ", energy capacity", "MWh", 0)
    return ("nameplate_mw", what, "MW", 0)


# chain 910 (session 23019, the second thirty's d08): "which county in Texas has the most" was given the state's total
AVOID = tuple(globals().get("AVOID", ())) + (" county", " counties", " city ", " cities", " utility ", " utilities", "zip code")
# chain 910 (session 23035, the fourth thirty's fb04): "the median wait from interconnection request to operation for battery projects ... that
# began operating in 2024" came here for "batter" and "operating" and was refused for its wait; it is the interconnection-time answer's question
AVOID = AVOID + ("interconnection request", "request to operation", "request to commercial", " wait", "how long")


# chain 910 (session 23024): this answer reads one year at a time, so a question that sets one year against another ("in 2025, against
# 2024") is asked once a year and given one card (engine.sides_named, after the entity sides)
YEAR_SIDES = True


# chain 910 (session 23140, the fourteenth thirty's pa04, a battery operator's "How many battery sites of 20 MW or smaller came online in Texas
# in 2025, and what is their combined capacity?", given all of Texas's 2025 batteries: "or smaller" was not in this answer's AVOID, so the size
# was not read). The size is read as the generator answer reads it (q_capacity_by_technology.size_asked, session 23135): batteries (or units)
# of N MW or more, over, under or up to N MW, each on its nameplate MW; sites (plants, projects, facilities) of a size, each plant's battery
# generators of the rows read summed (a plant's solar or gas generators are not in its battery size). Every battery read is kept in the CSV
# with meets_size; the card gives what meets the size beside all of them. A size word tied to nothing is refused by name
_SIZE_140 = (" or more", " or larger", "at least ", "larger than", "bigger than", "greater than", "smaller than", "less than")
AVOID = tuple(a for a in AVOID if a not in _SIZE_140)
CONDITIONS_READ = tuple(globals().get("CONDITIONS_READ", ())) + (r"\d[\d,]* (?:mw|megawatts?|gw|gigawatts?) or (?:more|larger|less|smaller)",
                                                                  r"at least \d[\d,]*", r"(?:larger|bigger|greater|smaller|less) than")
_compute_140 = compute
_numbers_140 = numbers
_card_140 = card


def _size_140(question):
    import q_capacity_by_technology as cap
    q = re.sub(r"\bbatter(?:y|ies)\b", "generators", question or "", flags=re.I) if not re.search(
        r"\b(?:sites?|plants?|projects?|facilit(?:y|ies)|farms?)\b", question or "", re.I) else question
    return cap.size_asked(q), cap


def compute(in_dir=None, question=None):      # noqa: F811
    size, cap = _size_140(question)
    rows, meta = _compute_140(in_dir, question)
    if not size:
        return rows, meta
    plants = {}
    for r in rows:
        r["plant_id"] = r["entity"].split(":")[1] if r["entity"].count(":") >= 2 else r["entity"]
        plants[r["plant_id"]] = plants.get(r["plant_id"], 0.0) + r["nameplate_mw"]
    for r in rows:
        r["meets_size"] = cap._meets(r["nameplate_mw"] if size["of"] == "generator" else plants[r["plant_id"]], size)
    if not any(r["meets_size"] for r in rows):
        raise NoData(f"none of the {len(rows)} battery generators read in {meta['where']} is {cap._size_words(size)} "
                     f"({'each battery generator' if size['of'] == 'generator' else 'each site, its battery generators summed,'} on its nameplate MW)")
    meta["size"] = size
    meta["size_words"] = cap._size_words(size)
    return rows, meta


def numbers(rows):      # noqa: F811
    if not rows or "meets_size" not in rows[0]:
        return _numbers_140(rows)
    out = _numbers_140([r for r in rows if r["meets_size"]])
    out.update({"plants": len({r["plant_id"] for r in rows if r["meets_size"]}), "all_generators": len(rows),
                "all_nameplate_mw": round(sum(r["nameplate_mw"] for r in rows), 6)})
    return out


def card(rows, meta, n):      # noqa: F811
    s = meta.get("size")
    if not s:
        return _card_140(rows, meta, n)
    out = _card_140([r for r in rows if r["meets_size"]], meta, n)

    def many(k, one, more):
        return f"{fmt(k, 0)} {one if k == 1 else more}"
    energy = (f"{fmt(n['energy_mwh'], 0)} MWh" if n["with_energy"] == n["generators"]
              else f"{fmt(n['energy_mwh'], 0)} MWh for the {fmt(n['with_energy'], 0)} that state it")
    when = (f"began operating in {meta['added']} and {{v}} still operating in {meta['label']}" if meta.get("added")
            else f"{{v}} operating in {meta['label']}")
    all_ = (f"all {many(n['all_generators'], 'battery generator', 'battery generators')} "
            + (f"that began operating in {meta['added']}" if meta.get("added") else "listed"))
    if s["of"] == "plant":
        lead = (f"In {meta['where']}, {many(n['plants'], 'battery site', 'battery sites')} {meta['size_words']} (each site's battery generators "
                f"summed) {when.format(v='was' if n['plants'] == 1 else 'were')}, {fmt(n['nameplate_mw'], 1 if n['nameplate_mw'] < 10 else 0)} MW "
                f"in all ({energy}), in {many(n['generators'], 'battery generator', 'battery generators')} (EIA-860M); of {all_}, "
                f"{fmt(n['all_nameplate_mw'], 0)} MW")
    else:
        lead = (f"In {meta['where']}, {many(n['generators'], 'battery generator', 'battery generators')} {meta['size_words']} "
                f"{when.format(v='was' if n['generators'] == 1 else 'were')}, {fmt(n['nameplate_mw'], 1 if n['nameplate_mw'] < 10 else 0)} MW in all "
                f"({energy}), at {many(n['plants'], 'site', 'sites')} (EIA-860M); of {all_}, {fmt(n['all_nameplate_mw'], 0)} MW")
    out["subtitle"] = lead
    out["why"] += (" The size is " + ("each site's: the nameplate MW of its battery generators in the rows read, summed (a site's solar or other "
                                      "generators are not in it), with the site taken as EIA's plant." if s["of"] == "plant" else
                                      "each battery generator's nameplate MW as EIA-860M lists it; a site built as several smaller batteries is "
                                      "not counted by its whole size (asked for sites of a size, each site's batteries are summed)."))
    return out


PY = PY.replace('d = pd.read_csv(path, skiprows=skip)\n',
                'd = pd.read_csv(path, skiprows=skip)\n'
                'all_ = d\n'
                'if "meets_size" in d.columns:      # session 23140: the batteries that meet the size asked\n'
                '    d = d[d["meets_size"].astype(str) == "True"]\n'
                '    print("plants=%d" % d["plant_id"].nunique())\n'
                '    print("all_generators=%d" % len(all_))\n'
                '    print("all_nameplate_mw=%.3f" % all_["nameplate_mw"].sum())\n', 1)


# chain 910 (session 23193, the seventeenth thirty's sa04, a battery operator's "How many MW of battery storage were operating in Texas in
# EIA's latest monthly inventory, against a year before?", given the latest month alone). The ERW holds one EIA-860M inventory, its newest
# month, so the fleet a year before is rebuilt from it as storage_buildout_monthly rebuilds every month (docs/methods/storage_buildout.md): a
# battery counts at a month's end when its first operating month (EIA's operating year and month) is that month or earlier and it had not
# retired by then; a battery of EIA's retired lists (eia860m_retired_generators, and eia860m_retired_generators_all for those retired
# earlier) counts from its first operating month to the month before its retirement month. Each at its MW of the newest list. Read only when
# the question names no year (a year named keeps its own reading)
YEAR_BEFORE_193 = re.compile(r"\b(?:a|one) year (?:before|earlier|ago|prior|back)\b|\b(?:twelve|12) months (?:before|earlier|ago|prior|back)\b|"
                             r"\b(?:a|one) year on\b|\bthe same month (?:a|one|the) (?:year|prior year) (?:before|earlier)\b|\byear[- ]on[- ]year\b",
                             re.IGNORECASE)
RETIRED_193 = ("eia860m_retired_generators", "eia860m_retired_generators_all")
_compute_193 = compute
_numbers_193 = numbers
_card_193 = card


def _ym_193(year, month):
    y, m = str(year).strip()[:4], str(month).strip()
    if not y.isdigit() or not m.isdigit():
        return None
    return int(y) * 12 + int(m) - 1


def compute(in_dir=None, question=None):      # noqa: F811
    q = question or ""
    if not YEAR_BEFORE_193.search(q) or re.search(r"\b(?:19|20)\d\d\b", q):
        return _compute_193(in_dir, question)
    rows, meta = _compute_193(in_dir, YEAR_BEFORE_193.sub(" ", q))
    if meta.get("size"):
        raise NoData("the question asks for batteries of a size and a year before; this answer reads one of the two")
    ids = {r["entity"] for r in rows}
    op = read_table("eia860m_operating_generators", in_dir, usecols=["entity_id", "operating_year", "operating_month"],
                    keep=lambda c: c["entity_id"].isin(ids))
    first = {r.entity_id: _ym_193(r.operating_year, r.operating_month) for r in op.itertuples()}
    if any(first.get(i) is None for i in ids):
        raise NoData("a battery of the newest list has no first operating month, so the fleet a year before is not rebuilt")
    month = _ym_193(rows[0]["month"][:4], rows[0]["month"][5:7])
    back = month - 12
    for r in rows:
        r.update({"list": "operating", "first_month": f"{first[r['entity']] // 12}-{first[r['entity']] % 12 + 1:02d}", "retired_month": None,
                  "operating_year_before": first[r["entity"]] <= back})
    place = {r["state"] for r in rows}
    bas = {r["balancing_authority"] for r in rows}
    by_ba = meta["where"] in [w for _, w in BAS.values()]
    seen = set(ids)
    for t in RETIRED_193:
        d = read_table(t, in_dir, keep=lambda c: (c["technology"] == "Batteries") & ~c["entity_id"].isin(seen))
        for r in d.itertuples():
            if (by_ba and r.balancing_authority not in bas) or (not by_ba and meta["where"] != "the US" and r.state not in place):
                continue
            a, z = _ym_193(r.operating_year, r.operating_month), _ym_193(str(r.retirement_date)[:4], str(r.retirement_date)[5:7])
            if a is None or z is None:
                raise NoData(f"a retired battery of {t} has no first operating month or retirement month, so the fleet a year before is not rebuilt")
            seen.add(r.entity_id)
            rows.append({"entity": r.entity_id, "name": r.name, "state": r.state, "balancing_authority": r.balancing_authority,
                         "nameplate_mw": float(r.nameplate_mw), "energy_mwh": None, "operating_year": r.operating_year, "month": rows[0]["month"],
                         "table": t, "read": r.retrieved_at, "list": "retired", "first_month": f"{a // 12}-{a % 12 + 1:02d}",
                         "retired_month": f"{z // 12}-{z % 12 + 1:02d}", "operating_year_before": a <= back < z})
        meta["tables"].append(table_line(t, in_dir))
    meta["year_before"] = f"{back // 12}-{back % 12 + 1:02d}"
    return rows, meta


def numbers(rows):      # noqa: F811
    listed = [r for r in rows if r.get("list", "operating") == "operating"]
    n = _numbers_193(listed)
    if not any("operating_year_before" in r for r in rows):
        return n
    then = [r for r in rows if r["operating_year_before"]]
    mw = sum(r["nameplate_mw"] for r in then)
    n.update({"year_before_generators": len(then), "year_before_mw": round(mw, 6),
              "year_before_retired_since": sum(1 for r in then if r["list"] == "retired"),
              "added_mw": round(n["nameplate_mw"] - mw, 6), "added_pct": round(100 * (n["nameplate_mw"] - mw) / mw, 6) if mw else None})
    return n


def card(rows, meta, n):      # noqa: F811
    out = _card_193([r for r in rows if r.get("list", "operating") == "operating"], meta, n)
    if not meta.get("year_before"):
        return out
    then = pd.Period(meta["year_before"], "M").strftime("%B %Y")
    pct = f", {fmt(n['added_pct'], 0)}% more" if n["added_pct"] is not None and n["added_mw"] > 0 else ""
    gone = (f", {fmt(n['year_before_retired_since'], 0)} of them retired since" if n["year_before_retired_since"] else "")
    out["subtitle"] += (f"; a year before, at the end of {then}, {fmt(n['year_before_mw'], 0)} MW was operating there "
                        f"({fmt(n['year_before_generators'], 0)} battery generators{gone}), so {fmt(n['added_mw'], 0)} MW was added net of retirements{pct}")
    out["why"] += (f" EIA-860M is held for its newest month only, so the fleet at the end of {then} is rebuilt from it as the ERW's "
                   "storage_buildout_monthly rebuilds every month: a battery counts when its first operating month (EIA's operating year and "
                   "month) is that month or earlier and it had not retired by then (EIA's retired lists, eia860m_retired_generators and "
                   "eia860m_retired_generators_all), each at its MW of the newest list. A battery that began then but was reported to EIA "
                   "late is in it; one whose MW changed since is counted at its MW of now.")
    return out


PY = PY.replace('d = pd.read_csv(path, skiprows=skip)\n',
                'd = pd.read_csv(path, skiprows=skip)\n'
                'if "list" in d.columns:      # session 23193: the fleet a year before, and the newest list alone\n'
                '    then = d[d["operating_year_before"].astype(str) == "True"]\n'
                '    print("year_before_generators=%d" % len(then))\n'
                '    print("year_before_mw=%.3f" % then["nameplate_mw"].sum())\n'
                '    print("year_before_retired_since=%d" % (then["list"] == "retired").sum())\n'
                '    d = d[d["list"] == "operating"]\n'
                '    print("added_mw=%.3f" % (d["nameplate_mw"].sum() - then["nameplate_mw"].sum()))\n', 1)
