# Spec: the utilities' own filings on the Datacenters grid view, and "where can a gigawatt go"

Energy Research Warehouse (ERW). Chain 980, parts B and E, 21 December 2026, for window 1. It replaces rows AF-C940-1, 2, 3
and 5 of `docs/state/after_freeze.md`; row AF-C940-4 (the registrations) stands. No site file was touched here.

## What changed from the plan of 17 December

The plan drew, for each utility and stage, the latest filing's largest figure. A fresh reader checked all 102 figures that
rule picks: 53 should not be shown. The rule takes a utility's newest small contract over its large one still in force, a
total that holds three later stages as "asked", and a parent's old figure beside its utility's new one. So the lines are
chosen by hand (`lines_980.csv`, kept beside the internal table, not in git), one a company and stage, and the builder refuses a line that breaks a rule.

## The two data files

Built on the data machine, never committed until the table is registered as public (the repository is public):

    .venv/Scripts/python.exe -I docs/state/c980/large_load/build_view.py \
        warehouse/output/analysis_internal/large_load_utility_filings.csv site/data/datacenter \
        warehouse/output/analysis_internal/c980_large_load

| file | holds |
|---|---|
| `utility_filings.json` | `grids`: the shown lines by grid key (`ercot caiso nyiso miso pjm spp isone`, then `elsewhere` for utilities outside those seven and `across` for a parent whose figure spans several). `rows`: every figure row of the table that is the company's own and not another industry's, 926 today; `unsure` holds the words to print on the 47 rows still not sure, `known_limit` marks those the review lists. `left_out`: how many rows were left out, and why. `none_named`: the 19 parents whose filings state no figure. |
| `gigawatt.json` | The answer file for the gigawatt question: `one_customer` (signed, one customer, 1,000 MW or more), `one_customer_not_signed`, `signed_in_all` (signed, several customers), `in_service`. |

A line: `id grid company state stage mw filed form url says caution unsure one_customer`. `state` and `caution` may be null.

## Block 1, on `/datacenters?view=grids`: "What the utilities' own filings say"

- One table a grid, after the queue table: Company, Asked, In study, Signed, On now. A cell is the megawatts, linked to its
  filing, with the filing month under it. The words of `says` and `caution` go in the row's fold, not in the cell.
- The heads are plain: "Asked for", "Being studied", "Signed", "On now". Not "under agreement".
- A line whose `unsure` is not null shows "not sure" beside the figure and its words in the fold.
- `nyiso` and `isone` have no line. Print: "No filing read gives a data-center figure for a utility in this grid." New
  York's own load queue is already on the page above it.
- `elsewhere` is its own table, "Outside the seven grid markets"; `across` is one row under it.
- One sentence above the first table: "Do not add these figures: one project can appear in two filings, two stages or two
  companies." No total, no share, no bar that stacks two of them.
- The fold "Every figure in the filings" lists `rows`, filtered to the grid, newest first, with its mark.
- Source line: SEC EDGAR, the filing months from `filed_from` to `filed_to`, and the method link.

## Block 2: "Where can a gigawatt go?"

The question is a developer's: who has shown they can take one customer of 1,000 MW, and what stands in front of the next?

| Part | From this table | From files the site has |
|---|---|---|
| Who has signed one customer of a gigawatt | `gigawatt.json`, `one_customer`: company, state, MW, month, link, caution | |
| Who is close | `one_customer_not_signed` | |
| How much is ahead of you there | the same company's "Asked", "Being studied" and "Signed" lines | ERCOT's approvals: `site/data/large_load_status.json`. New York's waits: `site/data/datacenter/how_soon.json` |
| On what terms | | the utility's large-load rule: `site/data/siting/large_load_rules.json`, joined on utility and state |
| At what price | | the grid's flat-load price already on this view (`dcpow` keys) |

- Lead with the list, largest first. No score and no rank across grids: the filings do not count alike.
- A company in the list with no rule held says "rule not held"; never leave the cell empty.
- Say what is missing: "Google signed with Black Hills in Cheyenne, Wyoming, in September 2026; the filings give the power
  plants, not the size of the load."
- Say in one line: "A signature is not a connection. Few of these are on yet."

## Checks window 1 adds

- Key `llf|<event_id>` on each figure: `check-values.mjs` recomputes MW, stage, month and link from the table by event_id.
- `build_view.py` exits 1 when a line's stage is not one of the four, its row is another body's or not data centers, its grid
  is not the row's, or a company has two figures for one stage. Run it in the step that builds the other data files.
- It prints the lines that have a newer filing of the same stage. Today two, both meant: NIPSCO's 2,800 MW contract (the
  newer 788 MW is a smaller one) and FirstEnergy's 19,070 MW (the newer filing gives only the 4,000 MW in active talks).
- After each new quarter's filings the lines are read again by a person or a reader; nothing picks them by rule.

## Order for landing

1. The table's mends (`mends_980.csv`) and its one added row (`rows_980.csv`) are in
   `warehouse/output/analysis_internal/c980_large_load/` on the data machine. `apply_980.py` runs after
   `runs/c925/build_table.py`, or a rebuild loses them. These lists name rows of an internal table: they enter git only
   when the table is public.
2. Registration (AF-C940-4): Samuel ruled on 21 December that the SEC rows go to the grid view, so the table, or the two
   files alone, becomes public in that landing. License: public, the SEC's website dissemination sentence, read 27 November
   2026 (license read 2062). Publisher: U.S. Securities and Exchange Commission, EDGAR.
3. Then the two files, the blocks, the checks, and the before and after snapshot.
