"""Chain 900, part B: which of Research's written answers takes each question Monday's path may type, with the general
path (the one that calls a model) switched off, so nothing here calls a model.
    python runs/c900/research_check.py  (from the data machine's checkout)"""
import os
import sys
os.environ["RESEARCH_GENERAL"] = "off"
sys.path.insert(0, os.path.join(os.getcwd(), "warehouse", "analysis", "research"))
import engine  # noqa: E402

QUESTIONS = [
    "In which hours of the year does a 2-hour battery in Texas earn half of its revenue?",
    "Where does a Texas battery earn half its revenue?",
    "How much wind and solar did CAISO curtail in 2025?",
    "How much of the large load ERCOT has approved to energize was drawing power at its joint peak?",
]
for q in QUESTIONS:
    mod, why = engine.pick(engine.common.places_written_whole(engine.common.dates_written_whole(q)))
    print(f"{q}\n  -> {mod.NAME if mod else 'no written answer'} ({why[0]}: {why[1]})")
