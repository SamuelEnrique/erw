"""Chain 940 (session 26023), mend 60: runs/c925/build_table.py's Exelon rows. Chain 900's measure "of which other
phase 1 additions in 2025" (4 GW in the deck of 1 May 2025, 5 GW in that of 31 July) had no stage words, so its status
was not stated. The same decks define phase 1: "Phase 1 represents projects where initial design is complete and
deposits are collected", and these figures are a part of the 16 GW "undergoing analysis and design" (in study). A
measure naming phase 1 is now in study. Found by eye read 19 (review C940-83)."""
P = "C:/Users/Shared/Documents/erw-c940/runs/c925/build_table.py"
s = open(P, encoding="utf-8").read()
EDITS = [
    ('        cls, words = stage_from(r["measure"])\n'
     '        v = float(r["value"])\n'
     '        x = base_row("exelon", par, r["deck_filed"], r["source_url"])\n',
     '        cls, words = stage_from(r["measure"])\n'
     '        if cls == "not stated" and re.search(r"\\bphase 1\\b", r["measure"], re.I):  # session 26023 (mend 60): the decks\' footnote,\n'
     '            cls, words = "in study", "phase 1"  # "initial design is complete and deposits are collected"\n'
     '        v = float(r["value"])\n'
     '        x = base_row("exelon", par, r["deck_filed"], r["source_url"])\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 60: {len(EDITS)} edits")
