"""Chain 910: append the side-by-side paragraph (from the builder's report, docs/state/c910/modules/sides.md) and the
thirty's outcome after it to docs/methods/research_typed_questions.md, once.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\method_note_sides.py
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
NOTE = os.path.join(ROOT, "docs", "methods", "research_typed_questions.md")
with open(NOTE, encoding="utf-8", newline="") as f:
    s = f.read()
if "**Side by side.**" in s:
    sys.exit("the paragraph is already in the note; nothing written")
nl = "\r\n" if "\r\n" in s else "\n"
with open(os.path.join(ROOT, "docs", "state", "c910", "modules", "sides.md"), encoding="utf-8") as f:
    rep = f.read().replace("\r\n", "\n")
m = re.search(r"\n## The method paragraph[^\n]*\n\n(.*?)\n\n## ", rep, re.S)
para = m.group(1).strip()
after = ("**The thirty after it** (`docs/state/c910/thirty_after_sides.json`; session 23014). Of the seven comparison questions, five are answered "
         "side by side (v02, v04, v05, v06, v07), each side's figures and the difference recomputed by hand with the `csv` module "
         "(`runs/c910/handcheck_sides_*.py`). b04 is refused by name: it asks for the last twelve months, and the retail power answer reads a year or a "
         "month (before this chain it gave the latest month alone to such a question; it now refuses a span of months ending now). i03, two grids and "
         "three fuels and a share, is refused. So of the 24 the warehouse can answer, 22 are answered with no model and 2 refused; the 17 answered "
         "before keep the same answer and the same numbers. Ten near neighbours written before the build's result was seen "
         "(`ten_sides_c910.json`): 4 answered, each the question asked, and 6 refused, none with a neighbouring answer.")
text = (nl + para + nl + nl + after + nl).replace("\n", nl) if nl != "\n" else "\n" + para + "\n\n" + after + "\n"
with open(NOTE, "a", encoding="utf-8", newline="") as f:
    f.write(text)
print("appended", len(text), "characters; em dashes:", text.count(chr(0x2014)))
