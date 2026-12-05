# Look B on Thesis Builder (`/thesis`)

Chain 800, desktop window 1, sessions 13080 to 13089, 5 December 2026. Samuel chose look B on 5 December (inputs left,
results right; one figure or chart a panel; explanation in hover tips or a Fold; no visible grey paragraph; at most 68
characters a line). Thesis Builder is window 2's page; tonight's look B on it is this window's, for layout only. No
word window 2 wrote was changed; the one new word is "Try:", the label a line of example words needs. Branch
`wip/c800-thesis`, not landed. The page stays in review.

## What changed

- "What a report covers", seven numbered boxes across the page: one Fold whose summary names the seven ("What a report
  covers: scope, trends, capital, policy, risks, incumbents, timing", read from `lib/thesis/progress.ts`). Open, the
  seven are a numbered list ruled between rows, each part's line and its source as before. With a run open the Fold is
  not drawn, as window 2's FT7 has it.
- The Ask box and the finished reports: `InputsAndResults`, the box at the left (320 px), the reports at the right.
  On a phone one column, the box first. While the showcase is empty a reviewer still gets the box alone (window 2's
  FT17).
- The Ask box drawn as `InputPanel` is: fog, one rule, its title in the serif at 20 px; each field a labelled `Field`
  with the shared control, 44 px tall; Stage and Geography one under the other; the one cardinal button across the
  box. The form keeps its own submit (busy, closed, the gate, the cap's words), so `InputPanel`'s own form is not used.
- The three example boxes under the field: plain underlined words after "Try:", one under another (see the fixes
  below), each still a button that fills the field; the refusal's suggestions the same, without "Try:".
- The two finished reports, boxed cards in two columns: one list ruled between rows, each row one link (the title in
  the serif, ink, underlined in the rule color, cardinal under the pointer; window 2's two lines under it as they were).
  The open report's row on fog.
- The line on where the reports were written (hostile read T8's mend): the same words, moved under the list, where a
  table's source line stands.

- After the second build (the last of the two this window was allowed tonight), two fixes from its pictures, not
  built: the example words stand one under another after "Try:" with no commas (in the 320 px box a long one wrapped
  and left ", Interconnection ..." alone at a line's start), their underline in the captions grey rather than the
  rule color (too faint to say "button"), each at least 24 px tall; and the Fold sits on the header's rule (the first
  picture shows a second rule 20 px under it). Seen only in `*_fix_preview_not_built.png`, drawn by changing the
  served page's DOM with the same values as inline styles (`runs/c800/thesis_fixpreview.mjs`, not committed). The
  next build of this branch is the first to draw them: look at it before a landing.

## Pictures and words

Taken as a reviewer (the reviewer link on, port 3896) with `runs/c800/shots_lookb.mjs`, at 1280 and 390 px, first
screen and whole page (`_full`), for `/thesis` and for one finished showcase report,
`/thesis?run=20261205T100847Z-aaea5a&tab=trends` (Transmission and interconnection software):

- `thesis_<width>_before*.png`, `thesis_<width>_after*.png`
- `thesis_run_20261205T100847Z_aaea5a_tab_trends_<width>_before*.png` and `_after*.png`
- `thesis_1280_fix_preview_not_built.png`, `thesis_390_fix_preview_not_built.png`,
  `thesis_1280_fold_open_fix_preview_not_built.png` (the Fold open: the seven parts, each line and source, all there)

Visible words (the main element's text as drawn: a closed Fold's contents not counted; hover tips and screen-reader
text not counted):

| page | width | before | after |
|---|---|---|---|
| `/thesis` | 1280 | 262 | 181 |
| `/thesis` | 390 | 262 | 181 |
| the report | 1280 | 592 | 593 |
| the report | 390 | 563 | 564 |

The 81 words gone from `/thesis` are the seven parts' lines and sources, now in the Fold (open, all 7 are there).
The report gains one word, "Try:". The fixes add or remove no word (the commas went with their words). Page height
at 390 px: 1,643 before, 1,323 after.

## Against chain 820's patch (`wiring-thesis.patch`)

The patch was written before window 2's first-visit cuts landed; it was applied by hand, window 2's words and order
kept where the two meet:

- The patch's Fold was "How a run works: seven stages, each cited", with a new line under the title naming the
  stages "..., each cited". Window 2's FT13 renamed the strip "What a report covers", and FT3 and FT10 made the
  sources plain ("Web sources", "EIA data", most stages none), so "each cited" would now be wrong for two parts
  (chain 820's own note for Samuel). Here: the Fold carries window 2's name, and its summary names the seven, read
  from `progress.ts`; no line is added under the title.
- The patch's Run box title "Run a niche": window 2's FT14 "Ask for a report" kept.
- The patch's five reports as one CostTable (a figure column each, the run's dollars and minutes as numbers):
  not used. Window 2's FT21 wrote the cards' two lines (pinned by `tests/test_session13501_thesis_block.py` and
  `tests/test_session12405_window2.py:163`), so the cards became a list ruled between rows with those lines as they are.
- The patch drew the strip and the form above an open run; window 2's FT7 (the run first, no strip) kept.
- The patch knew no empty showcase; window 2's FT17 (a reviewer with no report listed gets the box alone) kept.
- The T8 line (where the reports were written) did not exist in the patch's tree; kept, under the list.
- Taken from the patch as written: `InputsAndResults`, `Field` and `CONTROL` in the box, the "Try:" line with its
  hover `!`, the numbered list inside the Fold, the one cardinal button.

## First-visit cuts (`first-visit/thesis.md`)

None was open: window 2 had landed every cut the read's challenge kept or changed before this branch was cut.

| id | state here |
|---|---|
| FT1 to FT19 | already done on main (window 2, sessions 13501 and 13505); kept as landed |
| FT20 | not applied: dropped by the read's own challenge (the fold and the chart's Table differ) |
| FT21 | already done on main (session 13501); the lines kept word for word in the ruled list |
| FT22 to FT25 | not applied: Samuel's to rule (the field's label and placeholder, the greyed tabs, the showcase) |

## For Samuel and window 2

- **Storage is named in a showcase report a reviewer can open.** Transmission and interconnection software
  (`20261205T100847Z-aaea5a`), Trends tab: trend 3's fact says "over 2,060 GW of generation and storage capacity", and
  trend 4's title is "Solar and storage dominate the queue and agreements, with 2024 entries down" (see
  `thesis_run_..._1280_after_full.png`). The report's text is window 2's run, not this branch's; nothing here changed it.
- The same report's first chart writes every x label as a full date ("1997-01-01"), and at 1280 px they run into
  each other; the second chart too. A renderer matter for window 2.
- Not checked: the internal view (no internal cookie here), a running run's progress box, a refusal on screen (it
  needs a niche sent to the gate; no run was started), the page with the showcase empty (FT17's lone box: code kept,
  not drawn).
- The look parts' own tests on main: 63 of 64 pass; `components/look/ViewTabs.test.mjs:58` fails (3 tabs, 7 expected)
  on this branch and does not touch any file it changed. Someone's change to ViewTabs or its test.
- At 390 px the Fold's label "What a report covers:" wraps to two lines beside its value: the part's own layout,
  left as it is.

## Not changed

- No figure, no word of window 2's, the run caps and their words, the run route, `access.ts`, `progress.ts`,
  `lib/thesis/showcase.ts`, `warehouse/thesis/`, `lib/release.ts`.
- An open report (the tabs, the charts, the tables) and the progress box of a running run: as they were.
