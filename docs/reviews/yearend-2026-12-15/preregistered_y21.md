# Round Y21, registered before any reader answers (chain 920, session 25001, 16 December 2026, 05:12 UTC)

The batch is `batch21.md`: twelve posts from Part W's answers (`docs/state/c920/questions_w.md`, `answers/q401` to `q420`).

**The batch was checked for its claims, not only its figures** (round Y20's lesson; `runs/c920/check_batch21.py`, kept in the window's run folder: 22 checks, 0 differ). Every superlative ("the most", "the largest") was taken over the whole table, and its bound is in the words ("of the 6,470 places that report", "at any year's end in the government's records", "since 2010"). Every "less than half", "about a third" and "more than twice" was computed. Every video line's years are held.

The check found two faults, and both were mended before this file was written:
- **T11** said "eight of the ten largest are power plants". The seventh lists itself as "Other, Power Plants", so nine of the ten report as power plants.
- **T3**'s "federal waters of the Gulf": 8 structures have no district. All 8 are removed, and their area codes are the Gulf's, so the count standing now is not touched.

**The readers.** Nine fresh readers: the three personas of `docs/reviews/kill-step-2026-12-11/prompts.md` (investor, engineer, outsider), word for word with its common tail, in three draws of three. Each reads only `batch21.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q417, the fuel's energy a power plant turns into electricity.
  - T3: q413, oil and gas platforms in the Gulf.
  - T4: q407, crude oil by train.
  - T6: q419, Brazil's water.
  - T7: q415, wind and solar contract prices.
  - T8: q416, the utilities' output.
  - T10: q401, the reservoirs above Lake Powell.
  - T11: q410, the largest reported emitter.
  - T12: q414, power plants' toxic releases.
- **Positive controls**, word for word as in rounds Y8 to Y20:
  - T2, Thanksgiving.
  - T9, the queue.
- **Negative control:** T5, eleven weeks of falling gasoline, word for word as in rounds Y8 to Y20.

**Not sent.** In short (`candidates.md`, Part W, will give each):
- q402 (Alaska, 2021 the newest year held), q403 (Iceland, to 2019, use refused), q411 (refused), q412 (the next ten years refused) and q420 (per person refused) are refused in part, or end too early.
- q404 (two rivers at or near their lowest October since 2015) is for Samuel; December is not held.
- q405 (coal at the mine and at the plant: different coal) cannot be set side by side fairly.
- q406 (LNG export plants), q408 (a barrel at the lease, +28%), q409 (renewable diesel six times) and q418 (Spain's sun, 18.5%) are for the trade or for Samuel.

**Scoring.** As in Y1 to Y20: R0 on draw 1, and R4 over three draws, with every named fault checked against the tables. The round is valid for R4 when Thanksgiving passes at least two draws and the negative control at most one. The queue is reported, not required.

**Where the figures come from.** Every figure in the candidates is a figure of `answers/answersW.json`, or a rounding of one. Where it is a headline, route 2 recounted it (`count_check_w.txt`: 106 figures, 0 differ; route 2 was written from the questions before route 1's code). Some words are the editor's, not the tables'.

| Words in the batch | What the table gives |
|---|---|
| "less than half", "44%", "32%", "33%", "43%", "33%", T1 | EIA Electric Power Annual table 8.1, heat rates, 3.412142 MMBtu a MWh over each: 2025 gas 43.85%, coal 32.05%, nuclear 32.67%; 2015 gas 43.36%, coal 32.51%; every kind and year 2015 to 2025 under 50% (petroleum 31.11% in 2025) |
| "about a third", "4,047", "the end of 2001", "1,312", "2 new", "76", T3 | BOEM platform structures, installed less removed at each year's end: the most 4,047 (2001); 1,312 active in the file of October 2026 (32%); 2025: 2 installed, 76 removed |
| "about a quarter", "78 million", "289 million", "since 2010", "6 million", T4 | EIA crude oil received by rail from another PADD, every pair: 2025 77,835 thousand barrels; 2014 289,117, the most of every year held (2010 to 2026); 2010 5,653 (27% of 2014) |
| "58%", "5.5%", "16%", "13%", T6 | ONS, SIN, 2025: hydro 57.7% of hydro, thermal, wind and solar; wind 16.5%, solar 13.1%. EIA-923 US conventional hydro over all utility-scale, 2025: 5.5% |
| "more than twice", "3", "3", "1", "2", "6", "only 5", T7 | Berkeley Lab PPAs, levelized price weighted by MW, by year signed, real dollars: solar 2024 53.3 (24 contracts), 2021 23.2, 2015 51.1; wind 2024 71.6 (5), 2021 26.2 |
| "8.7%", "2.2%", "about four times", "9.6%", "3.1%", T8 | Federal Reserve G.17, seasonally adjusted production, September 2026 against September 2025: electric and gas utilities +8.74%, all industry +2.25% (3.9 times), electric power +9.57%, gas +3.07% |
| "2.44 million acre-feet", "18% less", "62%", "140 thousand", "65% less", T10 | Reclamation, storage on 2026-10-22: Flaming Gorge 2,441,797 acre-feet (2025-10-22 2,994,775: -18.5%; the most held 3,913,631 on 1983-07-13: 62.4%); Blue Mesa 139,818 (396,160: -64.7%) |
| "16.6 million", "6,470", "Labadie", "15.4 million", "nine of the ten", T11 | EPA GHGRP 2023, direct point emitters: James H Miller Jr (AL) 16,558,381 tCO2e, the most of 6,470; Labadie (MO) 15,388,715; nine of the ten list Power Plants among their sectors |
| "less than half", "195 million", "433 million", "388", "558", T12 | EPA TRI, electric utilities (sector 2211), total releases in pounds: 2023 194.6 million (388 facilities), 2015 432.6 million (558); 45% |
| "the federal waters", "the height of the oil-train boom", "after inflation", "the largest single source ... reported", "toxic chemical", "go into winter" | the editor's words (BOEM's file is of the Outer Continental Shelf; Berkeley Lab's prices are in real dollars; TRI counts what is released, not the harm; the newest day is 22 October) |
