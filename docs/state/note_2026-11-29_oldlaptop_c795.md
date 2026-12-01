# Note of chain 795 (29 and 30 November 2026), run on the desktop's second window

Kept current. Chain file: `queue/done/795-evening-29-november-oldlaptop-rulings-decided-menu.md`; progress: `docs/state/progress_c795.md`.

## The two pages

- Samuel's ten: https://github.com/SamuelEnrique/erw/blob/main/docs/reviews/for-samuel-2026-11-30.md
- Every decision: https://github.com/SamuelEnrique/erw/blob/main/docs/reviews/rulings-decided-2026-11-29.md
- The standing form: https://github.com/SamuelEnrique/erw/blob/main/docs/reviews/README.md

## The counts (03:18 UTC)

- 322 questions argued by fourteen agents (one for the change and one for the page as it is, in each of seven batches), then read cold by three more; 196 lines decided: 76 requested, 10 after the poster (all built), 2 to be built (data requests), 95 kept, 13 Samuel's. 166 defaults stand; 17 security and 44 license, publisher or key lines are put off.
- The cold read marked about 55 lines. About 20 decisions changed. Three went to Samuel's page.

## Requested (rows 162 to 202; 203 to 208 stand ready, frozen of `docs/state/landing_request_oldlaptop.md`)

- 07:50 UTC: all 78 landed (the desktop's landings 2 to 5); rows 203 to 208 from 1 December 08:00 UTC. The rebuilds: request 110, one left, storage (row 220); the peak premium was loaded at 20:23 UTC on 30 November: see session 12006 below.
- The menu (row 162), then one row a tool. All of them merged together without a conflict (`erw-c795b`, 02:18 UTC, main `e8cf2a3f2`'s parents); the type check is clean but for files Next writes; every changed test passes with the node packages linked (702 passed, 47 skipped).
- Rows that stack on another: 192 on 170, 194 on 164, 195 on 180, 197 on 185, 198 on 179.
- Rows whose words are false until the desk rebuilds a file in the same landing: 166 (storage), 168 (conditions), 169 (demand), 172 (companies, its test fails until then), 186 (states), 187 (congestion), 188 (board), 189 (interconnection), 191 (peak premium).
- Conflicts with gate 7: 172, 186, 197, and 193 and 196 only as main itself conflicts.

- On top of gate 5 (`wip/c790-g5`): rows 192 to 202 together, every test file naming a changed file, 5,692 passed, 353 skipped, 0 failed; with the six frozen branches as well, 2,109 passed and 1 failed (`test_audit_changed_12`, mended on `wip/c795-tax-g5`). 03:18 UTC.

## The two rebuilds left, session 12006 (30 November, 17:00 UTC; row 220)

- The live set holds the old peak premium (no mean, no traded block) and the old storage build-out; 209's forecast files are on main (`chosen_rule` `walk_forward_730`, `4c8d63113`).
- The peak premium: `warehouse/run_daily.sh` skips it on GitHub (no history there); `dm_peak_premium` of the data machine's daily run builds and loads it.
- Storage: GitHub's run builds `storage_buildout_monthly` and never held `eia860m_retired_generators_all`, so the decided batteries were never added, and a rebuild on the desktop would be undone the next day. Row 220 restores the list from the archive in that run (in the call that restores the held deals, so the archive's run log is read once; it took about 4 minutes on this machine) and builds nothing without it. Trial on October's inventory: with the list 362.9 and 1,115.4 MW (2015 and 2019), without it 250.2 and 1,004.0.

## 1 December, 10:45 UTC, session 12006

- The desktop has landed nothing since 13:05 UTC on 30 November: rows 203 to 208, 211 to 220 read "requested". All eleven branches and `wip/c790-g8gen` merge with main. Its last gate (`wip/c790-films2`, 13:46 UTC) passed every check and reads NOT READY for its last step alone, the cleanup (exit 255: the folder `erw-land-3a60515a` could not be removed).
- The data machine's daily run of 30 November was refused at its push (3 of 12,189 tests; `wip/red-dm-2026-11-30`, `b96a9b937`). Two are mended in row 221 (`wip/c795-dec1tests`): the companies' list holds 306 (NorthWestern Energy Group is not in it that day), and one forecast, the Carolinas' third day, has no hours to read. The third is SPP South's model, in day-ahead on main while the page now shows real time (the capture file of that night holds SPP South's real time whole for twelve months; main's held it from September 2026): `wip/c790-g8gen` already holds it in real time. Tried: that batch, the refused commit (its copy of `site/data/seller/capture.json` kept) and row 221 together, the three test files pass. So: the batch and row 221, then the refused commit.
- Do not rebuild that model alone: built on the workbook of 30 November, SPP's main hub differs from the frozen snapshot by up to USD 1,365 per MW in solar's September 2026 (EIA's revision), so the snapshot and the hubs go together, as in the batch.
- EIA reports New York's solar since 23 November 2026, 12:00 UTC (2 to 593 MW in daylight; zero in every hour before). It stopped the mix's monthly files (`dm_monthly_profiles`, test_session94); row 221 mends the test and the words. A month counts from December on.
- Not mended here, the desk's: `dm_test_replication` (test_session5502: the signature pack of 14 November quotes the datacenter bill of its day) and `dm_nuclear_outages_gen` (EIA's first new day is 27 November, so 26 November is missing after the held table).

Decisions made without you, session 12006:

- The companies' count is held to a band (290 to 330), as the directory's list moves by the day.
- The words on New York's solar say "before 23 November 2026"; item 14 of `generator_earns_algorithm.md` keeps its old line until row 218 lands (it sits beside a line that row changes).

- The list is restored, not downloaded again: no request is added to EIA. It is of August 2026 and is to be read again before January 2028.
- Without the list the table is left as it is, not built: a build without it contradicts the page's words.

## Samuel's answers (30 November, 02:30 PST), session 12005

- Recorded on his page and in `docs/roadmap.md`'s Rulings, one dated line each (`5da23ec98`).
- Requested: rows 211 (California's gas), 212 (the held grids' carbon on the hub comparison), 213 (the trader week's SPP real time), 214 (the report card listed, with its replication).
- Not before 1 December 08:00 UTC: rows 215 (SPP's hub pages), 216 (the impossible-values rule), 217 (the three buttons); 218 (item 2, the held prices; its method note `docs/methods/held_rows_live_set.md` on the branch).
- Nothing to land: items 1 (the first window's), 6 (the two lines stay) and 10 (the roadmap's line).

Decisions made without you, session 12005:

- Item 5 was split: naming SPP's real-time table for its hub pages also moves the network page's SPP price from day-ahead to real time, so that half waits for the poster.
- Item 9 waits for the poster: the header is on the battery, network and datacenter pages, and the order was every word on those three. It is one merge after 08:00 UTC.
- Item 8 carries the eight entries of the faults list that read "held for approval" and the 2020 heat page's words, which the readied branch left as they were.
- Item 4: one row and, by carbon, one bar a grid, not one a hub: carbon is the grid's, and no held hub's price is read for it. A held hub picked as A or B reads "license needed" again (since the file names held hubs only, it read "not in this period").
- The page's own test of `/prices/compare` failed on main since the rebuild of 06:26 UTC (13 checks stated the copy of 16 November; the gates skip it, having no node_modules): mended with row 212.
- Item 2: the 34 tables leave by a license the public rule does not serve (`internal`), no migration. Left for Samuel, a hold and not one of the 34: `latest_prices` still gives the public key each held grid's newest price.
- Item 10's roadmap line keeps the date it was approved with on the page, 29 November, with the day of the yes beside it.

## Waits for the poster

- The after-tax NPV on the battery and generator pages (with an editable rate), the GPU at 1.275 kW, the trend's same month a year before, the regions' carbon floor, the queue sums rounded once, Rhode Island's order. Branches `wip/c795-tax`, `-datacenter`, `-allgrids`, `-queuesround`, `-policyri`: rows 203 to 208, requested to land from 1 December 08:00 UTC, after the poster is due (the freeze itself ended at 03:19 UTC).

## Found on the way

- Several readied branches said "Samuel's ruling" where none was given, or "default on the site" where landing makes it false; every one requested is mended.
- `wip/ready-forecast-nw-genonly` failed the type check; mended in row 180's head.
- The wrong reason was the commonest fault the cold read found: a ruling of Samuel's cited for what it does not cover.

## For Samuel

- The ten items. Nothing else waits.
