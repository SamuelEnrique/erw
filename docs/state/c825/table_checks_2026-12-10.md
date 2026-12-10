# Chain 825, part A2: warehouse tables against their publishers' own totals

Checked 2026-12-10, 08:33 to 08:42 UTC, on the data machine's tables in
C:\Users\Shared\Documents\erw\warehouse\output (read only).
nuclear_fleet_status (95 against 94) is fixed elsewhere and is not repeated here.

Verdicts: EQUAL (within rounding), DIFFERENT DEFINITION, WRONG (same definition,
the table disagrees), NOT CHECKED.

## Summary

- WRONG: interconnection_durations_summary (US median_months, all four years;
  ERCOT 2022 and 2025), and the same figure in interconnection_queue_summary
  (on_median_years_to_operation). The ERW shows the US median rising to 65.3
  months in 2025; LBNL's own table says 60.8 months, and falling from 62.7 in 2024.
  Corrections: interconnection_durations_summary_corrections.csv and
  interconnection_queue_summary_corrections.csv in this folder.
- DIFFERENT DEFINITION: queue total_active_mw (1,865 GW against LBNL's 2,061 GW:
  LBNL adds estimated hybrid storage); queue total_active_requests (8,513 against
  LBNL's headline "~8,200"); CAISO curtailment June, November and December 2025
  (the ERW sums CAISO's 5-minute file exactly; CAISO's monthly chart file differs);
  storage_buildout_monthly August 2026 (history rebuilt from the October inventory).
- EQUAL: queue requests_entered and mw_entered; ercot_large_load_status (four
  variables, against ERCOT's saved reports); CAISO curtailment every month of 2026
  and July to October 2025; CAISO solar_generation_mwh; US battery capacity
  September 2026; uranium enrichment services; US nuclear net generation; nuclear
  capacity factor.
- NOT CHECKED: ERCOT large load reports after June 2026 (none in the files the
  connector holds; ercot.com did not resolve from this machine);
  iso_curtailment_monthly ERCOT rows (the table has none); storage October 2026
  (not yet in the EIA API).

## Checks

| table | series | period | table value | publisher value | publisher source URL | retrieved UTC | verdict | note |
|---|---|---|---|---|---|---|---|---|
| interconnection_durations_summary | lbnl_durations:us median_months | 2025 | 65.30 (n 163) | 60.82 (n 294) | https://eta-publications.lbl.gov/sites/default/files/2026-05/lbnl_ix_queue_data_file_thru2025.xlsx tab "37. IR to COD - all" | 2026-12-10T08:33:50Z | WRONG | ERW trend rises 61.4 to 65.3; LBNL's falls 62.7 to 60.8. Cause below |
| interconnection_durations_summary | lbnl_durations:us median_months | 2024 | 61.40 (n 257) | 62.71 (n 335) | same, tab 37 | 2026-12-10T08:33:50Z | WRONG | same cause |
| interconnection_durations_summary | lbnl_durations:us median_months | 2023 | 56.20 (n 205) | 55.75 (n 265) | same, tab 37 | 2026-12-10T08:33:50Z | WRONG | same cause (0.45 months) |
| interconnection_durations_summary | lbnl_durations:us median_months | 2022 | 57.95 (n 156) | 55.16 (n 176) | same, tab 37 | 2026-12-10T08:33:50Z | WRONG | same cause |
| interconnection_durations_summary | lbnl_durations:ercot median_months | 2025 | 48.70 (n 69) | 48.05 (n 74) | same, tab "38. IR to COD - region" | 2026-12-10T08:33:50Z | WRONG (small) | same cause |
| interconnection_durations_summary | lbnl_durations:ercot median_months | 2024 | 43.50 (n 95) | 43.46 (n 95) | same, tab 38 | 2026-12-10T08:33:50Z | EQUAL | |
| interconnection_durations_summary | lbnl_durations:ercot median_months | 2023 | 45.50 (n 63) | 45.53 (n 63) | same, tab 38 | 2026-12-10T08:33:50Z | EQUAL | |
| interconnection_durations_summary | lbnl_durations:ercot median_months | 2022 | 44.50 (n 44) | 46.45 (n 43) | same, tab 38 | 2026-12-10T08:33:50Z | WRONG | same cause |
| interconnection_queue_summary | queue:us:all on_median_years_to_operation | 2022 to 2025 | 4.83, 4.68, 5.11, 5.44 | 4.60, 4.65, 5.23, 5.07 (tab 37 months / 12) | same, tab 37 | 2026-12-10T08:33:50Z | WRONG | the same computation as the durations table, in years |
| interconnection_queue_summary | queue:us:all requests_entered | 2022 to 2025 | 3435, 3400, 2603, 2323 | 3435, 3400, 2603, 2323 | same, tab "05. Annual Requests" | 2026-12-10T08:33:50Z | EQUAL | |
| interconnection_queue_summary | queue:us:all mw_entered | 2022 to 2025 | 681,952.5; 861,011.3; 536,732.3; 549,988.1 MW | 681,899.2; 860,936.3; 536,732.3; 549,988.1 MW | same, tab 05 | 2026-12-10T08:33:50Z | EQUAL | 2022 and 2023 differ by 53 and 75 MW (under 0.01%) |
| interconnection_queue_summary | queue:us:all total_active_mw | end of 2025 | 1,864,963.3 MW | 2,061,331 MW (1,556.9 + 504.4 GW; page: 1,312 GW generation + ~749 GW storage) | same, tab "07. Active Capacity by Year"; https://eta-publications.lbl.gov/publications/queued-2026-edition-characteristics | 2026-12-10T08:33:37Z | DIFFERENT DEFINITION | LBNL estimates hybrid storage for projects without a storage MW (tab 08 note 1). ERW storage parts 552.7 GW against LBNL storage 749.3 GW; solar 772.6, gas 252.8, wind 219.8 GW equal LBNL's |
| interconnection_queue_summary | queue:us:all total_active_requests | end of 2025 | 8,513 | "~8,200 projects" (page) | https://eta-publications.lbl.gov/publications/queued-2026-edition-characteristics | 2026-12-10T08:33:37Z | DIFFERENT DEFINITION | LBNL's own file has 8,513 rows with q_status active; its headline count is unexplained there. Say "8,513 active requests in the file" |
| ercot_large_load_status | approved_to_energize_mw | reports of 2026-04-24, 05-21, 06-19 | 9042, 9062, 8927 | 9042, 9062, 8927 | ERCOT LLWG reports, e.g. https://www.ercot.com/files/docs/2026/06/18/June-19-LLWG-Report.pptx (saved copies in warehouse/raw/ercot_large_load_status/20261208T182400Z) | 2026-12-08T18:24Z (connector's copy) | EQUAL | read from slide text |
| ercot_large_load_status | observed_nonsimultaneous_peak_mw | same | 4008, 3900, 3900 | 4008, 3900, 3900 | same | 2026-12-08T18:24Z | EQUAL | the 04-24 report's figure is for March 2026; ts_utc is the report day |
| ercot_large_load_status | observed_simultaneous_peak_mw | same | 3701, 3701, 3675 | 3701, 3701, 3675 | same | 2026-12-08T18:24Z | EQUAL | |
| ercot_large_load_status | all | after 2026-06-19 | no rows | not found | TAC zips of 2026-07-28, 08-25, 10-27, 11-18 (saved) hold LLWG chair decks, not the status update | 2026-12-08T18:24Z | NOT CHECKED | latest row is June 2026, six months old: a report must date it. ercot.com did not resolve here (DNS) at 2026-12-10T08:36Z |
| iso_curtailment_monthly | caiso:ISO curtailed_solar_mwh + curtailed_wind_mwh | 2026-08, 09, 10 | 154,937.1; 166,629.5; 182,465.2 MWh | 154,939; 166,629; 182,465 MWh | https://www.caiso.com/content/charts/curtailments-monthly.csv (dated 11/6/2026) | 2026-12-10T08:37:31Z | EQUAL | CAISO gives wind and solar combined only; every 2026 month Jan to Oct equal within 11 MWh; November 2026 not yet published |
| iso_curtailment_monthly | caiso:ISO solar + wind | 2025-06, 2025-11, 2025-12 | 255,878.6; 27,190.4; 29,285.7 | 253,672; 28,933; 30,155 | same CSV | 2026-12-10T08:37:31Z | DIFFERENT DEFINITION | the ERW equals CAISO's own 5-minute file to the MWh (https://www.caiso.com/documents/production-and-curtailments-data-june-december-2025.xlsx, retrieved 08:40:08Z); CAISO's monthly chart differs from its own file (its read-me warns 5-minute and hourly reports can differ). Jul to Oct 2025 equal within 13 MWh |
| iso_curtailment_monthly | caiso:ISO solar_generation_mwh | 2025-09 to 2025-12 | 5,221,114.7; 4,690,261.8; 3,020,660.7; 2,661,600.8 | same to 0.1 MWh | https://www.caiso.com/documents/production-and-curtailments-data-2025.xlsx sheet Production | 2026-12-10T08:39:40Z | EQUAL | latest month the table holds; no 2026 solar_generation rows |
| iso_curtailment_monthly | ERCOT rows | any | none | none | | | NOT CHECKED | the table has only caiso:ISO and spp:SPP; ERCOT publishes no curtailment figure (connector note) |
| storage_buildout_monthly | us:total battery_operating_mw | 2026-09 | 56,125.6 MW (1,157 units) | 56,129.5 MW nameplate (1,152 generators, statuses OP, OS, OA, SB) | https://api.eia.gov/v2/electricity/operating-generator-capacity/data/ (energy_source_code MWH, period 2026-09) | 2026-12-10T08:38:33Z | EQUAL | net summer 55,754.8 MW |
| storage_buildout_monthly | us:total battery_operating_mw | 2026-08 | 54,613.9 MW (1,141 units) | 54,517.8 MW (1,135 generators) | same API, period 2026-08 | 2026-12-10T08:38:31Z | DIFFERENT DEFINITION | the ERW rebuilds past months from the October 2026 inventory by first operating month; EIA's August inventory differs by 96 MW (0.18%) |
| storage_capacity | operating capacity_mw | October 2026 inventory | 56,772.2 MW (1,168 units) | not in the API yet (latest 2026-09) | same API | 2026-12-10T08:38:34Z | NOT CHECKED | built from https://www.eia.gov/electricity/data/eia860m/xls/october_generator2026.xlsx; equals storage_buildout 2026-10 |
| eia_uranium_marketing_annual | enrichment_total | 2023, 2024, 2025 | 15.2, 15.2, 12.7 million SWU | 15.2, 15.2, 12.7 | https://www.eia.gov/uranium/marketing/xls/umartableS2figuresS3n4.xlsx Table S2 | 2026-12-10T08:39:07Z | EQUAL | |
| eia_uranium_marketing_annual | enrichment_us_origin | 2023, 2024, 2025 | 4.3, 2.9, 2.9 | 4.3, 2.9, 2.9 | same | 2026-12-10T08:39:07Z | EQUAL | |
| eia_uranium_marketing_annual | enrichment_foreign_origin | 2023, 2024, 2025 | 10.9, 12.3, 9.8 | 10.9, 12.3, 9.8 | same | 2026-12-10T08:39:07Z | EQUAL | |
| state_generation_mix_monthly | eia:US net_generation_nuclear_mwh | 2026-07, 08, 09 | 71,171,673; 70,661,112; 64,719,687 MWh | 71,171.673; 70,661.112; 64,719.687 thousand MWh | https://api.eia.gov/v2/electricity/electric-power-operational-data/data/ (US, sector 99, NUC) | 2026-12-10T08:38:25Z | EQUAL | June 68,786,110 also equal |
| eia_capacity_factors_annual | eia_epa_cf:nuclear:all capacity_factor | 2023, 2024, 2025 | 0.930, 0.908, 0.911 | 0.93, 0.908, 0.911 | https://www.eia.gov/electricity/monthly/xls/table_6_07_b.xlsx | 2026-12-10T08:39:10Z | EQUAL | 2022 0.927 equal too |

## The WRONG one: cause

warehouse/derived/interconnection_durations.py (and queue_summary.py for
on_median_years_to_operation) recompute the median from LBNL's public
project file: requests with q_status "operational" and both q_date and
on_date. Recomputed here from the same file: 2025 n 163, median 65.28; 2024
n 257, 61.37; 2023 n 205, 56.21; 2022 n 156, 57.97. The ERW does that
arithmetic correctly.

LBNL's own duration tabs (37 and 38) use a larger sample than the public
file holds as operational with an on_date: 2025 n 294 against 163 (SPP 139
against 11), 2024 n 335 against 257 (MISO 45 against 10). Filling on_date
from prop_date does not reproduce it (2025 n 180). So the ERW's figure is
not LBNL's figure, though the table's entity, its header and the report
attribute it to LBNL's Queued Up.

Fix suggested: read LBNL's published medians from tabs 37 (US) and 38
(by region) of the data file instead of recomputing them, or keep the
recomputation under a name that says it is the ERW's arithmetic on the
public file's operational subset and cite LBNL's tab figure beside it.
The p25, p75, mw and 5-year rows were not checked; they share the cause.

## Files

- runs/c825/a2/table_checks.md (this file)
- runs/c825/a2/interconnection_durations_summary_corrections.csv
- runs/c825/a2/interconnection_queue_summary_corrections.csv
- scripts and downloads: runs/c825/a2/*.py, runs/c825/a2/dl/ (publisher files)
