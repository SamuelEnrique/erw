# Held data the new check finds in public files, by file (30 November 2026)

Session 11810 (chain 790), for Samuel: what `warehouse/held_public.py` finds on the state of main after part A's landing (`45fd3b7d7`, read 30 November 2026, 01:14 to 01:24 UTC), in 3,626 public files against the 166 tables that are held for a license or internal (read on the data machine, but the two kinds whose figures another table makes public: FERC Form 714's demand and ERCOT's node prices). Nothing was taken out and no figure on any page moved. The check stops a gate or a nightly run that would add to this list; the lines below stand in `warehouse/metadata/held_public_known.csv` until you rule.

## In short

- **14 files hold held prices or figures computed from them** (group 1). They are page files in the public GitHub repository: eight years of hourly NYISO zone prices (2019 to 2026) and three of ISO-NE (2024 to 2026) in `site/data/datacenter/`, MISO Indiana Hub in `site/data/merchant_snapshot.json`. Decision 1 did not count them. None is under `site/public`, so none has an address on the site.
- **17 files name held rows** by their own ids, with words or numbers of the rows (group 2): deals, datacenter projects, Texas commission records, company parts.
- **5 files under `site/public/attention/stories/`** list news stories of `news_stories`, an internal table (group 3); these have addresses a visitor can open.
- **37 held or internal tables are in the live set's rules** (group 4): the 34 that are "license needed" carry license "public" in the live set, so the anon key reads them (checked 00:36 UTC); the 3 internal ones are not readable.
- Group 5 is figures the check matched that are public by another table (EIA's), and group 6 a codebook's example ids. They need no ruling.

## 1. Held prices, or figures computed from them, in a file of the repository

| File | Held table | Runs of eight figures matched | The first run (the series and its hour; no figure is printed here) |
|---|---|---:|---|
| `site/data/battery_stack_review.json` | `battery_stack_review_monthly` (license needed) | 684 | nyiso:N.Y.C. dayahead_2h_discharged_mwh_per_mw N.Y.C. nyiso  from 2024-09-01T00:00:00Z |
| `site/data/clean/nyiso.json` | `cost_of_power_monthly` (license needed) | 5 | nyiso:N.Y.C. da_simple_mean N.Y.C. nyiso_dam  from 2025-04-01T00:00:00Z |
| `site/data/datacenter/isone_2024.json` | `iso_hub_prices_history` (license needed) | 2,922 | isone:.H.INTERNAL_HUB lmp_dam .H.INTERNAL_HUB isone_dam  from 2024-09-01T04:00:00Z |
| `site/data/datacenter/isone_2025.json` | `iso_hub_prices_history` (license needed) | 8,750 | isone:.H.INTERNAL_HUB lmp_dam .H.INTERNAL_HUB isone_dam  from 2025-01-01T05:00:00Z |
| `site/data/datacenter/isone_2026.json` | `iso_hub_prices_history` (license needed) | 7,424 | isone:.H.INTERNAL_HUB lmp_dam .H.INTERNAL_HUB isone_dam  from 2026-01-01T05:00:00Z |
| `site/data/datacenter/isone_2026.json` | `isone_dam_zone_prices` (license needed) | 15,714 | isone:.H.INTERNAL_HUB lmp_dam .H.INTERNAL_HUB isone_dam  from 2026-08-26T04:00:00Z |
| `site/data/datacenter/isone_2026.json` | `isone_rtm_zone_prices_hourly` (license needed) | 12,902 | isone:.H.INTERNAL_HUB lmp_rtm .H.INTERNAL_HUB isone_rtm  from 2026-08-26T07:00:00Z |
| `site/data/datacenter/isone_2026.json` | `isone_zone_prices_history` (internal) | 13,712 | isone:.Z.CONNECTICUT lmp_dam .Z.CONNECTICUT isone_dam  from 2026-08-26T04:00:00Z |
| `site/data/datacenter/nyiso_2019.json` | `iso_zone_prices_history` (license needed) | 191,560 | nyiso:CAPITL lmp_dam CAPITL nyiso_dam  from 2019-01-01T05:00:00Z |
| `site/data/datacenter/nyiso_2020.json` | `iso_zone_prices_history` (license needed) | 192,054 | nyiso:CAPITL lmp_dam CAPITL nyiso_dam  from 2020-01-01T05:00:00Z |
| `site/data/datacenter/nyiso_2021.json` | `iso_zone_prices_history` (license needed) | 191,816 | nyiso:CAPITL lmp_dam CAPITL nyiso_dam  from 2021-01-01T05:00:00Z |
| `site/data/datacenter/nyiso_2022.json` | `iso_zone_prices_history` (license needed) | 192,043 | nyiso:CAPITL lmp_dam CAPITL nyiso_dam  from 2022-01-01T05:00:00Z |
| `site/data/datacenter/nyiso_2023.json` | `iso_zone_prices_history` (license needed) | 192,289 | nyiso:CAPITL lmp_dam CAPITL nyiso_dam  from 2023-01-01T05:00:00Z |
| `site/data/datacenter/nyiso_2024.json` | `iso_hub_prices_history` (license needed) | 2,905 | nyiso:N.Y.C. lmp_dam N.Y.C. nyiso_dam  from 2024-09-01T04:00:00Z |
| `site/data/datacenter/nyiso_2024.json` | `iso_zone_prices_history` (license needed) | 192,998 | nyiso:CAPITL lmp_dam CAPITL nyiso_dam  from 2024-01-01T05:00:00Z |
| `site/data/datacenter/nyiso_2025.json` | `iso_hub_prices_history` (license needed) | 8,739 | nyiso:N.Y.C. lmp_dam N.Y.C. nyiso_dam  from 2025-01-01T05:00:00Z |
| `site/data/datacenter/nyiso_2025.json` | `iso_zone_prices_history` (license needed) | 192,474 | nyiso:CAPITL lmp_dam CAPITL nyiso_dam  from 2025-01-01T05:00:00Z |
| `site/data/datacenter/nyiso_2026.json` | `iso_hub_prices_history` (license needed) | 7,433 | nyiso:N.Y.C. lmp_dam N.Y.C. nyiso_dam  from 2026-01-01T05:00:00Z |
| `site/data/datacenter/nyiso_2026.json` | `iso_zone_prices_history` (license needed) | 144,979 | nyiso:CAPITL lmp_dam CAPITL nyiso_dam  from 2026-01-01T05:00:00Z |
| `site/data/datacenter/nyiso_2026.json` | `nyiso_dam_zone_prices` (license needed) | 19,206 | nyiso:CAPITL lmp_dam CAPITL nyiso_dam  from 2026-08-26T04:00:00Z |
| `site/data/merchant_snapshot.json` | `cost_of_power_monthly` (license needed) | 3 | miso:INDIANA.HUB rt_simple_mean INDIANA.HUB miso_rtm  from 2024-09-01T00:00:00Z |
| `site/data/merchant_snapshot.json` | `iso_hub_prices_history` (license needed) | 18,281 | miso:INDIANA.HUB lmp_rtm INDIANA.HUB miso_rtm  from 2024-09-01T05:00:00Z |
| `site/data/merchant_snapshot.json` | `iso_rtm_hub_prices` (license needed) | 881 | miso:INDIANA.HUB lmp_rtm INDIANA.HUB miso_rtm  from 2026-08-27T05:00:00Z |
| `site/data/merchant_snapshot.json` | `merchant_revenue_monthly` (license needed) | 114 | miso:INDIANA.HUB battery_2h_flat_price INDIANA.HUB miso_rtm  from 2024-09-01T00:00:00Z |

## 2. Held rows named by their own ids

| File | Held table | Rows named |
|---|---|---:|
| `docs/reviews/changed-since-audit-2026-11-28/policy/page.json` | `policy_actions` (license needed) | 2 |
| `docs/reviews/changed-since-audit-2026-11-28/policy/restate_keys.json` | `policy_actions` (license needed) | 2 |
| `docs/reviews/companies-seed.csv` | `datacenter_facilities` (license needed) | 19 |
| `docs/reviews/companies-seed.csv` | `datacenter_operator_sites` (license needed) | 66 |
| `docs/reviews/companies-seed.csv` | `datacenter_projects` (license needed) | 129 |
| `docs/reviews/companies-seed.csv` | `energy_deals` (license needed) | 450 |
| `docs/reviews/companies-seed.csv` | `policy_actions` (license needed) | 2 |
| `docs/reviews/deals-audit-2026-11-06/sample_deals.csv` | `energy_deals` (license needed) | 106 |
| `docs/reviews/deals-audit-2026-11-06/sample_facilities.csv` | `datacenter_facilities` (license needed) | 11 |
| `docs/reviews/deals-audit-2026-11-06/sample_facilities.csv` | `datacenter_projects` (license needed) | 60 |
| `docs/reviews/policy-audit-2026-11-06-fresh-sample.csv` | `policy_actions` (license needed) | 2 |
| `docs/reviews/policy-audit-2026-11-06-sample.csv` | `policy_actions` (license needed) | 1 |
| `docs/reviews/policy-audit-2026-11-06-third-sample.csv` | `policy_actions` (license needed) | 4 |
| `docs/reviews/policy-audit-2026-11-06/rescore-trial-3128.json` | `policy_actions` (license needed) | 1 |
| `docs/reviews/policy-audit-2026-11-06/rescore-trial-3130.json` | `policy_actions` (license needed) | 1 |
| `docs/reviews/policy-audit-2026-11-06/rescore-trial-3131.json` | `policy_actions` (license needed) | 1 |
| `docs/reviews/policy-impact-2026-11-06.csv` | `policy_actions` (license needed) | 1 |
| `docs/reviews/policy-impact-reads-2026-10-21.csv` | `policy_actions` (license needed) | 11 |
| `docs/reviews/sources-by-row-2026-10-21-public-rows.csv` | `energy_deals` (license needed) | 9 |
| `site/data/deal_duplicates.json` | `energy_deals` (license needed) | 16 |
| `site/data/map.json` | `datacenter_facilities` (license needed) | 87 |
| `site/data/map.json` | `datacenter_projects` (license needed) | 65 |
| `site/data/policy/action_tags.json` | `policy_actions` (license needed) | 1 |

## 3. News stories of an internal table, at public addresses

| File | Held table | Rows named |
|---|---|---:|
| `site/public/attention/stories/2026-10-05.json` | `news_index` (license needed) | 8 |
| `site/public/attention/stories/2026-10-05.json` | `news_stories` (internal) | 1,944 |
| `site/public/attention/stories/2026-10-12.json` | `news_index` (license needed) | 7 |
| `site/public/attention/stories/2026-10-12.json` | `news_stories` (internal) | 1,438 |
| `site/public/attention/stories/2026-10-19.json` | `news_index` (license needed) | 6 |
| `site/public/attention/stories/2026-10-19.json` | `news_stories` (internal) | 1,920 |
| `site/public/attention/stories/2026-10-26.json` | `news_index` (license needed) | 5 |
| `site/public/attention/stories/2026-10-26.json` | `news_stories` (internal) | 2,299 |
| `site/public/attention/stories/2026-11-02.json` | `news_index` (license needed) | 2 |
| `site/public/attention/stories/2026-11-02.json` | `news_stories` (internal) | 518 |

## 4. Held tables the live set loads

`ai_power_regions` (license needed), `api_cost_ledger` (internal), `clean_energy_summary` (license needed), `cost_of_power_carbon` (license needed), `cost_of_power_hourly_profile` (license needed), `cost_of_power_monthly` (license needed), `datacenter_facilities` (license needed), `datacenter_projects` (license needed), `energy_deals` (license needed), `energy_projects` (license needed), `event_window_daily` (license needed), `ferc_eqr_contracts` (internal), `grid_stress_days` (license needed), `hub_price_comparison` (license needed), `impact_tax_rules` (license needed), `iso_dam_hub_prices` (license needed), `iso_queue_statistics` (license needed), `iso_rt_top_intervals` (license needed), `iso_rtm_hub_prices` (license needed), `iso_trader_daily` (license needed), `isone_dam_zone_prices` (license needed), `isone_interconnection_queue` (license needed), `isone_rtm_zone_prices` (license needed), `isone_rtm_zone_prices_hourly` (license needed), `merchant_revenue_monthly` (license needed), `miso_interconnection_queue` (license needed), `news_index` (license needed), `nyiso_dam_zone_prices` (license needed), `nyiso_interconnection_queue` (license needed), `nyiso_rtm_zone_prices` (license needed), `policy_actions` (license needed), `policy_reads` (license needed), `price_board_carbon` (internal), `price_board_latest` (license needed), `price_board_peak_offpeak` (license needed), `price_board_spreads` (license needed), `scarcity_hours_by_grid` (license needed).

To close it without moving a figure: the live rows of a held grid get a license the row-level rule does not serve (one migration, and the site reads them with its internal key), which is a person's act.

## 5. Matched, and public by another table (no ruling needed)

- `event_window_daily`: 18 files (computed from EIA's public figures; the table is held whole because it also holds figures that are not).
- `clean_energy_hourly`: 11 files (computed from EIA's public figures; the table is held whole because it also holds figures that are not).
- `clean_energy_summary`: 4 files (computed from EIA's public figures; the table is held whole because it also holds figures that are not).

## 6. A codebook's example ids

`docs/redivis/codebook/variables.csv`, `package/src/erw/data/codebook.json`, `site/data/codebook_methods.json` print example row ids of held tables (news, deals, datacenter projects, Texas commission records).
