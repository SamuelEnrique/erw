"""Mend 106 (session 26023, eye read 53 K55). CenterPoint's slides of 23 April 2026: "Firmly Committed Large Industrial
Load(2) ~12.2GWs ~7.5GWs 8GWs of data center load expected to be energized by 2029". Mend 52 stopped the release's
"expecting 8 gigawatts" from taking "committed" from the figure before it (the expectation is written before the
figure); on the slide it is written after ("8GWs of data center load expected to be energized"), and the 8 GW was
still under agreement. A figure followed, within its own words, by "expected to be energized" takes no stage from the
figure before it."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [
    ('''            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (eye10 K7): "load forecast, now expecting to energize 8 gigawatts"
''',
     '''            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (eye10 K7): "load forecast, now expecting to energize 8 gigawatts"
        if stage_basis == "the figure before it" and re.match(r"\\s*(?:of\\s+)?(?:[\\w-]+\\s+){0,3}?(?:expected|anticipated|forecast(?:ed)?)\\s+to\\s+be\\s+energized\\b", after, re.I):
            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (mend 106): "8GWs of data center load expected to be energized"
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 106 applied")
