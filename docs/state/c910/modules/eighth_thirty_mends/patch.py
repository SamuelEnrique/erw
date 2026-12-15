"""Chain 910 (session 23068): the eighth thirty's jd05 and ja07 mends in four answers. Each replacement must occur exactly once; files
are read and written with their line ends as they are. Usage: patch_68.py <the research folder>"""
import os
import sys

folder = sys.argv[1]
EDITS = {
    "q_curtailment_year.py": [
        ("from research_common import HOUR_OF_DAY, NoData, callout, do_file, fmt, read_table, table_line, pct_of",
         "from research_common import HOUR_OF_DAY, NoData, callout, do_file, fmt, read_table, refuse_part_of_year, table_line, pct_of"),
        ('def read_question(question):\n    q = " " + re.sub(',
         'def read_question(question):\n'
         '    # chain 910 (session 23068, the eighth thirty\'s jd05): "the first quarter of 2025, against the first quarter of 2024" was given the\n'
         '    # two whole years; a part of a year is refused by name (a month named with its year is read)\n'
         '    refuse_part_of_year(question, "a whole calendar year, or one month named with its year")\n'
         '    q = " " + re.sub('),
        ('                 "days saw", "days had", "days with", "days when", "days on which")\n',
         '                 "days saw", "days had", "days with", "days when", "days on which")\n'
         '# session 23068 (the eighth thirty\'s ja07): "how clean was the grid in those hours" asks for the CO2 rate in the curtailment hours, the\n'
         '# curtailment-hours answer\'s figure, and was given the year\'s curtailment\n'
         'AVOID = AVOID + (" how clean ", " how dirty ", " cleaner than ", " dirtier than ", " cleanest ", " dirtiest ", "in those hours", "in the hours")\n'),
    ],
    "q_curtailment_days.py": [
        ("from research_common import NoData, callout, do_file, fmt, read_table, table_line",
         "from research_common import NoData, callout, do_file, fmt, read_table, refuse_part_of_year, table_line"),
        ('    t = re.sub(r"(?<=\\d),(?=\\d)", "", (question or "").lower())\n',
         '    t = re.sub(r"(?<=\\d),(?=\\d)", "", (question or "").lower())\n'
         '    # chain 910 (session 23068): a quarter, a half or a season is refused by name; the year to date is read (below)\n'
         '    refuse_part_of_year(re.sub(r"year[- ]to[- ]date|so far", " ", t), "a whole calendar year, one month named, or the year to date")\n'),
    ],
    "q_flat_load_spread.py": [
        ("from research_common import NoData, callout, do_file, fmt, read_table, table_line",
         "from research_common import NoData, callout, do_file, fmt, read_table, refuse_part_of_year, table_line"),
        ("def _year(question):\n",
         "def _year(question):\n"
         "    # chain 910 (session 23068): a quarter, a half or a season is refused by name (this year so far is read)\n"
         '    refuse_part_of_year(re.sub(r"(?i)year[- ]to[- ]date|so far", " ", question or ""), "a calendar year named, or this year so far")\n'),
    ],
    "q_curtailment_hours_price_co2.py": [
        ('CO2_WORDS = (" tons", "tonnes", "co2", "carbon", "emission")\n',
         '# session 23068 (the eighth thirty\'s ja07): "how clean was the grid in those hours" asks for the CO2 rate\n'
         'CO2_WORDS = (" tons", "tonnes", "co2", "carbon", "emission", " how clean ", " how dirty ", " cleaner than ", " dirtier than ", " cleanest ",\n'
         '             " dirtiest ")\n'),
        ("MEASURE_WORDS = MEASURE_WORDS + CLOCK_WORDS\n",
         "MEASURE_WORDS = MEASURE_WORDS + CLOCK_WORDS\n"
         "# session 23068 (ja07): the words of a grid's CO2 rate said as clean or dirty, as engine.words pads them; \"clean energy\" is not one\n"
         'MEASURE_WORDS = MEASURE_WORDS + (" how clean ", " how dirty ", " cleaner than ", " dirtier than ", " cleanest ", " dirtiest ")\n'),
    ],
}
for name, edits in EDITS.items():
    path = os.path.join(folder, name)
    src = open(path, encoding="utf-8", newline="").read()
    for old, new in edits:
        count = src.count(old)
        if count != 1:
            sys.exit(f"{name}: found {count} times, not once: {old[:80]!r}")
        src = src.replace(old, new)
    open(path, "w", encoding="utf-8", newline="").write(src)
    print(f"{name}: {len(edits)} edits")
