"""Chain 910 (session 23020): the second thirty's d02, taken by no answer: "How many MW of solar began operating in Texas
in 2025, against wind?" The generator card (capacity_by_technology) reads EIA-860M's operating generators, each with the
year it began operating, as the battery card does; the battery card answers "began operating in 2025" and this one did
not. It now reads the generators that began operating in a year named and still operate, and its technologies can be
set side by side.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_capacity_began.py

Each old text must be there exactly once; nothing is written otherwise.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research", "q_capacity_by_technology.py")
PAIRS = [
    ('TABLES = ["eia860m_operating_generators"]\n',
     '# chain 910 (session 23020, the second thirty\'s d02): a year in which generators began operating is read, as the battery card reads it;\n'
     '# a year named any other way is refused by name (EIA-860M is held for its latest month only)\n'
     'ANY_YEAR = True\n'
     'ADDED = (" added", " new ", " came online", " come online", " began operating", " begun operating", " commissioned", " brought online", " built",\n'
     '         " entered service", " started operating")\n'
     'TABLES = ["eia860m_operating_generators"]\n'),
    ('    tech, place = read_question(question)\n    word, eia = TECH[tech]\n',
     '    tech, place = read_question(question)\n'
     '    ql = " " + re.sub(r"\\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "\n'
     '    years = sorted(set(re.findall(r"\\b((?:19|20)\\d\\d)\\b", ql)))      # the latest month, if named, is already taken out\n'
     '    if len(years) > 1:\n'
     '        raise NoData("the question names more than one year; this answer reads the generators that began operating in one")\n'
     '    if years and not any(w in ql for w in ADDED):\n'
     '        raise NoData(f"the question names {years[0]}; EIA-860M is held for its latest month only, so what was operating in a past year is not held; "\n'
     '                     "the generators that began operating in a year and still operate are")\n'
     '    word, eia = TECH[tech]\n'),
    ('    if d.empty:\n        raise NoData(f"no operating {word} generators are listed for {where}")\n',
     '    if d.empty:\n        raise NoData(f"no operating {word} generators are listed for {where}")\n'
     '    if years:\n'
     '        d = d[d["operating_year"].astype(str).str[:4] == years[0]]\n'
     '        if d.empty:\n'
     '            raise NoData(f"no operating {word} generator that began operating in {years[0]} is listed for {where}")\n'),
    ('    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "where": where, "label": label, "word": word, "eia": eia,\n'
     '                  "asks": f"How many MW of {word} generators were operating in {where} in {label} (EIA-860M\'s latest month held)?"}\n',
     '    added = years[0] if years else None\n'
     '    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "where": where, "label": label, "word": word, "eia": eia, "added": added,\n'
     '                  "asks": (f"How many MW of {word} generators that began operating in {added} were operating in {where} in {label} (EIA-860M\'s latest "\n'
     '                           "month held)?" if added else\n'
     '                           f"How many MW of {word} generators were operating in {where} in {label} (EIA-860M\'s latest month held)?")}\n'),
    ('           f"{fmt(n[\'generators\'], 0)} generators EIA-860M lists{summer}")\n',
     '           f"{fmt(n[\'generators\'], 0)} generators EIA-860M lists{summer}")\n'
     '    if meta.get("added"):      # session 23020: what began operating in the year named and still operates\n'
     '        sub = (f"{fmt(n[\'nameplate_mw\'], 0)} MW of {meta[\'word\']} generating capacity (nameplate) in {meta[\'where\']} began operating in {meta[\'added\']} and "\n'
     '               f"was still operating in {meta[\'label\']}, {fmt(n[\'generators\'], 0)} generators EIA-860M lists{summer}")\n'),
    ('           "solar among them) are not in EIA-860M.")\n',
     '           "solar among them) are not in EIA-860M."\n'
     '           + (f" Only those whose operating year is {meta[\'added\']}: a generator that began operating that year and has retired since is not in this "\n'
     '              "month\'s list, so the figure is what was added and still runs; a unit added at an older plant carries its own year."\n'
     '              if meta.get("added") else ""))\n'),
]
APPEND = (
    '# chain 910 (session 23020): side by side (engine.side_by_side). The technologies are this answer\'s interchangeable entities ("solar ...,\n'
    '# against wind"); the states are the battery card\'s. The one number they are compared on is the nameplate MW\n'
    'SIDES = (("solar",), ("wind",), ("nuclear",), ("coal",), ("natural gas", "gas"), ("hydro", "hydroelectric"), ("geothermal",))\n'
    '\n\n'
    'def SIDE_NUMBER(question, meta, n):      # noqa: N802\n'
    '    what = (f"Generating capacity that began operating in {meta[\'added\']} and was still operating in {meta[\'label\']}, {meta[\'where\']}" if meta.get("added")\n'
    '            else f"Generating capacity operating in {meta[\'label\']}, {meta[\'where\']}")\n'
    '    return ("nameplate_mw", what, "MW", 0)\n'
)
s = open(P, encoding="utf-8", newline="").read().replace("\r\n", "\n")
bad = [(o[:60], s.count(o)) for o, _ in PAIRS if s.count(o) != 1]
if bad or "def SIDE_NUMBER" in s:
    raise SystemExit(f"not written: {bad or 'SIDE_NUMBER is already there'}")
for o, n in PAIRS:
    s = s.replace(o, n)
open(P, "w", encoding="utf-8", newline="\n").write(s.rstrip("\n") + "\n\n\n" + APPEND)
print("written:", len(PAIRS), "and the sides")
