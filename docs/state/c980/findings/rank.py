"""The order of the thirty, the advice, and the words around them on the review page. Read by page.py."""
ORDER = "russia offices texasoil prompt chinasolar germany gas2002 microsoft energy venezuela newpower texas bill rigs netoil britain fossil refineries windy eugas uranium chips gasprice evs california offshore worldcoal coalplant flare reactors".split()
APPROVE, RESERVE = 16, 26
WHY = {
"prompt": "the title had to name whose prompts; it now does", "chinasolar": "one clause was hard to say aloud; it is now in the small line", "gas2002": "it wants how much power gas makes today beside it",
"microsoft": "it must say that the cloud Microsoft rents to others is included; it now does", "energy": "the energy inside imported goods is named but not measured", "venezuela": "it hid July, which has no Saudi figure; the sentence and the small line are mended",
"newpower": "the title said power where it meant capacity; it now says capacity", "bill": "a reader already knows that bills rose since 2021", "refineries": "it does not say how small the closed refineries were", "windy": "it had to name California; it now does",
"eugas": "the last words could be misread; mended", "chips": "the months and the inflation were unclear; mended", "gasprice": "Europe's early prices are of another kind; the small line says only what they are today", "evs": "it wants the electric share of new sales, and no ERW table read here gives it",
"california": "it does not say whether the summers since were hot", "worldcoal": "\"the least\" could be read as the least of any country; mended", "coalplant": "without an earlier year, half is no surprise", "flare": "readers already think oil fields waste gas, and it is 1% of the gas America uses", "reactors": "readers already think America has built few"}
HEAD = """# Findings for the Research page: thirty candidates, ranked

Chain 980, 22 December 2026. Internal. Reading time: two minutes for the table, about twenty-five for all of it. Nothing here is on the site.

**I would approve the first sixteen.** The approved findings ran out on 17 December, and the launch is 4 January. Sixteen would carry the page to 19 January at one a day.

**To approve:** write the numbers here or in a message, for example "1 to 14": ____

- **Every figure was worked twice,** by two programs that share no code, and the two agree. Every table is public.
- **By the present standard as written, one of the thirty passes** (4, the AI prompts): all six tests, and all three readers would stop. That standard lets one reader's no end a finding.
- **By chain 995's proposed standard, eleven pass** on the final words. The two standards disagree most on 8 to 10: every reader would stop, and the markers still wanted a clause or a restatement.
- **My order** puts first what a reader stops for and what survives its hardest objection."""
AFTER_TABLE = """**How to read it.** "Six tests" is the present standard, as I judged it. "Readers who stop" is three fresh readers of the mended words: an investor, an energy engineer, and someone outside the field. "Five gates" is chain 995's proposal, marked by a fresh marker on the final words. Where that marker asked for a clause, most were then added; those words have not been marked again.

**Near things already posted or offered.** None makes the same claim, but do not run them side by side:

- 2 (offices) and the finding of 4 December on data center construction.
- 6 (Germany) and the one of 9 December on US coal.
- 27 (world coal) and the one of 17 December.
- 3 (Texas and Venezuela) and January's New Mexico and Mexico post; 12 (Texas wind and sun) and January's solar farms post."""
TAIL = """## What was dropped

Forty-two questions were written before any table was opened. Four could not be answered from the tables. Thirty-seven candidates were drawn from the rest, and seven of those were dropped:

- **Nigeria's oil, graphite and wood pellets.** All three markers refused them.
- **Dams.** All three refused it: most of the dams counted are tiny.
- **Gasoline prices.** The answer depended on the years chosen.
- **Dam licenses taking six years.** Most of that is the schedule the law sets, not delay.
- **Virginia's imported power.** It repeats the finding of 6 December.

## What the readings changed

- **The power bill (13).** The bill is below 2010's only because homes use less: each kilowatt-hour costs 3% more. The sentence now says so.
- **Wind states (19).** The first wording said prices rose less there. Against the rest of the country the gap is 11 points, against the rest of the West only 2. It now says "no faster". It is in reserve because many people will read a cause into the map.
- **California (25).** The first wording set today against 2001, a crisis year. It now names 2022 as well.

## Before one is published

- Run `figures.py`, `check.sh` and `check_rows.py` again: EIA revises 2025 and 2026, and seven findings (2, 10, 11, 13, 15, 22 and 26) use figures of this year.
- The stills have no alt text file and no page entry yet. That is the step after your approval.
- **Everything is in** `docs/state/c980/findings/`: the questions, the figures, the second route, each batch the readers saw, and all their marks (`marks.py`).
"""
