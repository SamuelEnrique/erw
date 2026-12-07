# Go or no go: the reviewer pages, 6 December 2026, 20:30 PST

For Samuel. Every page a reviewer link opens, read as a reviewer on production through reviewer-2's link (testing), at 1280 and 390 px, after the last landing of the night (L38, `171e5dd52`, deployed 17:46 PST). Session 14100.

## In short

- **Go.** Every reviewer page opens and passes. Every link and control leads to a page a reviewer can open. No held figure and no battery tool appears. Nothing runs off the side at 390 px.
- **Your three rulings are live.** Thesis Run is off: one line says why, and the server refuses a run with a 403. All grids shows 19 priced rows, then one "license needed" row a grid. The menu fits two lines at 390 px.
- **Open, for you:**
  - Thesis Builder shows no finished report. Window 2's second readers judged every report of today below your bar: the best scored 6 of 10, and the bar is 7.
  - ERCOT's figures on Datacenters stop at October: ERCOT's zone prices end on 29 November.
- Your links: both tokens are in `scv-private\reviewer-links.txt`. Send reviewer-1 to the committee and keep reviewer-2 for testing. Both close on 20 December (UTC).

## The pages

| Page | 1280 px | 390 px | Result | Still open |
|---|---|---|---|---|
| `/start` | ![](scv-go/start_1280.jpg) | ![](scv-go/start_390.jpg) | Pass. The box answers for each grid at 100 MW: ERCOT 34.07, CAISO 29.39, SPP 31.92 USD/MWh. The limits line names Ask only (15 questions a day). | None |
| `/grid`, Now | ![](scv-go/grid_grid_ercot_view_now_1280.jpg) | ![](scv-go/grid_grid_ercot_view_now_390.jpg) | Pass. ERCOT, CAISO, SPP and the Lower 48; every control used once. | None |
| `/grid`, Network | ![](scv-go/grid_grid_ercot_view_network_1280.jpg) | ![](scv-go/grid_grid_ercot_view_network_390.jpg) | Pass. A held grid's node no longer writes its name into the address. | None |
| `/grid`, Mix | ![](scv-go/grid_grid_caiso_view_mix_1280.jpg) | ![](scv-go/grid_grid_caiso_view_mix_390.jpg) | Pass | The held grids' EIA rows stay in "as a table", by your 4 December ruling |
| `/grid`, Clean | ![](scv-go/grid_grid_spp_view_clean_1280.jpg) | ![](scv-go/grid_grid_spp_view_clean_390.jpg) | Pass | None |
| `/grid`, Exchange | ![](scv-go/grid_grid_us48_view_exchange_1280.jpg) | ![](scv-go/grid_grid_us48_view_exchange_390.jpg) | Pass | None |
| `/cost-of-power` (Datacenters) | ![](scv-go/cost_of_power_1280.jpg) | ![](scv-go/cost_of_power_390.jpg) | Pass. The three CSV links that answered 404 are now drawn for the internal view only. | ERCOT's window is Nov 2025 to Oct 2026, a month behind CAISO and SPP (data, below) |
| `/cost-of-power?view=allgrids` | ![](scv-go/cost_of_power_view_allgrids_1280.jpg) | ![](scv-go/cost_of_power_view_allgrids_390.jpg) | Pass. 23 rows, 48 before tonight: 19 priced, then ISO-NE, MISO, NYISO and PJM, one row each. The held grids' filter boxes are gone. | MISO's hover still gives its own reason (terms in review) |
| `/ask` | ![](scv-go/ask_1280.jpg) | ![](scv-go/ask_390.jpg) | Pass. Two investor starters lead. A live question on production (window 2, USD 0.17) was answered right from `interconnection_durations_summary`: median wait 37.85 months in 2015, 65.3 in 2025. | The chart under that answer draws project counts, not the months |
| `/research` | ![](scv-go/research_1280.jpg) | ![](scv-go/research_390.jpg) | Pass. Both siting cards are named Datacenters and were rebuilt today; their figures did not move. | Their ERCOT figures wait on the same zone prices |
| `/thesis` | ![](scv-go/thesis_1280.jpg) | ![](scv-go/thesis_390.jpg) | Pass on your ruling. The form is shown with Run off and the line "Live runs are off for this preview: each run calls a paid model." A run request gets a 403 with the same words. | **No finished report is shown**: none of today's reached your bar. You asked for three cards. |
| `/about` | ![](scv-go/about_1280.jpg) | ![](scv-go/about_390.jpg) | Pass | It links the IRW's GitHub (`ben-domingue/irw`), the warehouse the ERW is modeled on; no link to the ERW's own repository |
| `/data` and the method notes | ![](scv-go/data_1280.jpg) | ![](scv-go/data_390.jpg) | Pass. 66 pages and 872 links read. | The note `price_board_v4` carries NYISO and ISO-NE as names, hidden, in its page data. The same note shows held-grid names 31 times (no figure). Left as it is. |
| `/terms` | ![](scv-go/terms_1280.jpg) | ![](scv-go/terms_390.jpg) | Pass. The four source rows that linked missing notes are now plain text. | None |
| `/privacy` | ![](scv-go/privacy_1280.jpg) | ![](scv-go/privacy_390.jpg) | Pass | Its words are yours; nothing changed |

## How it was checked

- **Pages:** 66 pages at each width, read as a reviewer with the link's cookie. Every internal link (872) was fetched as a reviewer, and none led to the in-review page. Shut addresses answer the in-review page or 404 (`runs/c800/s141/walk.mjs`).
- **Controls:** every button, tab, fold and select on 13 pages, at both widths (up to 40 a page), used once each: 0 faults, 0 page errors (`controls.mjs`).
- **Payload:** the reviewer payload scan, read from production. It found no battery figure and no held figure, only the two hidden names above.
- **Ask:** no question was sent from this window (no model spend here). Window 2 asked one.
- **Rechecked at 20:30 PST (04:30 UTC):** the walk at 1280 px again opened 66 pages and 872 links, with 0 console errors. The one flag is `/demos/battery`, which has been a public demo page since 30 November.

## Landed tonight (each gated in full; snapshot of the 29 live pages before and after: 0 differences each)

- **L35** (`d149eaf58`): `/start` promises no Thesis runs. The menu fits two lines at 390 px.
- **L36** (`dbae7db6d`): All grids, one held row a grid. The link audit's mends. The siting cards. Window 2's rows 53 (Terms links) and 54 (Ask starters).
- **L37** (`aa56b5749`): Thesis with Run off and no report listed (row 55). `/start`'s Thesis steps follow what is shown.
- **L38** (`171e5dd52`): Thesis's line names the paid model (row 56).

## Still open

1. **Thesis: no report shown.** Window 2 assembled the nuclear report again under mended checks; fresh second readers gave it 6 of 10 twice. The fault left is in the data: the fleet table counts Palisades in 2026, 95 reactors against EIA's 94. Mending it needs a model call, and window 2's USD 20 was spent. To show it anyway: one line in `site/lib/thesis/showcase.ts`, and a landing after the freeze on your word.
2. **ERCOT's zone prices stop at 29 November,** so Datacenters' ERCOT window is a month behind CAISO and SPP. This is not a code fault.
   - ERCOT posts the zone workbooks once a week, on Sundays. Today's was posted at about 14:00 UTC.
   - The data machine's daily runs of 5 and 6 December were both closed at the step `dm_predict_ahead`, before the zone refresh and the page builder ran. Task result 0xC000013A, a console close; the cause of the close is not found.
   - The `dm_datacenter_page` TypeError in the log is from 4 December. It was mended on 5 December.
   - I did not refresh by hand: main on the data machine holds the dead run's files.
   - The 17:00 UTC run on 7 December refreshes both by itself if it gets past `dm_predict_ahead`. The freeze allows it, as a data refresh.
   - The by-hand commands are in the session 14100 report.
   - A lasting mend for your ruling: keep the load zones the daily ERCOT reports already carry. That is a table change.
3. **Model spend:** window 2 spent USD 19.60 of the 20 its word allowed. This window spent none.
