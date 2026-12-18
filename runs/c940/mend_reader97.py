"""Mend 97 (session 26023, the peaks, sensitivities and other bodies' forecasts read, runs/c940/peaks_read.out). Oncor's
"Active Requests Load" table of 26 February 2026 runs a bullet into its rows: "Manufacturing 32 6 GW ▪ Non-data-center load
in queue Other 26 5 GW represents ~60% increase in Oncor's current peak demand of 31 GW Total 650 273 GW". The "Other" row's
5 GW was left out as "not load: peak", from the bullet's words after it. In a sentence holding that table's heading, a
figure right after a row's label and its count of requests ("Other 26", "Manufacturing 32") is that row's load, whatever
words follow it; "Total" is not a row label here (the table's total is left out as before)."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''        ok, why = is_load(words, before, after, prev=i > 0)
''',
    '''        ok, why = is_load(words, before, after, prev=i > 0)
        if not ok and REQ_TABLE.search(s) and re.search(  # session 26023 (mend 97): "Other 26 5 GW", a row of "Active Requests Load"
                r"(?<![\\w&])(?:Data\\s?Cen\\s?ter\\s*/\\s*IT|Oil\\s*(?:\\+|&|and)\\s*Gas|Utility\\s*(?:\\+|&|and)\\s*Government|Manufacturing|"
                r"Crypto\\w*|Other)\\s+(?!(?:19|20)\\d\\d\\b)\\d{1,4}\\s+[~]?$", before[-40:]):
            ok, why = True, ""
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 97 applied")
