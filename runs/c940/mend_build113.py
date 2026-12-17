"""Mend 113 (session 26023, the read of the companies with one row, C940-175). build_table.py gives a row from chain
900's readers its load kind by the measure words they read. The 19 "none named" rows (a parent whose documents give no
figure) took that path too and read their note, "no MW or GW figure of data-center or large load in 209 documents",
as "data centers (the words after it), the reader's measure". A row with no figure has no kind: it is left empty."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/build_table.py"
EDITS = [
    ('''        if not x.get("x_load_kind"):  # chain 900's readers: by the measure they read
''',
     '''        if not x.get("x_load_kind") and x["status"] != "none named":  # chain 900's readers: by the measure they read (mend 113: not a row with no figure)
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 113 applied")

# then, by hand in the same step: the loop's two lines became the function fill_kind(x), defined before drop_repeats and
# called in its place, so that a test can call it (tests/test_session26020_c940_mend13.py, TestMendHundredThirteen)
