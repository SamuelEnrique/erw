"""Chain 910 (session 23018): the mends of the fourth twenty of near neighbours (twenty_d_c910.json, aimed at the older
answers) that are an answer's own. The engine's list of conditions is patched by patch_engine_conditions.py.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_fourth_twenty.py

Conditions an answer does read, declared so that the engine's longer list does not take its questions away:
  q_reserve_margin            a season (it reads the season named)
  q_capacity_by_technology    "summer" (net summer capacity is one of its figures)
  q_nuclear_outage_day        "summer" (V C Summer is a plant)
  q_spot_price_years, q_flat_load_dollars_tons   a season (each refuses it by name, in its own words)
  q_grid_notices              a count of days (it counts the days a notice stood)
An answer's own mends:
  p12  generation_mix summed the fuels named ("solar ..., against wind" was given wind and solar together). Two or more
       fuels named one by one are now given each, then together; "renewable" is still one sum.
  p17  datacenter_construction_growth gave the latest twelve months to "in each of the last three years". Not taken.
  p18  large_loads_texas_peak_share gave the share drawing power to "how much ... is data centers". Not taken.
  p20  premium_years gave the bus average's premium to "at ERCOT's West hub". It reads the hub named, as the count
       answer does (the table holds the four trading hubs, the hub average and the bus average); with no hub named its
       sentence is as before.
Each old text must be there exactly once; nothing is written unless every file can be.
"""
import os

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research")
SEASONS = '(r"summers?", r"winters?", r"springs?", r"autumns?")'


def patch(name, pairs, append=""):
    p = os.path.join(R, name)
    s = open(p, encoding="utf-8", newline="").read().replace("\r\n", "\n")
    bad = [(o[:70], s.count(o)) for o, _ in pairs if s.count(o) != 1]
    if bad or (append and ("CONDITIONS_READ" in s or append.strip().splitlines()[-1] in s)):
        raise SystemExit(f"{name}: not written: {bad or 'it already declares CONDITIONS_READ or holds the appended text'}")
    for o, n in pairs:
        s = s.replace(o, n)
    return p, s.rstrip("\n") + "\n" + (("\n\n" + append) if append else "")


NOTE = "# chain 910 (session 23018): a condition the engine's list (engine.CONDITION) holds since the fourth twenty, which this answer reads\n"
todo = [
    patch("q_reserve_margin.py", [], NOTE + "CONDITIONS_READ = " + SEASONS + "      # the season named is the season read\n"),
    patch("q_capacity_by_technology.py", [], NOTE + 'CONDITIONS_READ = (r"summers?",)      # net summer capacity is one of its figures\n'),
    patch("q_nuclear_outage_day.py", [], NOTE + 'CONDITIONS_READ = (r"summers?",)      # V C Summer is a plant\n'),
    patch("q_spot_price_years.py", [], NOTE + "CONDITIONS_READ = " + SEASONS + "      # refused by name in compute (NOT_A_YEAR)\n"),
    patch("q_flat_load_dollars_tons.py", [], NOTE + "CONDITIONS_READ = " + SEASONS + "      # refused by name in compute (SPAN_NOT_READ)\n"),
    patch("q_grid_notices.py", [], NOTE + 'CONDITIONS_READ = (r"how many days",)      # it counts the days on which a notice stood\n'),
    patch("q_datacenter_construction.py", [],
          "# chain 910 (session 23018, the fourth twenty's p17): \"in each of the last three years\" was given the latest twelve months\n"
          'AVOID = tuple(globals().get("AVOID", ())) + ("each of the last", "each year", "every year", "year by year", "by year")\n'),
    patch("q_large_loads_texas.py", [],
          "# chain 910 (session 23018, the fourth twenty's p18): \"how much of the large load ... is data centers\" was given the share drawing power\n"
          'AVOID = tuple(globals().get("AVOID", ())) + ("is data center", "are data center", "is datacenter", "are datacenter", "from data center", "crypto",\n'
          '                                             "bitcoin", "by type", "by kind", "by customer")\n'),
    patch("q_generation_mix.py", [
        ('    return place, fuels, (years[0] if years else None), latest_month\n',
         '    return place, fuels, (years[0] if years else None), latest_month\n'
         '\n\n'
         'def each_asked(question, fuels):\n'
         '    """True when the question names two or more fuels one by one (chain 910, session 23018, the fourth twenty\'s p12): each is then given, and\n'
         '    their sum after; "renewable" names one group of several and stays one sum."""\n'
         '    return len(fuels) > 1 and "renewable" not in (question or "").lower()\n'),
        ('                  "label": label, "kind": kind}\n',
         '                  "label": label, "kind": kind, "each": each_asked(question, fuels)}\n'),
        ('        sub = f"{lead}; {name} {twh(v)}, {fmt(v / n[\'total_mwh\'] * 100, 1)}% of it"\n',
         '        sub = f"{lead}; {name} {twh(v)}, {fmt(v / n[\'total_mwh\'] * 100, 1)}% of it"\n'
         '        if meta.get("each"):      # session 23018: each fuel named, then together\n'
         '            parts = [f"{GROUPS[f]} {twh(n[f + \'_mwh\'])} ({fmt(n[f + \'_share_pct\'], 1)}%)" for f in fuels]\n'
         '            sub = (f"{lead}; " + ", ".join(parts[:-1]) + " and " + parts[-1]\n'
         '                   + f", together {twh(v)}, {fmt(v / n[\'total_mwh\'] * 100, 1)}% of it")\n'),
    ]),
    patch("q_premium_years.py", [
        ('PLACES = {"texas", "ercot"}\n', 'PLACES = {"texas", "ercot", "houston"}      # session 23018: ERCOT\'s Houston hub is a hub this answer reads\n'),
        ('def compute(in_dir=None, question=None):\n    years = sorted(set(re.findall(r"\\b((?:19|20)\\d\\d)\\b", question or "")))\n',
         'def compute(in_dir=None, question=None):\n'
         '    # chain 910 (session 23018, the fourth twenty\'s p20): "at ERCOT\'s West hub" was given the bus average\'s premium. The hub named is\n'
         '    # read as the count answer reads it (the table holds six); a zone, a node or a region is refused there by name\n'
         '    from q_premium_years_count import _hub\n'
         '    hub, hub_named = _hub(question)\n'
         '    years = sorted(set(re.findall(r"\\b((?:19|20)\\d\\d)\\b", question or "")))\n'),
        ('keep=lambda c: (c["entity"] == f"ercot:{HUB}") & c["variable"].isin(["peak_minus_midday_median", "n_intervals"]))\n'
         '    prem = {',
         'keep=lambda c: (c["entity"] == f"ercot:{hub}") & c["variable"].isin(["peak_minus_midday_median", "n_intervals"]))\n'
         '    prem = {'),
        ('        rows.append({"year": int(y), "hub": HUB, "premium_usd_mwh"', '        rows.append({"year": int(y), "hub": hub, "premium_usd_mwh"'),
        ('                  "asks": f"How far did the Texas evening price premium move from {years[0]} to {years[1]}?"}\n',
         '                  "hub_named": hub_named,\n'
         '                  "asks": (f"How far did the Texas evening price premium move from {years[0]} to {years[1]}?" if not hub_named else\n'
         '                           f"How far did the evening price premium at {_place(hub)} move from {years[0]} to {years[1]}?")}\n'
         '\n\n'
         'def _place(hub):\n'
         '    from q_premium_years_count import HUBS\n'
         '    return HUBS[hub][0]\n'),
        ('    sub = (f"The Texas evening premium {way} from USD',
         '    named = meta.get("hub_named")\n'
         '    sub = (f"The Texas evening premium{\' at \' + _place(rows[0][\'hub\']) if named else \'\'} {way} from USD'),
        ('    why = ("The ERW\'s ERCOT peak premium at the bus average (HB_BUSAVG): the median real-time price',
         '    why = ((f"The ERW\'s ERCOT peak premium at {_place(rows[0][\'hub\'])} ({rows[0][\'hub\']})" if named else\n'
         '            "The ERW\'s ERCOT peak premium at the bus average (HB_BUSAVG)") + ": the median real-time price'),
    ]),
]
for p, s in todo:
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    print("written:", os.path.basename(p))
