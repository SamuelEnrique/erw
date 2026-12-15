"""Chain 910: for each of the thirty, the answer that took it, that answer's tables with each table's license word, and the hand check.

    .venv\\Scripts\\python.exe runs\\c910\\thirty_tables.py > docs\\state\\c910\\thirty_tables.txt

Reads the research worktree's results file and modules (no table opened, no model: RESEARCH_GENERAL=off).
"""
import glob
import importlib
import json
import os
import sys

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
WT = os.path.abspath(os.path.join(ROOT, "..", "erw-c910-research"))
R = os.path.join(WT, "warehouse", "analysis", "research")
sys.path.insert(0, R)
import engine  # noqa: E402
import research_common as common  # noqa: E402

by_name = {}
for m in engine.MODULES:
    mod = importlib.import_module(m)
    by_name[mod.NAME] = mod
with open(os.path.join(R, "thirty_c910_results.json"), encoding="utf-8") as f:
    j = json.load(f)
new = {"flat_load_dollars_tons", "battery_month_revenue", "ercot_as_price_year", "queue_outcomes", "caiso_curtailment_hours", "battery_fleet_years",
       "battery_spread_hubs", "spot_price_years", "premium_years_count", "interconnection_time_grids"}
for r in j["rows"]:
    a = r.get("answer")
    line = f"{r['id']} {r['outcome']}"
    if a:
        mod = by_name[a]
        tabs = "; ".join(f"{t} ({common.license_of(t.replace('<year>', '2025'))})" for t in mod.TABLES)
        checks = sorted(os.path.basename(p) for p in glob.glob(os.path.join(WT, "docs", "state", "c910", "modules", a, "handcheck*")))
        line += f" | {a}{' (new)' if a in new else ''} | tables: {tabs} | hand check files: {', '.join(checks) or 'none in this chain'}"
    print(line)
print()
print("new modules and their tables:")
for name in sorted(new):
    mod = by_name[name]
    print(" ", name, "|", ", ".join(mod.TABLES), "| READS", getattr(mod, "READS", {}))
