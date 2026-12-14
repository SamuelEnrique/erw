"""Chain 910: each written answer's name and the question it says it takes (ASKS), in the engine's order.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\list_asks.py
"""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research"))
import engine  # noqa: E402

for name in engine.MODULES:
    m = engine.load(name)
    print(f"{m.NAME}: {m.ASKS[:230]}")
