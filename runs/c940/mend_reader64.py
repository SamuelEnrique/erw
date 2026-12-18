"""Chain 940 (session 26023), mend 64: Dominion's slide of 18 May 2026, "Dominion VA includes 10.4 GW under Electric
Service Agreements, 11.1 GW under Construction Letter of Authorization and 29.5 GW under Substation Engineering
Letter of Authorization". (1) A figure followed by "under" one of these agreements is load though no load word is beside
it. (2) A figure taken by (1) does not carry the next figure as its continuation (the slide's "60 GW 51 GW 21 GW" some 500
characters on). (3) "Dominion VA" names Virginia Electric and Power, and another parent's company named in the 100
characters before a figure, with none of the filer's own after it, makes the figure that company's, as "at FPL" after
it does (mend 49): NextEra filed the same slide. Found by the read of the figures not taken as "no load word beside the
figure" (review C940-91). A first draft also read "ESAs of" and "TSAs of" before a figure: TXNM's ESAs are energy
storage agreements (eye read 21 N13), so both were left out; a second limited every continuation to 250 characters
and lost WEC's "Site potential up to 3.5 GW" (runs/c940/diff_60_64.read.out of that draft, kept as diff_60_64a)."""
P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
s = open(P, encoding="utf-8").read()
EDITS = [
    ('"19876": ["Dominion Energy Virginia", "Virginia Power", "Virginia Electric and Power"],',
     '"19876": ["Dominion Energy Virginia", "Dominion VA", "Virginia Power", "Virginia Electric and Power"],'),
    ('    mw, where = words\n    if where == "after":\n',
     '    if UNDER_AGREEMENT.match(after):\n'
     '        return True, ""  # session 26023 (mend 64): Dominion\'s "10.4 GW under Electric Service Agreements"\n'
     '    mw, where = words\n    if where == "after":\n'),
    ('def is_load(words, before, after, prev=False):\n',
     'UNDER_AGREEMENT = re.compile(r"\\s*under\\s+(?:Electric Service Agreements?|(?:Construction|Substation Engineering) Letters? of "\n'
     '                             r"Authorization)")  # session 26023 (mend 64)\n\n\n'
     'def is_load(words, before, after, prev=False):\n'),
    ('        prev_taken = ok\n        judged.append((ok, why, words))\n',
     '        prev_taken = ok and not UNDER_AGREEMENT.match(after)  # mend 64: an agreement figure carries no next figure\n'
     '        judged.append((ok, why, words))\n'),
    ('                grid, gb = (oba[0], "the company the figure is at, its balancing authority in EIA-861") if len(oba) == 1 else ("", "not stated")\n',
     '                grid, gb = (oba[0], "the company the figure is at, its balancing authority in EIA-861") if len(oba) == 1 else ("", "not stated")\n'
     '        if not at_other:  # session 26023 (mend 64): "Dominion VA includes 10.4 GW" in NextEra\'s copy of the slide\n'
     '            own = [w for name, al, *_ in ops.get(slug, []) for w in [name] + al if len(w) >= 3]\n'
     '            near = s[max(0, a - 100):a]\n'
     '            hits = [(mm.start(), name, st, ba) for sl, lst in ops.items() if sl != slug for name, al, st, ba, *_ in lst\n'
     '                    for w in [name] + al if len(w) >= 3 for mm in re.finditer(r"(?<![\\w&])" + re.escape(w) + r"(?![\\w&])", near)]\n'
     '            if hits:\n'
     '                p0, oname, ost, oba = max(hits)\n'
     '                if not any(re.search(r"(?<![\\w&])" + re.escape(w) + r"(?![\\w&])", near[p0:]) for w in own):\n'
     '                    at_other = "another company\'s, by the words before it: " + oname\n'
     '                    utility, ub = ul.get(slug, {}).get("parent", slug), "the parent (the figure is at another parent\'s company)"\n'
     '                    state, sb = (ost[0], "the company the figure is at, its one state in EIA-861") if len(ost) == 1 else ("", "not stated")\n'
     '                    grid, gb = (oba[0], "the company the figure is at, its balancing authority in EIA-861") if len(oba) == 1 else ("", "not stated")\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 64: {len(EDITS)} edits")
