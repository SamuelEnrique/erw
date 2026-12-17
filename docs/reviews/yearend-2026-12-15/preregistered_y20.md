# Round Y20, registered before any reader answers (chain 920, session 25001, 16 December 2026, 04:53 UTC)

The batch is `batch20.md`: twelve posts from Part V's answers (`docs/state/c920/questions_v.md`, `answers/q381` to `q400`). Before this file, every figure of its candidates was checked against `answersV.json` (`runs/c920/check_batch20.py`, kept in the window's run folder: 53 checks, 0 differ), as round Y19 asked after two of its batch figures proved ours and wrong.

**The readers.** Nine fresh readers: the three personas of `docs/reviews/kill-step-2026-12-11/prompts.md` (investor, engineer, outsider), word for word with its common tail, in three draws of three. Each reads only `batch20.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q381, strong geomagnetic storms.
  - T3: q386, oil reserves counted in years.
  - T4: q382, deaths in heat and in cold.
  - T6: q388, refineries: fewer, as much crude.
  - T7: q390, a mall building's electricity against a home's.
  - T8: q391, Texas's large-load requests against its record hour.
  - T10: q400, Scotland's wind against what Scotland used.
  - T11: q394, the Netherlands' public chargers against the US.
  - T12: q396, the age of hydropower plants.
- **Positive controls**, word for word as in rounds Y8 to Y19:
  - T2, Thanksgiving.
  - T9, the queue.
- **Negative control:** T5, eleven weeks of falling gasoline, word for word as in rounds Y8 to Y19.

**Not sent.** In short (`candidates.md`, Part V, will give each):
- q383 (drought, newest map 20 October, the country's share refused) and q385 (coal stocks, days refused, to July 2026) answer the question only in part.
- q384 (Britain's Christmas Day, 18% under early December) is kept for Samuel as a dated post for 25 December.
- q387 (gas reserves, 16.6 years, the most held) is folded into q386.
- q389 (landfill gas), q392 (hosting jobs, the industry wider than data centres), q393 (California's carbon price, $32.88), q395 (220 kV lines, 186 thousand miles) and q397 (minerals, lithium withheld) are for the trade.
- q398 (land under solar farms) and q399 (Ontario's nuclear, 48% in 2025) are kept for Samuel.

**Scoring.** As in Y1 to Y19: R0 on draw 1, and R4 over three draws, with every named fault checked against the tables. The round is valid for R4 when Thanksgiving passes at least two draws and the negative control at most one. The queue is reported, not required.

**Where the figures come from.** Every figure in the candidates is a figure of `answers/answersV.json`, or a rounding of one. Where it is a headline, route 2 recounted it (`count_check_v.txt`: 90 figures, 0 differ; route 2 was written from the questions before route 1's code). Some words are the editor's, not the tables'.

| Words in the batch | What the table gives |
|---|---|
| "13 days", "8 days", "7 by 22 October", "since 2005", "no year had more than 6", "May and October 2024, November 2025 and January 2026", T1 | GFZ Potsdam planetary Kp, every three hours: UTC days with a Kp of 7 or more, 2024 13, 2025 8, 2026 7 (held to 2026-10-22), 2005 15, the most of 2006 to 2023 6; days with Kp 9- or more since 2006: 2024-05-10, 2024-05-11, 2024-10-10, 2025-11-12, 2026-01-19 |
| "10.7 years", "11.1 years", "fewer than 9 or more than 15", "3.6 times", T3 | EIA proved reserves of crude oil and lease condensate over the year's production, US: 2021 10.73, 1977 11.10, least 9.04 (1986), most 14.47 (2011); production 1977 to 2021 114,217,000 thousand barrels over 1977's reserves 31,780,000 = 3.59 |
| "4,051", "896", "about four and a half times", "105", "229", T4 | NOAA NCEI Storm Events, deaths direct and indirect: heat and excessive heat 2015 to 2025 4,051; winter storm, heavy snow, blizzard, ice storm, cold and extreme cold 896 (4.52 times); cold December 2025 to February 2026 105; heat June to August 2025 229 |
| "130", "301", "18.2 million", "17.9 million", "2.4 times", T6 | EIA refinery capacity, 1 January: operable refineries 2026 130, 1982 301; atmospheric crude distillation 18,160 and 17,890 thousand barrels a calendar day; 139.7 and 59.4 a refinery (2.35 times) |
| "655", "234", "203", "11", "about 60 homes", T7 | EIA CBECS 2018 table C1, site electricity over buildings: enclosed and strip malls 654.6 MWh a building, office 234.2, retail other than mall 202.6; EIA-861M homes 2018 10.97 MWh a home (59.7 times) |
| "137 new requests", "140 gigawatts", "1.5 times", "91.1 gigawatts, July 2026", "8.9", "3.9", T8 | ERCOT Large Load Interconnection Status: new submissions 137 for 140,000 MW (March 2026 TAC report); approved to energize 8,927 MW, observed nonsimultaneous peak 3,900 MW (June 2026); ERCOT system load, highest hour held 91,133.7 MW at 2026-07-22T22:00Z (153.6%) |
| "30.9 terawatt-hours", "110%", "28.0", "72%", "49%", "18.5", T10 | DESNZ, generation and supply in the nations, 2025: Scotland's wind (major producers and others) 30,850,020 MWh against its consumption 27,997,217 (110.19%); renewables over all generation, Scotland 72.25%, England 48.67%; Scotland's transfer to England 18,518,766 MWh |
| "209,513", "77%", "271,488", "30 European countries", "970 thousand", "4.2 times", "229 thousand", T11 | Eurostat road_if_rchev recharging points: NL 2025 209,513; the 30 countries reporting 2024 970,474. AFDC US charging ports at the year's end: 2025 271,488, 2024 229,320 (77.17%, 4.23 times) |
| "64 years", "1962", "2,164", "202", "1.1%", T12 | ORNL Existing Hydropower Assets 2026, the year each plant's first unit came online: mean 1961.9 over 2,164 dated plants; 202 since 2000 with 1,115.8 MW of 102,728.4 (1.09%) |
| "the kind that bring the northern lights far south", "about ten years of oil left", "they can process as much crude", "data centres among them", "wind, water, sun and other renewables", "first generator" | the editor's words (Kp 7 is NOAA's G3, strong; ERCOT's table does not say which loads are data centres; a plant's first unit is not its dam's year) |
