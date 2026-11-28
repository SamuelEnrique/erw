# Session 11411: the interval words the builder's branches 4 and 5 give (HEAT_BASIS, RETAIL_POWER_BASIS), as the JSON
# draw_board.mjs reads, so the drawing shows what the page would after the data machine's next build.
#   python basis_words.py <out json>
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import board_page as bp  # noqa: E402

out = {}
if hasattr(bp, "HEAT_BASIS"):
    out["-heat"] = bp.HEAT_BASIS
if hasattr(bp, "RETAIL_POWER_BASIS"):
    out["group:retailpower"] = bp.RETAIL_POWER_BASIS
json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), indent=1)
print(json.dumps(out, indent=1))
