"""Mend 76 (session 26023, the re-read of rows whose reading was never read right: R39, R43, and Oncor's November 2025
table). Oncor's slides give a table "Active Requests Load" whose rows are a label, a count of requests and a figure:
"Oil + Gas 114 4 GW", "Utility + Government 93 3 GW". The figure's kind is its row's label (the count between them no
longer hides it), and its status is the table's heading, asked, when no stage word is its own."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''    lab = re.search(r"(" + NONDC.pattern + r"|utility\\s*(?:\\+|&|and)\\s*government)[\\s~+>]*$", before[-30:], re.I)  # session 26023 (mend 67)
''',
    '''    lab = re.search(r"(" + NONDC.pattern + r"|utility\\s*(?:\\+|&|and)\\s*government)[\\s~+>]*$", before[-30:], re.I)  # session 26023 (mend 67)
    if not lab and REQ_TABLE.search(s):  # session 26023 (mend 76): "Utility + Government 93 3 GW", a row of "Active Requests Load"
        lab = re.search(r"(" + NONDC.pattern + r"|utility\\s*(?:\\+|&|and)\\s*government)\\s+(?!(?:19|20)\\d\\d\\b)\\d{1,4}\\s+$", before[-34:], re.I)
'''),
    (
    '''def stage_of(before, after, s, ctx, pos=None, others=(), prev_fig=False, next_fig=False, inherit=None, exclude=()):
''',
    '''REQ_TABLE = re.compile(r"\\bActive\\s+R\\s?equests\\s+Load\\b")  # session 26023 (mend 76): Oncor's table heading
REQ_ROW = re.compile(r"(?:Data\\s?Cen\\s?ter\\s*/\\s*IT|Oil\\s*\\+\\s*Gas|Utility\\s*\\+\\s*Government|Manufacturing|Other)\\s+(?!(?:19|20)\\d\\d\\b)\\d{1,4}\\s+$")


def stage_of(before, after, s, ctx, pos=None, others=(), prev_fig=False, next_fig=False, inherit=None, exclude=()):
'''),
    (
    '''    tail = before[cut_b[-1]:] if cut_b else before
    if inherit and inherit[0] != "not stated"''',
    '''    tail = before[cut_b[-1]:] if cut_b else before
    if pos is not None and REQ_ROW.search(s[:pos]) and REQ_TABLE.search(s[:pos]) and "asked" not in exclude:
        return "asked", REQ_TABLE.search(s[:pos]).group(0), "the table's heading"  # session 26023 (mend 76): a row of the table
    if inherit and inherit[0] != "not stated"'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 76 applied")
