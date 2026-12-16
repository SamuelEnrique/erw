# Round Y54: nine readers on Part BD's candidates (chain 920, session 25001, 17 December 2026, about 00:05 UTC)

**No candidate survives R0, and none meets the trade rule. Nothing is kept.**
- **Closest, T10 (Sabine Pass):** every investor stopped and two engineers, but one reader would pass it on (an engineer, to a gas desk). Four professionals said the story is the capacity being built, not the ranking. Three engineers doubted the count of operating terminals, and they were right (below).
- **T3 (Canada's sales to the US):** every engineer stopped, and one investor; one passed it on (an engineer, to Northeast planners); every outsider "cannot say" (TWh).
- **T6 (the Colorado at Lees Ferry):** every engineer stopped, and one investor; two passed it on. Six professionals named the same fault, a true one (below).
- **T1 (Arkansas's drought):** two engineers stopped and no one else; no one passed it on. Five readers called the October map stale in December.

**Setup.**
- The round was registered in `preregistered_y54.md` before any reader answered. The batch is `batch54.md`.
- Every answer is kept word for word in `answers/y54_d<draw>_<persona>.md` (`runs/c920/save_y54.py`). The tally is `runs/c920/tally_y54.py` (`runs/c920/tally_y54.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1064 Arkansas's drought | n n n | Y Y n | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | Y Y Y | n n n | Y Y Y | 6 | none | 3 | dies |
| T3 | q1077 Canada's electricity to the US | n Y n | Y Y Y | n n n | 1 | every outsider | 0 | dies |
| T4 | q1079 Estonia | n n n | n n n | n n n | 0 | every outsider | 0 | dies |
| T5 | negative control: eleven weeks | Y Y Y | n Y n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q1063 the Colorado at Lees Ferry | n Y n | Y Y Y | n n n | 2 | none | 0 | dies |
| T7 | q1076 earthquakes in Texas and Oklahoma | n n n | n n n | Y n n | 0 | none | 1 | dies |
| T8 | q1072 active coal mines | n n n | n n n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 2 | the outsiders of draws 1 and 3 | 1 | dies |
| T10 | q1071 Sabine Pass | Y Y Y | Y Y n | n n n | 1 | every outsider | 0 | dies |
| T11 | q1069 Bonneville's lines | n n n | Y n Y | n n n | 0 | every outsider | 0 | dies |
| T12 | q1068 Washington's hydropower | n n n | n n n | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

## The faults the readers named, checked

### T11: "HIFLD's owner field splits holding companies like AEP into subsidiaries, so 'most of any owner' is shaky" (all six professionals)

Right. HIFLD prints each line's owner as its source wrote it (`runs/c920/faults_y54.py`, `faults_y54.out`). American Electric Power's lines of 345 kV or more are printed under 14 names (AEP Texas Central under four spellings, AEP Texas North under two, American Electric Power Co., Inc, Appalachian Power, Indiana Michigan Power, Ohio Power, Public Service Co of Oklahoma, Southwestern Electric Power under two, Kentucky Power, AEP), and together they hold 6,470 miles, more than Bonneville's 6,222. Oncor's two spellings hold 6,056. q1069 is mended in both routes, route 2 first (864 figures, 0 differ): its sentence now says "under one owner's name as printed" and gives AEP's and Oncor's sums.

### T10: "the 'seven operating' count depends on how commissioning plants are classed" (three engineers); "the real story is the capacity being built" (four professionals)

Right on the count. EIA's list gives Plaquemines LNG (both phases) and Corpus Christi Stage 3 the status Commissioning, so they are not among the seven operating terminals. Yet Plaquemines shipped 20.6% of America's LNG from January to September 2026, the second most of any terminal (q1074, `eia_lng_exports_monthly`). A post that ranks the operating terminals by EIA's status leaves out a terminal that ships more than all but one of them. Not kept, and not to be sent in this form.

### T6: "Lees Ferry is a release Reclamation sets, not natural flow" (all six professionals)

Right. The gauge is below Glen Canyon Dam, and its flow is the dam's release. The post said "below Glen Canyon Dam" but "carried", and compared it with another released flow (Keswick). The table holds the flow alone, not the release decisions, and the post must not name a cause. Two investors also named the short base (2015 to 2025, eleven years): the table begins in 2015.

### T3: "gross deliveries, not net"; "'the least of the 19 years' reads as if it belongs to 2024" (three engineers on the first; six readers on the second, every outsider among them)

- **Right on gross:** Statistics Canada's deliveries to the US are gross. EIA's own net flows from Canada to US regions, January to July, rose the same way, from 8.6 TWh in 2025 to 11.4 in 2026 (+32%; `faults_bd3.out`), but the post used neither the net figure nor the receipts from the US (`receipts_us_purchased`, held in the same table).
- **Right on the wording:** "41.2% more than in 2024 (20.5 TWh), the least of the 19 years held" did mean 2024; it read as unclear to six readers.
- Two investors called July's data stale in late December: Statistics Canada's newest month held is July 2026.

### T1: "the newest map is from 20 October, two months stale for a weekly product" (five readers)

Right. The Monitor publishes a map each week. The ERW's state table was last written with the map of 20 October 2026, so a post dated 17 December would carry an eight-week-old map. "The most in any map held" was also read two ways (any state's, or Arkansas's own): it was Arkansas's own.

### Others

- **T4:** eight readers called "everything but hydro, wind and the sun" evasive. The table holds no oil shale (the refusal of q1079), so the post could not name it. A table that names Estonia's fuels would be needed.
- **T7:** five readers wanted the link to wastewater injection. The table holds earthquakes alone, and the post must not name a cause it does not hold.
- **T8:** two engineers said a count of mines says nothing of output, and two that MSHA's "active" includes mines that work now and then. Both are right: the table holds the mine status as MSHA gives it, not tonnes.
- **T5 and T9 (controls):** the same faults as in every round since Y8 ($1.01 read as the price; the divorce line).

## What it teaches

- **A ranking from a list that classes things by status** (operating, commissioning) must be checked against a table of what they actually do (exports, output) before it is sent (T10).
- **An owner's name as printed is not an owner** (T11): sum a company's names, or do not rank owners.
- **A gauge below a dam measures a release** (T6): say "released", not "carried".
- **A weekly map** carries its date in the post's first words, and is not sent when the newest held is more than a few weeks old (T1).

## Not kept

Nothing from round Y54. Part BD's dead are listed in `candidates.md`.
