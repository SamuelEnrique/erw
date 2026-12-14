"""Chain 910: the flat-load dollars-and-tons answer asked in several wordings, with the engine's checks on.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\try_flat_load.py [out folder]

No model is called (RESEARCH_GENERAL=off). Tables are read from the main copy's linked folder.
"""
import json
import os
import sys
import time

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(WT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

IN = r"C:\Users\lossa\Documents\erw\runs\c910\in"
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(WT, "docs", "state", "c910", "modules", "flat_load_dollars_tons")
QS = [
    ("b02", "How many tons of CO2 would a flat 300 MW load have caused in 2025 at ERCOT's average hourly rate, against SPP's and CAISO's?"),
    ("b01", "What would a flat 100 MW load have paid for energy at day-ahead prices over the last twelve months in ERCOT, against SPP and against CAISO?"),
    ("ex", "What did a flat 300 MW load pay for day-ahead energy in ERCOT against CAISO in 2025, and how many tons of CO2 did it carry?"),
    ("ex2", "For a round-the-clock load of 300 megawatts in 2025, what did day-ahead energy cost and how much CO2 came with it, ERCOT against CAISO?"),
    ("ex3", "A 300 MW baseload load in Texas or California in 2025: the day-ahead cost and the carbon?"),
    ("w1", "What would a flat 100 MW load have paid for day-ahead energy, and how many tons of CO2 would it have carried, in ERCOT against CAISO over the last twelve months?"),
    ("w2", "For a round-the-clock load of 100 megawatts, what did day-ahead energy cost and how much CO2 came with it over the last twelve months, ERCOT against CAISO?"),
    ("w3", "A 100 MW baseload load in Texas or California: the day-ahead cost and the carbon over the last twelve months?"),
    ("y24", "What did a flat 300 MW load pay for day-ahead energy in ERCOT against CAISO in 2024, and the CO2?"),
    ("r1", "What would a flat 100 MW load have paid in New York over the last twelve months?"),
    ("r2", "What would a flat 100 MW load pay in ERCOT in 2027?"),
    ("r3", "What would a flat 100 MW load have paid for delivered power under the utility tariff in Texas over the last twelve months?"),
    ("r4", "What would a flat 100 MW load have paid in Arizona over the last twelve months?"),
    ("r5", "Should I put my flat 100 MW load in ERCOT or in SPP?"),
    ("r6", "What did a flat 100 MW load pay in ERCOT in 2024 and in 2025?"),
]
only = set(sys.argv[2:])
for key, q in QS:
    if only and key not in only:
        continue
    t0 = time.time()
    out = os.path.join(OUT, key)
    lines = []
    c = engine.answer(q, in_dir=IN, out_dir=out, checks=True, log=lines.append)
    print("=" * 100)
    print(key, "|", q)
    print("log:", " || ".join(lines))
    if c["id"] == "research_refusal":
        print("REFUSED:", c["refusal"].split(" The questions it answers today:")[0])
    else:
        print("id:", c["id"], "| answers:", c.get("answers"))
        print("sentence:", c.get("subtitle"))
        print("why:", c.get("why"))
        print("numbers:", json.dumps(c.get("numbers")))
        rp = c.get("reproduced") or {}
        print("python all matched:", rp.get("python_all_matched"), "|", len(rp.get("python") or []), "numbers | stata:", rp.get("stata"))
        for x in c.get("table_lines") or []:
            print("table:", json.dumps(x))
    print("seconds:", round(time.time() - t0, 1))
