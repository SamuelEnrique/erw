"""Chain 940 (session 26023), mend 66: eye read 22 D34. NextEra's release of 24 July 2026: "... Of that, FPL is in advanced
discussions on 12 GW, a portion of which it believes it could begin serving as soon as 2028." The figure has no load word
beside it; "that" is the sentence before's large-load interest. A figure right after "advanced (or active, ongoing)
discussions (or negotiations) on (or for, regarding)" is load when its sentence or the one before names large load or
data centers, as mend 9's "add an incremental" is."""
P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
s = open(P, encoding="utf-8").read()
EDITS = [
    ('            ok, why = True, ""  # "This site has the potential to add an incremental 2.2 GWs" (D34), the paragraph names the campus\n',
     '            ok, why = True, ""  # "This site has the potential to add an incremental 2.2 GWs" (D34), the paragraph names the campus\n'
     '        if not ok and why == "no load word beside the figure" and \\\n'
     '                re.search(r"\\b(?:advanced|active|ongoing) (?:discussions|negotiations) (?:on|for|regarding)\\s*(?:approximately |about |~)?$", before, re.I) and \\\n'
     '                (textutil.KEY.search(s) or textutil.KEY.search(ctx)):\n'
     '            ok, why = True, ""  # session 26023 (mend 66): "Of that, FPL is in advanced discussions on 12 GW"\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 66: {len(EDITS)} edits")
