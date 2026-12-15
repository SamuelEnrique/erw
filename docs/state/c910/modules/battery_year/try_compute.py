"""Chain 910: call one Research answer's compute, numbers and card directly on the chain's tables, to see an error the engine hides.
Usage: try_compute.py <module> <question> <tables folder>. Run from the research worktree's root with RESEARCH_GENERAL=off."""
import importlib
import os
import sys
import traceback

sys.path.insert(0, os.path.join(os.getcwd(), "warehouse", "analysis", "research"))
IN = sys.argv[3]      # the tables folder: the main copy's runs/c910/in
mod = importlib.import_module(sys.argv[1])
try:
    rows, meta = mod.compute(IN, sys.argv[2])
    n = mod.numbers(rows)
    print({k: v for k, v in n.items() if not k.startswith("usd_per_mw_")})
    print(mod.card(rows, meta, n)["subtitle"])
except Exception:
    traceback.print_exc()
