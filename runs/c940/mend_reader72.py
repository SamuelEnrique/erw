"""Chain 940 (session 26023), mend 72: eye read 27 K31. CenterPoint's release of 23 April 2026: "Announces 12.2 gigawatts
of firmly committed industrial load at Houston Electric, expecting 8 gigawatts of data center load to be energized by
2029": its "industrial load" holds the data centers; so does AEP's "commercial and industrial load additions". A bare
"industrial load (customers, growth)" is no longer a sign of other load than data centers; "other industrial" and
"industrial sectors" still are. Beside data centers in the same words it is read as data centers and other load
(CenterPoint's "more than 12 gigawatts of firmly committed industrial load and increased its data center load
forecast"); a first draft read that row as data centers alone. A second draft read the 8 GW of data center load,
named after "industrial load" in the words before it, as both; data centers nearer the figure in the words before it
make it the data centers', as mend 44 has it."""
P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
s = open(P, encoding="utf-8").read()
EDITS = [
    ('other large[- ]loads?|other industrial|industrial sectors|industrial (?:load|customers|growth)|"\n',
     'other large[- ]loads?|other industrial|industrial sectors|"  # session 26023 (mend 72): not a bare "industrial load"\n'),
    ('        nd, dc = NONDC.search(t), DC.search(t)\n',
     '        nd, dc = NONDC.search(t), DC.search(t)\n'
     '        ind = list(re.finditer(r"\\bindustrial (?:load|customers|growth)", t, re.I))  # session 26023 (mend 72)\n'
     '        if dc and ind:\n'
     '            if side == "before" and max(x.start() for x in DC.finditer(t)) > ind[-1].end():\n'
     '                return f"data centers (the words {side} it, nearest)"\n'
     '            return f"data centers and other load (the words {side} it)"\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 72: {len(EDITS)} edits")
