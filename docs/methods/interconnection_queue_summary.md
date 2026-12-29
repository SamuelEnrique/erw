# The interconnection queue, summarized by grid and technology

One derived table, `interconnection_queue_summary`, behind the page `/queues` ("The interconnection queue", in
review), built by `warehouse/derived/queue_summary.py`. No request is made: the builder reads
`lbnl_interconnection_queue`, which the warehouse already holds.

Tables: `interconnection_queue_summary` (named here by session 2960).

## Input and license

`lbnl_interconnection_queue`: Lawrence Berkeley National Laboratory and GridTracker, *Queued Up: 2026 Edition* data
file, one row per interconnection request, through the end of 2025 (38,201 requests: the seven ISOs and Berkeley Lab's
West and Southeast regions outside them).

License, in Berkeley Lab's words: "The Queued Up data file is licensed CC BY 4.0... You may use, share, or adapt the
dataset as long as you attribute it to Lawrence Berkeley National Laboratory and GridTracker." The summary is an
adaptation; it is public, and it and the page carry the attribution.

## Grids and technologies

Entity `queue:<grid>:<technology>`.

**Grids:** `caiso`, `ercot`, `isone`, `miso`, `nyiso`, `pjm`, `spp` (Berkeley Lab's `region`), `west` and `southeast`
(its two regions outside the ISOs), and `us`, every request of the file. A request is counted once, under the region
of the queue that holds it.

**Technologies,** from Berkeley Lab's `type_clean`:

| Technology | `type_clean` |
|---|---|
| `solar` | Solar |
| `solar_battery` | Solar+Battery: solar with storage at one point of interconnection |
| `battery` | Battery: storage alone |
| `wind` | Wind (onshore) |
| `offshore_wind` | Offshore Wind |
| `gas` | Gas |
| `other` | everything else: hydro, coal, nuclear, geothermal, oil, other storage, every other hybrid (wind with storage, gas with storage, solar with wind), and a request with no type |
| `all` | every request |

Storage alone and solar with storage are kept apart from solar and from each other.

## What is counted

- **Status** is Berkeley Lab's `q_status`: active, suspended, operational (written `operating`), withdrawn. A request
  of unknown status (10 in the file) is counted as entered and in no status.
- **MW** is the request's `capacity_mw` (its `mw_1 + mw_2 + mw_3`: for a hybrid, all of its parts). A request with no
  positive capacity (16) is counted and adds no MW. Each MW sum is written to two decimals and the page rounds it once to a whole MW (decided by chain 795 on 29 November 2026, on the queues audit of 26 November, finding 6; to a tenth before, so three of the default view's figures printed one MW high: 2005's MW still active 1,289, 2016's and 2022's MW entered 213,253 and 681,953, now 1,288, 213,252 and 681,952).
- **A hybrid's parts carry MW in two regions only** (session 10213, `docs/reviews/queues-model-audit-2026-11-26.md`,
  finding 1). In the 2026 edition 730 of CAISO's 733 requests with a second part (`type_2`) give that part its own MW,
  and 360 of the West's 1,862; in ERCOT, ISO-NE, MISO, NYISO, PJM, SPP and the Southeast none of the 2,462 does
  (`mw_2` empty). So "all of its parts" is both parts in CAISO and one figure elsewhere: CAISO's active MW are 190,717,
  or 129,435 with each hybrid at its largest part (-32.1 percent); the West's 448,601 or 394,235; every other grid's the
  same either way. The figures stand as the file gives them; the page says so beside the chart and the technology table.
- **In ERCOT each half of a solar and battery plant is a request of its own with its own MW** (chain 1010, read from
  `lbnl_interconnection_queue` on 29 December 2026). Of ERCOT's 1,796 active rows, 539 name a second type and none
  gives it MW: 291 are the solar half (`type_1` Solar, `type_2` Battery), 241 the battery half (`type_1` Battery, its
  own MW in `mw_1`) and 7 the wind half. No other grid's hybrids hold battery halves (one row in MISO, one in the
  West). So ERCOT's solar-with-storage MW count both parts, as two requests, and ERCOT's count of requests counts a
  plant twice where both halves are active. Berkeley Lab's own summary joins the halves: the sheet "02. Data Sample by
  Region" of the same data file
  (https://eta-publications.lbl.gov/sites/default/files/2026-05/lbnl_ix_queue_data_file_thru2025.xlsx, the copy kept
  on 22 December 2026) counts 1,527 active requests in ERCOT with 408.0 GW, where the rows are 1,796 with the same
  408.0 GW. The page counts the file's rows and prints the 1,527 beside them, with its link; it joins nothing.
- **The year entered** is `q_year`. A request without one (665) is in the totals of the whole file and in no year.

## The rows

All `freq P1Y`.

**By year entered** (`ts_utc` the first day of that year): `requests_entered`, `mw_entered`, and `requests_` and `mw_`
for `active`, `suspended`, `operating` and `withdrawn`. A year in which no request of that kind entered has no row.

**By operation year** (`ts_utc` the first day of the year operation began, from `on_date`):
`on_median_years_to_operation` and `on_requests_dated`, written when at least five requests are dated.

**For the whole file** (`ts_utc` the first day of the edition's last year, 2025):

| Variable | Meaning |
|---|---|
| `total_requests`, `total_mw`, `requests_without_year` | every request of the view |
| `total_active_requests`, `total_active_mw` | status active |
| `total_suspended_requests`, `total_suspended_mw` | status suspended; not in the active figures |
| `past_requests`, `past_mw` | requests that entered from 2000 to 2020 with a known status |
| `past_operating_share_pct`, `past_withdrawn_share_pct`, `past_open_share_pct` | of `past_requests`; open is active or suspended |
| `past_mw_operating_share_pct`, `past_mw_withdrawn_share_pct`, `past_mw_open_share_pct` | of `past_mw` |
| `operating_requests`, `years_to_operation_n` | requests that reached operation; those of them with both dates in order |
| `median_years_to_operation` | the median over those of the days from `q_date` to `on_date`, over 365.25 |

**Past requests** entered from 2000 to five years before the edition's last year. Five years is long enough for most
outcomes to be known in most views, not in all: of the requests of 2000 to 2020, 10.33 percent are still open in the
United States, but 58.67 percent of ERCOT's standalone batteries and 60.00 percent of SPP's solar with storage
(the headline's "still active or suspended" gives each view's). Recent years hold many open requests, though most are
not open: in the United States 28.6 to 49.3 percent of each year 2021 to 2024 is still open and most of the rest is
withdrawn; only 2025 is mostly open (79.0 percent). A share that included them would read as a low completion rate when
it is only an early one (session 10213, `docs/reviews/queues-model-audit-2026-11-26.md`, finding 3).

**When a figure is not written.** A share, when fewer than 20 past requests are counted: under that, one project moves
it by five points or more. A median, when fewer than 5 requests are dated. The page says "not held".

**Years to operation** uses only requests that reached operation and hold both a request date and an operation date,
the operation date not before the request (48 operating requests are dated the other way round and are left out):
3,098 of the 4,789 that reached operation. ISO-NE's operating requests carry no operation date, so ISO-NE has no
median.

## What the table does not hold

- Requests after the end of 2025. The file is a yearly edition.
- One date for every grid (session 10213, `docs/reviews/queues-model-audit-2026-11-26.md`, finding 5). Each grid's
  newest dates in the 2026 edition differ: the newest request date is 19 to 24 December 2025 in ERCOT, MISO, SPP, the
  West and the Southeast, 26 September 2025 in NYISO, 1 July 2025 in PJM, 14 January 2025 in ISO-NE (one request of
  2025) and 17 April 2023 in CAISO (none of 2024 or 2025). The newest operation date is 30 to 31 December 2025 in ERCOT,
  PJM and SPP, 15 November and 15 December 2025 in CAISO and the Southeast, 1 June 2025 in the West, 19 December 2024 in
  MISO and 31 December 2023 in NYISO (ISO-NE dates none), so the chart of waits has no point for a later year there
  because the file dates none. The statuses run past the year's end: 53 withdrawn requests (13,275 MW; 33 of MISO's,
  11 of PJM's) carry a withdrawal date of 2 to 16 January 2026, so "active at the end of 2025" is 8,513 requests where
  it would be up to 8,566 at that date (1,864,963 MW, up to 1,878,238). The page's fold says so.
- Every plant that operates: a request is operational only when its operator's queue says so, and operators differ in
  how long they keep finished and withdrawn requests. A share is of what the queues record.
- The storage part of a hybrid on its own.
- Cost, the developer, network upgrades, or why a request was withdrawn.
- A forecast. Nothing says which active request will be built.

## Rebuilding

```bash
python warehouse/lock.py run --task "the queue summary" --minutes 10 -- <python> warehouse/derived/queue_summary.py --snapshot
python warehouse/derived/queue_summary.py --out-dir DIR      # a trial: nothing in warehouse/output
```

The table is rebuilt whole each run: a new edition of the file replaces every figure.

## Checks

`tests/test_session95.py`: the summary on requests made for the test (the technology groups, a hybrid kept apart, the
statuses, a request with no year, the past window, a share only from 20 requests, a median only from 5 dated ones and
never from a date before the request); the table as built against the file, counted again by hand for three views;
the site's copy equal to the table; and the page's choices, run in Node. `site/scripts/check-queues.mjs`: every number
the page shows, against the site's copy, on the built site.

## The replication (session 7014, chain 301)

`replication/queues/replicate.py` rebuilds every figure of `site/data/queues.json` from `lbnl_interconnection_queue` by this note alone (the 76 views, the years entered, the operation years, the whole file and the counts): 17,254 of 17,254 equal on 16 November 2026. One rule the note leaves implicit: Berkeley Lab writes the region `ISO-NE`, and its grid is `isone`. `replicate.do` rebuilds five figures of the whole United States in Stata, its expected values at its top. The file is the 2026 edition's, built 4 October 2026; the next edition replaces it whole.

## The cross-checks (session 7018, chain 301)

Berkeley Lab's own summary of the same edition, "Queued Up: 2026 Edition, Characteristics of Power Plants Seeking Transmission Interconnection As of the End of 2025" (https://eta-publications.lbl.gov/publications/queued-2026-edition-characteristics, read 16 November 2026): "As of the end of 2025, there were ~8,200 projects actively seeking grid interconnection in the U.S., representing 1,312 GW of generation and approximately 749 GW of storage", and "solar (773 GW, -19%), storage (749 GW, -16%) and wind (220 GW, -19%)", "natural gas capacity (253 GW, +86%)". The file's active requests, by the parts of each request (type and MW of each part):

| Figure | Berkeley Lab's summary | The file, active requests |
|---|---|---|
| Active | ~8,200 projects | 8,513 requests |
| Solar | 773 GW | 772.6 GW |
| Natural gas | 253 GW | 252.8 GW |
| Wind | 220 GW | 219.7 GW (onshore 196.3, offshore 23.4) |
| Storage | approximately 749 GW | 552.7 GW (battery 544.1, other storage 8.6) |

Solar, gas and wind agree within 0.4 GW. Storage does not: the summary does not say on that page how its storage figure is built, and the difference (about 196 GW) is not reconciled here. Measured since (session 10213): 1,507 active requests have a battery part that carries no MW in the file (539 in ERCOT, 451 in the West, 206 in MISO, 146 in PJM, the rest elsewhere), 326.2 GW of capacity in all, the other part's; a battery the file sizes at nothing is in none of the 552.7 GW. That is a likely part of the difference, not an established one. The page's own technology groups count a request once by its cleaned type (a solar and storage hybrid is "solar with storage"), so its figures by group are not the summary's figures by part. The count of active requests is 4 percent above the summary's approximate count of projects.

**The difference, settled (chain 1010, 29 December 2026).** Berkeley Lab estimates the battery of a hybrid where the queue gives it no MW. ERW adds no estimate. That is the whole difference. The data file says so itself (https://eta-publications.lbl.gov/sites/default/files/2026-05/lbnl_ix_queue_data_file_thru2025.xlsx, the copy kept on 22 December 2026): its sheets of active capacity carry the note "Hybrid storage capacity is estimated for some projects using storage:generator ratios from projects that provide separate capacity data", and its codebook says of `mw_2` and `mw_3` that "the full report includes imputed storage capacity for hybrid and co-located generators where mw_2 and mw_3 values are missing. Those imputed values are excluded from the data reported here." Its own figures for the end of 2025, beside the request rows:

| | Berkeley Lab's summary sheets | The request rows (`lbnl_interconnection_queue`) | Difference |
|---|---|---|---|
| Storage standing alone | 391.451 GW (sheet "14. Hybrid Capacity") | 391.451 GW | 0.000 |
| Storage in hybrids | 357.856 GW (the same sheet, marked as estimated for some projects) | 161.298 GW | 196.558 |
| Active capacity, every type | 2,061.3 GW (sheet "07. Active Capacity by Year": 1,556.9 entered earlier and 504.4 in 2025) | 1,864.8 GW (the sum of every part) | 196.6 |
| Active requests | 8,244 (sheet "02. Data Sample by Region") | 8,513 | 269, all of it ERCOT's halves (1,796 rows, 1,527 in the sheet) |

So the estimate, 196.6 GW of hybrid storage, is the whole of the difference in storage and the whole of the difference in the total. The page says it for the United States under the active capacity and under the storage figures: its own total 2,061 GW with the link, and the difference, 196 GW, computed from that total and the page's own active capacity (1,864,963 MW in the table, which counts a request's `capacity_mw`). Of the 1,507 requests above, ERCOT's 539 are halves with nothing missing ("In ERCOT each half", above); which of the others Berkeley Lab sizes, and at what, its file does not say. The count of active requests is 3 percent above the sheet's, not 4: the "~8,200 projects" of the summary page is the sheet's 8,244.

The page prints both storage figures for the United States, side by side (session 7630, entry 114; decided by chain 795 on 29 November 2026; "not reconciled" until chain 1010): about 749 GW with the link above, 552.7 GW from the file's parts (`active_mw_parts_battery` and `active_mw_parts_other_storage`), and the 1,507 requests whose battery part has no MW. The 749, the 1,507 and the 326.2 are the 2026 edition's and are drawn for no other edition; a new edition's are typed again from its own documents. The page replaces no figure with the summary's.

**The wait of the newest year beside Berkeley Lab's own (chain 1010, item SIT-08, 29 December 2026).** For the United States, every technology, the headline "Request to operation, began operating in 2025" is 5.44 years, 65.3 months, the median over the 163 dated requests the file marks operational. Under it the page now says: "Berkeley Lab's own median for 2025 is 61 months. It counts every request with an operation date, about 130 of which the file marks withdrawn, active or suspended." The 61 is the publisher's, typed with its link: the row 2025 of the data file's sheet "37. IR to COD - all" gives a median of 60.8 months over 294 requests. The rest is counted from the file's request rows: 304 carry an operation date in 2025, of which the file marks 171 operational, 96 withdrawn, 33 active and 4 suspended, so 133 are not operational (drawn as "about 130", to the nearest ten); the median over every one of them that is dated in order, 296, is 60.8 months, the publisher's figure counted again. The counts and the two medians are kept in `site/data/queues_wait.json`, written from `lbnl_interconnection_queue` by `warehouse/derived/queue_wait_statuses.py`; they are no row of this table. Why a request with an operation date is marked withdrawn or active the file does not say, and the page does not guess. The sentence is the 2026 edition's and is drawn for no other.

**Active MW by part type (session 7051, done-line request 190).** Each grid's `all` row also holds `active_mw_parts_battery`, `_solar`, `_wind` (onshore and offshore), `_gas` and `_other_storage`: over the active requests, the MW of every part (`type_1` to `type_3` with `mw_1` to `mw_3`) of that type, so a hybrid's battery counts beside a battery standing alone. In the 2026 edition the United States' battery parts are 544,128 MW, the cross-check's 544.1 GW above (ERCOT 165,315; CAISO 109,820; the West outside CAISO 118,927). `replication/queues/replicate.py` recomputes them.

The replication recomputes every figure of the page's file from the table (17,254 of 17,254).

## The decisions on the page (session 7018, chain 301)

The page draws these at its foot (`site/lib/decisions.ts`, `QUEUES_DECISIONS`), each choice's default and source on hover:

1. Every figure is from Berkeley Lab's yearly Queued Up data file, one row a request through the end of 2025; a newer request is not in it, and the next edition replaces every figure. **Default:** The 2026 edition, through 2025. **Source:** Lawrence Berkeley National Laboratory and GridTracker, Queued Up: 2026 Edition data file (CC BY 4.0). (session 95)
2. A request is counted once, under the region of the queue that holds it: the seven ISOs, Berkeley Lab's West and Southeast outside them, and the United States as every request of the file. **Default:** Berkeley Lab's region; the US as every request. **Source:** The data file's region field; docs/methods/interconnection_queue_summary.md, "Grids and technologies". (session 95)
3. Technologies follow Berkeley Lab's cleaned type: solar, solar with storage, storage alone, onshore wind, offshore wind and gas each on its own, and every other type and hybrid in one "other"; storage alone and solar with storage are kept apart from solar. **Default:** Seven groups from the cleaned type, hybrids apart. **Source:** The data file's cleaned type field (type_clean). (session 95)
4. A request's MW is the sum of its parts as filed (all parts of a hybrid together, where the file gives each part MW: in CAISO and for some of the West's requests; in every other grid a hybrid's second part has no MW in the file); a request with no positive capacity is counted and adds no MW. **Default:** Every part's MW summed; none filled. **Source:** The data file's capacity of each part. (session 95)
5. Status is Berkeley Lab's: active, suspended, operational and withdrawn; a request of unknown status is counted as entered and in no status, and suspended requests are not in the active figures. **Default:** Berkeley Lab's four statuses; unknown counted as entered only. **Source:** The data file's queue status field. (session 95)
6. Completion and withdrawal shares are taken over requests that entered from 2000 to five years before the edition's last year, with a known status, so recent years, many of whose requests are still open, do not read as a low completion rate. **Default:** Entered 2000 to 2020 for the 2026 edition. **Source:** docs/methods/interconnection_queue_summary.md, "Past requests". (session 95)
7. A share is written only from at least 20 past requests and a median only from at least 5 dated ones; below that the cell reads "not held", since one project would move a smaller share by five points or more. **Default:** 20 requests for a share; 5 for a median. **Source:** docs/methods/interconnection_queue_summary.md, "When a figure is not written". (session 95)
8. Years to operation are the days from the request to the operation date over 365.25, for requests that reached operation with both dates in order; a request dated the other way round is left out, and ISO-NE, whose operating requests carry no date, has no median. Beside it, for a grid's every-technology view, stands the median of the requests that reached operation in the last three operation years, the figure the All grids tab draws, where at least 5 are dated. **Default:** Dated requests only, both dates in order; the recent wait (2023 to 2025 in the 2026 edition) beside the median of every year. **Source:** The data file's request and operation dates; docs/methods/siting.md, "Time to connect". (session 95; the recent wait decided by chain 795 on 29 November 2026)
9. The figures are of what the queues record: operators keep finished and withdrawn requests for different lengths of time, and the file holds no cost, developer, network upgrade or reason for a withdrawal, and no forecast of what will be built. **Default:** What the queues record, nothing inferred. **Source:** docs/methods/interconnection_queue_summary.md, "What the table does not hold". (session 95)

## What the reader meets (session 7545, chain 304, part C)

The page read as a developer choosing where to file (`docs/reviews/queues-read-2026-11-16.md`). Added to the page, every figure still a row of this table:

- **Every grid for one technology** in one table under the technology table (the same five columns).
- **Each year entered as counts** (requests entered, MW entered, reached operation, withdrawn, still active, suspended, MW still active), in a fold under the chart of outcomes: the `By year entered` rows of this note.
- **One operation year** that holds a median is written in a sentence with its median and its count, where two or more draw the line.
- **ERCOT's solar with storage: withdrawn 0.00 percent.** The 2026 edition holds no withdrawn and no suspended ERCOT request with a second part: of ERCOT's 1,158 withdrawn and 190 suspended requests, none has a `type_2`, and all 558 ERCOT requests with one are active or operational (read from `lbnl_interconnection_queue` on 16 November 2026). So ERCOT's solar-with-storage view (66 past requests) has a share withdrawn of 0.00 that is the file's labels, not a count of hybrids that stayed; its withdrawn hybrids are, it appears, filed under one technology. The page says so on the figure wherever it is drawn (`noneWithdrawn` in `site/lib/queues.ts`: a view with enough past requests for a share and no withdrawn or suspended request in any year; in this edition only this one). The cause is a question for the data machine (`docs/state/data_requests_done_line.md`, the row of session 7545).
- **The recent wait beside the median of every year** (session 7630, entry 92; decided by chain 795 on 29 November 2026): under the headline "Request to operation", for a grid's every-technology view, the median of the requests that reached operation in the last three operation years (2023 to 2025 in the 2026 edition), its count, and the same figure in months as the All grids tab draws it, from that tab's own file (`site/data/siting/connect.json`, `docs/methods/siting.md`), months over 12, two decimals. It is not a row of this table, and it is not Berkeley Lab's newest single year. It is drawn where that file holds a median over at least 5 requests: ERCOT 3.82 years over 227 beside 3.70 over every year, CAISO 8.33 beside 6.02, SPP 7.05 beside 4.06, PJM 5.94 beside 3.15, NYISO 7.27 over only 5 requests, all of 2023. A grid's recent years are not all dated ("What the table does not hold": MISO's dates stop in December 2024, NYISO's at the end of 2023), and the United States and ISO-NE have none.
- **ISO-NE's "not held" wait** says on hover that none of its built requests carries an operation date.
- **No load.** Every request in the file is a power plant or a battery; the page says so and links ERCOT's large-load report (`/datacenters`) and the All grids tab of `/cost-of-power`.
- **The operators' own lists** (`iso_queue_statistics`, on `/explore/interconnection` and `/map?tab=queues`) are another source read on another day; the lead names them. Their count for a grid and an entry year is not this table's.

## ERCOT's solar with storage is not comparable (session 7052, chain 370, done-line request 189)

In the 2026 edition none of ERCOT's 1,158 withdrawn and 190 suspended requests has a second part (`type_2` empty), while
558 of its active and operating requests have one; in the other regions 2,797 withdrawn requests have one. Berkeley Lab's
workbook (read 17 November 2026 from eta-publications.lbl.gov, its robots file read first) says of `type_2` only "If
populated, indicates hybrid / co-located project"; its methods sheet says nothing of how a withdrawn request is typed. So
a withdrawn solar-with-storage request in ERCOT is counted as Solar or Battery alone, and `queue:ercot:solar_battery`'s
shares (66 past requests, none withdrawn) are the file's labels, not a count. The figures stand as the file gives them
(nothing is estimated); the site's copy marks the pair as not comparable with another grid's (`not_comparable`, written
by `queue_summary.not_comparable()` for any grid that types no closed request as a hybrid while it types live ones), and
marks the United States' pair, whose withdrawn share counts ERCOT's 66 and so reads lower than a count would. Until
session 10213 the page drew only ERCOT's mark (`noneWithdrawn`), so the United States' 62.62 percent stood unmarked in the
default view's technology table; the page now draws the file's mark on that figure wherever it is drawn
(`docs/reviews/queues-model-audit-2026-11-26.md`, finding 2). Without ERCOT's 66 the United States' share withdrawn
would be 66.08 percent (1,194 past requests), not 62.62 (1,260); the figure stands as the file gives it. ERCOT's
Solar and Battery views take those requests in, so their withdrawn shares read higher than a typed count would.

## What waits for the owner (session 7018)

- The storage difference against Berkeley Lab's summary (552.7 GW in the file's parts, approximately 749 GW in the summary): a question for Berkeley Lab, or a reading of its slide deck. The page prints both since 29 November 2026 and gives the one measured likely part of the difference.

## Sign-off

- Signed off by:
- Date:
- Items of the section above ruled, and how:
