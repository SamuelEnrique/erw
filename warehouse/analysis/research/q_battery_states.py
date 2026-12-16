"""Research answer: which states hold, or added in a year, the most battery storage, in the latest month EIA-860M gives.

Chain 840 (part D2, the fourth twenty's b11). The same rows as battery_capacity (eia860m_operating_generators, technology
"Batteries", every row the file lists, the file's own month), summed by state and ranked by nameplate MW, or by energy capacity
(MWh) when the question asks for it (chain 840, window 2's row BW34). A question
naming a year with "added" (or came online, began operating) ranks the batteries whose operating year is that year and
that still operate in the file's month, said so; a battery that began that year and has retired since is not in the table.
A year without "added" is not read: the MW operating at a past time is not held here.
"""

import os
import re

import pandas as pd

from q_battery_capacity import ADDED
from q_generation_mix import CODES
from research_common import NoData, callout, do_file, fmt, latest_month_check, month_taken_out, read_table, table_line

NAME = "battery_states"
TITLE = "BATTERY STORAGE BY STATE"
ASKS = "Which states have the most battery storage operating, or added the most in a year, in EIA-860M's latest month?"
MATCH = [("batter", "battery storage", "energy storage"), ("which state", "what state", "top state", "by state", "leading state", "states with",
                                                              "states have", "states had", "states added", "states hold", "state has the most", "state had the most")]      # never "united states"
AVOID = ("earn", "revenue", "premium", "spread", "price", "charge", "carbon", "co2", "hour", "planned", "retire", "queue", " gas", "how many states", "number of states")      # chain 840: a count of states is neither answer's
PLACES = set()
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True      # chain 840 (BW71): EIA-860M's own latest month, named, is read; any other month is refused
TABLES = ["eia860m_operating_generators"]
TOP = 10
CSV_NAME = "erw_2026_research_battery_states.csv"
NAMES = {c: s.title() for s, c in CODES.items()}


def compute(in_dir=None, question=None):
    question, month_named = month_taken_out(question)      # chain 840 (BW71)
    q = " " + re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower()) + " "
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer ranks the batteries added in one")
    if years and not any(w in q for w in ADDED):
        raise NoData(f"the MW operating at a time in {years[0]} is not held (this table is EIA-860M's latest month only); "
                     "the batteries that began operating in a year are")
    d = read_table("eia860m_operating_generators", in_dir, keep=lambda c: c["technology"] == "Batteries")
    if years:
        d = d[d["operating_year"].astype(str).str[:4] == years[0]]
    if d.empty:
        raise NoData("no operating batteries are listed" + (f" that began operating in {years[0]}" if years else ""))
    vint = sorted(d["vintage"].unique())
    if len(vint) != 1:
        raise NoData(f"the table holds more than one month ({', '.join(vint)})")
    latest_month_check(month_named, str(vint[0])[:7])
    by_mwh = bool(re.search(r"\bmwh\b|energy capacity|megawatt.hours", q))
    rows = [{"entity": r["entity_id"], "state": r["state"], "nameplate_mw": float(r["nameplate_mw"]),
             "energy_mwh": float(r["energy_capacity_mwh"]) if str(r["energy_capacity_mwh"]).strip() not in ("", "nan") else None,
             "operating_year": r["operating_year"],
             "month": vint[0], "table": TABLES[0], "read": r["retrieved_at"]} for _, r in d.iterrows()]
    label = pd.Period(vint[0], "M").strftime("%B %Y")
    added = years[0] if years else None
    return rows, {"tables": [table_line(TABLES[0], in_dir)], "label": label, "added": added, "by_mwh": by_mwh,
                  "asks": (f"Which states added the most battery storage in {added} (batteries still operating in {label}, EIA-860M)?" if added else
                           f"Which states had the most battery storage operating in {label} (EIA-860M's latest month held)?")}


def ranked(rows, field="nameplate_mw"):
    by = {}
    for r in rows:
        s = by.setdefault(r["state"], [0.0, 0])
        s[0] += r[field] or 0.0
        s[1] += 1
    return sorted(((st, (round(v[0], 3), v[1])) for st, v in by.items()), key=lambda x: (-x[1][0], x[0]))      # rounded: float sums agree with battery_capacity


def numbers(rows):
    rk = ranked(rows)
    out = {"states": len(rk), "batteries": len(rows), "total_mw": round(sum(r["nameplate_mw"] for r in rows), 6)}
    for i, (st, (mw, k)) in enumerate(rk[:3], 1):
        out[f"state{i}"], out[f"state{i}_mw"] = st, round(mw, 6)
    re_ = ranked(rows, "energy_mwh")
    out["total_mwh"] = round(sum(r["energy_mwh"] or 0.0 for r in rows), 6)
    for i, (st, (mwh, k)) in enumerate(re_[:3], 1):
        out[f"mwh_state{i}"], out[f"mwh_state{i}_mwh"] = st, round(mwh, 6)
    return out


def card(rows, meta, n):
    rk = ranked(rows)
    top = "; ".join(f"{NAMES.get(st, st)} {fmt(mw, 0)} MW" for st, (mw, k) in rk[:3])
    share = sum(mw for _, (mw, k) in rk[:3]) / n["total_mw"] * 100 if n["total_mw"] else 0
    if meta.get("by_mwh"):
        top_e = "; ".join(f"{NAMES.get(n[f'mwh_state{i}'], n[f'mwh_state{i}'])} {fmt(n[f'mwh_state{i}_mwh'], 0)} MWh" for i in (1, 2, 3) if f"mwh_state{i}" in n)
        sub = (f"Of the {fmt(n['total_mwh'], 0)} MWh of battery energy capacity "
               + (f"that began operating in {meta['added']} and still operates in {meta['label']}" if meta["added"] else f"operating in {meta['label']}")
               + f", the most is in {top_e}")
    elif meta["added"]:
        sub = (f"Of the {fmt(n['total_mw'], 0)} MW of batteries that began operating in {meta['added']} and still operate in {meta['label']}, "
               f"the most are in {top}, {fmt(share, 0)}% of the whole between them")
    else:
        sub = (f"Of the {fmt(n['total_mw'], 0)} MW of batteries operating in {meta['label']}, the most are in {top}, {fmt(share, 0)}% of the whole between them")
    why = ("EIA-860M, the file's own month: every battery generator it lists, summed by its state, nameplate MW"
           + (" and the energy capacity EIA lists for each (a row without one counts none)" if meta.get("by_mwh") else "") + ". "
           + ("A battery that began operating in the year and has retired since is not in the file, so the year's additions can read low. " if meta["added"] else "")
           + f"{n['states']} states and {fmt(n['batteries'], 0)} batteries in all.")
    head = rk[:TOP]
    chart = {"kind": "bars_free", "x": [NAMES.get(st, st) for st, _ in head], "x_label": f"State, the {len(head)} largest",
             "series": [{"name": "Battery nameplate, MW", "type": "bar", "unit": "MW", "values": [round(mw, 0) for _, (mw, k) in head]}],
             "y_left_label": "MW", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Battery storage by state", meta["added"] or meta["label"], f"{fmt(n['total_mw'], 0)} MW",
                                 NAMES.get(n["state1"], n["state1"]), f"{fmt(n['state1_mw'], 0)} MW")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, battery_states). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
g = d.groupby("state")["nameplate_mw"].sum().reset_index().sort_values(["nameplate_mw", "state"], ascending=[False, True])
print("states=%%d" %% len(g))
print("batteries=%%d" %% len(d))
print("total_mw=%%.3f" %% d["nameplate_mw"].sum())
for i in range(min(3, len(g))):
    print("state%%d_mw=%%.3f" %% (i + 1, g["nameplate_mw"].iloc[i]))
e = d.groupby("state")["energy_mwh"].sum().reset_index().sort_values(["energy_mwh", "state"], ascending=[False, True])
print("total_mwh=%%.3f" %% d["energy_mwh"].fillna(0).sum())
for i in range(min(3, len(e))):
    print("mwh_state%%d_mwh=%%.3f" %% (i + 1, e["energy_mwh"].iloc[i]))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, battery_states: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring nameplate_mw, replace force",
        "collapse (sum) nameplate_mw, by(state)",
        "gsort -nameplate_mw state",
        'display "states=" _N',
        'display "state1_mw=" %12.3f nameplate_mw[1]',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's rows BW37 and BW39): one word turned; BW39: the most, not the least
AVOID = tuple(globals().get("AVOID", ())) + ("least", "fewest", "smallest", "lowest")


# chain 840 (the sixth twenty): a median, or a size threshold, is not the card's figure
AVOID = tuple(globals().get("AVOID", ())) + (" or more", " or larger", "at least ", "larger than", "bigger than", "greater than", "smaller than", "less than")


# chain 840 (window 2's row BW41): "rank the states" or "the states ranked" asks for the ranking too
MATCH = [MATCH[0], tuple(MATCH[1]) + ("rank the states", "states ranked", "ranking of states", "the states by ", "each state", "every state", "state by state")] + list(MATCH[2:])



# chain 910 (session 23159, the fifteenth thirty's qc02, a growth investor's "Which five states have the most battery storage capacity operating
# in EIA's latest monthly inventory?", given three states): the card named the three largest whatever count was asked. A count of two to ten
# states named ("five states", "top 4 states") is now the count the card names, its numbers give and its Python file prints; with no count
# named the card names three, as before. A count this answer cannot give (one, or more than ten, or "all") is refused by name; a ranking of
# every state is the chart's, ten at most
COUNT_159 = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
_K_159 = re.compile(r" (?:top |which |what |the )?(\d+|" + "|".join(COUNT_159) + r") (?:leading |largest |biggest |top )?states ")
_MORE_159 = re.compile(r" (one|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|dozen|all|every) "
                       r"(?:the |of the |fifty )?states ")
_compute_159 = compute
_numbers_159 = numbers
_card_159 = card


def _k_159(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    more = _MORE_159.search(q)
    if more:
        raise NoData(f"the question asks for {more.group(1)} states; this answer names two to ten")
    m = _K_159.search(q)
    if not m:
        return None
    k = int(m.group(1)) if m.group(1).isdigit() else COUNT_159[m.group(1)]
    if not 2 <= k <= 10:
        raise NoData(f"the question asks for {k} states; this answer names two to ten")
    return k


def compute(in_dir=None, question=None):      # noqa: F811
    k = _k_159(question)
    rows, meta = _compute_159(in_dir, question)
    if k:
        rows = [dict(r, top_n=k) for r in rows]
        meta["k"] = k
    return rows, meta


def numbers(rows):      # noqa: F811
    out = _numbers_159(rows)
    k = int(rows[0].get("top_n") or 0) if rows else 0
    if k:
        rk = ranked(rows)
        for i, (st, (mw, _)) in enumerate(rk[:k], 1):
            out[f"state{i}"], out[f"state{i}_mw"] = st, round(mw, 6)
        re_ = ranked(rows, "energy_mwh")
        for i, (st, (mwh, _)) in enumerate(re_[:k], 1):
            out[f"mwh_state{i}"], out[f"mwh_state{i}_mwh"] = st, round(mwh, 6)
        out["top_n"] = k
        out["named"] = min(k, len(rk))
        out["top_share_pct"] = round(sum(mw for _, (mw, _) in rk[:k]) / out["total_mw"] * 100, 6) if out["total_mw"] else None
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_159(rows, meta, n)
    k = meta.get("k")
    if not k:
        return out
    rk = ranked(rows)
    top = "; ".join(f"{NAMES.get(st, st)} {fmt(mw, 0)} MW" for st, (mw, _) in rk[:k])
    share = fmt(n["top_share_pct"], 0) if n.get("top_share_pct") is not None else "0"
    few = f" (only {n['named']} states hold any)" if n["named"] < k else ""
    if meta.get("by_mwh"):
        top_e = "; ".join(f"{NAMES.get(n[f'mwh_state{i}'], n[f'mwh_state{i}'])} {fmt(n[f'mwh_state{i}_mwh'], 0)} MWh"
                          for i in range(1, k + 1) if f"mwh_state{i}" in n)
        out["subtitle"] = (f"Of the {fmt(n['total_mwh'], 0)} MWh of battery energy capacity "
                           + (f"that began operating in {meta['added']} and still operates in {meta['label']}" if meta["added"] else f"operating in {meta['label']}")
                           + f", the {k} states with the most are {top_e}{few}")
    elif meta["added"]:
        out["subtitle"] = (f"Of the {fmt(n['total_mw'], 0)} MW of batteries that began operating in {meta['added']} and still operate in {meta['label']}, "
                           f"the {k} states with the most are {top}{few}, {share}% of the whole between them")
    else:
        out["subtitle"] = (f"Of the {fmt(n['total_mw'], 0)} MW of batteries operating in {meta['label']}, the {k} states with the most are {top}{few}, "
                           f"{share}% of the whole between them")
    return out


PY = PY + '''if "top_n" in d.columns:      # session 23159: the count of states asked
    k = int(d["top_n"].iloc[0])
    print("top_n=%d" % k)
    print("named=%d" % min(k, len(g)))
    for i in range(3, min(k, len(g))):
        print("state%d_mw=%.3f" % (i + 1, g["nameplate_mw"].iloc[i]))
    for i in range(3, min(k, len(e))):
        print("mwh_state%d_mwh=%.3f" % (i + 1, e["energy_mwh"].iloc[i]))
    print("top_share_pct=%.6f" % (g["nameplate_mw"].iloc[:k].sum() / d["nameplate_mw"].sum() * 100))
'''
