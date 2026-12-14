"""Chain 910 (session 23024): one year set against another. Three sets of questions today left "in 2025, against 2024"
refused by an answer that reads one year (the third thirty's y02, the fifth twenty's e03 and e17). Side by side
(session 23014) asks an answer once a side for its interchangeable entities; a year is such a side for an answer that
reads one year at a time. An answer says so with YEAR_SIDES = True, and the engine then asks it once a year.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_year_sides.py

The entity sides are tried first and are as before; years are tried only when they give nothing, so no side-by-side
card of today changes. Each old text must be there exactly once; nothing is written unless every file can be.
"""
import os

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research")


def patch(name, pairs, append=""):
    p = os.path.join(R, name)
    s = open(p, encoding="utf-8", newline="").read().replace("\r\n", "\n")
    bad = [(o[:70], s.count(o)) for o, _ in pairs if s.count(o) != 1]
    if bad or (append and "YEAR_SIDES" in s):
        raise SystemExit(f"{name}: not written: {bad or 'YEAR_SIDES is already there'}")
    for o, n in pairs:
        s = s.replace(o, n)
    return p, s.rstrip("\n") + "\n" + (("\n\n" + append) if append else "")


FLAG = ('# chain 910 (session 23024): this answer reads one year at a time, so a question that sets one year against another ("in 2025, against\n'
        '# 2024") is asked once a year and given one card (engine.sides_named, after the entity sides)\n'
        'YEAR_SIDES = True\n')
todo = [
    patch("engine.py", [
        ('    groups = _side_groups(mod)\n    if not groups or getattr(mod, "SIDE_NUMBER", None) is None:\n        return None\n'
         '    q = re.sub(r"\\s+", " ", question or "").strip()\n',
         '    groups = _side_groups(mod)\n    if not groups or getattr(mod, "SIDE_NUMBER", None) is None:\n        return None\n'
         '    named = _sides_from(question, groups)\n'
         '    if named is None and getattr(mod, "YEAR_SIDES", False):\n'
         '        # chain 910 (session 23024): one year set against another, for an answer that reads one year at a time. Tried only when the\n'
         '        # answer\'s own entities give no sides, so an entity card is never turned into a year card\n'
         '        years = sorted(set(re.findall(r"(?<![a-z0-9])((?:19|20)\\d\\d)(?![a-z0-9])", (question or "").lower())))\n'
         '        if len(years) >= 2:\n'
         '            named = _sides_from(question, [(y,) for y in years])\n'
         '    return named\n'
         '\n\n'
         'def _sides_from(question, groups):\n'
         '    """sides_named for one list of entity groups: the answer\'s SIDES, or the years the question names."""\n'
         '    q = re.sub(r"\\s+", " ", question or "").strip()\n'),
        ('    slugs = [re.sub(r"[^a-z0-9]+", "_", next((g[0] for g in _side_groups(mod) if lab.lower() in g), lab).lower()).strip("_") for lab in labels]\n',
         '    slugs = [re.sub(r"[^a-z0-9]+", "_", next((g[0] for g in _side_groups(mod) if lab.lower() in g), lab).lower()).strip("_") for lab in labels]\n'
         '    by_year = all(re.fullmatch(r"(?:19|20)\\d\\d", lab) for lab in labels)      # session 23024: the sides are years\n'
         '    if by_year:\n'
         '        slugs = ["y" + lab for lab in labels]\n'),
        ('    if len({(k, lab_, unit) for k, lab_, unit, _ in sn}) != 1:      # the same figure over the same period, or no card\n',
         '    if by_year:      # each side\'s label carries its own year: the same figure once the year is taken out of it\n'
         '        sn = [(k, re.sub(r"(?<![0-9])" + lab + r"(?![0-9])", "the year", lab_), unit, d_) for (k, lab_, unit, d_), lab in zip(sn, labels)]\n'
         '    if len({(k, lab_, unit) for k, lab_, unit, _ in sn}) != 1:      # the same figure over the same period, or no card\n'),
    ]),
    patch("q_ercot_hub_price.py", [], FLAG),
    patch("q_spp_hub_year.py", [], FLAG),
    patch("q_hub_price_year.py", [], FLAG),
    patch("q_battery_capacity.py", [], FLAG),
    patch("q_capacity_by_technology.py", [], FLAG),
    patch("q_retail_power.py", [], FLAG),
]
for p, s in todo:
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    print("written:", os.path.basename(p))
