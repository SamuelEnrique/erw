# For Samuel: the difference from PUDL, and the Friday walk (the portable laptop, chain 830)

Energy Research Warehouse (ERW). Kept current through the night; newest state first. Session 15400, begun 08:26 UTC on 10 December 2026 (00:26 PST). Step by step: `docs/state/progress_c830.md`.

## Where it stands (08:45 UTC)

- **Part A is done:** the count, the one screen, and the two new sections of `docs/positioning.md`.
- **Part B (the Friday walk) is next,** then part C (a reader's own file), then part D.
- The laptop began on battery at 17 percent; it has been on AC since about 08:38 UTC.

## The three counts, and the file that recounts them

Recount: `python docs/reviews/accelerator-2026-12-10/build_difference.py --check` (exit 0 when `difference.csv` and `difference_totals.md` still agree with `warehouse/metadata/coverage.csv`).

1. **506 of the ERW's 601 public tables come from sources PUDL's pages do not list** (84 percent of tables, 52 percent of rows). PUDL lists the source of 67, part of 23, and names 5 as wanted or not yet integrated. For the United States alone: 379 of 474 not listed.
2. **464 of 601 were found on neither PUDL's nor Grid Status's pages.** Among them all 12 large-load rule and tariff tables, all 14 policy, alert and event tables, and the 11 tables behind the revenue and cost models.
3. **The reverse: 55 ERW tables, a third of the ERW's public rows, repeat federal forms PUDL already holds,** with more years and better linking. Of PUDL's 23 sources the ERW publishes nothing from 12.

## The five sentences

1. "PUDL is the open record of the federal forms, and where we repeat it we should read it: that is 55 of our tables and a third of our rows."
2. "Four of five of our public tables, 506 of 601, come from sources PUDL's pages do not list; they are the market and the rules around it, not the forms."
3. "None of our 33 price and congestion tables, 8 ancillary service tables or 15 queue tables comes from a source PUDL lists; Grid Status covers much of that ground, faster and at the node."
4. "On neither's pages did we find what a large load is asked to sign: 12 tables of large-load rules and tariffs, read filing by filing."
5. "The tables are there to end in a decision: 11 tables behind what a battery or a generator earns and what a datacenter pays, with no counterpart found on either's pages. What we do not have yet is PUDL's strength: a released version of the whole warehouse that anyone can cite; one starter table is released."

Each with its count: `difference.md`, section 5.

## Where a neighbor is ahead (say it before they do)

- **PUDL: a release a paper can cite** (a DOI for each stable release, of everything it holds). The ERW's released version (v1.0) holds one starter table; the rest of the warehouse is in no released version. This is the weakest row of the comparison. (Corrected at 08:47 UTC: the first writing said "no released version", from `docs/platform-tools.md`, tool 19, which is behind `package/README.md`.)
- **PUDL: the forms in depth.** 2001 to 2025 for EIA-860 and 861, CEMS from 1995, FERC Form 1, the Electric Quarterly Reports in the open. The ERW's EIA-860 is a snapshot and its monthly EIA-923 is 2025 alone.
- **PUDL: users and funders it can name.** The ERW can name none.
- **Grid Status: the node, the minute, nine grid operators, an API and since 23 November an MCP server.**
- **CommonGrid: an editable, citable registry under an open license,** with rates, programs and substations the ERW does not hold.
- **The Stanford platform's stated plan** includes outages with unserved energy and equity by demographics. The ERW has neither.

## Three things to know before Friday

- **The Stanford platform's public page names no data source.** That it draws on PUDL was not found on any page read, so no document here says it. If you say it on Friday, it is from your own conversation.
- **PUDL's release note of 8 December says:** "Due to reduced funding, 2027 will return to quarterly releases only." It is on their public page; how to use it is yours to judge.
- **One clean technical difference to offer:** PUDL's own EIA-930 page says EIA's hourly CO2 estimates "have not (yet) been integrated into PUDL". The ERW holds them from July 2018 and computes hourly carbon intensity from them.

## The faults found on the walk, worst first

Part B is not walked yet. This section is filled as it is.

## The walk

`docs/reviews/accelerator-2026-12-10/friday.md` (not written yet).

## Yes or no (each default applies after 24 hours of silence)

1. **Should the ERW plan to read PUDL for the 55 tables that repeat it,** in place of its own readers of EIA-860, 861, 923 and the EIA-930 history? Default: yes, as a row for window 1 to plan after 20 December; nothing changes before then.
2. **`scripts/check_positioning.py` fails on main today for two reasons older than tonight** (a fourth file now imports the `gridstatus` library; `site/data/findings_audit.json` names the hosted service). Should window 1 bring the checker and section 5.3 of `docs/positioning.md` up to date? Default: yes, a row for window 1.
