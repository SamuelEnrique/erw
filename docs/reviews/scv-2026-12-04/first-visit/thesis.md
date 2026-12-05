# First visit: /thesis (Thesis Builder)

Files read, at commit `58021db8e` (origin/main, 5 December 2026): `site/app/thesis/page.tsx`, `site/components/thesis/RunForm.tsx`, `HowItWorks.tsx`, `RunWatch.tsx`, `Report.tsx`, `ThesisCharts.tsx`, `site/lib/thesis/niche.ts`, `progress.ts`, `showcase.ts`, `access.ts`, `view.ts`, `cells.ts`, `types.ts`, `server.ts`, `nicheModel.ts`, `site/app/api/thesis/run/route.ts`, `site/lib/reviewer.ts`, `site/lib/reviewercap.ts`, `site/components/SiteLink.tsx`, `site/components/Brand.tsx`, `site/components/svgchart.tsx` (the Chart and Table switch, lines 72 to 84, 205 to 224 and 376 to 400), `site/lib/start.ts` (the Thesis door), `.github/workflows/thesis.yml`, `warehouse/thesis/build.py:853-864`, `warehouse/thesis/run.py` (lines 983, 1005, 1186 to 1202, 1397 to 1404), `warehouse/thesis/series.py:569-580`; `hostile-read.md`, `brand-read.md`, `docs/state/landing_request_window2.md` (their Thesis rows); the old draft `runs/c840/drafts-dec4/thesis.md` with its Challenge; the picture `window2-shots/thesis-1280.png`.

Three things changed since the old draft and the pictures, and they change this read:

- **The page lists no finished report.** `SHOWCASE` is empty (`site/lib/thesis/showcase.ts:26-27`, Samuel's word of 4 December 13:00 PST at `:20-23`), so `Cards` draws nothing (`site/app/thesis/page.tsx:114`). Cards on screen: 0. There is no report a reviewer can open from the page; the only report a reviewer reads is one of the reviewer's own 2 runs.
- **There is no report page under `site/app/thesis/`.** The folder holds `page.tsx` alone. A report opens on the same page, at `/thesis?run=<id>` (first tab) or `/thesis?run=<id>&tab=<tab>` (`site/lib/thesis/view.ts:34-41`).
- **No file under `site/data/` holds a Thesis report or card.** A report is a row of the database table `thesis_runs`, read through `getRun` (`site/lib/thesis/server.ts:51`). The report below is described from the renderer and the runner, not from a stored text.

## What a reviewer sees, in order

The reviewer's view once scripts have run, no run open. Header and footer left out (`start.md` has them). Not shown to a reviewer and left out: the word "internal" and "preview of a reviewer's page" (`page.tsx:204`), the "Runs" table (`page.tsx:216-221`), the PitchBook panel (`page.tsx:106`), the "Run anyway" box (`RunForm.tsx:119-123`) and its mark on a report (`page.tsx:90`), the hidden help sentence for screen readers (`site/lib/thesis/niche.ts:27`, `RunForm.tsx:91`), and the whole "Finished reports" block while the showcase is empty (`page.tsx:113-140`).

The first view (counted):

1. Tab title "Thesis Builder | ERW" (`site/app/thesis/page.tsx:31`, template at `site/app/layout.tsx:15`)
2. Heading "Thesis Builder" (`page.tsx:201`)
3. "A market report on one energy niche, from cited sources and the warehouse's own series, in about 3 to 5 minutes." (`page.tsx:202`; the two figures from `site/lib/thesis/progress.ts:32`)
4. [control] "Method note", a link to `/data/methods/thesis` (`page.tsx:204`, address at `site/lib/thesis/view.ts:18`; open to a reviewer, `site/lib/reviewer.ts:41`)
5. "How a run works" (`site/components/thesis/HowItWorks.tsx:10`)
6. "1 Scope" (`progress.ts:12`, number at `HowItWorks.tsx:22`, label at `:24`)
7. "What the niche is, what is in and out, its terms." (`progress.ts:12`, drawn at `HowItWorks.tsx:29`)
8. "Web sources, cited" (`progress.ts:12`, drawn at `HowItWorks.tsx:30`)
9. "2 Trends" (`progress.ts:13`)
10. "Five trends, each with its number; a chart where a real series measures it." (`progress.ts:13`)
11. "Real series: the EIA's, and the warehouse's where the run holds them" (`progress.ts:13`)
12. "3 Capital" (`progress.ts:14`)
13. "Where money goes: programs, grants, loans, announced rounds." (`progress.ts:14`)
14. "Public sources, cited" (`progress.ts:14`)
15. "4 Policy" (`progress.ts:15`)
16. "The policy actions that bear on the niche." (`progress.ts:15`)
17. "The ERW's policy monitor" (`progress.ts:15`)
18. "5 Risks" (`progress.ts:16`)
19. "What could go wrong for the market, and what is not known." (`progress.ts:16`)
20. "Web sources, cited" (`progress.ts:16`)
21. "6 Incumbents" (`progress.ts:17`)
22. "The established companies the sources name, and their role." (`progress.ts:17`)
23. "Web sources, cited" (`progress.ts:17`)
24. "7 Timing" (`progress.ts:18`)
25. "Still being installed, or already deploying, with the evidence." (`progress.ts:18`)
26. "Web sources, cited" (`progress.ts:18`)
27. "Run a niche" (`page.tsx:211`)
28. Field label "Niche: one product or business, for one customer" (`site/lib/thesis/niche.ts:25`, drawn at `site/components/thesis/RunForm.tsx:87`)
29. [control] Text box, placeholder "For example: AI software that maps hidden geothermal resources" (`niche.ts:26`, drawn at `RunForm.tsx:88`; cut off in the box in the older picture, "...maps hidden geo")
30. [control] Chip "Geothermal mapping and sensing": fills the box, starts nothing (`niche.ts:30`, drawn at `RunForm.tsx:93`)
31. [control] Chip "Methane leak detection for oil and gas operators" (`niche.ts:30`)
32. [control] Chip "Interconnection study automation software" (`niche.ts:30`)
33. Field label "Stage" (`RunForm.tsx:96`)
34. [control] Text box, placeholder "Seed to Series B" (`RunForm.tsx:97`)
35. Field label "Geography" (`RunForm.tsx:99`)
36. [control] Text box, placeholder "United States" (`RunForm.tsx:100`)
37. [control] Button "Run"; "Sending" while the request goes (`RunForm.tsx:103`)
38. "This link starts up to 2 runs a day." (`RunForm.tsx:109`, the 2 from `site/lib/reviewer.ts:25`); once the database counts a reviewer's runs (migration 041), "2 of 2 runs left with this link." in its place (`RunForm.tsx:108`)
39. "A run takes about 3 to 5 minutes; the report opens here." (`RunForm.tsx:110`; the figures are typed here, not read from `progress.ts:32`)

- To the right of the form at 1280 px: nothing. The row is a grid of a 22 rem form and a wide second column (`page.tsx:209`); the second column holds only the cards and the internal Runs table (`page.tsx:214-222`), and a reviewer gets neither.
- No battery or storage chip stands on the first view (`niche.ts:28-30` records the one removed).

After a refused niche (not counted). A reviewer who types a sector, for example "geothermal", and presses Run:

40. "“geothermal” is a sector or a market topic, not a niche. Pick one of these, or write your own:" (`niche.ts:32`, drawn at `RunForm.tsx:115`)
41. [control] Three to five chips, each fills the box; Run must still be pressed (`RunForm.tsx:117`). The table holds 13 topics with 3 or 4 chips each, 51 chips in all (`niche.ts:91-118`); five defaults at `niche.ts:120-121`; an input outside the table gets chips from a small model call (`site/app/api/thesis/run/route.ts:59-60`).
42. Typing "storage", "battery" or "batteries" brings three storage chips: "Thermal energy storage for industrial heat", "Pumped storage hydro development", "Compressed air energy storage projects" (`niche.ts:100-101`). A buildings word brings "Thermal storage for commercial HVAC" among four (`niche.ts:114-115`). The old draft's lead still holds: not mended.

Other words the form can say to a reviewer (not counted):

43. "This link has started its 2 runs." with the Run button greyed, and still followed by "A run takes about 3 to 5 minutes; the report opens here." (`RunForm.tsx:107`, `:110`, `:103`): the words at the limit when the database counts.
44. "This review link has started its 2 Thesis runs for today; it can start more tomorrow." (`site/lib/reviewercap.ts:23`, sent at `route.ts:66`): the words at the limit by day.
45. "You have used the runs this link allows." and "Today's runs are used up." (`route.ts:33`, sent at `:72`)
46. "Describe the niche in a sentence." (`route.ts:33`); "The run could not be queued." (`RunForm.tsx:73`, `:75`); "This review link is not open in this browser." (`RunForm.tsx:59`)

While a run is under way (not counted). The address becomes `/thesis?run=<id>` (`RunForm.tsx:65`). Items 1 to 39 stay where they are; the run's part is drawn under the form (`page.tsx:225`):

47. The niche as typed, a heading (`page.tsx:88`)
48. "[stage], [geography] | Queued | requested 5 Dec 2026, 18:02 UTC", then "Running | requested ... | started ..." (`page.tsx:92-97`, words at `:34`)
49. A box: "Queued: the run is starting" (`site/components/thesis/RunWatch.tsx:52`), then one of "Reading the sources", "Writing the scope and the trends", "Drawing the trends' series", "Writing each trend's fact", "Writing capital, incumbents and risks", "Reading the policy monitor" (`progress.ts:23-28`), or "Running" (`progress.ts:67`)
50. "Just started." or "N minutes since Run." (`RunWatch.tsx:57`)
51. "A report takes about 3 to 5 minutes. You can leave this page and come back." (`RunWatch.tsx:58`)
52. The seven numbered stage names again, small, the current one filled (`RunWatch.tsx:62`)
53. If the run stops: "The run stopped." or "The run failed." (`page.tsx:102`) and one of the three sentences at `progress.ts:72-74`
54. If the run cannot be shown: "No run is held under this address." (`page.tsx:226`)

One finished report, the reviewer's own (not counted). Still under items 1 to 39:

55. The niche, a heading (`page.tsx:88`)
56. "[stage], [geography] | Done | requested [time] | finished [time] | report built [time]" (`page.tsx:92-97`): three times of day in one grey line
57. [control] 13 tabs in one row (`view.ts:11-15`, drawn at `Report.tsx:566-569`): "Scope and definitions", "Trends", "Capital", "Policy", "Risks", "Incumbents", "Timing", "References", "Company landscape", "Deal funnel", "Pipeline map", "Success stories", "Investors"
58. The open tab's name again as a heading, right under the lit tab (`Report.tsx:571`)
59. First screen, the Scope tab (`Report.tsx:182-209`): one paragraph of definition with small raised source numbers, each a link to its source (`Report.tsx:72-92`); then "In scope" (a list), "Sub-segments" (a table, heads "Sub-segment", "What it is"), "Value chain" ("Stage", "What it is"), "Definitions", "Out of scope" ("Niche", "Why")
60. Trends (`Report.tsx:214-242`): five numbered trends; each "Fact:" and a sentence with its sources; where a series was found, a caption, [control] a "Chart" and "Table" switch (`site/components/svgchart.tsx:77`), the chart, a source line ("Source: U.S. Energy Information Administration ([day]), [title].", `warehouse/thesis/run.py:1399`), and [control] a fold "The values" (`Report.tsx:232`); where none was found, the grey words "no real series: not drawn" (`Report.tsx:239`)
61. Capital: a sentence and a table, heads "Date", "Company", "Round", "Amount", "Investors" (`Report.tsx:399`)
62. Policy: a sentence and a table, heads "Date", "Agency", "Action", "Why" (`Report.tsx:464`). On a run started from this page the table is probably absent: see the note before the Cuts table.
63. Risks: a table, heads "Risk", "How", "Not known" (`Report.tsx:442`)
64. Incumbents: a sentence and a table, heads "Company", "Kind", "Measure", "Value", "As of" (`Report.tsx:422`)
65. Timing: one boxed word, "being installed", "deploying" or "not clear from the sources" (`Report.tsx:488`, values at `warehouse/thesis/run.py:983`), a paragraph, "Evidence" (a list)
66. References, the sources: a numbered list, each the source's id, its title as a link, and "read [day]" (`Report.tsx:496-511`)
67. The last five tabs, each the same greyed block: "Connect PitchBook or Harmonic to fill this" (`view.ts:171`, drawn at `Report.tsx:532`) over one empty table row with its column heads (`view.ts:173-181`). The hover says "The ERW does not search for companies. This tab is filled from a data provider's answer, pasted in the panel above." (`view.ts:172`); a reviewer has no panel above (`page.tsx:106`).

A card, for the day one returns (code only, nothing on screen): the niche in serif, "[n] of 5 trends drawn from a real series, [n] sources cited", "Run on 4 December 2026 on the warehouse machine, in [n] minutes for USD [n]" (`page.tsx:130-132`), under the heading "Finished reports" and the line "These reports were run on the warehouse machine, with its tables. A run from this page draws its trends from EIA series only." (`page.tsx:117-122`).

## After ten seconds

- Understood: this tool writes a market report on a narrow energy topic in a few minutes. The title and its line say so.
- Not understood: what a report looks like, or whether it is any good. There is no example on the page any more. The seven boxes describe the machine, in the word "run", before a reviewer has seen one result, and the right two thirds of the form's row are blank at 1280 px.
- What the page wants first: press Run. That is a wait of 3 to 5 minutes, one of 2 tries, and the progress box and the report then open under the form, below the first screen (the form's box ends near 850 px in the older 1280 px picture). A reviewer who presses Run and sees the same form may think nothing happened.

## Cuts

Four faults nobody meant, found on the way; each has its row below:

- **A landed mend is off the screen.** Hostile read T8 was mended by the line at `page.tsx:119-122`, which sits inside the cards block. With the showcase empty the line is not drawn, and the header again promises "the warehouse's own series" to a reviewer whose run holds no warehouse table (`.github/workflows/thesis.yml:71-72`). FT1, FT2.
- **A storage chip costs a run and shows nothing.** While migration 041 is not applied, a reviewer's run whose niche names "storage" or "battery" is not shown to that reviewer (`site/lib/thesis/access.ts:49`, `:60`): the page answers "No run is held under this address." (`page.tsx:226`). The form itself offers four such chips, and any typed battery niche that names a product passes the gate. With 041 applied the reviewer instead reads a storage report, against the ruling. FT4, FT5.
- **The Policy tab of a run from this page.** Traced in source, not run: the runner reads policy actions from `warehouse/output/policy_actions.csv` and gets nothing when the file is absent (`warehouse/thesis/build.py:853-856`); that file is not in git, and the job checks out git and restores no table (`.github/workflows/thesis.yml:58-100`). So a reviewer's Policy tab holds one sentence and no table, under a strip that says "The ERW's policy monitor". FT3.
- **No way back to a run.** "You can leave this page and come back", but a reviewer's page lists no run; the address is the only way (`access.ts:53`). FT6.

Sure cuts first. Dropped from the old draft, with the reason: its T11 ("Run" to "Write the report") and T13 ("runs" to "reports"), because the start page tells a reviewer "Press Run; a run takes some minutes." (`site/lib/start.ts:38`); its T14 to T17, because the cards are gone.

| id | file:line | current string | fault | replacement or "cut" |
|---|---|---|---|---|
| FT1 | `site/app/thesis/page.tsx:202` | "A market report on one energy niche, from cited sources and the warehouse&apos;s own series, in about {EXPECT_MIN.low} to {EXPECT_MIN.high} minutes." | jargon ("the warehouse's own series"), too long; and a reviewer's run draws none of the warehouse's series | "A cited market report on one energy niche, in about {EXPECT_MIN.low} to {EXPECT_MIN.high} minutes." |
| FT2 | `site/lib/thesis/progress.ts:13` | "Real series: the EIA's, and the warehouse's where the run holds them" | jargon, too long | "EIA data, and ERW data where a report has them" |
| FT3 | `site/lib/thesis/progress.ts:15` | "The ERW's policy monitor" | jargon (names a tool a reviewer cannot open; a run from this page reads none of it) | "ERW policy records, where a report has them" |
| FT4 | `site/lib/thesis/niche.ts:101` and `:115`, drawn at `site/components/thesis/RunForm.tsx:117` | "Thermal energy storage for industrial heat", "Pumped storage hydro development", "Compressed air energy storage projects"; "Thermal storage for commercial HVAC" | leads nowhere (storage is out of a reviewer's view; the run is spent and not shown) | for a reviewer, drop every chip that matches `/batter\|storage/i` (the pattern of `site/lib/thesis/access.ts:49`) where the chips are set, `RunForm.tsx:50` and `:70`, and fill to three from `DEFAULT_SUGGESTIONS` (`niche.ts:120-121`, none names storage). Leave the table: `site/scripts/test-thesis-niche.mjs:71` pins its topic ids |
| FT5 | `site/components/thesis/RunForm.tsx:46-53` and `site/app/api/thesis/run/route.ts:62-66` | no string: a reviewer's typed niche that names a battery or storage is sent and counted | leads nowhere | for a reviewer whose niche matches the same pattern, send nothing and say: "Battery and storage niches are not open with this link. Try another niche." (in the form through `setSaid`; in the route before `reviewerCap`, so no run is counted). The sentence is new: Samuel may want other words |
| FT6 | `site/components/thesis/RunWatch.tsx:58` | "You can leave this page and come back." | leads nowhere | "Keep this page's address: the report opens at it." The fuller mend is a list of the reviewer's own runs: `listBy` is written and unused (`site/lib/thesis/server.ts:49`, needs migration 041) |
| FT7 | `site/app/thesis/page.tsx:207` and `:225-227` | the seven-box strip and the form stay above an open run; the progress box and the report come last | repeat (the progress box draws the seven again, `RunWatch.tsx:62`; the tabs name them, `view.ts:11-13`) | when `choice.run` is set: no strip (`{choice.run ? null : <HowItWorks />}`), and the run's part (`:225-227`) drawn before the form's row (`:209`) |
| FT8 | `site/app/thesis/page.tsx:94-96` | "{STATUS[status] ?? status} \| requested {...}", " \| finished {...}", " \| report built {...}" | two counts of one thing (finished and built are one moment to a reader), process word | once `finished_at` is held: "Done \| finished [time]" only; "requested" and "started" only while the run is not finished; cut " \| report built ..." (`:96`) |
| FT9 | `site/components/thesis/RunForm.tsx:110` | "A run takes about 3 to 5 minutes; the report opens here." | repeat (of `page.tsx:202`, with the figures typed a second time); leads nowhere at the limit, where it follows "This link has started its 2 runs." | "A run takes about {EXPECT_MIN.low} to {EXPECT_MIN.high} minutes; the report opens here.", read from `progress.ts:32` and drawn only while `!closed` |
| FT10 | `site/lib/thesis/progress.ts:12`, `:16`, `:17`, `:18` | "Web sources, cited" (four times) | repeat | cut the four (`reads: ""`) and guard the line at `site/components/thesis/HowItWorks.tsx:30`: `{s.reads ? <p ...>{s.reads}</p> : null}`. "Public sources, cited" at `:14` stays |
| FT11 | `site/lib/thesis/progress.ts:13` | "Five trends, each with its number; a chart where a real series measures it." | jargon ("a real series measures it") | "Five trends, each with a number, charted where data exist." |
| FT12 | `site/lib/thesis/progress.ts:18` | "Still being installed, or already deploying, with the evidence." | jargon (the two halves read as one thing) | "Still in pilots, or already deploying at scale, with the evidence." (the writer's own brief, `warehouse/thesis/run.py:1005-1006`) |
| FT13 | `site/components/thesis/HowItWorks.tsx:10` (and the label at `:9`) | "How a run works" | jargon (the seven are the report's parts, not steps of a machine) | "What a report covers" |
| FT14 | `site/app/thesis/page.tsx:211` (and the label "Ask for a run" at `:210`) | "Run a niche" | jargon | "Ask for a report" |
| FT15 | `site/lib/thesis/progress.ts:73` and `:74` | "The run did not start: the job that runs it was not picked up. Nothing was spent. Start it again." and "The run stopped without finishing: its job ended before the report was written. Nothing partial is shown. Start it again." | process word ("the job", "picked up", "spent") | "The run did not start. Start it again." and "The run stopped before the report was written. Start it again." |
| FT16 | `site/lib/thesis/view.ts:172` | "The ERW does not search for companies. This tab is filled from a data provider's answer, pasted in the panel above." | leads nowhere (a reviewer has no panel, `page.tsx:106`) | "The ERW does not search for companies. A data provider's answer fills this tab." |
| FT17 | `site/app/thesis/page.tsx:209` | the form's row: a 22 rem form and an empty second column | leads nowhere (blank space where the reports were) | when the viewer is not internal and `SHOWCASE` is empty, no grid: the form alone, `max-w-[36rem]` |
| FT18 | `site/components/thesis/Report.tsx:571` | the open tab's name as a heading, for example "Scope and definitions" | repeat (the lit tab right above says it) | keep the heading for screen readers: add `sr-only` |
| FT19 | `site/components/thesis/Report.tsx:488` | the boxed word "being installed" (from `warehouse/thesis/run.py:983`) | jargon | draw "being installed" as "still in pilots" and "deploying" as "deploying at scale"; the stored word stays |
| FT20 | `site/components/thesis/Report.tsx:232` | "The values" (a fold under each chart) | repeat (the chart's own "Table" button shows the same numbers, `site/components/svgchart.tsx:77`) | cut the fold. Unsure: the fold shows every row as published, the button only the rows read as numbers; keep the fold if the two can differ |
| FT21 | `site/app/thesis/page.tsx:131` and `:132` (not on screen while the showcase is empty) | "{c.drawn} of 5 trends drawn from a real series, {c.sources} sources cited" and "Run on 4 December 2026 on the warehouse machine, in {c.minutes} minutes for USD {c.usd.toFixed(2)}" | jargon; process word (a cost, a machine); repeat ("on the warehouse machine" is in the line at `:120`); and the typed date will be wrong for any later run | before a report is listed again: "{c.drawn} charts from published data, {c.sources} sources cited" and "Written in {c.minutes} minutes", with the day read from the run |
| FT22 | `site/lib/thesis/niche.ts:25` | "Niche: one product or business, for one customer" | jargon (the plain sentence exists at `:27` and is hidden) | For Samuel's ruling, the form's words are his (`niche.ts:23`): "What a startup sells, and to whom". The start page's "Under Niche" (`site/lib/start.ts:38`) changes with it; pinned at `site/scripts/test-thesis-niche.mjs:27` |
| FT23 | `site/lib/thesis/niche.ts:26` | "For example: AI software that maps hidden geothermal resources" | too long (cut off in the box), repeat (of the first chip) | For Samuel's ruling (`niche.ts:23`): "For example: methane leak detection"; pinned at `site/scripts/test-thesis-niche.mjs:28` |
| FT24 | `site/lib/thesis/view.ts:14-15` and `:171` | the tabs "Company landscape", "Deal funnel", "Pipeline map", "Success stories", "Investors", each holding "Connect PitchBook or Harmonic to fill this" | leads nowhere (5 of 13 tabs ask a reviewer to do what a reviewer cannot) | For Samuel's ruling, the greyed tabs are his of 8 October 2026 (`view.ts:6-8`): for a reviewer draw the first eight tabs only (pass the viewer to `ReportTabs` at `page.tsx:107`, leave out `CONNECTOR_IDS`, `view.ts:170`) |
| FT25 | `site/lib/thesis/showcase.ts:26-27` | the empty list: no finished report on the page | leads nowhere (the only way to see a report is a 3 to 5 minute wait) | For Samuel's ruling (his word at `showcase.ts:20-23`): list one report as soon as a new run has been read end to end; until then FT17 |

## Batteries, storage, games, held grids, seller

- First view (items 1 to 39): none found. Searched `page.tsx`, the seven files of `site/components/thesis/`, the eleven of `site/lib/thesis/` and `route.ts` for batter, storage, game, play, seller, pjm, miso, nyiso, isone.
- Storage chips, one step in: `site/lib/thesis/niche.ts:101` (three chips, on "storage", "battery" or "batteries") and `niche.ts:115` (one chip of four, on a buildings word). FT4.
- A typed battery or storage niche: nothing in the form or the route refuses it for a reviewer (`RunForm.tsx:46-53`, `route.ts:56-66`); the only test is on reading the run afterwards (`site/lib/thesis/access.ts:49`, `:60`). FT5.
- The gate's model call may write a chip that names batteries for an input outside the table; its brief names "batteries" as a family that is too wide (`niche.ts:168`) and nothing strips such a chip (`niche.ts:183-195`). FT4's filter at `RunForm.tsx:70` covers it.
- Inside a report: the text is written per run and is not in the repository. Nothing in the renderer (`Report.tsx`) or in the runner (`warehouse/thesis/run.py`, `series.py`, `build.py`, searched for pjm, nyiso, held, batter, storage) keeps a held grid's name with a figure, or a battery, out of a report's sentences; the older builder's own example and brief name batteries (`warehouse/thesis/build.py:7`, `:909`). A run on the third chip, "Interconnection study automation software", may well cite a held grid's queue from a web page. Not checkable from source.
- The chart colour list holds the token name `fuel-storage` (`site/components/thesis/ThesisCharts.tsx:14`): a colour, not a word on screen.
- Games and the seller tool: none found. The Method note (`docs/methods/thesis.md`) was searched for the same words: no match, and it holds no markdown link.
- A dead report on batteries stays in the repository, not on the site: `docs/thesis/grid-scale-battery-storage-software-for-merchant-operators.xlsx`.

## Count

- Before, the first view: 39 (31 strings, 8 controls).
- After the sure cuts: 35 (27 strings, 8 controls). FT10 takes four lines; the others reword, move or hide in place.
- An open report adds 16 above its body (the niche, the status line, 13 tabs, the tab's heading). After FT18: 15. With Samuel's yes on FT24: 10.
- If the brand read's Thesis change 1 also lands (the heading and the seven boxes as one line), the first view holds 18.

## Already found elsewhere, not repeated

- Hostile read T1 to T7 and T9 to T16: faults inside the five reports. Each is marked mended for the next runs in `docs/state/landing_request_window2.md` (T7 in part), and all five reports are off the page. T8 is marked mended; its line is off the screen with the cards, and FT1 and FT2 carry what is left of it.
- Hostile read M8, open for Samuel: the Method note reads as a work log (eight session numbers; `docs/methods/thesis.md:5` says "The tool is internal."). P4, P9, P11: privacy and terms on Thesis.
- Brand read Thesis 1 (the seven boxes as one line), 2 (the cards as a ruled list) and 3 (the chips as links in one line): open; W4 is in the source (`page.tsx:130`, the card title at `text-xl`).
- The review page's question 4 (`docs/reviews/scv-2026-12-04.md:10`): 2 runs a day or 2 over the review, migration 041. It decides which of items 38, 43 and 44 a reviewer reads.

## Not read

- Any stored report. The reports are rows of `thesis_runs`; no database was asked. The report above is the renderer's and the runner's shape; no title, sentence or source of a real report was read.
- Whether migration 041 is applied. The review page's default says no; then item 38 reads "2 runs a day" and the storage dead end of FT4 holds.
- The Policy fault and the place of the progress box were traced in source. No build, no browser, no run: heights are from the older 1280 px picture.
- `PitchbookPanel.tsx`, `ProviderBlock.tsx`, `site/lib/thesis/providers.ts`, `pitchbook.ts` and the two other routes under `site/app/api/thesis/`: internal view only, not opened.
- The pictures `window2-shots/thesis-390.png` and `brand-read/thesis-1280.png`: not opened; both are older than the empty showcase.
- The Method note beyond its first lines and two searches. `docs/voice.md` was not read.
- Test pins: found for FT4, FT22 and FT23 only; the other rows' strings were searched in the Thesis scripts of `site/scripts/` and no pin was found, but `tests/` was not searched row by row.

## Challenge

Second reader, 5 December 2026. Each row's file and line were opened at `58021db8e`; the claims on the showcase, the T8 line, the storage chips, migration 041 and the Policy tab were traced in the source (`page.tsx`, `showcase.ts`, `access.ts`, `route.ts`, `niche.ts`, `server.ts`, `site/lib/supabase.ts:426`, `thesis.yml`, `warehouse/thesis/build.py:853-856`, `run.py:1186-1196`, `series.py:569-580`, migration 041's file, `git ls-files warehouse/output`). `tests/` and `site/scripts/` were searched for every quoted string. Nothing was built, run or asked of a database.

What the traces say, before the rows:

- The showcase: confirmed. `SHOWCASE` is an empty list on purpose (`site/lib/thesis/showcase.ts:26-27`, Samuel's word at `:20-23`; the hostile read's faults took the five reports off, `:16-23`). `Cards` returns nothing (`page.tsx:114`), so a reviewer's second column is an empty `div` (`page.tsx:214-222`). `site/app/thesis/` holds `page.tsx` alone and `site/data/` holds no Thesis file.
- T8's line: confirmed. It stands after the `return null` (`page.tsx:119-122` against `:114`), so it is not drawn, and `page.tsx:202` promises the warehouse's series. The job holds no series table: the only tracked files under `warehouse/output` are logs, two news tables and six entity tables, none a series table, and `series.py:569-580` then offers the outside series alone (`THESIS_CATALOG_FILE` is not set in `thesis.yml`).
- A storage chip: confirmed for the case of 041 not applied. The chip passes the gate as curated (`niche.ts:141`, `:153`), the day's cap counts it (`route.ts:65`), `thesis_submit_by` answers 404 and the run is queued plainly (`route.ts:74-82`), then `runBy` answers 404, `by` is undefined and the pattern refuses the read (`page.tsx:181-182`, `access.ts:60`): "No run is held under this address." from the first second, with no progress box. With 041 applied the pattern is never consulted (`access.ts:58`) and the reviewer reads the storage report.
- Whether 041 is applied: the source cannot say. The repository keeps no record of applied migrations (`warehouse/supabase/apply.py` only prints). The notes of 4 December say not applied (`docs/reviews/scv-2026-12-04.md:10`, `docs/state/note_2026-12-04_data_c800.md:13`). The two questions put to Samuel carry opposite defaults: no at `scv-2026-12-04.md:10`, yes at `docs/reviews/scv-2026-12-04/window2.md:250-251`. One more consequence, not in the first read: a run started before 041 is applied has no label, so applying it mid-review hides that run from the reviewer who started it (`access.ts:58`, `page.tsx:181`).
- The Policy tab: confirmed. `policy_actions.csv` is not tracked, the job restores no table, `policy_candidates` returns nothing (`build.py:853-856`), the "policy pick" stage is skipped (`run.py:1190`) and the tab holds the writer's one sentence, drawn with no source number (`Report.tsx:462`), or "Nothing was found for this tab in this run." (`Report.tsx:457`). The showcase's reports held 39 policy rows (hostile read T16); a reviewer's holds none.

The rows:

- FT1: change. Line and quote right; no pin. "A cited market report" can read as a report others cite, and the start page already has the plain form (`site/lib/start.ts:37`). Wording: "A market report on one energy niche, from cited sources, in about {EXPECT_MIN.low} to {EXPECT_MIN.high} minutes."
- FT2: change. Line and quote right; no pin. The replacement keeps the promise the fault is about: no report a reviewer can read holds ERW data while the showcase is empty. Wording: "EIA data". When a report is listed again the cards' line (`page.tsx:119-122`) says where those ran; `tests/test_session12405_window2.py:261` pins that line and it stays.
- FT3: change. Line and quote right; no pin. Same fault as FT2: on a run from this page the tab is one sentence written from the web research (`run.py:1004`, `:985`). Wording: "Web sources" (not "cited": the sentence carries no source number). The fuller mend is the job reading the table, which is a change to `thesis.yml` and not a cut. The progress words "Reading the policy monitor" (`progress.ts:28`) are never reached on such a run.
- FT4: change. Lines right (`niche.ts:101`, `:115`; 51 chips counted). Two corrections. The form cannot read the pattern where it is: `access.ts:12` is server-only and `RunForm.tsx` is a client file, so move the pattern to `niche.ts` and let `access.ts:49` read it from there. And with FT5 placed first (below), the storage topic's own chips are never drawn for a reviewer, so the filter at `RunForm.tsx:70` and `:50` only takes "Thermal storage for commercial HVAC" (three of four left) and a model's chips; fill from `DEFAULT_SUGGESTIONS` only when fewer than three are left. Pins that hold: `site/scripts/test-thesis-niche.mjs:71`, `:76`, `:95` (the table stays). `site/scripts/test-thesis-progress.mjs:66-69` bars only "batter" and "long-duration storage": add the pattern there.
- FT5: change. The fault is real: "batteries for utilities" and "storage for data centers" pass the gate (`site/scripts/test-thesis-niche.mjs:57-58`). The sentence's facts hold (`site/lib/reviewer.ts:16-17`; "with this link" is the form's own phrase, `RunForm.tsx:108`), and it is still Samuel's to word. Corrected places: in the form, before the gate block at `RunForm.tsx:46`, so a typed "battery storage" gets the sentence and not the storage chips; in the route, right after the length test at `route.ts:53`, before `judge` at `:59` (no model call) and before `reviewerCap` at `:65` (no run counted). The route's answer must not carry `refused: true`, or the form draws it as a refusal with chips (`RunForm.tsx:69-71`); a plain `{ ok: false, reason }` reaches `setSaid` at `:73`. Use the one pattern of FT4, since it is the one that hides the run. Strings that must stay as they are: `site/scripts/test-thesis-progress.mjs:83-88`, `tests/test_session12405_window2.py:119`.
- FT6: change. Line and quote right; no pin; `listBy` is unused (`site/lib/thesis/server.ts:49`). The replacement drops the true and needed claim that the reader may leave. Wording: "You can leave this page and come back to its address."
- FT7: keep. Lines right. It changes the internal view too (the Runs table then follows the report); `tests/test_session12405_window2.py:116` pins `{internal ? (` and holds. `site/scripts/check-thesis.mjs:118` wants the form kept under a missing run, and it is.
- FT8: change. Lines right; no pin. Do it for a reviewer only (`viewer` is in scope at `page.tsx:81`): the internal line's requested, finished and built times are how the owner reads a run's wait and length.
- FT9: change. Line and quote right; no pin; `progress.ts` is pure and `RunWatch.tsx:13` already reads `EXPECT_MIN` in a client file. Once FT7 puts the run above the form, "here" is wrong. Wording: "A run takes about {EXPECT_MIN.low} to {EXPECT_MIN.high} minutes; the report opens on this page.", drawn only while `!closed`.
- FT10: keep. Four lines right, and the guard at `HowItWorks.tsx:30` is needed. One note for Samuel: chain 805's prompt asked for the kind of source on each stage (`queue/done/805-night-4-december-window2-thesis-ask-about.md:54`); FT1's "from cited sources" says it once. Pin: `site/scripts/test-thesis-progress.mjs:25` holds the ids only.
- FT11: keep. Line and quote right; no pin.
- FT12: keep, with FT19 in the same sitting, or the strip and the Timing tab name one thing in two ways. The words are the writer's brief (`warehouse/thesis/run.py:1005-1006`) and agree with the method note's gloss (`docs/methods/thesis.md:21`). No comment near the line names the owner's word.
- FT13: keep. `HowItWorks.tsx:10` and `:9` right; the words are window 2's (`docs/reviews/scv-2026-12-04/window2.md:24`), not the owner's. No pin.
- FT14: keep. `page.tsx:211` and `:210` right; window 2's words (`window2.md:25`). The button stays "Run" (`tests/test_session12211_start.py:117`, `site/scripts/check-thesis.mjs:104`). No pin on the heading.
- FT15: keep. Lines and quotes right. Pinned, and the first read missed it: `site/scripts/test-thesis-progress.mjs:49` and `:52` assert "Nothing was spent", run by `tests/test_session12405_window2.py:121-127`; change both lines in the same sitting. The cut is also right on the facts: for a reviewer something was spent, since the day's cap counts a run before it is queued (`route.ts:65`) and migration 041 counts every run that did not fail.
- FT16: keep. Line and quote right; no pin. It is a hover, but it says a thing that is false for a reviewer.
- FT17: keep. Line right; `tests/test_session12405_window2.py:116` holds.
- FT18: keep. Line right; no pin (`site/scripts/check-thesis.mjs:203` reads `data-thesis-tab`).
- FT19: keep, with FT12. Keep the stored word in `data-timing`. Pins: `tests/test_session169.py:271`, `:366` hold (the stored word); `site/scripts/check-thesis.mjs:507` reads the drawn word and must change.
- FT20: drop. The two tables differ: the fold holds every row and column as published; the chart's Table holds only the rows read as numbers and the drawn columns (`site/lib/thesis/view.ts:94-101`, `site/components/svgchart.tsx:219-223`). The chart's own label points at the fold, "the table below holds the same numbers" (`site/components/thesis/ThesisCharts.tsx:20`), and the fold is shut, so it costs one line.
- FT21: drop from this sitting. Nothing is drawn while the list is empty; it belongs with FT25. Then: the type holds no day (`showcase.ts:24`), so read it from the run's id; the dollars are a figure an investor may want and are Samuel's to cut. Pins then: `tests/test_session12405_window2.py:163`, `site/scripts/test-thesis-progress.mjs:76`.
- FT22: drop from the cuts; a question for Samuel (`niche.ts:23`). Pins: `site/scripts/test-thesis-niche.mjs:27`, and `tests/test_session12211_start.py:116`, which wants the label to begin "Niche:" as the start page's step does (`site/lib/start.ts:38`).
- FT23: drop from the cuts; a question for Samuel. The replacement trades the repeat of the first chip for a repeat of the second and names no customer. Pins: `site/scripts/test-thesis-niche.mjs:24`, `:28`, `:45`.
- FT24: drop from the cuts; a question for Samuel (`view.ts:6-8`). With his yes, an address that names a left-out tab must fall back to the first (`view.ts:32`). `site/scripts/test-thesis-pitchbook.mjs:154` pins the 13 labels and holds if `TABS` stays whole.
- FT25: drop from the cuts; a question for Samuel (`showcase.ts:20-23`).

The "Batteries, storage, games, held grids, seller" section: every line it names was opened and is right, with one claim wrong. Item 42 and that section say that typing "storage" or "battery" brings the three storage chips: both words have 7 letters, the box needs 8 (`RunForm.tsx:88`, `:46`; `route.ts:53`), so the browser's own length message answers and the gate is never asked. "batteries", "battery storage" and "energy storage" do bring them. Added:

- The pattern hides more than batteries: a typed "CO2 storage monitoring software" or a gas or hydrogen storage niche passes the gate and is hidden the same way (`access.ts:49`). FT5 must refuse on the same pattern.
- No test bars a storage chip: `site/scripts/test-thesis-progress.mjs:66-69` reads "batter" and "long-duration storage" only.
- `docs/methods/thesis.md` holds none of the words (searched: 0 lines). `docs/thesis/grid-scale-battery-storage-software-for-merchant-operators.xlsx` exists and was not opened.
- Not opened by me: `build.py` and `series.py` beyond the lines named above; the claim that nothing in the runner keeps a battery or a held grid's figure out of a report's sentences was checked in `run.py` only (one match, a storage bucket at `:1640`).

Other lines of the first read found wrong: "Test pins: found for FT4, FT22 and FT23 only" (FT15 and FT19 are pinned, FT22 twice); "The review page's default says no" (the second question on 041 defaults yes); FT5's route place (`:62-66` is after the model call at `:59`).

### After the challenge

- Kept 11 (FT7, FT10, FT11, FT12, FT13, FT14, FT15, FT16, FT17, FT18, FT19), changed 8 (FT1, FT2, FT3, FT4, FT5, FT6, FT8, FT9), dropped 6 (FT20, FT21 and, as questions for Samuel, FT22, FT23, FT24, FT25).
- On screen after, the first view: 35 of 39 (27 strings, 8 controls), as the first reader counted: FT10 takes four lines, the rest reword or move. An open report: 15 above its body after FT18, of 16; 10 only with Samuel's yes on FT24.
- Tests that must change in the same sitting: `site/scripts/test-thesis-progress.mjs:49` and `:52` (FT15), and `:66-69` to hold FT4 and FT5; `site/scripts/check-thesis.mjs:507` (FT19; a browser check no test runs, already behind at `:276`). Pins that must still hold after the edits: `tests/test_session12405_window2.py:116`, `:119`, `:163`, `:261`; `tests/test_session12211_start.py:116-117`; `site/scripts/test-thesis-progress.mjs:83-88`; `site/scripts/test-thesis-niche.mjs:71`, `:76`, `:95`.

### This page's three cuts that matter most

- site/components/thesis/RunForm.tsx:46 and site/app/api/thesis/run/route.ts:53: no string, a reviewer's battery or storage niche is sent, counted and then answered "No run is held under this address." -> "Battery and storage niches are not open with this link. Try another niche.", said before the gate and before the cap counts, with the storage chips filtered out for a reviewer (one of a reviewer's 2 runs is spent on a report the page will not show)
- site/app/thesis/page.tsx:202: "A market report on one energy niche, from cited sources and the warehouse's own series, in about 3 to 5 minutes." -> "A market report on one energy niche, from cited sources, in about 3 to 5 minutes." (a run from this page draws none of the warehouse's series; with it, site/lib/thesis/progress.ts:13 -> "EIA data" and :15 -> "Web sources")
- site/app/thesis/page.tsx:207 and :225-227: the seven-box strip and the form stay above an open run -> no strip while a run is open, and the run's part drawn before the form's row (after Run the progress box and the report open below the first screen, so the page looks unchanged)
