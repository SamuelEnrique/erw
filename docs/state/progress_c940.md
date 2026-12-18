# Chain 940 progress: the large-load dataset, from chain 925's tooling to a finished internal table

Energy Research Warehouse (ERW). lab-desktop (the data machine), one window, sessions 26000 to 26999 (checked free on
every branch at 09:07 UTC 17 December 2026). Branch `wip/c940-large-load` only, worktree `erw-c940`, cut from
`origin/wip/c925-extract` with origin/main (4066912bd) merged in. Started 09:02 UTC; unattended for 24 hours. Model
spend USD 0: no model API is called. Chain 925's rules hold (chain 840's): the freeze to the end of 20 December UTC,
so no file under `site/` changes; internal only; nothing from private conversations; no proposal text; neutral;
every figure one a document gave. What must land is a row in `docs/state/landing_request_window1.md` on this branch.

Review page for Samuel: `docs/reviews/review-2026-12-17-large-load.md`.

**If this window stops here:** the next window fetches, takes the worktree `erw-c940` (or makes it again from
`origin/wip/c940-large-load`), reads this file's newest line and goes on with the Part it names. The kept SEC text is
in `../erw-c925f/runs/c925/raw/` (77 MB, not in git; a copy in this worktree's `runs/c925/raw/`); the internal table
was written under the lock at 10:16 UTC (C925-2 done) and again at 10:32 UTC (table15, mend 15) 10:38 UTC (table16, mend 16) 10:41 UTC (table17, mend 17), 10:44 UTC (table18, mend 18), 10:48 UTC (table19, mend 19), 10:50 UTC (table20, mend 20), 10:53 UTC (table21, mend 21), 10:56 UTC (table22, mend 22), 11:00 UTC (table23, mend 23), 11:02 UTC (table24, mend 24), 11:04 UTC (table25, mend 25), 11:08 UTC (table26, mend 26), 11:12 UTC (table27, mend 27), 11:15 UTC (table28, mend 28), 11:18 UTC (table29, mend 29), 11:20 UTC (table30, mend 30), 11:23 UTC (table31, mend 31), 11:27 UTC (table32, mend 32), 11:30 UTC (table33, mend 33), 11:32 UTC (table34, mend 34), 11:40 UTC (table35, mend 35), 11:43 UTC (table36, mend 36), 11:45 UTC (table37, mend 37), 11:48 UTC (table38, mend 38), 11:51 UTC (table39, mend 39), 11:55 UTC (table40, mend 40), 11:58 UTC (table41, mend 41), 12:00 UTC (table42, mend 42), 12:03 UTC (table43, mend 43), 12:05 UTC (table44, mend 44), 12:08 UTC (table45, mend 45), 12:09 UTC (table46, mend 46), 12:13 UTC (table48, mend 48), 12:18 UTC (table49, mend 49), 12:21 UTC (table50, mend 50), 12:27 UTC (table51, mend 51), 12:30 UTC (table52, mend 52), 12:34 UTC (table53, mend 53), 12:39 UTC (table56, mends 55 and 56), 12:43 UTC (table57, mend 57), 12:46 UTC (table58, mend 58), 12:51 UTC (table59, mend 59), 12:54 UTC (table60, mend 60), 13:13 UTC (table64, mend 64), 13:25 UTC (table65, mend 65), 13:26 UTC (table66, mend 66), 13:35 UTC (table67, mend 67), 13:40 UTC (table69, mend 69; 68 not kept), 13:43 UTC (table71, mends 70 and 71), 13:46 UTC (table72, mend 72), 13:51 UTC (table73, mend 73) and 13:58 UTC (table74, mend 74), 14:06 UTC (table76, mend 76), 14:11 UTC (table77, mend 77), 14:14 UTC (table78, mend 78), 14:15 UTC (table79, mend 79), 14:18 UTC (table80, mend 80), 14:20 UTC (table81, mend 81), 14:24 UTC (table82, mend 82), 14:28 UTC (table83, mend 83), 14:32 UTC (table84, mend 84), 18:16 UTC (table123, mends 85 to 123), 18:22 UTC (table124, mend 124), 18:56 UTC (table125, mend 125), 19:08 UTC (table128, mends 126 to 128), 19:19 UTC (table129, mend 129), 19:27 UTC (table130, mend 130), 19:36 UTC (table131, mend 131), 20:02 UTC (table132, mend 132), 20:20 UTC (table133, mend 133), 20:44 UTC (table134, mend 134), 20:46 UTC (table135, mend 135), 21:24 UTC (table136, mend 136), 21:28 UTC (table137, mend 137), 21:44 UTC (table138, mend 138); do not write it again unless the table changes. The mended reader is `runs/c925/large_load_rows.py` on this branch; the latest table
build is `runs/c940/table138/` (written) (not in git; `runs/c940/table125.build.out`; build with `--pge` naming the main checkout's
`warehouse/output/analysis_internal/pge_data_center_pipeline.csv`, or PG&E's 38 rows from chain 900's slides drop out). If Part D's fetch was cut off, run it again the same way (`runs/c925/sec_fetch.py --worklist runs/c940/partd/worklist_d.csv`, SEC_USER_AGENT from the main checkout's `.env` in the environment): it resumes from `runs/c925/extract/manifest.csv`.

## State, newest first

- 00:01 UTC: C940-422: eye read 183, kept 59/60, dropped 59/60, both differences mine (listed limits). If this window stops here: table138 is written; landing rows C940-70 to C940-83 requested (C940-415 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 184`, closed by close_eye.py) on table138.
- 23:59 UTC: C940-421: eye read 182, kept 60/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-83 requested (C940-415 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 183`, closed by close_eye.py) on table138.
- 23:59 UTC: C940-420: eye read 181, kept 60/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-83 requested (C940-415 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 182`, closed by close_eye.py) on table138.
- 23:58 UTC: C940-419: eye read 180, kept 60/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-83 requested (C940-415 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 181`, closed by close_eye.py) on table138.
- 23:57 UTC: C940-418: eye read 179, kept 59/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-83 requested (C940-415 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 180`, closed by close_eye.py) on table138.
- 23:56 UTC: C940-417: eye read 178, kept 60/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-83 requested (C940-415 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 179`, closed by close_eye.py) on table138.
- 23:55 UTC: C940-416: eye read 177, kept 60/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-83 requested (C940-415 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 178`, closed by close_eye.py) on table138.
- 23:55 UTC: C940-415: eye read 176, kept 59/60, dropped 59/60. If this window stops here: table138 is written; landing rows C940-70 to C940-83 requested (C940-415 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 177`, closed by close_eye.py) on table138.
- 23:54 UTC: landing row C940-83 appended (replaces C940-82; reviews C940-402 to C940-414); 359 chain tests and the nine landing tests (137 passed, 2 skipped) pass with it; 3,618 branch files, none under site/, none with an em dash. If this window stops here: table138 is written; landing rows C940-70 to C940-83 requested (C940-415 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 176`, closed by close_eye.py) on table138.
- 23:49 UTC: C940-414: eye read 175, kept 58/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-82 requested (C940-402 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 176`, closed by close_eye.py) on table138.
- 23:48 UTC: C940-413: eye read 174, kept 59/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-82 requested (C940-402 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 175`, closed by close_eye.py) on table138.
- 23:47 UTC: C940-412: eye read 173, kept 59/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-82 requested (C940-402 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 174`, closed by close_eye.py) on table138.
- 23:46 UTC: C940-411: eye read 172, kept 59/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-82 requested (C940-402 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 173`, closed by close_eye.py) on table138.
- 23:45 UTC: C940-410: eye read 171, kept 60/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-82 requested (C940-402 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 172`, closed by close_eye.py) on table138.
- 23:44 UTC: C940-409: eye read 170, kept 57/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-82 requested (C940-402 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 171`, closed by close_eye.py) on table138.
- 23:44 UTC: C940-408: eye read 169, kept 59/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-82 requested (C940-402 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 170`, closed by close_eye.py) on table138.
- 23:42 UTC: C940-407: eye read 168, kept 59/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-82 requested (C940-402 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 169`, closed by close_eye.py) on table138.
- 23:41 UTC: C940-406: eye read 167, kept 59/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-82 requested (C940-402 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 168`, closed by close_eye.py) on table138.
- 23:41 UTC: C940-405: eye read 166, kept 58/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-82 requested (C940-402 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 167`, closed by close_eye.py) on table138.
- 23:40 UTC: C940-404: eye read 165, kept 58/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-82 requested (C940-402 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 166`, closed by close_eye.py) on table138.
- 23:39 UTC: C940-403: eye read 164, kept 54/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-82 requested (C940-402 on, not yet in a row); Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 165`, closed by close_eye.py) on table138.
- 23:38 UTC: C940-402: same-sentence fields probe, a repeat of C940-351, no change. If this window stops here: table138 is written; landing rows C940-70 to C940-82 requested; Part A goes on with probes not yet run (grep the review and `ls runs/c940/ runs/c940/probe_ids/` first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 164`, closed by close_eye.py) on table138.
- 23:36 UTC: landing row C940-82 (replaces C940-81; reviews C940-390 to C940-401), chain tests 359 passed, landing tests 137 passed and 2 skipped with the row. If this window stops here: table138 is written; landing rows C940-70 to C940-82 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 164`, closed by close_eye.py) on table138.
- 23:32 UTC: C940-401: eye read 163, kept 55/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-81 requested (C940-390 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 164`, closed by close_eye.py) on table138.
- 23:31 UTC: C940-400: eye read 162, kept 58/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-81 requested (C940-390 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 163`, closed by close_eye.py) on table138.
- 23:30 UTC: C940-399: eye read 161, kept 59/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-81 requested (C940-390 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 162`, closed by close_eye.py) on table138.
- 23:28 UTC: C940-398: method note's older-table counts checked on table138 and brought to it. If this window stops here: table138 is written; landing rows C940-70 to C940-81 requested (C940-390 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 161`, closed by close_eye.py) on table138.
- 23:27 UTC: C940-397: repeats on table138 as on table131 (18 and 27); method note names table138. If this window stops here: table138 is written; landing rows C940-70 to C940-81 requested (C940-390 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 161`, closed by close_eye.py) on table138.
- 23:26 UTC: C940-396: eye read 160, kept 56/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-81 requested (C940-390 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 161`, closed by close_eye.py) on table138.
- 23:25 UTC: C940-395: the read frames on table138, all read and settled (751 rows, 580 sentences, 166 figures beside rows). If this window stops here: table138 is written; landing rows C940-70 to C940-81 requested (C940-390 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 160`, closed by close_eye.py) on table138.
- 23:24 UTC: C940-394: eye read 159, kept 59/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-81 requested (C940-390 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 160`, closed by close_eye.py) on table138.
- 23:23 UTC: C940-393: eye read 158, kept 58/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-81 requested (C940-390 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 159`, closed by close_eye.py) on table138.
- 23:22 UTC: C940-392: eye read 157, kept 56/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-81 requested (C940-390 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 158`, closed by close_eye.py) on table138.
- 23:21 UTC: C940-391: mw against the figure as written, 0 of 969 differ; the 132 split rows all settled by hand. If this window stops here: table138 is written; landing rows C940-70 to C940-81 requested (C940-390 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 157`, closed by close_eye.py) on table138.
- 23:20 UTC: C940-390: eye read 156, kept 58/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-81 requested (C940-390 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 157`, closed by close_eye.py) on table138.
- 23:19 UTC: landing row C940-81 requested (replaces C940-80; covers C940-381 to C940-389); 359 chain tests and the nine landing tests pass; no em dash, no site file on the branch. If this window stops here: table138 is written; landing rows C940-70 to C940-81 requested (C940-390 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 156`, closed by close_eye.py) on table138.
- 23:15 UTC: C940-389: eye read 155, kept 56/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-80 requested (C940-381 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 156`, closed by close_eye.py) on table138.
- 23:14 UTC: C940-388: eye read 154, kept 58/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-80 requested (C940-381 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next: `bash runs/c940/eye_draw.sh 155`, closed by close_eye.py) on table138.
- 23:13 UTC: C940-387: eye read 153, kept 59/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-80 requested (C940-381 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94154, closed by close_eye.py; dropped side printed from table139) on table138.
- 23:12 UTC: C940-386: the five not-load scans again on table138; no figure lost. If this window stops here: table138 is written; landing rows C940-70 to C940-80 requested (C940-381 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94153, closed by close_eye.py; dropped side printed from table139) on table138.
- 23:10 UTC: C940-385: eye read 152, kept 57/60 (3 differences mine), dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-80 requested (C940-381 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94153, closed by close_eye.py; dropped side printed from table139) on table138.
- 23:08 UTC: C940-384: all 19 PG&E decks against chain 900's table; 8 carry the pipeline slide, the one unread is the listed April 2025 deck. If this window stops here: table138 is written; landing rows C940-70 to C940-80 requested (C940-381 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94152, closed by close_eye.py; dropped side printed from table139) on table138.
- 23:07 UTC: C940-383: eye read 151, kept 59/60, dropped 60/60. If this window stops here: table138 is written; landing rows C940-70 to C940-80 requested (C940-381 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94152, closed by close_eye.py; dropped side printed from table139) on table138.
- 23:06 UTC: C940-382: eye read 150, kept 58/60, dropped 59/60 (3 differences mine). If this window stops here: table138 is written; landing rows C940-70 to C940-80 requested (C940-381 on, not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94151, closed by close_eye.py; dropped side printed from table139) on table138.
- 23:05 UTC: C940-381: eye read 149, kept 58/60, dropped 59/60 (3 differences mine); row C940-80 requested. If this window stops here: table138 is written; landing rows C940-70 to C940-80 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94150, closed by close_eye.py; dropped side printed from table139) on table138.
- 23:00 UTC: C940-380: eye read 148, kept 55/60 (5 differences mine), dropped 60/60, both blind. If this window stops here: table138 is written; landing rows C940-70 to C940-79 requested (C940-373 to C940-380 not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94149, closed by close_eye.py; dropped side printed from table139) on table138.
- 22:58 UTC: C940-379, mend 139 (build_table.py lists in not_taken.csv a generic row left out as chain 900's; table139 in runs/, rows as table138). If this window stops here: table138 is written; landing rows C940-70 to C940-79 requested (C940-373 to C940-379 not yet in a row); Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94148, closed by close_eye.py; dropped side printed from table139) on table138.
- 22:52 UTC: C940-378: eye read 147, kept 60/60, dropped 60/60, both blind. If this window stops here: table138 is written; landing rows C940-70 to C940-79 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94148, closed by close_eye.py) on table138.
- 22:51 UTC: C940-377: the 47 not-sure rows by question (Q4 42, Q5 1, Q6 4). If this window stops here: table138 is written; landing rows C940-70 to C940-79 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94147, closed by close_eye.py) on table138.
- 22:51 UTC: C940-376: eye read 146, kept 59/60, dropped 60/60, both blind (the difference mine). If this window stops here: table138 is written; landing rows C940-70 to C940-79 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94147, closed by close_eye.py) on table138.
- 22:49 UTC: C940-375: eye read 145, kept 60/60, dropped 60/60, both blind. If this window stops here: table138 is written; landing rows C940-70 to C940-79 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94146, closed by close_eye.py) on table138.
- 22:48 UTC: C940-374: eye read 144, kept 60/60, dropped 60/60, both blind. If this window stops here: table138 is written; landing rows C940-70 to C940-79 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94145, closed by close_eye.py) on table138.
- 22:47 UTC: C940-373: eye read 143, kept 59/60, dropped 60/60, both blind (the difference mine). If this window stops here: table138 is written; landing rows C940-70 to C940-79 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94144, closed by close_eye.py) on table138.
- 22:46 UTC: landing row C940-79 requested (reviews C940-362 to C940-372; tests_c372.out 358 passed, tests_landing_c372.out 137 passed and 2 skipped). If this window stops here: table138 is written; landing rows C940-70 to C940-79 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94143, closed by close_eye.py) on table138.
- 22:40 UTC: C940-372: each Known limits entry's figure claims against table138 (36 claims), all hold. If this window stops here: table138 is written; landing rows C940-70 to C940-78 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94143, closed by close_eye.py) on table138.
- 22:38 UTC: C940-371: eye read 142, kept 59/60, dropped 60/60, both blind (the difference mine). If this window stops here: table138 is written; landing rows C940-70 to C940-78 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94143, closed by close_eye.py) on table138.
- 22:37 UTC: C940-370: blind first passes against settled verdicts (1,688 of 1,771 as settled), no change. If this window stops here: table138 is written; landing rows C940-70 to C940-78 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94142, closed by close_eye.py) on table138.
- 22:36 UTC: C940-369: eye read 141, kept 52/60 (8 differences, all mine), dropped 60/60, both blind. If this window stops here: table138 is written; landing rows C940-70 to C940-78 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94142, closed by close_eye.py) on table138.
- 22:34 UTC: C940-368: eye read 140, kept 58/60, dropped 60/60, both blind (each difference mine). If this window stops here: table138 is written; landing rows C940-70 to C940-78 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94141, closed by close_eye.py) on table138.
- 22:33 UTC: C940-367: eye read 139, kept 60/60, dropped 60/60, both blind. If this window stops here: table138 is written; landing rows C940-70 to C940-78 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94140, closed by close_eye.py) on table138.
- 22:32 UTC: C940-366: eye read 138, kept 60/60, dropped 60/60, both blind. If this window stops here: table138 is written; landing rows C940-70 to C940-78 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94139, closed by close_eye.py) on table138.
- 22:30 UTC: C940-365: quotations of C940-309 to C940-364 checked; 4 corrected (a fifth was right by the page's footnote-mark rule). If this window stops here: table138 is written; landing rows C940-70 to C940-78 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94138, closed by close_eye.py) on table138.
- 22:29 UTC: C940-364: eye read 137, kept 60/60, dropped 60/60, both blind. If this window stops here: table138 is written; landing rows C940-70 to C940-78 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94138, closed by close_eye.py) on table138.
- 22:28 UTC: C940-363: the 27 mended and a-row-now sentences all hold on table138. If this window stops here: table138 is written; landing rows C940-70 to C940-78 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94137, closed by close_eye.py) on table138.
- 22:27 UTC: C940-362: eye read 136, kept 58/60, dropped 60/60, both blind. If this window stops here: table138 is written; landing rows C940-70 to C940-78 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94137, closed by close_eye.py) on table138.
- 22:23 UTC: landing row C940-78 (reviews C940-353 to C940-361) requested; 358 chain tests and 137 landing-file tests pass (2 skipped). If this window stops here: table138 is written; landing rows C940-70 to C940-78 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94136, closed by close_eye.py) on table138.
- 22:22 UTC: C940-361: eye read 135, kept 60/60, dropped 58/60, both blind; C940-360's Fortis line corrected (TEP 3, ITC 6). If this window stops here: table138 is written; landing rows C940-70 to C940-77 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94136, closed by close_eye.py) on table138.
- 22:20 UTC: C940-360: settled Known-limits rows against the section; CMS's charts entry widened. If this window stops here: table138 is written; landing rows C940-70 to C940-77 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94135, closed by close_eye.py) on table138.
- 22:18 UTC: C940-359: verdict_likes.py, the word-matched probe kept as a script; 9 groups, all explained. If this window stops here: table138 is written; landing rows C940-70 to C940-77 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94135, closed by close_eye.py) on table138.
- 22:16 UTC: C940-358: eye read 134, kept 52/60, dropped 58/60, both blind (each difference mine). If this window stops here: table138 is written; landing rows C940-70 to C940-77 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94135, closed by close_eye.py) on table138.
- 22:14 UTC: C940-357: eye read 133, kept 59/60, dropped 59/60, both blind (each difference mine). If this window stops here: table138 is written; landing rows C940-70 to C940-77 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94134, closed by close_eye.py) on table138.
- 22:13 UTC: C940-356: eye read 132, kept 59/60, dropped 60/60, both blind; close_eye.py prints the counts. If this window stops here: table138 is written; landing rows C940-70 to C940-77 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94133, closed by close_eye.py) on table138.
- 22:12 UTC: C940-355: eye read 131, kept 59/60 and dropped 60/60 both blind. If this window stops here: table138 is written; landing rows C940-70 to C940-77 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94132) on table138.
- 22:11 UTC: C940-354: entity_ids against the company directory, counts only. If this window stops here: table138 is written; landing rows C940-70 to C940-77 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94131) on table138.
- 22:09 UTC: C940-353: eye read 130 blind, 59/60; five blind first passes 288/300, every difference mine. If this window stops here: table138 is written; landing rows C940-70 to C940-77 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94131) on table138.
- 22:08 UTC: landing row C940-77 requested (reviews C940-341 to C940-352; 358 chain tests, landing-file tests 137 passed). If this window stops here: table138 is written; landing rows C940-70 to C940-77 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94130) on table138.
- 22:07 UTC: C940-352: measure words read; the method note has a Columns section. If this window stops here: table138 is written; landing rows C940-70 to C940-76 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94130) on table138.
- 22:04 UTC: C940-351: like rows on table138 (repeats C940-329, with WEC's two filings corrected). If this window stops here: table138 is written; landing rows C940-70 to C940-76 requested; Part A goes on with probes not yet run (grep the review first) and fresh eye reads (next seed 94130) on table138.
- 22:02 UTC: C940-350: eye read 129 blind, 58/60 (both mine); service years against their words, one explained. If this window stops here: table138 is written; landing rows C940-70 to C940-76 requested; Part A goes on with probes and fresh eye reads (next seed 94130) on table138.
- 22:01 UTC: C940-349: figures and qualifiers against the sentence; a leading '+' documented in the method note. If this window stops here: table138 is written; landing rows C940-70 to C940-76 requested; Part A goes on with probes and fresh eye reads (next seed 94129) on table138.
- 22:00 UTC: C940-348: eye read 128 blind, 54/60 (six differences mine). If this window stops here: table138 is written; landing rows C940-70 to C940-76 requested; Part A goes on with probes and fresh eye reads (next seed 94129) on table138.
- 21:59 UTC: C940-347: eye read 127 blind, 59/60 as settled; summary at table138. If this window stops here: table138 is written; landing rows C940-70 to C940-76 requested; Part A goes on with probes and fresh eye reads (next seed 94128) on table138.
- 21:57 UTC: C940-346: eye read 126 blind, 58/60 as settled; stage words one status each; landing-file tests 137 passed. If this window stops here: table138 is written; landing rows C940-70 to C940-76 requested; Part A goes on with probes and fresh eye reads (next seed 94127) on table138.
- 21:52 UTC: C940-345: eye read 125 blind on table138, 59/60 as settled; unkeyed scan unchanged (51). If this window stops here: table138 is written; landing rows C940-70 to C940-76 requested; Part A goes on with probes and fresh eye reads (next seed 94126) on table138.
- 21:50 UTC: C940-344: eye read 124 blind on table138, 56/60 as settled (4 the reader's), dropped 58 right + 2 KL as settled. If this window stops here: table138 is written; landing rows C940-70 to C940-76 requested; Part A goes on with probes and fresh eye reads (next seed 94125) on table138.
- 21:49 UTC: C940-343: Parts B, D, E, F sheets rebuilt from table138, data lines unchanged; headers brought to table138. If this window stops here: table138 is written; landing rows C940-70 to C940-76 requested; Part A goes on with probes and fresh eye reads (next seed 94124) on table138.
- 21:47 UTC: C940-342: not-sure rows all rest on Q4 to Q6; same sentence and figure settled alike but one group, explained by the filings' words. If this window stops here: table138 is written; landing rows C940-70 to C940-76 requested; Part A goes on with probes and fresh eye reads (next seed 94124) on table138.
- 21:47 UTC: C940-341: eye read 123 blind on table138, 58/60 as settled, dropped 60/60 right. If this window stops here: table138 is written; landing rows C940-70 to C940-76 requested; Part A goes on with probes and fresh eye reads (next seed 94124) on table138.
- 21:45 UTC: C940-340: identifiers checked; mend 138 (a chart value between two values takes its label as measure); table138 written (one field). If this window stops here: table138 is written; landing rows C940-70 to C940-76 requested; Part A goes on with probes and fresh eye reads (next seed 94123) on table138.
- 21:40 UTC: C940-339: eye read 122, the last 46 figures left out beside rows: 45 right, 1 KL (ConEd, listed). All 166 read: 159 right, 7 KL, no mend. If this window stops here: table137 is written; landing rows C940-70 to C940-74 requested (C940-75 to follow for reviews 329 to 339); Part A goes on with probes and fresh eye reads (next seed 94123) on table137.
- 21:39 UTC: C940-338: eye read 121, 60 more figures left out beside rows: 57 right, 3 KL (listed); eye 120's P22 corrected to KL. 46 of the 166 left to draw. If this window stops here: table137 is written; landing rows C940-70 to C940-74 requested; Part A goes on: the last 46 figures left out beside rows (sample_partial.py --exclude eye120,eye121, seed 94122), then probes and fresh eye reads on table137.
- 21:38 UTC: C940-337: eye read 120, a new population: 60 of the 166 figures left out of sentences that give a row (sample_partial.py); 58 right, 2 KL (NextEra's copy of the merger chart); two list entries amended. If this window stops here: table137 is written; landing rows C940-70 to C940-74 requested; Part A goes on with probes and fresh eye reads (next seed 94121) on table137.
- 21:33 UTC: C940-336: eye read 119 blind (59/60 as settled); one dropped sentence never drawn before, right; settled dropped 607. If this window stops here: table137 is written; landing rows C940-70 to C940-74 requested; Part A goes on with probes and fresh eye reads (next seed 94120) on table137.
- 21:32 UTC: C940-335: periods against forms and filing dates: no change. If this window stops here: table137 is written; landing rows C940-70 to C940-74 requested; Part A goes on with probes and fresh eye reads (next seed 94119) on table137.
- 21:31 UTC: C940-334: eye read 118 blind (55/60 as settled, the 5 others the reader's, each listed); settled unchanged. If this window stops here: table137 is written; landing rows C940-70 to C940-74 requested; Part A goes on with probes and fresh eye reads (next seed 94119) on table137.
- 21:29 UTC: C940-333: grids by state; mend 137 (an ISO named only before the sentence says so, 33 rows' basis); table137 written; tests 356 passed. If this window stops here: table137 is written; landing rows C940-70 to C940-74 requested; Part A goes on with probes and fresh eye reads (next seed 94118) on table137.
- 21:26 UTC: C940-332: 24 ranged rows checked: no change. If this window stops here: table136 is written; landing rows C940-70 to C940-73 requested; Part A goes on with probes and fresh eye reads (next seed 94118) on table136.
- 21:25 UTC: C940-331: MW and qualifiers against the words; mend 136 (a qualifier set apart by 'another'); table136 written (one field changed from table135); settled 751: 576 / 128 / 47; tests 354 passed. If this window stops here: table136 is written; landing rows C940-70 to C940-73 requested; Part A goes on with probes and fresh eye reads (next seed 94118) on table136.
- 21:21 UTC: C940-330: service years checked against filing dates and date words: no change. If this window stops here: table135 is written; landing rows C940-70 to C940-72 requested; Part A goes on with probes and fresh eye reads (next seed 94118) on table135.
- 21:20 UTC: C940-329: same sentence and figure in several filings, fields compared: 13 groups of 99, no change. If this window stops here: table135 is written; landing rows C940-70 to C940-72 requested; Part A goes on with probes and fresh eye reads (next seed 94118) on table135.
- 21:19 UTC: C940-328: 9 tests for settle_dropped.py; chain 925's and 940's tests 352 passed. If this window stops here: table135 is written; landing rows C940-70 and C940-71 requested (a C940-72 row to follow with the tests); Part A goes on with probes and fresh eye reads (next seed 94118) on table135.
- 21:17 UTC: C940-327: eye read 117, a blind third read of the last 31 rows on two reads: 31/31 as settled; every settled row now has three eye reads or more but 3 settled by hand. If this window stops here: table135 is written; landing rows C940-70 and C940-71 requested; Part A goes on with probes and fresh eye reads (next seed 94118) on table135.
- 21:16 UTC: C940-326: eye read 116, a blind third read of 60 of the 90 rows settled on two reads: 59/60 as settled; CMS's 2022 ~200 MW settled as a Known limit (kind from the next entry's label); settled 751: 576 / 128 / 47. If this window stops here: table135 is written; landing rows C940-70 and C940-71 requested; Part A goes on with probes and eye reads (next: the other 30 two-read rows, seed 94117) on table135.
- 21:14 UTC: C940-325: eye read 115 blind (58/60 as settled, the 2 others the reader's; dropped as settled); settled unchanged. If this window stops here: table135 is written; landing rows C940-70 and C940-71 requested; Part A goes on with probes and fresh eye reads (next seed 94116) on table135.
- 21:12 UTC: C940-324: eye read 114 blind (58/60 as settled, the 2 others the reader's; dropped 60/60); settled unchanged. If this window stops here: table135 is written; landing rows C940-70 and C940-71 requested; Part A goes on with probes and fresh eye reads (next seed 94115) on table135.
- 21:10 UTC: C940-323: eye read 113 blind (58/60 as settled); WEC's 2.6 GW of three 2026 decks settled as a Known limit (the 500 MW's kind); settled 751: 577 / 127 / 47. If this window stops here: table135 is written; landing row C940-70 requested; Part A goes on with probes and fresh eye reads (next seed 94114) on table135.
- 21:09 UTC: C940-322: stage words across a bullet mark, 10 rows, none new. If this window stops here: table135 is written; landing row C940-70 requested; Part A goes on with probes and fresh eye reads (next seed 94113) on table135.
- 21:08 UTC: C940-321: the drawn dropped sentences settled one verdict each (606: 567 right, 12 Known limits, 17 mended, 10 a row now), `settle_dropped.py`. If this window stops here: table135 is written; landing row C940-70 requested; Part A goes on with probes and fresh eye reads (next seed 94113) on table135.
- 21:05 UTC: C940-320: eye read 112 blind (55/60 as settled, the 5 others the reader's; dropped 60/60) and the dropped sentences of eye reads 110 and 111, missed before (59 + 1 Known limit; 58 + 2 Known limits); settled unchanged 580 / 124 / 47. If this window stops here: table135 is written; landing row C940-70 requested; Part A goes on with probes and fresh eye reads (next seed 94113) on table135.
- 21:02 UTC: C940-319: the Known limits list (38 entries) read again on table135: WEC's no-state counts corrected (Port Washington 19, corridor 6), PG&E's March figures made exact. If this window stops here: table135 is written; landing row C940-70 requested; Part A goes on with probes and fresh eye reads (next seed 94112) on table135.
- 20:59 UTC: C940-318: rows settled right beside the Known limits entries naming their figure: 3 settled as Known limits (Evergy 1.4 GW, FirstEnergy ~95 GW, Black Hills 75 MW option), the PPL entry marked mended; settled 751: 580 / 124 / 47. If this window stops here: table135 is written; landing row C940-70 requested; Part A goes on with probes and fresh eye reads (next seed 94112) on table135.
- 20:57 UTC: C940-317: eye read 111 blind (53/60 as settled; 6 the reader's); AES Indiana's 390 MW (3 rows) settled as the list's entry; settled 751: 583 / 121 / 47. If this window stops here: table135 is written; landing row C940-70 requested; Part A goes on with probes and fresh eye reads (next seed 94112) on table135.
- 20:54 UTC: C940-316: like rows' settled verdicts side by side; 6 corrected (DTE's two 4 GW to right; 3 Oncor base load and WEC's 3,200 MW to Known limits); settled 751: 586 / 118 / 47. If this window stops here: table135 is written; landing row C940-70 requested; Part A goes on with probes and fresh eye reads (next seed 94111) on table135.
- 20:51 UTC: C940-315: eye read 110, blind first pass; 4 settled verdicts corrected to the Known limits list (3 CenterPoint Houston rows, AES's 1.2 GW sub-bullet); settled 751: 588 / 116 / 47. If this window stops here: table135 is written; landing row C940-70 requested; Part A goes on with probes and fresh eye reads (next seed 94111) on table135.
- 20:47 UTC: C940-314: 114 Forms 8-K of which no document was read, listed (docs/state/c940/cover_only_8k.csv); mends 134 (an unanswered index is a failed document) and 135 (the coverage notes built again); table135 written (rows as table133's). If this window stops here: table135 is written; landing row C940-70 requested; Part A goes on with probes and fresh eye reads (next seed 94110) on table135.
- 20:40 UTC: C940-313: PG&E's 18 never-drawn deck rows read, 18 right; C940-312's 'every row read' corrected; now true. If this window stops here: table133 is written; landing row C940-69 requested; Part A goes on with probes and fresh eye reads (next seed 94110) on table133.
- 20:39 UTC: C940-312: the 6 rows no eye read had drawn, read (4 right, 2 Q4); every row of table133 read by eye at least once. If this window stops here: table133 is written; landing row C940-69 requested; Part A goes on with probes and fresh eye reads (next seed 94109) on table133.
- 20:37 UTC: C940-311: eye read 107, first pass written blind (54/60 as settled; the 6 others the reader's, each settled verdict holds on a full read); dropped 60 of 60. If this window stops here: table133 is written; landing row C940-69 requested; Part A goes on with probes and fresh eye reads (next seed 94108) on table133.
- 20:35 UTC: C940-310: Part F's sheet on table133 against table113's: every change by a recorded mend. If this window stops here: table133 is written; landing row C940-69 requested; Part A goes on with probes and fresh eye reads (next seed 94107) on table133.
- 20:34 UTC: C940-309: eye read 106 (51/6/3, every verdict as settled after one correction; dropped 60 of 60). If this window stops here: table133 is written; landing row C940-69 requested; Part A goes on with probes and fresh eye reads (next seed 94107) on table133.
- 20:32 UTC: C940-308: every quotation looked for in the documents; 16 corrected to the documents' words (no figure changed); the quoting convention stated at the page's head. If this window stops here: table133 is written; landing row C940-69 requested; Part A goes on with probes and fresh eye reads (next seed 94106) on table133.
- 20:26 UTC: C940-307: eye read 105 (49/6/5, every verdict as settled; dropped 60 of 60). If this window stops here: table133 is written; landing row C940-69 requested; Part A goes on with probes and fresh eye reads (next seed 94106) on table133.
- 20:24 UTC: C940-306: no earlier value is a generic row; state and grid agree on every figure. If this window stops here: table133 is written; landing row C940-69 requested; Part A goes on with probes and fresh eye reads (next seed 94105) on table133.
- 20:23 UTC: C940-305: eye read 104 (51/5/4, every verdict as settled); chain 900's Exelon and NorthWestern rows hold no earlier value compared with (two Exelon restatements stand). If this window stops here: table133 is written; landing row C940-69 requested; Part A goes on with probes and fresh eye reads (next seed 94105) on table133.
- 20:22 UTC: C940-304: eye read 103 (chain 900's cell-checked rows: 59 of 60 right); mend 133 (chain 900's FirstEnergy reader's 3 earlier values left out, rule 2); table133 written at 20:19 UTC, 988 rows; 341 tests; landing row C940-69 requested. If this window stops here: table133 is written; landing row C940-69 requested; Part A goes on with probes and fresh eye reads (next seed 94104) on table133.
- 20:15 UTC: C940-303: eye reads 101 (50/6/4) and 102 (the 19 rows still read once: all agree); C940-301's 'every row read twice' was wrong by a count on spaces, fixed; now true: 750 rows, 591 right, 112 Known limits, 47 not sure. If this window stops here: table132 is written; landing row C940-68 requested; Part A goes on with probes and fresh eye reads (next seed 94103) on table132.
- 20:11 UTC: C940-302: every sentence of the extract that gives no row has been read (579 drawn, the last read at mend 128). If this window stops here: table132 is written; landing row C940-68 requested; Part A goes on with probes on table132.
- 20:10 UTC: the review's opening gives the settled verdicts (750 rows read at least twice: 591 right, 112 Known limits, 47 not sure), counted again by `review_counts.py` from `settled_verdicts.csv`. If this window stops here: table132 is written; landing row C940-68 requested; Part A goes on with probes on table132.
- 20:09 UTC: C940-301: eye read 100, a blind second read of the 102 single-read rows (agrees on 98; the 4 others each a listed Known limit missed); settled on table132: 750 rows, each read at least twice, 591 right, 112 Known limits, 47 not sure. If this window stops here: table132 is written; landing row C940-68 requested; Part A goes on with probes on table132.
- 20:07 UTC: C940-300: the table's edges (MW against value and unit, smallest and largest by status, far service years): all as written, no mend. If this window stops here: table132 is written; landing row C940-68 requested; next, a blind second read of the 102 rows only one eye read has judged (eye reads 100 and 101).
- 20:06 UTC: C940-299: eye read 99 (the 45 rows no draw had judged: 29 right, 14 Known limits, 1 Q4, 1 not right and mended by mend 132; dropped 60 of 60); settled verdicts on table132: 750 of 751 rows (595 right, 108 Known limits, 47 not sure), after a fix to settle_verdicts.py's field check; Cloverleaf's copies added to the Known limits list. If this window stops here: table132 is written; landing row C940-68 requested; every generic row has a verdict; Part A goes on with probes and fresh eye reads (next seed 94100) on table132.
- 20:03 UTC: C940-298: mend 132 (a bullet led by one state's postal code gives that state: FirstEnergy's WV 6 GW); table132 written under the lock at 20:02 UTC (one field changed); 340 tests pass. If this window stops here: table132 is written; landing row C940-68 to be requested for it; eye read 99 (the 45 rows no eye read had judged, `--exclude-settled`) is drawn and half read; Part A goes on on table132.
- 19:58 UTC: C940-297: one verdict for each drawn kept row of table131 (706 rows: 566 right, 94 Known limits, 46 not sure; 101 rows had been judged differently between reads, settled by the Known limits list and open questions; four corrections to earlier eye reads; FirstEnergy's 14,365 MW added to the Known limits list). If this window stops here: table131 is written; landing row C940-67 requested; Part A goes on with eye reads (next seed 94099, with `past_verdicts.py` beside each draw and `settle_verdicts.py` after) and probes on table131.
- 19:54 UTC: C940-296: eye read 98 on table131 (51 of 60 rows right, 6 Known limits, 3 Q4; dropped 60 of 60), no mend. If this window stops here: table131 is written; landing row C940-67 requested; Part A goes on with eye reads (next seed 94099) and probes on table131.
- 19:50 UTC: C940-295: every row that differs between table113 (read whole) and table131 read (19 changed rows, each by a recorded mend; 22 new rows right), no mend. If this window stops here: table131 is written; landing row C940-67 requested; Part A goes on with eye reads (next seed 94098) and probes on table131.
- 19:49 UTC: C940-294: eye read 97 on table131 (42 of 60 rows right, 13 Known limits, 5 Q4; dropped 60 of 60), no mend. If this window stops here: table131 is written; landing row C940-67 requested; Part A goes on with eye reads (next seed 94098) and probes on table131.
- 19:48 UTC: C940-293: any dropped figure kept nowhere that day with load and stage words just before (51, each left out by a written rule), no mend. If this window stops here: table131 is written; landing row C940-67 requested; Part A goes on with eye reads (next seed 94097) and probes on table131.
- 19:47 UTC: C940-292: figures dropped with no load word beside them and kept nowhere that day (23, all right to leave out), no mend. If this window stops here: table131 is written; landing row C940-67 requested; Part A goes on with eye reads (next seed 94097) and probes on table131.
- 19:46 UTC: C940-291: eye read 96 on table131 (48 of 60 rows right, 8 Known limits, 4 Q; dropped 59 of 60, 1 Known limit: PSE&G's slides' 9,400 MW, added to the limit on slides whose text runs together), no mend. If this window stops here: table131 is written; landing row C940-67 requested; Part A goes on with eye reads (next seed 94097) and probes on table131.
- 19:45 UTC: C940-290: no-state rows whose sentence names one state, on table131 (23 of 264; none new to mend), no mend. If this window stops here: table131 is written; landing row C940-67 requested; Part A goes on with eye reads (next seed 94096) and probes on table131.
- 19:44 UTC: C940-289: eye read 95 on table131 (54 of 60 rows right, 3 Known limits, 3 Q; dropped 59 of 60, 1 Known limit), no mend. If this window stops here: table131 is written; landing row C940-67 requested; Part A goes on with eye reads (next seed 94096) and probes on table131.
- 19:43 UTC: C940-288: kind beside a data-center company's name (14 rows; 8 name Digital Realty, Microsoft or Oracle without "data center"), a Known limit, no mend. If this window stops here: table131 is written; landing row C940-67 requested; Part A goes on with eye reads (next seed 94095) and probes on table131.
- 19:42 UTC: C940-287: eye read 94 on table131 (54 of 60 rows right, 3 Known limits, 3 Q4; dropped 59 of 60, 1 Known limit), no mend. If this window stops here: table131 is written; landing row C940-67 requested; Part A goes on with eye reads (next seed 94095) and probes on table131.
- 19:41 UTC: C940-286: eye read 93 on table131 (49 of 60 rows right, 9 Known limits, 2 Q4; dropped 60 of 60); probes of words across a bullet or footnote mark before a figure (none lost), no mend. If this window stops here: table131 is written; landing row C940-67 requested; Part A goes on with eye reads (next seed 94094) and probes on table131.
- 19:37 UTC: C940-285: dropped figures with load and a stage before and a not-load word after (18; 17 right); mend 131 (the words after a figure end at the next bullet: FirstEnergy's WV ~6 GW); table131 written at 19:36 UTC (991 rows). If this window stops here: add landing row C940-67 for table131 if it is not there; Part A goes on with eye reads (next seed 94093) and probes on table131.
- 19:33 UTC: C940-284: figures dropped as a peak (51; 49 peaks, 2 load given elsewhere in the same exhibit), no mend. If this window stops here: table130 is written; landing row C940-66 requested; Part A goes on with eye reads (next seed 94093) and probes on table130.
- 19:32 UTC: C940-283: eye read 92 on table130 (48 of 60 rows right, 7 Known limits, 5 Q4; dropped 60 of 60), no mend. If this window stops here: table130 is written; landing row C940-66 requested; Part A goes on with eye reads (next seed 94093) and probes on table130.
- 19:31 UTC: C940-282: figures a document gives more than once, copies compared (64 differ, 59 only in wording; one chart's second 4 GW label lost, a Known limit), no mend. If this window stops here: table130 is written; landing row C940-66 requested; Part A goes on with eye reads (next seed 94092) and probes on table130.
- 19:30 UTC: C940-281: eye read 91, the first on table130 (45 of 60 rows right, 9 Known limits, 6 Q4; dropped 60 of 60), no mend. If this window stops here: table130 is written; landing row C940-66 requested; Part A goes on with eye reads (next seed 94092) and probes on table130.
- 19:29 UTC: C940-280: eye read 90 (41 of 60 rows right, 13 Known limits, 5 Q4, 1 not right; dropped 60 of 60); **mend 130** (demand at distribution level is not large load: CenterPoint's 2 GW of 27 October 2026); **table130 written** at 19:27 UTC, 990 rows, 750 found again, PASS; 336 tests. If this window stops here: table130 is written; landing row C940-66 requested; Part A goes on with eye reads (next seed 94091) and probes on table130.
- 19:24 UTC: C940-279: stages taken from the figure before across a bullet, 9 rows (DTE's 3-4 GW, the class right, the cause traced to an earlier rule; Oncor's three as read before), no mend; the Known limit for run-together slides updated for mend 129. If this window stops here: table129 is written; landing row C940-65 requested; Part A goes on with eye reads (next seed 94090) and probes on table129.
- 19:22 UTC: C940-278: eye read 89, the first on table129 (47 of 60 rows right, 9 Known limits, 4 Q4; dropped 59 of 60, 1 Known limit), no mend. If this window stops here: table129 is written; landing row C940-65 requested; Part A goes on with eye reads (next seed 94090) and probes on table129.
- 19:20 UTC: C940-277: eye read 88 on table128 (50 of 60 rows right, 7 Known limits, 3 Q4 or Q5; dropped 60 of 60); stage words taken across bullets probed (73 rows); **mend 129** (words two bullets on are not the figure's, a card's fields excepted; Sempra's 26 GW of 2024 now not stated); **table129 written** at 19:19 UTC, 990 rows, 750 found again, PASS; 334 tests. If this window stops here: table129 is written; landing row C940-65 requested; Part A goes on with eye reads (next seed 94089) and probes on table129.
- 19:10 UTC: C940-275 and C940-276: eye read 87, the first on table125 (58 of 60 rows right, 2 Known limits; dropped 60 of 60); figures with "load" or "demand" just after them that the extract never kept (105 distinct, most peaks, plants or thresholds); **mends 126 to 128** (more key words after a figure's unit and "datacenter"; a financial interest is no stage; what transmission projects support is not load); extract rebuilt for 7 parents from the saved text, 10 sentences added, none lost; **table128 written** at 19:08 UTC, 990 rows, 750 found again, PASS; 332 tests; sheets, counts, opening lines and method note on table128. If this window stops here: table128 is written; landing row C940-64 requested; Part A goes on with eye reads (next seed 94088) and probes on table128.
- 18:57 UTC: C940-270 to C940-274: stage probes and rows moved since table117, as before; eye reads 85 and 86 (51 and 53 of 60, a new Known limit); figures the extract never kept read in the saved text (besides WEC's, mended, 4 load figures in 3 documents are missing: 3 are rows from another copy, PPL's 8,000 MW is in no row; Known limits); **mend 125** ("MW of new customer demand" a key word, WEC's 500 MW in three decks); extract rebuilt for 4 parents from the saved text, no request; **table125 written** at about 18:56 UTC, 981 rows, 741 found again, PASS; 326 tests; sheets, counts, opening lines and method note on table125. If this window stops here: table125 is written; landing row C940-63 requested; Part A goes on with eye reads (next seed 94087) and probes on table125.
- 18:34 UTC: C940-264 to C940-269, no mend: eye reads 81 to 84 (55, 51, 52 and 57 of 60 rows right, the rest Known limits or Q6; dropped 59 and 60 of 60 each); rows alike within a document (C940-265); the method note counts eye reads 64 to 82 (1,005 of 1,140 rows right, 122 charts or slides with no state, 6 from a neighbouring name on one slide; C940-267). If this window stops here: table124 is written and its landing row C940-62 requested; Part A goes on with eye reads (next seed 94085) and probes on table124.
- 18:28 UTC: C940-257 to C940-263, no mend: service years and found again on table124 (as before); eye reads 78 to 80 (56, 53 and 51 of 60 right, the rest Known limits or Q6; 60 of 60 dropped each); the questions' counts hold; eye reads 64 to 80 together (88% right, 11% Known limits). If this window stops here: table124 is written and its landing row C940-62 requested; Part A goes on with eye reads (next seed 94081) and probes on table124.
- 18:23 UTC: eye read 77 (C940-255); **mend 124** (C940-256): the header's Retrieved line gives the documents' fetch times, the build time its own line; table124 (rows as table123's) **written** at 18:22:22 to 18:22:45 UTC, 978 rows, 738 found again, PASS; 324 tests; sheets, counts and opening lines on it; landing row C940-62. If this window stops here: the table is written; Part A goes on with eye reads and probes on table124.
- 18:17 UTC: eye reads 75 and 76 (C940-250, C940-253), the rare stage bases (C940-249), not-load drops by another bullet (C940-251), figures in two exhibits of one filing (C940-252, the method note says it); **table123 written** under `lock.py run` at 18:15:53 to 18:16:16 UTC (C940-254): 978 rows, 738 found again, PASS, sha256 in `runs/c940/table123.sha256`; the steps of `runs/c940/after_write123.md` done; landing row C940-61. The data machine's own daily run of 17:00 UTC waited 60 minutes for GitHub's daily run's lock and did not run (`runs/data_machine_daily.out` in the main checkout, Last Result 1): not this chain's to start. If this window stops here: the table is written; Part A goes on with eye reads and probes on table123; a new mend writes again only by a new after_writeN.md.
- 18:07 UTC: whose and found again (C940-244); eye read 74 and **mend 123** (C940-245): companies named together in the sentence before give the parent (PPL's 2.3 GW, 1 row); table123 built, 322 tests, 738 found again. If this window stops here: table123 waits for the lock; follow `runs/c940/after_write123.md` (it replaces after_write122.md).
- 18:03 UTC: eye read 73 (C940-242); rows under a subsidiary's CIK (C940-241); **mend 122** (C940-243): Exelon's deck columns written as the parent ("Exelon Corp", "Exelon Corp (Mid-Atlantic)"), 22 rows; table122 built, 320 tests, 738 found again. If this window stops here: table122 waits for the lock; follow `runs/c940/after_write122.md` (it replaces after_write121.md).
- 17:58 UTC: eye reads 71 and 72 (C940-235, C940-237), the continuing rows (C940-236), the Known limits' share in draws (C940-238), MW against the figure as written (C940-239); **mend 121** (C940-240): 221 rows of chain 900's readers take their accession from the SEC address; table121 built, 318 tests, 738 found again. If this window stops here: table121 waits for the lock; follow `runs/c940/after_write121.md` (it replaces after_write120.md).
- **17:49 UTC.** C940-230 to C940-232, no mend: eye reads 68 and 69 (56 and 60, 51 and 60 of 60, the rest Known limits); one figure with two statuses in one document (3, as C940-155); the figures left out that changed since table84 (42 new, 2 gone, each from a mend; every repeat has a kept row). The steps after table120's write are in `runs/c940/after_write120.md` (with `runs/c940/opening120.py` for the review's opening lines); the lock is still the daily run's.

- **17:44 UTC.** C940-224 to C940-229, no mend: eye reads 66 and 67 (53 and 59, 52 and 60 of 60, the rest Known limits); the 159 not-stated rows again by group; every row changed since table104 and every large row changed since table52 traced to its mend; each company's states; PG&E decks outside chain 900's table (none loses a figure). WEC's I-94 rows and CenterPoint's Houston rows added to the no-state Known limit. The lock is still the daily run's: table120 (mends 85 to 120) waits to be written. Next: further eye reads and probes; write table120 once the lock is free.

- **17:37 UTC.** C940-221 and C940-222: the builder's drops for chain 900's readers lose nothing (60 of 60); eye read 65 (53 and 59 of 60, the rest Known limits); mend 120 (Exelon's 17 GW of 12 February 2025, asked from the deck's own "large load pipeline"); PG&E's deck of 24 April 2025 added to Known limits. table120: 978 rows, 738 found again, 316 tests pass. **If this window stops here:** as at 17:30, but write `runs/c940/table120` ("mends 85 to 120").

- **17:30 UTC.** C940-215 to C940-220: Q7's full extent (23 Fortis figures), not-load figures with a load noun (12), every threshold (219), every repeat has a kept row (154), every no-load-word figure (165; CenterPoint's chart segment added to Known limits); eye read 64 (58 and 59 of 60) and mends 118 and 119 (PG&E deck figures chain 900's table does not give: 40 MW in service, 10 GW of pre-application interest, 1.8 GW). table119: 978 rows, 738 found again, 0 failed, 314 tests pass. **If this window stops here:** when `lock.py status` shows no holder (not 17:00 to about 23:00 UTC), from erw-c940: `$PY /c/Users/Shared/Documents/erw/warehouse/lock.py run --task "c940 large-load table (internal), mends 85 to 119" --minutes 30 -- bash runs/c940/write_internal.sh runs/c940/table119 > runs/c940/write119.out 2>&1`, then copy coverage, regenerate the Part D, E and F sheets into docs/state/c940, run review_counts with `--table runs/c940/table119` and keep its CSV, update the review's opening lines and add landing row C940-61 (replacing C940-60) on table119.

- **17:16 UTC.** C940-208 to C940-214: stages from the sentence before (42) and from the figure before (65) read in full; eye read 63 (56 and 60 of 60); parent rows with a company named near (14); figures left out for totals, changes, peaks, resources and others (215 read), all right; the "for a total of" rule written into the method. table117 stands as the table to write. **If this window stops here:** as at 17:09, write table117.

- **17:09 UTC.** C940-206 (every "Known limits" claim of the eye reads against the section: 3 cases listed), C940-207 (every "not sure" case read; mend 117, a sub-bullet reads its lead-in; AES's 2.1 GW and 310 MW of 2025 under agreement). table117 built: 974 rows, 734 found again, 310 tests pass. **If this window stops here:** write table117 (not table115 or 116) outside 17:00 to ~23:00 UTC with `lock.py run ... -- bash runs/c940/write_internal.sh runs/c940/table117`, then the sheets and a new landing row C940-61 on table117.

- **16:59 UTC.** C940-204 (company against nearer siblings, none), C940-205 (eye read 62; mend 116, the merger slide's 132 GW and 21 GW in Dominion's copy are another body's). table116 built: 974 rows, 734 found again, 308 tests pass. Lock held by the daily run (expires by 19:54). **If this window stops here:** write table116 (not table115) outside 17:00 to ~23:00 UTC with `lock.py run ... -- bash runs/c940/write_internal.sh runs/c940/table116`, then the sheets and a new landing row C940-61 on table116.

- 16:48 UTC (session 26023): eye reads 60 and 61 on table115 (54 of 60 right each, the rest Known limits; dropped 60 of 60);
  Q7 for Samuel (Fortis's report of TEP's 600 MW full build; default no, a Known limit); grid against state, service
  years, the one figure not found again (PG&E's 1,400 MW, printed apart from its label): no change (C940-194 to 198).
  table115 validated in place (exit 0); sheets previewed in `runs/c940/preview115/` (Part D first 28 lines, by quarter 24,
  Part F 87 differ from the written sheets; Part E none). Lock held by the GitHub daily run. If this window stops here:
  write table115 as the 16:42 entry says, outside 17:00 to ~23:00 UTC.
- 16:42 UTC (session 26023): the same sentence across filings read the same (C940-192, no change); qualifiers read,
  mend 115 (Ameren's ranges written with "to"), table115 (974 rows, 734 found again, 306 tests; C940-193). Lock held by
  the GitHub daily run. If this window stops here: write table115 by `lock.py run --task "c940 large-load table
  (internal), mends 85 to 115" --minutes 30 -- bash runs/c940/write_internal.sh runs/c940/table115`, outside 17:00 to
  ~23:00 UTC, then the sheets, review_counts (keep the CSV), the opening lines and a landing row.
- 16:38 UTC (session 26023): eye read 59 on table113 (kept 57 of 60 right, 2 Known limits, 1 mended; dropped 60 of 60);
  mend 114 (a figure that only continues the one before takes its kind: Black Hills's crypto customer's 75 MW), table114
  (974 rows, 734 found again, 304 tests). Also C940-189 (rows equal to sums of others, no change) and C940-190 (AF-C940-2
  and 5 brought to table113). Lock still held by the GitHub daily run. If this window stops here: write table114 by
  `lock.py run --task "c940 large-load table (internal), mends 85 to 114" --minutes 30 -- bash runs/c940/write_internal.sh
  runs/c940/table114`, outside 17:00 to ~23:00 UTC, then the sheets, review_counts (keep the CSV), the opening lines and
  a landing row.
- 16:31 UTC (session 26023): table113 validated in place (exit 0, 974 rows, nothing written; `runs/c940/table113.validate_dry.out`); drive C 30.0 GB free; the lock still held by the GitHub daily run. Dates and states against the figure checked (C940-188). If this window stops here: write table113 by the same command with `runs/c940/table113` and "mends 85 to 113", outside 17:00 to ~23:00 UTC.
- 16:29 UTC (session 26023): kind and stage each checked against the figure's own window (C940-186, C940-187): no change. Table113 waits for the lock. If this window stops here: write table113 by the same command with `runs/c940/table113` and "mends 85 to 113".
- 16:27 UTC (session 26023): repeats recounted and method note updated (C940-184); figures not taken on table113 and eye read 58 of 60 not taken, all right (C940-185). Table113 waits for the lock. If this window stops here: write table113 by the same command with `runs/c940/table113` and "mends 85 to 113".
- 16:25 UTC (session 26023): Q6 added for Samuel (AES's 310 MW retail supply; default: stays as read; C940-183). Table113 waits for the lock. If this window stops here: write table113 by the same command with `runs/c940/table113` and "mends 85 to 113".
- 16:25 UTC (session 26023): eye read 57 on table113: kept 53/60 right, 6 Known limits, 1 not sure; dropped 60/60; no change (C940-182). Table113 waits for the lock. If this window stops here: write table113 by the same command with `runs/c940/table113` and "mends 85 to 113".
- 16:23 UTC (session 26023): the 26 Known limits read again on table113: 6 updated (C940-180). Table113 waits for the lock. If this window stops here: write table113 by the same command with `runs/c940/table113` and "mends 85 to 113".
- 16:21 UTC (session 26023): what writing table113 changes, previewed aside (C940-179): 974 rows; Part D first figures of IDACORP and ConEd go (not data centers), Otter Tail's moves to May 2022. Table113 waits for the lock. If this window stops here: write table113 by the same command with `runs/c940/table113` and "mends 85 to 113".
- 16:20 UTC (session 26023): status drift across filings, 7 groups, all as the documents say; probes clean on table113 (C940-178). Part E has no state left. Table113 waits for the lock. If this window stops here: write table113 by the same command with `runs/c940/table113` and "mends 85 to 113".
- 16:17 UTC (session 26023): eye read 56 on table113: kept 53/60 right, 7 Known limits; dropped 60/60; no change. Table113 waits for the lock. If this window stops here: write table113 by the same command with `runs/c940/table113` and "mends 85 to 113".
- 16:15 UTC (session 26023): Exelon, PG&E and FirstEnergy read; every company now read whole (C940-165 to C940-176), no change. Table113 waits for the lock. If this window stops here: write table113 by the same command with `runs/c940/table113` and "mends 85 to 113".
- 16:14 UTC (session 26023): the remaining 34 companies read whole; mend 112 (other load named before the sentence) and mend 113 (no kind on a "none named" row). Table113 built and verified (974 rows), NOT written (lock held). Next: FirstEnergy, PG&E and Exelon read whole. If this window stops here: write table113 by the same command with `runs/c940/table113` and "mends 85 to 113".
- 16:10 UTC (session 26023): every Black Hills, Pinnacle West, PPL, AES and Alliant row read (57 groups, no change). Table111 waits for the lock. If this window stops here: write table111 by the same command with `runs/c940/table111` and "mends 85 to 111".
- 16:09 UTC (session 26023): every Ameren, AEP and CenterPoint row read; mend 111 (stage words a sentence says are lacking); three Known limits brought up to date. Table111 built and verified (974 rows), NOT written (lock held). If this window stops here: write table111 by the same command with `runs/c940/table111` and "mends 85 to 111".
- 16:07 UTC (session 26023): every MDU row read (15 groups, all right). Table110 waits for the lock. If this window stops here: write table110 by the same command with `runs/c940/table110` and "mends 85 to 110".
- 16:06 UTC (session 26023): every Sempra row read (63 groups; 59 right, 4 Known limits). Table110 waits for the lock. If this window stops here: write table110 by the same command with `runs/c940/table110` and "mends 85 to 110".
- 16:06 UTC (session 26023): every WEC row read (26 groups, all right); data-center company names probed (5 rows, a Known limit). Table110 waits for the lock. If this window stops here: write table110 by the same command with `runs/c940/table110` and "mends 85 to 110".
- 16:05 UTC (session 26023): every NorthWestern row read (46 groups, all right). Table110 waits for the lock. If this window stops here: write table110 by the same command with `runs/c940/table110` and "mends 85 to 110".
- 16:04 UTC (session 26023): every DTE row read (43 groups, all right). Table110 waits for the lock. If this window stops here: write table110 by the same command with `runs/c940/table110` and "mends 85 to 110".
- 16:03 UTC (session 26023): sentences left out of the extract for want of a key word read (51; 1 large load, PolyMet, a Known limit). Table110 waits for the lock. If this window stops here: write table110 by the same command with `runs/c940/table110` and "mends 85 to 110".
- 16:02 UTC (session 26023): unseen figures probed (extract and saved text); mend 110 (a footnote digit on the unit, "~2,100 MW2"). Table110 built and verified (974 rows), NOT written (lock held). If this window stops here: write table110 by the same command with `runs/c940/table110` and "mends 85 to 110".
- 15:58 UTC (session 26023): every CMS row read (24 right, 9 Known limits, 1 mended); mend 109 (a footnote letter on the unit, "~195 MWb"). Table109 built and verified (973 rows), NOT written (lock held). If this window stops here: write table109 by the same command with `runs/c940/table109` and "mends 85 to 109".
- 15:55 UTC (session 26023): eye read 55 (56/60 kept right, 60/60 dropped), no change. Table108 waits for the lock. If this window stops here: write table108 by the same command with `runs/c940/table108` and "mends 85 to 108".
- 15:55 UTC (session 26023): two probes (not-stated stage words 10/10 right; kinds from words after, 9 read); mend 108 (large load words before another item's data-center words). Table108 built and verified (971 rows), NOT written (lock held). If this window stops here: write table108 by the same command with `runs/c940/table108` and "mends 85 to 108".
- 15:52 UTC (session 26023): eye read 54 (56/60 kept right, 60/60 dropped); mend 107 (a copy with no state or no date words joins the stated copy). Table107 built and verified (971 rows), NOT written (lock held). If this window stops here: write table107 by the same command with `runs/c940/table107` and "mends 85 to 107".
- 15:49 UTC (session 26023): eye read 53 (56/60 kept right, 60/60 dropped); mend 106 (an expected figure takes no stage from the one before); two review corrections. Table106 built and verified (975 rows), NOT written (lock held). If this window stops here: write table106 by the same command with `runs/c940/table106` and "mends 85 to 106".
- 15:45 UTC (session 26023): eye read 52 (49/60 kept right, 60/60 dropped); mend 105 (a state only in the figure's own sub-bullet); a trial mend not kept. Table105 built and verified (975 rows), NOT written (lock held). If this window stops here: write table105 by the same command with `runs/c940/table105` and "mends 85 to 105".
- 15:41 UTC (session 26023): in-service rows read again; mend 104 (a chart's earlier quarter column is left out); table104 built and verified (975 rows), NOT written (lock held). If this window stops here: write table104 by the same command with `runs/c940/table104` and "mends 85 to 104".
- 15:37 UTC (session 26023): mend 103 (a copy with no stage repeats the same figure given its stage); table103 built and verified (978 rows), NOT written (lock held). If this window stops here: write table103 by the same command with `runs/c940/table103` and "mends 85 to 103".
- 15:35 UTC (session 26023): eye read 51 on table102 (55/60 kept right, none not right; 60/60 dropped) (C940-154). Table102 still waits for the lock.
- 15:34 UTC (session 26023): rows with no state read; mends 100 (the grid named gives the parent's one state in it), 101 (a state only inside the figure's own ■ bullet) and 102 (a copy with no state repeats the same figure with one state); table102 built and verified (991 rows), NOT written (lock held). If this window stops here: write table102 by the same command with `runs/c940/table102` and "mends 85 to 102".
- 15:28 UTC (session 26023): eye read 50 (51/60 kept right, 60/60 dropped), mend 99 (companies named together give their shared state); table99 built and verified, NOT written (lock held). If this window stops here: write table99, not table98, by the same command with `runs/c940/table99` and "mends 85 to 99".
- 15:26 UTC (session 26023): every repeat beside the row it repeats read (124 pairs; restatements, and four charts whose equal values join: a Known limit) (C940-151). Table98 still waits for the lock.
- 15:24 UTC (session 26023): peaks and sensitivities read; mends 97 (a row of Oncor's Active Requests table is load) and 98 (two table labels are two figures; repeat rule now `drop_repeats` in build_table.py); table98 built and verified (1,004 rows), NOT written (the daily run holds the lock). If this window stops here: when the lock is free and it is outside 17:00 to ~23:00 UTC, write table98 (`lock.py run --task "c940 large-load table (internal), mends 85 to 98" --minutes 30 -- bash runs/c940/write_internal.sh runs/c940/table98`), rebuild the sheets, add a landing row.
- 15:18 UTC (session 26023): repeats (125, each with its row) and thresholds of 300 MW or more (35, all right) checked (C940-149). Table96 still waits for the lock.
- 15:18 UTC (session 26023): company against state and grid (none outside) and rows of 60 MW or less (26, all right) read; method note item 6 points to the later bases (C940-148). Table96 still waits for the lock.
- 15:16 UTC (session 26023): eye read 49 on table96 (52 of 60 right, none not right; 60 of 60); nothing to mend (C940-147). Table96 still waits for the lock.
- 15:15 UTC (session 26023): rows of other load (35) and service years before filing (1) read; nothing to mend (C940-146). Table96 still waits for the lock.
- 15:14 UTC (session 26023): eye read 48 on table96 (49 of 60 right, none not right; 60 of 60); nothing to mend. Table96 still waits for the lock (same line as below).
- 15:13 UTC (session 26023): state and grid against EIA-861 read (all 92 outside the parent's states right); mend 96 (the state's companies' one balancing authority; 84 rows gain a grid); table96 built and verified (1,002 rows), NOT written (the daily run holds the lock). If this window stops here: when the lock is free and it is outside 17:00 to ~23:00 UTC, write table96 (`lock.py run --task "c940 large-load table (internal), mends 85 to 96" --minutes 30 -- bash runs/c940/write_internal.sh runs/c940/table96`), rebuild the sheets, add a landing row.
- 15:09 UTC (session 26023): eye read 47 (49 of 60, 60 of 60); mend 95 (Washington the state, guarded; 6 Avista rows gain WA); table95 built and verified (1,002 rows), NOT written (the daily run holds the lock). If this window stops here: when the lock is free and it is outside 17:00 to ~23:00 UTC, write table95 (`lock.py run --task "c940 large-load table (internal), mends 85 to 95" --minutes 30 -- bash runs/c940/write_internal.sh runs/c940/table95`), rebuild the sheets, add a landing row.
- 15:05 UTC (session 26023): mend 94 (a list heading naming one state; 46 NorthWestern rows gain MT); table94 built and verified (1,002 rows), NOT written (the daily run holds the lock). If this window stops here: when the lock is free and it is outside 17:00 to ~23:00 UTC, write table94 (`lock.py run --task "c940 large-load table (internal), mends 85 to 94" --minutes 30 -- bash runs/c940/write_internal.sh runs/c940/table94`), rebuild the sheets, add a landing row.
- 15:04 UTC (session 26023): eye read 46 (49 of 60, 60 of 60); mends 92 (the text before gives the one state, guarded; 43 rows) and 93 (a total takes no state named beside another figure; 1 row); table93 built and verified (1,002 rows), NOT written (the daily run holds the lock). If this window stops here: when the lock is free and it is outside 17:00 to ~23:00 UTC, write table93 (`lock.py run --task "c940 large-load table (internal), mends 85 to 93" --minutes 30 -- bash runs/c940/write_internal.sh runs/c940/table93`), rebuild the sheets, add a landing row.
- 14:58 UTC (session 26023): service dates read; mends 90 (NorthWestern items' Start Date, 32 rows) and 91 (2035F, between now and 2032; 3 rows); table91 built and verified, NOT written (the daily run holds the lock). If this window stops here: when the lock is free and it is outside 17:00 to ~23:00 UTC, write table91 (`lock.py run --task "c940 large-load table (internal), mends 85 to 91" --minutes 30 -- bash runs/c940/write_internal.sh runs/c940/table91`), rebuild the sheets, add a landing row.
- 14:54 UTC (session 26023): mends 88 (Black Hills aliases, with a guard) and 89 (the kind label says sentence or text before); table89 built and verified (1,003 rows), NOT written (the daily run holds the lock). If this window stops here: when the lock is free and it is outside 17:00 to ~23:00 UTC, write table89 (`lock.py run --task "c940 large-load table (internal), mends 85 to 89" --minutes 30 -- bash runs/c940/write_internal.sh runs/c940/table89`), rebuild the sheets, add a landing row.
- 14:48 UTC (session 26023): eye read 45 (54 of 60 rows right, 59 of 60 sentences); mend 87 (one state's customer count gives the state, 2 rows gain NJ); table87 built and verified, NOT written (the daily run holds the lock). If this window stops here: when the lock is free and it is outside 17:00 to ~23:00 UTC, write table87 (`lock.py run --task "c940 large-load table (internal), mends 85 to 87" --minutes 30 -- bash runs/c940/write_internal.sh runs/c940/table87`), rebuild the sheets, add a landing row.
- 14:43 UTC (session 26023): continues-the-figure-before rows read (55, all right; NorthWestern item by item); review C940-137. Table86 still waits for the lock.
- 14:42 UTC (session 26023): not-load figures behind looser trigger words read (38 near load words, all right in outcome); review C940-136. Table86 still waits for the lock.
- 14:41 UTC (session 26023): large no-load-word figures of rowless sentences read (74, all right); review C940-135. Table86 still waits for the lock.
- 14:40 UTC (session 26023): in-service rows and the small left-out reasons read (all right); review C940-134. Table86 still waits for the lock.
- 14:39 UTC (session 26023): mend 86 (an ISO named takes EIA-861's code: SPP to SWPP, 3 rows); table86 (mends 85 and 86) built and verified, NOT written: the daily run holds the lock. If this window stops here: when the lock is free, write table86 (`lock.py run --task "c940 large-load table (internal), mends 85 and 86" --minutes 30 -- bash runs/c940/write_internal.sh runs/c940/table86`), rebuild the sheets, add a landing row.
- 14:36 UTC (session 26023): parent rows naming an operating company read (20, all right); review C940-132. Table85 still waits for the lock.
- 14:36 UTC (session 26023): stage-before, service-year and no-state reads; mend 85 (commission full names, "near Leola, SD"); table85 built and verified, NOT written: the daily run holds the data lock since 14:34 UTC. If this window stops here: when `lock.py status` says free (and it is not 17:00 to about 23:00 UTC), run `lock.py run --task "c940 large-load table (internal), mend 85" --minutes 30 -- bash runs/c940/write_internal.sh runs/c940/table85`, then the sheets and a landing row. Next: reading goes on; the next mends wait for the same write.
- 14:33 UTC (session 26023): stages inherited across an item boundary read (6); mend 84 ("executed 1 GW agreement"); a first draft refused by verify, nothing written; table84 written under the lock at 14:32 UTC (1,004 rows, PASS); review C940-130; landing row C940-60. Next: rows with stage basis "the sentence before" whose sentence has a stage word of its own.
- 14:30 UTC (session 26023): eye read 44 (59 and 60 of 60 right); review C940-129; no mend. Next: a draw of chain 900's rows (never drawn in this chain's eye reads).
- 14:29 UTC (session 26023): not-stated rows with stage words read (14, none changed); readings new since reread74 read (6; 1 mended); mend 83 (a table's next row gives no kind); table83 written under the lock at 14:28 UTC (1,004 rows, PASS); review C940-128; landing row C940-59. Next: eye read 44, kept rows drawn from table83.
- 14:25 UTC (session 26023): eye read 43 of left-out figures (60 of 60 right in outcome); review C940-127; no mend. Next: the "not stated" rows whose sentence holds a stage word the reader did not use.
- 14:24 UTC (session 26023): eye read 42 (58 and 60 of 60 right); mend 82 (Exelon's substations accommodating 100 MWs); table82 written under the lock at 14:24 UTC (1,004 rows, PASS); review C940-126; landing row C940-58. Next: eye read 43 of left-out figures on table82.
- 14:21 UTC (session 26023): the thresholds of sentences with rows read; mend 81 (Black Hills's additional load requests of 2.5 GW+); table81 written under the lock at 14:20 UTC (1,005 rows, PASS); review C940-125; landing row C940-57. Next: eye read 42, a fresh draw of 60 kept rows of table81 (rows the mends since table74 added first).
- 14:19 UTC (session 26023): the "not load" (50) and earlier-value/total/peak (51) figures of sentences with rows read; mend 80 (CMS's Switch 230 MW contracted, three decks); table80 written under the lock at 14:18 UTC (1,004 rows, PASS); review C940-124; landing row C940-56. Next: the repeats whose kept row has another stage ("a repeat of the same figure"), then the thresholds in sentences with rows.
- 14:16 UTC (session 26023): the 31 "no load word" figures of sentences with rows read (`runs/c940/noload_siblings.py`); mends 78 (FirstEnergy's contracted 8 GW) and 79 (ComEd's TSAs of 6.5 GW); tables 78 and 79 written under the lock (table79: 1,001 rows, PASS); the opening's Exelon line moved; review C940-123; landing row C940-55. Next: the other left-out reasons whose sentence gave rows ("an earlier value", "a total"), read the same way.
- 14:12 UTC (session 26023): eye read 41, 60 more figures not taken (60 rightly, no mend); review C940-122. Next: the "no load word" figures of sentences that gave other rows, read whole.
- 14:11 UTC (session 26023): eye read 40, 60 more figures not taken (59 rightly; Oncor's 9 GW in a list mended by mend 77); table77 written under the lock at 14:11 UTC (997 rows, PASS); sheets on table77; review C940-121; landing row C940-54. Next: eye read 41, a third draw of figures not taken.
- 14:08 UTC (session 26023): the 45 rows whose present reading no eye read had marked right, read again (`runs/c940/reread_changed.py`); mend 76 (Oncor's Active Requests table rows); table76 written under the lock at 14:06 UTC (995 rows, PASS); sheets on table76; review C940-120; landing row C940-53. Next: eye read 40 on table76.
- 14:03 UTC (session 26023): eye read 39 on table74 (59 and 60 of 60, no mend); review C940-119. Next: eye read 40.
- 14:02 UTC (session 26023): eye read 38 on table74 (59 and 60 of 60, no mend); review C940-118. Next: eye read 39.
- 14:02 UTC (session 26023): eye read 37 on table74 (57 and 60 of 60); mend 75 tried, not kept (reader as after 74, table74 stands); review C940-117. Next: eye read 38.
- 14:00 UTC (session 26023): eye read 36 on table74 (58 and 60 of 60, no mend); review C940-116. Next: eye read 37.
- 14:00 UTC (session 26023): eye read 35 on table74 (58 and 60 of 60, no mend); review C940-115. Next: eye read 36.
- 13:59 UTC (session 26023): eye read 34 on table74 (60 and 60 of 60, no mend); review C940-114. Next: eye read 35.
- 13:58 UTC (session 26023): the in-service and in-study rows read by group (`runs/c940/service_study_73.out`); mend 74
  (Oncor's Batch Zero chart by position, as its own text says); table74 written at 13:58 UTC; 217 pass; review
  C940-113; landing row C940-52. Next: eye read 34 on table74.
- 13:54 UTC (session 26023): eye read 33 on table73 (58 of 60 and 60 of 60, no mend); review C940-112. Next: eye read 34.
- 13:54 UTC (session 26023): eye read 32 on table73 (58 of 60 kept, 59 of 60 dropped and 1 not sure; no mend; a Known limits line); review C940-111. Next: eye read 33.
- 13:53 UTC (session 26023): the three largest utilities' 46 rows read, opening holds (review C940-110). Next: eye read 32.
- 13:52 UTC (session 26023): eye read 31 on table73 (58 and 60 of 60, no mend); review C940-109. Next: eye read 32.
- 13:52 UTC (session 26023): eye read 30 on table72 (59 and 60 of 60); mend 73 ("Government: 4 requests totaling");
  table73 written at 13:51 UTC; 215 pass; review C940-108; landing row C940-51. Next: eye read 31.
- 13:49 UTC (session 26023): eye read 29 on table72 (59 and 60 of 60, no mend); review C940-107. Next: eye read 30.
- 13:49 UTC (session 26023): the 181 "not stated" rows read by group, no change (review C940-106). Next: eye read 29.
- 13:48 UTC (session 26023): eye read 28 on table72 (kept 58 of 60, dropped 60 of 60; no mend; one Known limits line
  added); review C940-105. Next: the "not stated" rows read whole by reason (181), then eye read 29.
- 13:46 UTC (session 26023): eye read 27 on table71 (kept 57 of 60, dropped 60 of 60); mend 72 ("industrial load" holds
  data centers); table72 written at 13:46 UTC; 213 pass; review C940-104; landing row C940-50. Next: eye read 28.
- 13:43 UTC (session 26023): eye read 26 on table69 (kept 57 of 60, dropped 60 of 60); mends 70 (a date before the
  figure) and 71 (an increase is not load); table71 written at 13:43 UTC (996 rows); 211 pass; review C940-103;
  landing row C940-49. Next: eye read 27, a draw of all of table71.
- 13:40 UTC (session 26023): eye read 25 on table67 (kept 59 of 60, dropped 60 of 60); mend 69 (a data center cell of
  Oncor's queue table); table69 written at 13:40 UTC; 209 pass; review C940-102; landing row C940-48. Next: eye
  read 26, a draw of all of table69.
- 13:38 UTC (session 26023): Part F's sheet read for rows moved since table60 (Dominion's to Virginia Electric, SCE's
  5.6 GW gone; all as the mends meant); Part E rows 50 and 51 (NE, VT; no request); mend 68 tried and not kept
  (C940-100); table67 stands. Next: eye read 25, a draw of all of table67.
- 13:36 UTC (session 26023): eye read 24 on table66 (kept 57 of 60, dropped 60 of 60); mend 67 (a slide label of
  other load right before a figure); table67 written at 13:35 UTC; 207 pass; review C940-99; landing row C940-47.
  Next: the method note's count of reads brought to table67, then Part F's sheet read for rows that moved since table60.
- 13:32 UTC (session 26023): eye read 23, the draw of rows and sentences not read before: only 10 were left, all
  right (C940-98). Next: eye read 22's two "not sure" rows (Sempra's 15 GW, CMS's 900 MW) settled from their
  filings' text if it can say; then a draw of rows read before on table66 (eye read 24).
- 13:31 UTC (session 26023): Part E's last eight states (ME, NH, RI, HI, DE, DC, TN, AK): robots and terms, no row
  names them, dockets not searched; rows 42 to 49; 152 requests of a ceiling raised to 165. Review C940-97. Next: eye
  read 23 drawn from table66 (rows and sentences none drawn before).
- 13:27 UTC (session 26023): Known limits read again on table66 (one mended item out, one double item merged, the rest
  hold); method note paragraph on the reads by reason. Next: Part G's rows checked against table66, then Part F's
  sheet's new rows read.
- 13:26 UTC (session 26023): eye read 22 on table64 (kept 56 of 60, dropped 59 of 60); mend 65 (SCE's 10-year system
  forecast out; Edison none named) and mend 66 (FPL's 12 GW in advanced discussions); table66 written at 13:26 UTC
  (997 rows); 205 pass; review C940-96; landing row C940-46. Next: method note, then Known limits read again on table66.
- 13:22 UTC (session 26023): Part E, ID (no figure), UT (Docket 26-035-05: an executed large-load contract, "more than
  100 MW"; BHE's SEC filings name none), AR (not read); 129 of 130 requests; review C940-95. Next: the opening's
  "could not be read" list checked against rows 32 to 41, then a fresh eye draw of table64.
- 13:19 UTC (session 26023): Part E's next states, seven read first by robots and terms (NV, WA, MA, CT, OK, MS, NM;
  rows 32 to 38; no figure); probe ceiling 130, 114 used; review C940-94. Next: AR, ID and UT robots, then the rest.
- 13:15 UTC (session 26023): not-taken reads on table64: 134 "not load" beside a load word (C940-92, one miss to Known
  limits), 60 earlier values and 9 changes (C940-93, all rightly left out). Next: Part E's next states.
- 13:14 UTC (session 26023): the 164 distinct figures left out as "no load word" read; mend 64 (Dominion's ESAs and
  letters of authorization, 10.4 and 11.1 GW; NextEra's copies named to Virginia Electric); 203 pass; table64 written
  under the lock at 13:13 UTC (1,001 rows); sheets rebuilt; review C940-91; landing row C940-45. Next: the not-taken
  reasons "an earlier value" and "a total" read the same way, then Part E's next states.
- 13:07 UTC (session 26023): grid field by EIA-861 checked (all hold; C940-89 in the review); eye read 21, 60 figures
  not taken (58 rightly left out); mends 61 to 63 tried and not kept (each moved other rows); the reader restored to
  after mend 60 (a rebuild gives table60 exactly; 199 pass); review C940-90. table60 stays the written table.
- 13:02 UTC (session 26023): eye read 20, a fresh draw of the table as written (58 of 60 right); the method note and
  AF-C940-5 carry it; review C940-88. Earlier this hour: Part E's ND and SD (C940-86), AF-C940-2 on table60 (C940-87).
  Next: Known limits gain nothing new (K18 is of a kind listed); a check that the review's codes run in order with no
  code twice, then the landing row for these docs.
- 12:59 UTC (session 26023): Part E, North Dakota (read: MDU's rate case PU-26-241 testimony, no figure) and South Dakota
  (terms a script shell: not read); 86 of 90 requests; review C940-86. Part E's list is done. Next: a length pass on
  the review page's opening and its newest sections (short bullets), then the after-freeze rows read against table60.
- 12:56 UTC (session 26023): reads 17 to 19 counted by review_counts (C940-84); the method note gains the reading of
  chain 900's 221 rows; repeats unchanged on table60 (29 and 27). Next: a cold read of the whole review page (as a
  reader who saw none of the work), for words that no longer hold and for length.
- 12:55 UTC (session 26023): eye read 19, the last 38 of chain 900's rows (35 right, 2 mended, 1 Known limit); mend 60
  (Exelon's phase 1 additions in study); 199 pass; table60 written under the lock at 12:54 UTC; review C940-83;
  landing row C940-43. Every row of the table has now been read by eye or against its cell once. Next: the review
  page read whole, top to bottom, for counts stale against table60.
- 12:52 UTC (session 26023): eye read 18, chain 900's FirstEnergy and PG&E rows checked against their cells by machine
  (159 of 176 agree, 17 prose read by eye); mend 59 (build_table: "beyond 2029F" names no year; 2 rows); 198 pass;
  table59 written under the lock at 12:51 UTC; review C940-82; landing row C940-42. Next: the 38 Exelon and
  NorthWestern rows not in read 17, read by eye (the last of chain 900's rows).
- 12:49 UTC (session 26023): eye read 17, 60 of chain 900's readers' 221 rows (60 right). Review C940-81. Next: eye
  read 18, the other 161 of those rows in three draws.
- 12:47 UTC (session 26023): eye read 16, the last 9 undrawn rows (9 of 9 right): every generic row has now been read by
  eye once. Review C940-80. Next: chain 900's readers' rows (Exelon, FirstEnergy, PG&E decks; 221 rows) read by eye on
  table58, a draw of 60 from them (seed 94017).
- 12:47 UTC (session 26023): Known limits read whole (three added); mend 58 (Colstrip's ownership shares; 8 rows gone;
  2 tests; 197 pass); table58 (997 rows, 758 found again, PASS) written under the lock at 12:46 UTC; review C940-79;
  landing row C940-41. Next: an eye read 16 (seed 94016) on table58.
- 12:44 UTC (session 26023): repeats counted again by a saved script (table57: 29 and 27); the method note corrected;
  review C940-78. Next: the review page read whole, top to bottom, for counts that no longer match table57.
- 12:43 UTC (session 26023): eye read 15 (53 of 60 right); mend 57 (list items led by a state label; 3 rows; 2 tests;
  195 pass); table57 (1,005 rows, 766 found again, PASS) written under the lock at 12:43 UTC; review C940-77; landing
  row C940-40. Next: the review page read whole once, top to bottom, for counts that no longer match table57.
- 12:40 UTC (session 26023): rows marked another body's read again; mend 55 (a chart title's footnote mark and unit;
  1 row gone) and mend 56 (another body's figure takes no EIA-861 state or grid; 2 rows); 193 pass; table56 (1,005
  rows, 766 found again, PASS) written under the lock at 12:39 UTC; review C940-76; landing row C940-39. Next: a
  fifteenth draw of kept rows (seed 94015), before 16:45 UTC.
- 12:36 UTC (session 26023): states named only inside a company's name read (44 of 46 right); mend 54 not kept (it moved
  the fault); table53 stands; review C940-75. Next: the "x_whose" field's "another body's" rows read again on table53,
  then a fifteenth draw of kept rows (seed 94015) if time allows before 16:45 UTC (the data run's lock at 17:00).
- 12:35 UTC (session 26023): eye read 14 (kept only; 54 of 60 right); mend 53 (a sentence naming other states sets the
  parent's state aside; progress toward agreements is asked; 5 rows; 3 tests; 191 pass); table53 written under the
  lock at 12:34 UTC; review C940-74; landing row C940-38. Next: rows whose state was named in the sentence by a
  company's name ("Dominion Energy Virginia") read for whether the state is the figure's.
- 12:31 UTC (session 26023): NextEra's 16.5 GW of federal hub projects asked as Q5 (default: stays; C940-73). Next: the
  "in study" and "in service" rows over 1 GW read whole.
- 12:30 UTC (session 26023): under-agreement rows over 5 GW read (47 distinct); mend 52 (an expected figure takes no
  stage from the figure before; a figure after a two-label chart legend is not stated; 2 rows; 2 tests; 188 pass);
  table52 written under the lock at 12:30 UTC; review C940-72; landing row C940-37. Next: the "in study" and "in
  service" rows over 1 GW read the same way.
- 12:27 UTC (session 26023): asked rows over 10 GW read (106 distinct); mend 51 (forecast data submitted to a planner is
  not stated; 1 row; 1 test; 186 pass); table51 (1,006 rows, 767 found again, PASS) written under the lock at 12:27
  UTC; review C940-71; landing row C940-36. Next: the "under agreement" rows over 5 GW read the same way.
- 12:26 UTC (session 26023): "none named" parents spot-read (Entergy's kept text searched whole, Xcel's largest
  figure; none is load; C940-70). Next: the "asked" rows of the largest figures (over 10 GW) read for whose and
  measure (queue totals beside data-center parts).
- 12:25 UTC (session 26023): opening lines and coverage sheet checked against table50 (agree; C940-69); section times
  12:03 to 12:23 corrected to their commit times. Next: the "none named" parents' latest documents spot-read (do any
  name a data-center figure the reader dropped?).
- 12:23 UTC (session 26023): Part D's first figures read again, table35 to table50 (nine parents changed, each by a
  mend). Review C940-68. Next: the review page's opening five lines checked against review_counts.csv (the second
  count) once more, then the coverage sheet read.
- 12:22 UTC (session 26023): Batch Zero rows read for consistency (31 rows); classes follow the nearest words and
  differ across like figures; added to Known limits, not mended. Review C940-67. Next: Part D's first figures and
  growth sheet re-read against table50 (what moved since table13).
- 12:22 UTC (session 26023): eye read 13 (56 of 60 right); mend 50 (the same figure in the sentence before; 1 test;
  185 pass); table50 (1,006 rows, 767 found again, PASS) written under the lock at 12:21 UTC; method note's repeats
  line corrected; review C940-66; landing row C940-35. Next: CenterPoint's "Eligible as Studied Load" against Oncor's
  studied load (a consistency read of Batch Zero classes across Texas utilities).
- 12:19 UTC (session 26023): Part E's 22 paired rows read (C940-64); mend 49 (a figure "at" another parent's company:
  Dominion's copy of FPL's 8 GW; 2 tests; 184 pass); table49 (1,007 rows, 768 found again, PASS) written under the
  lock at 12:18 UTC; review C940-65; landing row C940-34. Next: the method note brought to mends 45 to 49.
- 12:16 UTC (session 26023): every row's filing checked against the work lists (all agree; C940-63); AF-C940-2's list
  of balancing authorities outside the view's keys gains SCEG (mend 46). Next: Part E's commission facts sheet read
  whole against table48.
- 12:15 UTC (session 26023): units (0 of 989 differ) and repeats (28 restated rows within one document; none twice
  from one sentence) checked; method note states the 28. Review C940-62. Next: the event dates and forms checked
  against EDGAR's index as the extract holds it (filed date, form, accession for every row).
- 12:14 UTC (session 26023): stage words read by distinct words (asked 43, under agreement 75); NorthWestern's
  "development agreement" (48 rows) raised as Q4 with the default "under agreement". Review C940-61. Next: the
  units and multiplied values checked whole (MW from GW, "thousand", ranges).
- 12:14 UTC (session 26023): "not stated" read whole (116 distinct); mend 48 (Otter Tail's approved new load, 1 row;
  1 test; 182 pass); table48 (1,007 rows, 768 found again, PASS) written under the lock at 12:13 UTC; review C940-60;
  landing row C940-33. Next: the "asked" rows' stage words read for the distinct words (not every row).
- 12:12 UTC (session 26023): "in study" (35 distinct, 33 right) and "in service" (20 distinct, all right) read whole;
  no change. Review C940-59. Next: the "not stated" rows read for stage words the reader missed.
- 12:11 UTC (session 26023): grid read for the 93 rows named in the sentence (right but one not sure); a state rule
  like mend 46 tried and not kept (no row changed); the reader is as after mend 46 (table46). Review C940-58.
  Next: the stage of the 43 "in study" rows read whole.
- 12:10 UTC (session 26023): method note brought to mends 43 and 44; "whose" read whole (14 rows marked another
  body's, 8 not right); mend 45 (another body's words only in the figure's clause; 3 tests); mend 46 (an ISO in
  another clause gives way to the named company's BA; 1 test); 181 pass; table45 and table46 written under the lock
  at 12:08 and 12:09 UTC; Part F 118 figures, 246 checks; review C940-56, C940-57; landing row C940-32. Next: the
  grid field read whole for rows whose grid is "named in the sentence".
- 12:05 UTC (session 26023): load kind read for 43 distinct rows naming other load (28 right, 8 not, 5 of them mended, 7 not sure);
  mend 44 (data centers named nearest before; "excludes other load"; 2 tests, 177 pass); table44 (1,007 rows, 768
  found again, PASS) written under the lock at 12:05 UTC; review C940-55; landing row C940-31. Next: the method note
  brought to mends 43 and 44; then the "whose" field (another body's) read whole.
- 12:03 UTC (session 26023): method note brought to mend 42 and eye read 12; service dates read whole (212 distinct,
  207 right); mend 43 (a date of the next figure, of a peak, of a law; 3 tests, 175 pass); table43 (1,007 rows,
  768 found again, PASS) written under the lock at 12:03 UTC; review C940-54; landing row C940-30. Next: the load kind
  field ("data centers" or not) read whole for the rows that say "not data centers".
- 12:02 UTC (session 26023): eye read 12 (seed 94012, table41): kept 54 of 60, the last 10 unread dropped sentences
  all right (every sentence giving no row now read); mend 42 (a state's demand clause; 1 test, 172 pass); table42
  (1,007 rows, 768 found again, PASS) written under the lock at 12:00 UTC; review C940-53; landing row C940-29.
  Next: the method note draft brought to mends 39 to 42 and eye read 12; then the service-date field read whole.
- 11:59 UTC (session 26023): state field checked (no conflict with a named company's state; 11 unusual rows read,
  7 not right); mend 41 ("primarily in" a state; 1 test, 171 pass; a slide-bullet draft changing 101 rows dropped);
  table41 (1,007 rows, 768 found again, PASS) written under the lock at 11:58 UTC; review C940-52; landing row
  C940-28. Next: a twelfth fresh draw (seed 94012) of table41, kept rows and dropped sentences.
- 11:57 UTC (session 26023): the utility of 106 company-named rows read whole (85 right, 13 mended, 7 not, 1 not sure); mend 40 (two companies
  named together, Southern's operating companies: parent; 3 tests, 170 pass); table40 (1,007 rows, 768 found again,
  PASS) written under the lock at 11:55 UTC; review C940-51; landing row C940-27. Next: the state field read whole
  for rows whose state came from "the named company's one state" or the parent, then a twelfth draw.
- 11:53 UTC (session 26023): method note draft brought to mend 38 and eye read 11; Part E holds every state with a
  figure (31 of 31), so its request budget stays unspent; mend 39 (a slide panel's possessive state over a company named
  in another panel; 1 test, 167 pass); table39 (1,008 rows, 769 found again, PASS) written under the lock at 11:51 UTC;
  review C940-50; landing row C940-26. Next: the "whose" and "state" fields read whole for the rows a slide gave
  (x_text "table or slide"), as the stages were read, then a twelfth draw.
- 11:50 UTC (session 26023): eye read 11 (seed 94011, table37): kept 54 of 60 right (all 5 wrong are Known limits),
  dropped 59 of 60; mend 38 (Oncor's Samson Solar; 1 test, 166 pass); table38 (1,008 rows, 769 found again, PASS)
  written under the lock at 11:48 UTC; review C940-49; landing row C940-25. Next: the method note's counts brought to
  table38 with eye read 11; then Part E's remaining request budget (13 of 90) on a state not yet read.
- 11:47 UTC (session 26023): mend 37 (AES's 2 GW of power sold, Portland's wind label; 2 tests, 165 pass); table37
  (1,009 rows, 770 found again, PASS) written under the lock at 11:45 UTC; review C940-48; landing row C940-24.
  Next: the remaining Known limits checked for a narrow mend (Black Hills's option, CenterPoint's 8 GW, NextEra's
  16.5 GW, Oncor's slides), then a sixth fresh eye draw.
- 11:45 UTC (session 26023): mend 36 (SCE's 10-year forecast, Exelon's storage slide; 2 tests, 163 pass); table36
  (1,011 rows, 772 found again, PASS) written under the lock at 11:43 UTC; opening line 3's Exelon under-agreement
  figure corrected to 18,000 MW (6 May 2026); review C940-47; landing row C940-23. Next: the remaining Known limits
  checked for a narrow mend; a sixth fresh eye draw.
- 11:43 UTC (session 26023): Part F's 115 figures read (103 right; the 8 not right all in Known limits); review
  C940-46. Next: Part D's growth sheet (part_d_by_quarter.csv) read for figures that are known faults, then a sixth
  fresh eye draw of table35 (seed not used before).
- 11:41 UTC (session 26023): Part D's first figures read again (16 changed since table13; 13 right by earlier mends);
  mend 35 (DTE's term sheet, Con Edison's 47 MW; 2 tests, 161 pass); table35 (1,013 rows, 774 found again, PASS)
  written under the lock at 11:40 UTC; review C940-45; landing row C940-22. Next: Part D's growth sheet
  (part_d_by_quarter.csv) read for the same kind of change, then Part F's check sheet read against table35.
- 11:38 UTC (session 26023): Part E, three more states (NC robots name ClaudeBot, KS no answer, AL read: Docket 33709,
  Rate FCR-LLDC, no figure); 77 of 90 requests; review C940-44. Next: Part D's 2022 and 2023 filings read again on
  table34, then the method note's counts brought to table34.
- 11:35 UTC (session 26023): the 18 "none named" parents checked against all 1,175 of their documents
  (`runs/c940/none_named_scan.py`): all stand; review C940-43. Every status has now been read whole. Next: Part E's next
  states (the commission dockets beyond the top five).
- 11:33 UTC (session 26023): mend 34 (AES's PPAs; 1 test, 159 pass); table34 (1,013 rows, 774 found again, PASS)
  written under the lock at 11:32 UTC; "not stated" rows of table33 checked (8 new, right); review C940-42; landing
  row C940-21. Next: the 18 "none named" rows, then Part E's next states.
- 11:31 UTC (session 26023): every "under agreement" row read (365; 356 right); mend 33 (dated headlines, a state's
  demand, average capacity; 3 tests, 158 pass); table33 (1,014 rows, 775 found again, PASS) written under the lock at
  11:30 UTC; review C940-41; landing row C940-20. Next: AES's 2.2 GW of PPAs (mend 34), then the "not stated" rows read
  again on table33.
- 11:28 UTC (session 26023): "asked" pipeline rows read (135; 125 right); mend 32 (CMS's "a Online", DTE's "upside to
  plan", contracts submitted after the figure; 4 tests, 155 pass); table32 (1,015 rows, 776 found again, PASS) written
  under the lock at 11:27 UTC; review C940-40; landing row C940-19. Next: the "under agreement" rows read whole.
- 11:24 UTC (session 26023): strong "asked" rows read (174; 155 right); mend 31 (4 rules, 4 tests; 151 pass); table31
  (1,015 rows, 776 found again, PASS) written under the lock at 11:23 UTC; review C940-39; landing row C940-18. Next:
  the "asked" pipeline rows read whole (about 135).
- 11:21 UTC (session 26023): every "not stated" row read (182; 169 right); mend 30 (2 rules, 2 tests; 147 pass);
  table30 (1,016 rows, 777 found again, PASS) written under the lock at 11:20 UTC; review C940-38; landing row C940-17.
  Next: the "asked" rows with strong words (pipeline, requests, letters of intent: 300 or so), read whole by company.
- 11:19 UTC (session 26023): weak "asked" rows read (90; 73 right, 14 known limits); mend 29 (2 rules, 2 tests; 145
  pass); table29 (1,020 rows, 781 found again, PASS) written under the lock at 11:18 UTC; review C940-37; landing row
  C940-16. Next: the "not stated" rows read whole (182), largest first.
- 11:17 UTC (session 26023): "in service" rows read (19 of 19 right) and "under agreement" rows with no agreement
  word (43 of 45; 2 not sure, Known limits); no change to the table (table28 stays). Next: "asked" rows whose stage
  word is weak (potential, opportunities, interest, eligible), read whole.
- 11:16 UTC (session 26023): every "in study" row read (44; 38 right); mend 28 (1 rule, 2 tests; 143 pass); table28
  (1,021 rows, 782 found again, PASS) written under the lock at 11:15 UTC; review C940-35; landing row C940-15. Next:
  every "in service" row read (19), then the "under agreement" rows whose stage words are not an agreement word.
- 11:13 UTC (session 26023): eye read 10 (seed 94010, table26): kept 55 of 60 right, left out 58 of 60; mend 27 (3
  rules, 3 tests; 141 pass); table27 (1,022 rows, 783 found again, PASS) written under the lock at 11:12 UTC; review
  C940-33, C940-34; method draft gains the headline read and the fifth draw; landing row C940-14. Next: the "in study"
  rows read whole (44), since that stage changed most in mends 24 to 26.
- 11:09 UTC (session 26023): each parent's headline figure per stage read (78; 61 right); mend 26 (8 rules, 5 tests;
  138 pass): Duke's 7.6 GW and Ameren's 2.8 GW now under agreement; table26 (1,020 rows, 781 found again, PASS)
  written under the lock at 11:08 UTC; review opening updated (Duke); landing row C940-13. Next: eye read 10 of
  table26 (seed 9410), then the method draft's counts.
- 11:05 UTC (session 26023): rows marked another body's read (22; 13 not right, mostly ERCOT's figures on Sempra's
  slides); mend 25 (3 tests; 133 pass); table25 (1,025 rows, 786 found again, PASS) written under the lock at 11:04
  UTC; landing row C940-12. Next: the largest single figure per parent and stage (the grid view's figures), each read
  by eye against its sentence, since those are what a reader would see first.
- 11:03 UTC (session 26023): review page opening in short bullets; North and South Dakota left not pressed (no case
  number named); slide rows in study or in service read (8; 2 not right); mend 24 (1 test; 130 pass); table24 (1,032
  rows, 793 found again, PASS) written under the lock at 11:02 UTC; landing row C940-11. Next: the rows whose x_whose
  says another body's (read for the company named), then Part F's notes on table24.
- 11:01 UTC (session 26023): eye read 9 of table22 (kept 46 of 60, dropped 60 of 60); mend 23 (4 rules, 4 tests; 129
  pass); table23 (1,034 rows, 795 found again, PASS) written under the lock at 11:00 UTC; method draft gains the
  targeted reads and the fourth draw; landing row C940-10. Next: Part E's last allowed states (North and South
  Dakota: robots allow) for figures, if any document can be named by docket; else a length pass on the review page.
- 10:57 UTC (session 26023): AES and NextEra rows read for generation (33; 7 not load); mend 22 (5 rules, 4 tests;
  125 pass); table22 (1,045 rows, 806 found again, PASS) written under the lock at 10:56 UTC; landing row C940-9.
  Next: eye read 9 of table22 (fresh draw, seed 9409), to measure the reading after mends 18 to 22.
- 10:54 UTC (session 26023): the "not stated" rows with a stage word nearby (23; 12 not right); mend 21 (customer
  agreements, a named contract, growth pairs; 3 tests; 121 pass); AEP's 24 GW now under agreement; table21 (1,052
  rows, 813 found again, PASS) written under the lock at 10:53 UTC; landing row C940-8. Next: generation taken as
  load (AES, NextEra Energy Resources), a narrow look; then eye read 9 of table21.
- 10:51 UTC (session 26023): every row whose stage came from the figure before it read by eye (107; 12 not right);
  mend 20 (thresholds; 2 tests; 118 pass); table20 (1,052 rows, 813 found again, PASS) written under the lock at
  10:50 UTC; landing row C940-7. Next: the 163 rows staged by "the reader's measure", by a sample of 40.
- 10:49 UTC (session 26023): every row whose stage came from the sentence before read by eye (52; 19 not right);
  mend 19 (4 rules, 4 tests; one older test widened; 116 pass); table19 (1,055 rows, 816 found again, PASS) written
  under the lock at 10:48 UTC; sheets on table19; landing row C940-6. Next: rows whose stage came from "the figure
  before it" (107), read the same way.
- 10:45 UTC (session 26023): Part E's last two states (Virginia paused; South Carolina's documents disallowed): every
  state of the table has an entry. A scan of left-out figures near data-center words (9; 6 load); mend 18 (PPL's
  Kentucky pipeline; 1 test, 112 pass); table18 (1,063 rows, 824 found again, PASS) written under the lock at 10:44
  UTC; sheets on table18; landing row C940-5. Next: a review page pass for length; then eye read 9 of table18.
- 10:41 UTC (session 26023): eye read 8 of table16 (kept 50 of 60, dropped 59 of 60). Mend 17 (a figure's own bullet
  names its stage; an option to halve capacity is not load; 2 tests, 111 pass). Table17 (1,061 rows, 822 found again,
  PASS) written under the lock at 10:41 UTC; the sheets on table17; landing row C940-4. Next: Part E's last states,
  then a review page pass for length (short bullets).
- 10:38 UTC (session 26023): Part E: Colorado (held testimony, 944 MW held already), Louisiana (held filings, no
  figure), Minnesota (documents disallowed), Montana (certificate fails), North and South Dakota (not pressed); 93
  commission figures; the request guard raised to 90 (63 used). Mend 16 (AEP's "commitments from customers", one row,
  1 test, 109 pass); table16 written under the lock at 10:38 UTC; the sheets on table16. Landing row C940-2 added
  (C940-1's docs on table15). Next: a landing record for table16, then eye read 8 of table16.
- 10:35 UTC (session 26023): Part E's next states. Missouri read from held documents (8 figures, 3 the same as the
  SEC table's). Indiana read from held documents (1 figure; NIPSCO's 2,400 MW the same). Oregon: one request, no
  record found by docket number. Not read: West Virginia, Wisconsin and Maryland (their robots files name ClaudeBot),
  Iowa (all agents) and Wyoming (a session page). 92 commission figures now. Eye read 7 of the table as written:
  kept 49 of 60 right, dropped 60 of 60. Mend 15 (three narrow faults of it, 3 tests, 108 pass), then table15
  (1,062 rows, PASS, 823 found again) written under the lock at 10:32 UTC. The coverage sheet and the Part D, E and F
  sheets were built again on table15. Next: Part E's next states past Oregon (Colorado, Louisiana, North Dakota,
  Montana, South Dakota, Minnesota by MW), robots and terms first.
  (A commit at 10:35 took the table folders `runs/c940/table2/` to `table15/` into git by a broad `git add -f`; the next
  commit untracked them again, files kept on disk. They stay in that commit's history on this wip branch.)
- 10:24 UTC (sessions 26021 and 26022): Parts A to G and the review page done. Part D's fetch ended (1,877
  requests in 869 s, none refused; 5,990 documents). Mend 14 from the 2022 and 2023 rows (105 tests pass). Table13,
  then table14 under the data lock: **C925-2 done**, `warehouse/output/analysis_internal/large_load_utility_filings.csv`
  written 10:16:55 UTC (1,066 rows, PASS, 827 found again, none failed; lock free after; main's git status as before).
  Part D's sheets, Part E's facts, Part F's check sheet and the coverage sheet are on table13 (same rows as table14).
  Review page `docs/reviews/review-2026-12-17-large-load.md` written; every figure counted again by
  `runs/c940/review_counts.py` (`docs/state/c940/review_counts.csv`). Landing row C940-1 (docs only, after the freeze)
  and the C925-2 record in the landing file. Next: Part E's next states (after Georgia, by MW), each site's robots and
  terms read first.
- 10:14 UTC (sessions 26018 to 26020): event ids made unique where a PG&E deck repeats a figure in its two
  columns (the validator had blocked 8 rows); table11 validates PASS (0 errors, 0 warnings). Part C's write script
  for this machine (`runs/c940/write_internal.sh`, build, found again, validate, then the one copy). Part G's five
  rows in `docs/state/after_freeze.md` (AF-C940-1 to 5). The method note draft extended. Eye read 6
  (`runs/c940/eye6/`): kept rows right 50 of 60 (56 are load), dropped sentences right 56 of 59 (one fetched after
  the build, not judged); mend 13 from it (8 tests, 102 pass). The second count script
  (`runs/c940/review_counts.py`). Part D's fetch near its end. Next: table12 from the whole extract, Part D's
  sheets, the write under the lock, Part F, the review page, the landing row.
- 10:02 UTC (sessions 26013 to 26017; written as 10:20, read from the commit): Part B's fetch done (1,335 requests in 648 s, none refused; the manifest
  holds 4,113 documents). Table11: 1,043 rows, 33 parents with rows, 18 "none named" (Central Hudson now read through
  Fortis), 1 not read (El Paso Electric: no SEC filing from 2024); 804 generic rows found again, none failed. The 589
  added filings gave 8 rows (most Item 8.01 8-Ks are debt). Mends 9 to 12, each with a test (94 pass). Part B's note
  for each parent is on the coverage sheet (`docs/state/c940/partb_notes.csv`). Part E: robots and terms of eleven
  commissions read first (`docs/state/c940/part_e_sites.csv`): Ohio (names ClaudeBot), Illinois (all agents),
  Kentucky (Python clients), Florida (script shell) and Michigan (refuses this client) not read; New Jersey's search
  refused its one form post; facts for Texas, Pennsylvania, New York, California and Georgia
  (`docs/state/c940/part_e_commission_facts.csv`, 61 figures). Part F's script made (`runs/c940/partf/check_sheet.py`).
  Part D's fetch (1,066 filings of 2022 and 2023) running. Next: Part D's rows, Part C's write, Part F's sheet, Part G,
  the review page.
- 09:55 UTC (sessions 26011 and 26012): Part B under way. What chain 925's work list did not hold, from the SEC's
  bulk submissions file (no request): 555 Item 8.01 8-Ks and 8 amendments (`runs/c940/partb/missed_filings.csv`);
  Central Hudson files nothing with the SEC from 2024, so its parent Fortis's three 40-Fs and 23 quarterly 6-Ks are
  read for it (a figure counts only where Central Hudson is named); El Paso Electric files nothing from 2024; ALLETE
  (Form 15 of 29 December 2025) and Avangrid (2 January 2025) are read to their last filings. The second work list
  (`runs/c940/partb/worklist_b.csv`, 589 filings) is being fetched by `runs/c925/sec_fetch.py --worklist` from this
  machine (kind "event": an 8.01 filing's body and exhibit 99 only, test 26011). Part D's list is made:
  `runs/c940/partd/worklist_d.csv`, 1,066 filings of 51 parents for 2022 and 2023. A mend found while ranking Part E's
  states: West Virginia's "50 GW by 2050 initiative" is not load (it had ranked the state third). 90 tests pass.
  Next: when the fetch ends, rebuild, verify, diff; then Part D's fetch, Part C's write, Part E.
- 09:39 UTC (sessions 26008 to 26010): Part A's reader is done. Seven rounds of mends, 87 tests pass (chain 925's and
  `tests/test_session2600[2789]_c940_mends.py`, `tests/test_session26010_c940_mends.py`). Five eye reads of 60 kept rows
  and 60 dropped sentences, each a fresh draw (`runs/c940/eye*/`, verdicts in `runs/c940/verdicts.py`): kept rows right
  39, 36, 36, 27, 46 of 60; dropped right 54, 59, 56, 60, 59 of 60. The last read (table9, after six rounds): 51 of 60
  kept rows are load, 46 of 60 have every field right; slides are the weak part. Table10 (after the seventh): 1,036
  rows of 33 parents, 17 "none named" (OG&E joins: its only figure was a rule's one megawatt), 798 generic rows found
  again. Next: Part B, the holes.
- 09:24 UTC (sessions 26001 to 26007): Part A under way. The table builds from `runs/c925/extract` (1,072 rows of 34
  parents, 16 "none named", 2 not read; every one of the generic reader's 835 rows found again in its own sentence by
  `verify_rows.py`). Eye read 1 (60 kept rows, 60 dropped sentences, `runs/c940/eye/`): 39 and 54 right. Four rounds
  of mends to the reader and one to the table builder (thresholds, earlier values, changes, peaks, totals, resources,
  footnotes, repeats in one document, Samuel's Piketon ruling); eye read 2 on a fresh draw (`runs/c940/eye2/`): 35 and
  59 right before round four. 57 tests pass (`tests/test_session26002_c940_mends.py`, `tests/test_session26007_c940_mends.py`,
  chain 925's three). Next: a third, final draw for the share, then the table under the lock (Part C) and Part B.
- 09:10 UTC (session 26000): start. Worktree made; the merge of origin/main conflicted in the landing file only
  (main's C920 rows kept whole, chain 925's section after them). Read `docs/state/progress_c925.md` and
  `docs/reviews/review-2026-12-15-large-load.md` whole. The extract: 2,778 documents in the manifest, 1,172 sentences
  with a figure in 50 parents' files, 14 of them empty. Drive C 25.6 GB free. Next: Part A, the table.
