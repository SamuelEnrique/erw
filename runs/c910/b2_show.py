"""Builder 2: print the words of a stored card (docs/state/c910/modules/<name>/<name>.json)."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
WT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
for name in sys.argv[1:]:
    with open(os.path.join(WT, "docs", "state", "c910", "modules", name, name + ".json"), encoding="utf-8") as f:
        c = json.load(f)
    for k in ("title", "answers", "subtitle", "why", "source_line", "footnote", "numbers", "callouts", "chart", "reproduced", "csv_header", "do_file"):
        print(f"[{k}] {c.get(k)}")
    print()
