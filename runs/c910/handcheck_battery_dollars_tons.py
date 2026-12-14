"""Chain 910 (session 23030): the battery dollars-and-tons card's numbers by another route.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_battery_dollars_tons.py

The csv, json and re modules only: no pandas, no numpy, no code shared with q_battery_dollars_tons.py or with the builder
it calls (warehouse/derived/battery_carbon.py). The card's numbers are read from what runs/c910/bdt_prove.py stored
(three_wordings.json, one_grid.json and the EXAMPLE's CSV in docs/state/c910/modules/battery_dollars_tons/).

A. THE DOLLARS, from this machine's battery_stack_monthly.csv, streamed line by line. The window rule is written out here
   again: a month counts when 90 percent of its days are held, and a month that is not whole (held days plus days left
   out short of the month's days) counts only if a whole month comes after it; a grid's own window is the newest twelve
   consecutive months that all count; two grids are read over the twelve months that end at the earlier of their two
   last months.
B. ERCOT'S TONS, 4 hours with perfect foresight, from the battery tab's own published hours
   (site/public/battery/erw_2026_battery_carbon.csv, built 10 December 2026 on the data machine: each hour's charge and
   discharge) times the rate of that hour, twice: with the rate printed in that file, and with the rate read here from
   this machine's carbon_intensity_hourly.csv (entity eia930:ERCO, variable intensity_demand). The day's rule is
   written out here again: a day on which the battery moves in an hour with no rate is left out whole; avoided =
   kg discharged - kg charged + the kg of the charge still stored at the day's end (stored = max(0, sum of
   eta x charge - discharge / eta), eta the square root of 0.86; left = stored / eta MWh, at the day's kg charged per
   MWh charged). The file's MW are rounded to six places, so a month may differ in the fourth place of a ton.
   What this route does NOT redo is the dispatch itself (a linear program a day): it takes the hours the tab published.
C. THE BUILDER'S OWN FIGURES. The lines the builder printed on this machine at every cell (ERCOT 2, 4 and 8 hours at
   21:32 UTC on 14 December; CAISO over the common window at 22:11 UTC, with its JSON month by month), and the site's
   file site/data/battery_carbon.json (built 10 December on the data machine). No hours of CAISO are published, so
   CAISO's tons have no route here that does not pass through the builder: said plainly in the report.

"agrees" is within the tolerance printed on the line. Exit 0 when every line that must agree does.
"""
import csv
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
IN = r"C:\Users\lossa\Documents\erw\runs\c910\in"
MAIN_RUNS = r"C:\Users\lossa\Documents\erw\runs\c910"
OUT = os.path.join(WT, "docs", "state", "c910", "modules", "battery_dollars_tons")
ENT = {"ERCOT": "ercot:HB_HUBAVG", "CAISO": "caiso:TH_SP15_GEN-APND"}
ETA = 0.86 ** 0.5
state = {"ok": True}


def rows_starting(path, starts):
    """The rows of a table whose line begins with one of `starts`, as dictionaries; the file is read line by line."""
    header = None
    with open(path, encoding="utf-8", newline="") as f:
        for line in f:
            if line.startswith("#"):
                continue
            if header is None:
                header = next(csv.reader([line]))
                continue
            if line.startswith(starts):
                yield dict(zip(header, next(csv.reader([line]))))


def beside(what, hand, card, tol, must=True):
    apart = hand - card
    good = abs(apart) <= tol
    if must and not good:
        state["ok"] = False
    word = "agrees" if good else ("DIFFERS" if must else "differs (see the note)")
    print(f"  {what:<62} here {hand:>13,.4f} | card {card:>13,.4f} | apart {apart:+.4f} | tol {tol:g} | {word}")


def same(what, hand, card, must=True):
    good = hand == card
    if must and not good:
        state["ok"] = False
    print(f"  {what:<62} here {str(hand):>13} | card {str(card):>13} | {'agrees' if good else ('DIFFERS' if must else 'differs (see the note)')}")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as f:
        return json.load(f)


three = load("three_wordings.json")
card = three["wordings"][0]["numbers"]
one = {x["what"]: x for x in load("one_grid.json")}
print("the card:", three["wordings"][0]["question"])
print("its sentence:", three["wordings"][0]["subtitle"])
card_rows = list(rows_starting(os.path.join(OUT, "erw_2026_research_battery_dollars_tons.csv"), ("ERCOT,", "CAISO,")))

# ---------------------------------------------------------------------------------------------------------------------------
print("\nA. THE DOLLARS, from battery_stack_monthly.csv on this machine")
table, twice = {}, 0
for r in rows_starting(os.path.join(IN, "battery_stack_monthly.csv"), tuple(e + "," for e in ENT.values())):
    grid = [g for g, e in ENT.items() if e == r["entity"]][0]
    v = re.match(r"(foresight|dayahead)_(\d+)h_(.+)$", r["variable"])
    if not v:
        continue
    cell = table.setdefault((grid, v.group(1), int(v.group(2))), {}).setdefault(r["ts_utc"][:7], {})
    if v.group(3) in cell:
        twice += 1
    cell[v.group(3)] = float(r["value"])
print(f"  rows of the two hubs read; a month's figure found twice: {twice}")
if twice:
    state["ok"] = False


def counts(v):
    return "revenue_total_usd_per_mw" in v and v.get("days_in_month", 0) > 0 and v.get("days_held", 0) >= 0.9 * v["days_in_month"] - 1e-9


def whole(v):
    return v.get("days_in_month", 0) > 0 and v.get("days_held", 0) + v.get("days_left_out", 0) >= v["days_in_month"]


def back(month, k):
    n = int(month[:4]) * 12 + int(month[5:7]) - 1 - k
    return f"{n // 12}-{n % 12 + 1:02d}"


def good_months(months):
    last_whole = max([m for m in months if whole(months[m])] or [""])
    return {m for m in months if counts(months[m]) and (whole(months[m]) or m <= last_whole)}


def own_window(months):
    good = good_months(months)
    for m in sorted(months, reverse=True):
        twelve = [back(m, k) for k in range(11, -1, -1)]
        if all(x in good for x in twelve):
            return twelve
    return None


def dollars(key, window):
    months = table[key]
    return (sum(months[m]["revenue_total_usd_per_mw"] for m in window), sum(months[m]["revenue_energy_usd_per_mw"] for m in window),
            sum(months[m]["revenue_ancillary_usd_per_mw"] for m in window), int(sum(months[m]["days_held"] for m in window)),
            int(sum(months[m]["days_in_month"] for m in window)))


own = {g: own_window(table[(g, "foresight", 4)]) for g in ENT}
for g in ENT:
    print(f"  {g}'s own last twelve months, 4 hours, perfect foresight: {own[g][0]} to {own[g][-1]}")
    short = [(m, int(table[(g, 'foresight', 4)][m]['days_held']), int(table[(g, 'foresight', 4)][m]['days_in_month'])) for m in own[g]
             if table[(g, "foresight", 4)][m]["days_held"] < table[(g, "foresight", 4)][m]["days_in_month"]]
    print(f"    months of it held short of every day (month, days held, days in the month): {short}")
last = min(w[-1] for w in own.values())
common = [back(last, k) for k in range(11, -1, -1)]
print(f"  the twelve months both hold, ending at the earlier last month: {common[0]} to {common[-1]}")
for g in ENT:
    if not all(m in good_months(table[(g, "foresight", 4)]) for m in common):
        print(f"  {g} does not hold every one of them: DIFFERS")
        state["ok"] = False
same("first month", common[0], card["first_month"])
same("last month", common[-1], card["last_month"])
for g in ENT:
    k = g.lower()
    total, energy, anc, held, in_months = dollars((g, "foresight", 4), common)
    beside(f"{g} USD per MW, the twelve months", total, card[f"{k}_usd_per_mw"], 0.0002)
    beside(f"{g} USD per MW, energy", energy, card[f"{k}_usd_energy_per_mw"], 0.0002)
    beside(f"{g} USD per MW, ancillary services", anc, card[f"{k}_usd_ancillary_per_mw"], 0.0002)
    same(f"{g} days held of the days in the months", (held, in_months), (card[f"{k}_days_held"], card[f"{k}_days_in_months"]))
e, c = dollars(("ERCOT", "foresight", 4), common)[0], dollars(("CAISO", "foresight", 4), common)[0]
beside("USD per MW apart", abs(round(e, 4) - round(c, 4)), card["usd_apart_per_mw"], 0.0002)
same("the grid with the higher dollars", "ERCOT" if e > c else "CAISO", card["highest_usd_grid"])
print("  ERCOT alone, the other cells (each over ERCOT's own window of that cell):")
for what, strat, dur in (("ERCOT, 2 hours, perfect foresight", "foresight", 2), ("ERCOT, 4 hours, perfect foresight", "foresight", 4),
                         ("ERCOT, 8 hours, perfect foresight", "foresight", 8), ("ERCOT, 4 hours, the day-ahead schedule", "dayahead", 4)):
    n = one[what]["numbers"]
    w = own_window(table[("ERCOT", strat, dur)])
    total, _e, _a, held, in_months = dollars(("ERCOT", strat, dur), w)
    same(f"{what}: window", (w[0], w[-1]), (n["first_month"], n["last_month"]))
    beside(f"{what}: USD per MW", total, n["ercot_usd_per_mw"], 0.0002)
    same(f"{what}: days held of days", (held, in_months), (n["ercot_days_held"], n["ercot_days_in_months"]))

# ---------------------------------------------------------------------------------------------------------------------------
print("\nB. ERCOT'S TONS, 4 hours with perfect foresight: the tab's published hours times each hour's rate")
hours = []
for r in rows_starting(os.path.join(WT, "site", "public", "battery", "erw_2026_battery_carbon.csv"), ("20",)):
    hours.append({"ts": r["hour_utc"], "day": r["local_day"], "month": r["local_month"], "ch": float(r["charge_mw"]), "dis": float(r["discharge_mw"]),
                  "file": float(r["intensity_kg_per_mwh"]) if r["intensity_kg_per_mwh"] != "" else None})
print(f"  hours in the tab's file: {len(hours)}, {hours[0]['ts']} to {hours[-1]['ts']}; local days: {len({h['day'] for h in hours})}")
lo, hi = hours[0]["ts"], hours[-1]["ts"]
here, twice = {}, 0
for r in rows_starting(os.path.join(IN, "carbon_intensity_hourly.csv"), ("eia930:ERCO,intensity_demand,",)):
    if lo <= r["ts_utc"] <= hi:
        if r["ts_utc"] in here:
            twice += 1
        here[r["ts_utc"]] = float(r["value"])
print(f"  hours of eia930:ERCO intensity_demand on this machine in that span: {len(here)}; an hour found twice: {twice}")
unlike = sum(1 for h in hours if h["file"] is not None and h["ts"] in here and abs(h["file"] - here[h["ts"]]) > 0.00006)
only_file = sum(1 for h in hours if h["file"] is not None and h["ts"] not in here)
only_here = sum(1 for h in hours if h["file"] is None and h["ts"] in here)
print(f"  hours whose rate differs between the tab's file and this machine's table: {unlike}; held by the file only: {only_file}; by this machine only: {only_here}")


def tons(rate_of):
    days = {}
    for h in hours:
        days.setdefault(h["day"], []).append(h)
    months, left_out = {}, []
    for day in sorted(days):
        hs = days[day]
        b = months.setdefault(hs[0]["month"], {"kd": 0.0, "kc": 0.0, "kl": 0.0, "kept": 0, "solved": 0, "ch": 0.0, "dis": 0.0})
        b["solved"] += 1
        if any((h["ch"] > 1e-9 or h["dis"] > 1e-9) and rate_of(h) is None for h in hs):
            left_out.append(day)
            continue
        kd = sum(h["dis"] * rate_of(h) for h in hs if h["dis"] > 1e-9)
        kc = sum(h["ch"] * rate_of(h) for h in hs if h["ch"] > 1e-9)
        ch, dis = sum(h["ch"] for h in hs), sum(h["dis"] for h in hs)
        left = max(0.0, sum(ETA * h["ch"] - h["dis"] / ETA for h in hs)) / ETA
        b["kd"] += kd
        b["kc"] += kc
        b["kl"] += kc * min(1.0, left / ch) if ch > 1e-9 else 0.0
        b["kept"] += 1
        b["ch"] += ch
        b["dis"] += dis
    return months, left_out


ercot4 = one["ERCOT, 4 hours, perfect foresight"]["numbers"]
for label, rate_of in (("the rate printed in the tab's file", lambda h: h["file"]), ("the rate read from this machine's table", lambda h: here.get(h["ts"]))):
    months, left_out = tons(rate_of)
    print(f"  with {label}:")
    t = sum(b["kd"] - b["kc"] + b["kl"] for b in months.values()) / 1000
    beside("ERCOT t CO2 avoided per MW, the twelve months", t, card["ercot_t_avoided_per_mw"], 0.002)
    beside("the same against the card of ERCOT asked alone", t, ercot4["ercot_t_avoided_per_mw"], 0.002)
    beside("t discharged", sum(b["kd"] for b in months.values()) / 1000, card["ercot_t_discharged_per_mw"], 0.002)
    beside("t charged", sum(b["kc"] for b in months.values()) / 1000, card["ercot_t_charged_per_mw"], 0.002)
    beside("t of the charge left stored at a day's end", sum(b["kl"] for b in months.values()) / 1000, card["ercot_t_left_per_mw"], 0.002)
    beside("MWh charged per MW on the days kept", sum(b["ch"] for b in months.values()), card["ercot_mwh_charged_per_mw"], 0.01)
    beside("MWh discharged per MW on the days kept", sum(b["dis"] for b in months.values()), card["ercot_mwh_discharged_per_mw"], 0.01)
    same("days kept, days solved", (sum(b["kept"] for b in months.values()), sum(b["solved"] for b in months.values())),
         (card["ercot_days_carbon"], card["ercot_days_solved"]))
    print(f"    days left out whole: {left_out}")
    for r in card_rows:
        if r["grid"] == "ERCOT" and r["measure"] == "co2_average":
            b = months[r["month"]]
            beside(f"{r['month']} t avoided ({b['kept']} of {b['solved']} days here, {r['days']} of {r['days_solved']} on the card)",
                   (b["kd"] - b["kc"] + b["kl"]) / 1000, float(r["value"]), 0.0005)
            if (b["kept"], b["solved"]) != (int(r["days"]), int(r["days_solved"])):
                print("    the days of that month DIFFER")
                state["ok"] = False

# ---------------------------------------------------------------------------------------------------------------------------
print("\nC. THE BUILDER'S OWN FIGURES")
LINE = re.compile(r"(ercot|caiso) (foresight|dayahead) (\d)h: (\d{4}-\d\d)\.\.(\d{4}-\d\d), (\d+) days, (\d+) cells, default cell (-?[\d.]+) t CO2 avoided per MW "
                  r"over (\d+) of (\d+) days")


def printed(path):
    out = {}
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            m = LINE.search(line)
            if m:
                out[(m.group(1), m.group(2), int(m.group(3)))] = {"window": (m.group(4), m.group(5)), "cells": int(m.group(7)), "t": float(m.group(8)),
                                                                  "kept": int(m.group(9)), "solved": int(m.group(10))}
    return out


print("  the builder at every cell (12 cells a duration) on this machine's tables, as it printed:")
ercot_lines = printed(os.path.join(MAIN_RUNS, "bc_trial_ercot.out"))
for dur in (2, 4, 8):
    p, n = ercot_lines[("ercot", "foresight", dur)], one[f"ERCOT, {dur} hours, perfect foresight"]["numbers"]
    beside(f"ERCOT {dur} h, perfect foresight: t avoided per MW", n["ercot_t_avoided_per_mw"], p["t"], 0.00005)
    same(f"ERCOT {dur} h: days kept of days solved, window", (n["ercot_days_carbon"], n["ercot_days_solved"], n["first_month"], n["last_month"]),
         (p["kept"], p["solved"]) + p["window"])
caiso_lines = printed(os.path.join(HERE, "bdt_builder_caiso_cut.out"))
p = caiso_lines[("caiso", "foresight", 4)]
beside("CAISO 4 h over the common window: t avoided per MW", card["caiso_t_avoided_per_mw"], p["t"], 0.00005)
same("CAISO 4 h: days kept of days solved, window", (card["caiso_days_carbon"], card["caiso_days_solved"], card["first_month"], card["last_month"]),
     (p["kept"], p["solved"]) + p["window"])
print("  (on the lines above 'here' is the card and 'card' the builder's printed figure)")
with open(os.path.join(HERE, "bdt_builder_caiso_cut.json"), encoding="utf-8") as f:
    cut = json.load(f)["cases"]["caiso|foresight|4"]
cell = cut["cells"]["86|1"]
print("  CAISO month by month, the builder's JSON over the common window (card beside the builder):")
for r in card_rows:
    if r["grid"] == "CAISO" and r["measure"] == "co2_average":
        i = cut["months"].index(r["month"])
        beside(f"CAISO {r['month']} t avoided ({r['days']} of {r['days_solved']} days on the card, {int(cell['days_carbon'][i])} kept by the builder)",
               float(r["value"]), (cell["kg_discharged"][i] - cell["kg_charged"][i] + cell["kg_left"][i]) / 1000, 0.0002)
    if r["grid"] == "CAISO" and r["measure"] == "usd":
        i = cut["months"].index(r["month"])
        beside(f"CAISO {r['month']} USD per MW (the builder's copy of the table)", float(r["value"]), cut["table"][i], 0.0001)

print("  the site's file site/data/battery_carbon.json (the battery tab's figures; not this machine's run):")
with open(os.path.join(WT, "site", "data", "battery_carbon.json"), encoding="utf-8") as f:
    site = json.load(f)
print(f"    built {site['built']}; tables read: {json.dumps(site.get('retrieved'))}")
for what, key in (("ERCOT, 2 hours, perfect foresight", "ercot|foresight|2"), ("ERCOT, 4 hours, perfect foresight", "ercot|foresight|4"),
                  ("ERCOT, 8 hours, perfect foresight", "ercot|foresight|8"), ("ERCOT, 4 hours, the day-ahead schedule", "ercot|dayahead|4")):
    s, n = site["cases"][key], one[what]["numbers"]
    d = s["summary"]["86|1"]
    beside(f"{what}: t avoided per MW", n["ercot_t_avoided_per_mw"], d["t_avoided_per_mw"], 0.00005)
    beside(f"{what}: USD per MW", n["ercot_usd_per_mw"], sum(s["table"]), 0.0002)
    same(f"{what}: days kept, days solved, window", (n["ercot_days_carbon"], n["ercot_days_solved"], n["first_month"], n["last_month"]),
         (d["days_carbon"], d["days_solved"], s["months"][0], s["months"][-1]))
s = site["cases"]["caiso|foresight|4"]
d = s["summary"]["86|1"]
print(f"    CAISO 4 h on the site: window {s['months'][0]} to {s['months'][-1]}, {d['t_avoided_per_mw']} t over {d['days_carbon']} of {d['days_solved']} days, "
      f"USD {sum(s['table']):,.4f}. Another window than the card's ({card['first_month']} to {card['last_month']}), so the totals are not the same thing;")
print("    the eleven months the two share, month by month (the note: the site's rates and prices were read on 10 December, this machine's on other days):")
sc = s["cells"]["86|1"]
shared_card, shared_site = 0.0, 0.0
for r in card_rows:
    if r["grid"] == "CAISO" and r["measure"] == "co2_average" and r["month"] in s["months"]:
        i = s["months"].index(r["month"])
        site_t = (sc["kg_discharged"][i] - sc["kg_charged"][i] + sc["kg_left"][i]) / 1000
        shared_card += float(r["value"])
        shared_site += site_t
        beside(f"CAISO {r['month']} t avoided ({r['days']} days on the card, {int(sc['days_carbon'][i])} on the site)", float(r["value"]), site_t, 0.0002, must=False)
    if r["grid"] == "CAISO" and r["measure"] == "usd" and r["month"] in s["months"]:
        beside(f"CAISO {r['month']} USD per MW", float(r["value"]), s["table"][s["months"].index(r["month"])], 0.0001, must=False)
beside("CAISO, the eleven shared months together, t avoided", shared_card, shared_site, 0.0002, must=False)
nov25 = [float(r["value"]) for r in card_rows if r["grid"] == "CAISO" and r["measure"] == "co2_average" and r["month"] == "2025-11"][0]
nov26 = (sc["kg_discharged"][-1] - sc["kg_charged"][-1] + sc["kg_left"][-1]) / 1000
print(f"    the months they do not share: November 2025 on the card {nov25:.4f} t; November 2026 on the site {nov26:.4f} t")
print(f"    card {card['caiso_t_avoided_per_mw']} = shared {shared_card:.4f} + {nov25:.4f}; site {d['t_avoided_per_mw']} = shared {shared_site:.4f} + {nov26:.4f}")

# ---------------------------------------------------------------------------------------------------------------------------
print("\nD. TWO GRIDS AT THE OTHER CELLS (runs/c910/bdt_prove_more.py)")
more_path = os.path.join(OUT, "two_grids_more.json")
if not os.path.exists(more_path):
    print("  two_grids_more.json is not there: not checked")
else:
    for x in load("two_grids_more.json"):
        print(f"  {x['what']}:")
        if not x["numbers"]:
            print(f"    no card: {x['refusal'][:400]}")
            continue
        n = x["numbers"]
        strat, dur = n["strategy"], n["duration_hours"]
        windows = {g: own_window(table[(g, strat, dur)]) for g in ENT}
        end = min(w[-1] for w in windows.values())
        both = [back(end, k) for k in range(11, -1, -1)]
        same("window", (both[0], both[-1]), (n["first_month"], n["last_month"]))
        for g in ENT:
            total, _e, _a, held, in_months = dollars((g, strat, dur), both)
            beside(f"{g} USD per MW, from the table", total, n[f"{g.lower()}_usd_per_mw"], 0.0002)
            same(f"{g} days held of days", (held, in_months), (n[f"{g.lower()}_days_held"], n[f"{g.lower()}_days_in_months"]))
        if strat == "foresight":      # the builder printed both grids at these cells on this machine
            for g, lines in (("ercot", ercot_lines), ("caiso", caiso_lines)):
                p = lines[(g, strat, dur)]
                beside(f"{g.upper()} t avoided per MW: the card beside the builder's printed figure", n[f"{g}_t_avoided_per_mw"], p["t"], 0.00005)
                same(f"{g.upper()} days kept of days solved, window", (n[f"{g}_days_carbon"], n[f"{g}_days_solved"], n["first_month"], n["last_month"]),
                     (p["kept"], p["solved"]) + p["window"])
        else:      # the site's file: ERCOT's window is the card's; CAISO's is a month later, so its shared months are set side by side
            se = site["cases"][f"ercot|{strat}|{dur}"]
            beside("ERCOT t avoided per MW: the card beside the site's file", n["ercot_t_avoided_per_mw"], se["summary"]["86|1"]["t_avoided_per_mw"], 0.00005)
            scase = site["cases"][f"caiso|{strat}|{dur}"]
            cl = scase["cells"]["86|1"]
            a = b = 0.0
            k = 0
            for r in x["rows"]:
                if r["grid"] == "CAISO" and r["measure"] == "co2_average" and r["month"] in scase["months"]:
                    i = scase["months"].index(r["month"])
                    a += float(r["value"])
                    b += (cl["kg_discharged"][i] - cl["kg_charged"][i] + cl["kg_left"][i]) / 1000
                    k += 1
            beside(f"CAISO t avoided, the {k} months the card shares with the site's file", a, b, 0.0002, must=False)
            print(f"    CAISO on the card, the twelve months: {n['caiso_t_avoided_per_mw']} t over {n['caiso_days_carbon']} of {n['caiso_days_solved']} days; "
                  f"no builder run of this cell over the card's window was made, so the month the site does not hold has no second figure")

print("\nEVERY LINE THAT MUST AGREE AGREES" if state["ok"] else "\nA LINE THAT MUST AGREE DIFFERS")
sys.exit(0 if state["ok"] else 1)
