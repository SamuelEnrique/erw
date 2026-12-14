"""Builder 2: a trial, in memory only, of an AVOID addition to q_battery_capacity (the file is not edited).

Adds the words by which a question asks for a run of year-ends to battery_capacity's AVOID for this process, then prints
(1) every earlier test question whose pick differs from the record, (2) the pick of some year-run questions that
battery_fleet_years turns away with its own AVOID, before and after. No table is opened, no model is called.
"""
import json
import os
import sys

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
WT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MAIN = r"C:\Users\lossa\Documents\erw"
sys.path.insert(0, os.path.join(WT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_battery_capacity as cap  # noqa: E402
import q_battery_fleet_years as fleet  # noqa: E402

PROBES = ["How many MW of battery storage were operating at the evening peak in the United States at the end of each of the last five years?",
          "How many MW of battery storage were discharging in the United States at the end of each of the last five years?",
          "How many MW of battery storage were operating in the United States at the end of each of the last five years?",
          "How much battery storage capacity was operating in the United States at the end of 2025?",
          "How many MW of battery storage were operating in Texas in the latest month held?"]


def picked(q):
    m, why = engine.pick(q)
    return m.NAME if m else "none (" + why[0] + ")"


before = {q: picked(q) for q in PROBES}
cap.AVOID = tuple(cap.AVOID) + tuple(fleet.MATCH[2])
with open(os.path.join(MAIN, "docs", "state", "c910", "pick_baseline.json"), encoding="utf-8") as f:
    base = json.load(f)["picks"]
moved = [(k, v["pick"], picked(v["question"]), v["question"]) for k, v in base.items() if picked(v["question"]) != v["pick"]]
print("words added in memory:", fleet.MATCH[2])
print("earlier questions:", len(base), "| picks that differ from the record with the words added:", len(moved))
for k, was, now, q in moved:
    print(f"MOVED {k}: {was} -> {now} | {q}")
for q in PROBES:
    print(f"{before[q]:24s} -> {picked(q):24s} {q}")
