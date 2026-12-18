"""Chain 940 (session 26023), mend 118 (eye read 64, PG&E's slides): "load requesting 20 megawatts of power or more" is a
threshold; "or more" after "of power", "of load" or "of demand" marks it as "or more" right after the unit does."""
P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
s = open(P, encoding="utf-8").read()
EDITS = [("""        # session 26007: "future extra-large projects of over 25 MW." (APS, eye2 K30)
        return False, "a threshold, not load"
""", """        # session 26007: "future extra-large projects of over 25 MW." (APS, eye2 K30)
        return False, "a threshold, not load"
    if re.match(r"\\s*of\\s+(?:power|load|demand|capacity)\\s+(?:or|and)\\s+(?:greater|more|larger|above|higher)\\b", after, re.I):
        return False, "a threshold, not load"  # session 26023 (mend 118): "requesting 20 megawatts of power or more" (PG&E)
""")]
for a, b in EDITS:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 118 written")
