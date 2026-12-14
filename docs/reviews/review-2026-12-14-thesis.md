# Thesis Builder, 14 December 2026: the niche fits the warehouse first (chain 905, window 2)

Internal. For Samuel. Short bullets; each line says where the detail is. No report has cleared yet (this page is updated as each try is judged). Two niches closed after three tries each: battery storage in ERCOT and time to connect. Curtailment, the next by rank when it was taken, is on its tries.

## What changed

- The fit check runs before the writer, with no model call (`warehouse/thesis/fit.py`). For a niche it lists the warehouse series that measure the niche's own question. With fewer than two, the run is refused by name, before any paid call, and the refusal says what is held nearest.
- Example, run for real: "Datacenter time to power" refused in 6 s, USD 0: "the warehouse holds 0 current series that measure its own question (How many months does a data center wait from its request for power to its connection?) ... Held nearest: large loads with ERCOT's approval to energize; median months from interconnection request to operation (power plants', not loads')." (`runs/c905/refuse_dc.out`)
- A niche that fits has its own series offered first, each marked with its measure, and the writer is told which to put the first trends on. At assembly a trend on a neighbour's series is left out while two of the niche's own stay.
- Since 13:00 UTC the fit check draws no series about batteries or storage: bar line 7 admits no trend about them, and both readers of curtailment try 1 failed its battery charging trend on it. A battery electric vehicle and gas in storage are not such. ERCOT battery storage is now refused (1 series).
- Tests: `tests/test_session22000_fit.py` (20 then; 39 at 13:00). The 66 test files that name the thesis: 1,064 passed, 11 skipped.

## Fourteen niches ranked by fit (`docs/state/c905/niche_fit.md`)

- First ranking (morning): ten fit: ERCOT battery storage (5 series from 3 tables), time to connect new power plants (4), projects that leave the queue (4), curtailment and where the surplus goes (3), LNG export terminals (3), public EV fast charging (3), renewable natural gas (2), geothermal (2), wood pellets (2), uranium (2). The tries took them in that order.
- Ranking at 13:00, after two mends of the fit check (time to connect lost Berkeley Lab's agreements by recorded date, not the nation's; no battery or storage series): nine fit: LNG export terminals (3), projects that leave the queue (3), public EV fast charging (3), renewable natural gas (2), geothermal (2), time to connect (2), curtailment (2), wood pellets (2), uranium (2). Five refused: ERCOT battery storage and the four below. Decision: curtailment keeps its three tries (the rule is three failures, then the next); LNG is next after it.
- Four refused by name: datacenter time to power, gas plants beside data centers, large-load waits, nuclear restarts and uprates. These are the niches of the 27 failed tries before today, and the reason they failed.

## Each try, its two scores, what blocked

| Try | Niche | Run | Reader a | Reader b | What blocked |
|---|---|---|---:|---:|---|
| 1 | Merchant battery storage in ERCOT | `1e63d0` | 4 | 4 | Scope put tolled batteries out and then in; a "share" title over a level; a title verb against its Fact; January 2026 (Winter Storm Fern) as base, unnamed; Jupiter's USD 1.4 billion and GridStor's USD 120 million missing; a rescinded moratorium given as standing |
| 2 | Battery storage in ERCOT | `453e79` | 5 | 6 | A grid-forming incentive written as adopted (it is a proposal, tabled); investors "not disclosed" where the Companies row names them; esVolta's latest round wrong; DRRS and Winter Storm Fern missing; two reserve prices one story; a part month set against a whole one; two fleet sizes from two counts; a data-center rule under Policy, which the scope left out |
| 3 | Battery storage in ERCOT | `a5ea06` | 5 | 5 | DRRS written as open to storage since June: storage's part is NPRR1340, recommended by ERCOT's Board on 8 December 2026 and still before the PUCT; Jupiter's USD 536 million counted beside the USD 1.4 billion it is part of; trends 3 and 4 measured from January 2026, the storm month, and one measure split in two; Goshe called private after its sale to Energy Vault; Lydian's USD 689 million holds no ERCOT battery; investors "not disclosed" where the sources name them |
| 4 | Time to connect new power plants to the grid (try 1) | `d3c9eb` (from `f622a6`) | 4 | 4 | Open questions empty; two transmission loans and a data-center company the scope put out; withdrawals by withdrawal date about half of Berkeley Lab's own 2025 figure; California's figures beside the nation's; the study-software companies (Enverus and Pearl Street, Tapestry, Nira) missing |
| 5 | Time to connect (try 2) | `6799fa` (from `93ed5c`) | 5 | 5 | PJM's reopened queue (Cycle 1, April to August 2026) missing; the agreements series' early years (875 MW for the nation in 2015) are the requests whose agreement date the file records, not the nation's; co-located load events and two Policy items outside the scope; Enverus's sale to Blackstone not said |
| 6 | Time to connect (try 3, the last) | `5e3d1d` (from `5b0781`) | 5 | 5 | Critical Loop (battery microgrids for industrial loads) half of Capital, outside the scope; one open question; PJM's Cycle 1 still missing (its own page carries the held grid's figure in its address, so the run cannot cite it); the Capital lead cites two transmission loans' pages and the Companies lead names transmission and wind owners whose rows were left out |
| 7 | Curtailed wind and solar power and where the surplus goes (try 1) | `4cfd64` (from `4d021b`) | 4 | 4 | A trend titled about battery charging (bar line 7); AES listed though taken private on 2 December 2026; DOE's hydrogen hubs ("all seven", September 2025: two, 1 October 2025) and a dead bill written as pending; investors named in the cited pages written as not disclosed, project financings called private rounds; April and May's record curtailment missing; a begin-construction deadline given as end-2027 (it was 4 July 2026) |

Time to connect closed after three failures (5 and 5 at best). What improved: the nation's series in place of one grid's, the scope held on Capital and Policy, every trend Fact equal to its values, every event and company row the readers checked right. What still blocks it: the year's main queue event is PJM's, a grid held for a license, and its figures cannot be shown; the study-software firms are few and small.

Storage closed after three failures (best 5 and 6, try 2). What improved over the three tries: Winter Storm Fern, DRRS's adoption, esVolta's facilities and the named lenders reached the report; every event reader b checked in try 3 was real and dated right. What still blocks it: a market rule that has several steps (a Board vote, then the PUCT, then a second rule for storage), and rounds that are parts of one another; no code rule reads either.

Line 2 (every trend a real series that measures the niche) passed in try 1 from both readers for the fleet series. The verdicts are beside each report in `docs/state/c905/reports/`.

## For Samuel's ruling

- Bar line 7 forbids "a trend or title about batteries or storage". Both readers of try 1 asked for a ruling: read as written, no report on the best-fitting niche can pass it. Reader b did not fail the report on it; reader a said the report would fail on it alone, and failed it on other faults. Today's runs treat batteries as shown (`BATTERIES_SHOWN`, as since chain 825). Should a battery niche be written at all?
- Since 13:00 the fit check applies line 7 as written: no battery or storage series is drawn, and ERCOT storage is refused. Line 7 also reaches curtailment: batteries are where most of California's midday surplus goes, so a report on "where the surplus goes" either names them or leaves its own question half answered (reader a of curtailment try 2: "the report is about California storage, not curtailment"; a risk titled "Battery fire and permitting rules" was failed under line 7). Does line 7 cover a battery company, a risk or a Policy item, or only a trend and the report's title?
- PJM's figures are held for a license, so the year's largest queue event (PJM's Cycle 1, over 700 projects accepted in August 2026) cannot be told with its numbers; both readers of time to connect try 3 failed the report for leaving it out. A held grid's event told without a figure: allowed?
- Policy is left with one paragraph when the year's events name no document on their pages (a market launch, a plan approved by a board). Readers call that thin. Should such an event stand under Policy with its page, not a document's name?

## Part D, ready with no model call (`docs/state/c905/ready/`)

- For each of the fourteen niches, in the 13:00 order: the fit verdict; for the nine that fit, 21 charts (and the one series refused ERCOT storage still has), each with its values (CSV), a plain SVG, and a Python and a Stata file that reproduce it from the table alone. Every Python file was run and gives its chart's values. The Stata files were not run (no Stata on this machine).
