"""Chain 910 (session 23175): what the month questions pinned as refused by tests 23031 and 23041 give now, on each test's own made-up tables.

    <python> runs/c910/pins_175.py
"""
import importlib
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tests"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
os.environ["RESEARCH_GENERAL"] = "off"
import engine  # noqa: E402

Y = 2019
ASKS = {"test_session23031_research_grid_co2_rate": ({"marginal": False}, [f"In which month of {Y} did ERCOT's grid emit the most CO2 per MWh?"]),
        "test_session23041_research_grid_co2_rate_hours": ({}, [f"In which month of {Y} did ERCOT's grid emit the most CO2 per MWh?",
                                                               f"How many kilograms of CO2 per MWh did CAISO's grid emit by month in {Y}?",
                                                               f"What was the cleanest month of {Y} on the CAISO grid, in kg of CO2 per MWh?",
                                                               f"Which hour of the day was the cleanest on CAISO's grid in each month of {Y}, in kg of CO2 per MWh?"])}
for name, (kw, qs) in ASKS.items():
    t = importlib.import_module(name)
    for q in qs:
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            t.tables(d, **kw)
            c = engine.answer(q, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
        print(name[13:18], c.get("id"), "|", q)
        print("   ", (c.get("refusal") or c.get("subtitle") or "")[:400])
        if c.get("numbers"):
            print("   ", {k: v for k, v in c["numbers"].items() if "month" in k})
