# Window 1, Monday 14 December 2026 (chain 900): for your read

Short bullets, newest first. Times UTC. Model spend: USD 0. Progress, one line a step: `docs/state/progress_c900.md`.

## Newest first

- **11:15 Part B done: `docs/reviews/demo-2026-12-14.md`.** Your path at 13:00 PST, one row a step: the battery
  tab's two CO2 rows (4,721 t avoided at the average rate, 9,942 t added at the marginal), the four Decisions records,
  one typed Research question, Ask, and the Grid network view. Walked on a local build at 1440 and 1280 px: no
  sideways scroll, no page error, nothing to mend on the five pages.
  - **Type Research's question exactly as the sheet gives it.** Looser wording ("Where does a Texas battery earn half
    its revenue?") is taken by no written answer and goes to the model.
  - **Record 4 keeps its sign at the page's default.** Since chain 870 Decisions uses EIA's tested fleet heat rate
    (10,975 Btu per kWh): +718,431 t at the average rate, +60,612 t at the marginal. The sign turns only with the new
    turbine's rate (9,447), the other choice.
  - The Grid view's latest hour on the build was 2026-12-12 04:00 UTC: the daily runs of 12 and 13 December stopped
    before their commit (below).
- **10:55 Part A drafted: `docs/accelerator/impact_pathway.md`.** Every line printed by `runs/c900/impact_pathway.py`
  from tables held. Per GW of large load a year (80 percent load factor, stated), siting in one grid rather than
  another moves 34,865 t (CAISO or NYISO) to 2,233,938 t (CAISO or SPP) at the marginal rate; median 1,036,709 t.
  **A gigaton a year takes 965 GW of large load a year whose grid the ERW decides outright** at the median (448 GW at
  the largest pair difference). ERCOT approves about 1.9 GW a year to energize and received about 140 GW of requests
  in its recent wave. Curtailed energy of CAISO and SPP in 2025, used in full: 0 to 12.4 Mt a year. The ERW's share is
  a variable, shown at 0.01, 0.1 and 1.
- **10:59 The daily run, mended (landing, `task/c900-daily-mend`).**
  - 11 December: the Supabase load was refused because the loader and the coverage builder read
    `iso_hub_prices_history`'s run two ways (chain 840's FW31 changed one of them). Now one rule, with a test.
  - 12 and 13 December: the run stopped before the live set, the commit and the Redivis draft, because the staged
    Redivis documents (`docs/redivis/release-full/`, chain 885) carried six ids of `news_stories` and
    `large_load_statements`, internal tables. The examples are removed from three descriptions; chain 885's generator
    will write them again on its next staging unless it leaves them out (for window 4).
  - The data machine's checkout had been left mid-merge since 13 December 09:00 PST, so that day's run failed its
    coverage gate. Resolved; `scripts/sync.py` now resolves or aborts such a merge instead of leaving it.
  - The 12 and 13 December page files failed ten consistency tests on a clean copy and stay on
    `wip/red-dm-2026-12-13`; tonight's run rebuilds them. Only that run's records (coverage, archive manifest, Redivis
    record) are replayed onto main.
- **11:05 Drive C was full (42 MB).** Seven clean, pushed worktrees of earlier chains removed: 13 GB free. Tonight's
  data run needs room; the other 40-odd worktrees hold about 1.6 GB each.

## Open, with a default that holds after 24 hours

1. Chain 885's Redivis staging writes example values of internal tables into `docs/redivis/release-full/`. Leave
   examples out for internal and held tables in its generator? Default: yes, at window 4's next staging.
