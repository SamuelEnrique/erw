# Marginal CO2 rates from EPA's AVERT (chain 840, session 15801)

Two tables from the U.S. Environmental Protection Agency's AVoided Emissions and geneRation Tool (AVERT), written by `warehouse/connectors/epa_avert.py`. Both are public: AVERT is a work of the U.S. government. The robots file of www.epa.gov and the AVERT pages were read on 10 December 2026 before any file was fetched (`runs/license_reads/s15801/`, not in git).

## 1. `epa_avert_co2_rates_annual`: the rates EPA publishes

EPA's workbook "AVERT v4.3 Avoided Emission Rates 2017-2023" (April 2024, https://www.epa.gov/avert/avoided-emission-rates-generated-avert). For each of AVERT's fourteen regions and EPA's weighted national average, each year 2017 to 2023, and each of eight resource shapes (onshore wind, offshore wind, utility PV, distributed PV, utility and distributed PV-plus-storage, portfolio and uniform energy efficiency): the CO2 avoided per MWh, in EPA's words "annual average marginal emission rates for specific EE/RE resources", each from a 0.5 percent displacement of the region's demand in the resource's hourly shape. EPA's lb/MWh times 0.45359237 gives kg/MWh. The energy efficiency and distributed PV rates are per retail MWh: EPA has already adjusted them for transmission and distribution losses. EPA's "-" (no offshore wind in a region) has no row.

EPA says what the rates are for: "quick estimates of avoided emissions", and AVERT "is a marginal emissions assessment tool and not a tool for emissions accounting".

## 2. `epa_avert_marginal_co2_hourly`: the rate of each hour of 2023, Texas and California

The battery tab moves energy from some hours to others, so one annual rate cannot say what it does: at a flat rate a battery only ever adds its losses. AVERT itself works hour by hour, and EPA publishes the data it works from: one regional data file (RDF) a region and year (https://www.epa.gov/avert/download-avert). An RDF gives, for every fossil unit of the region, its expected generation (MW) and CO2 (short tons; the ozone season, May to September, apart from the rest of the year) at each of the region's load bin edges, and the region's fossil load in each of the year's 8,760 hours.

For each hour of 2023, AVERT's own displacement (AVERT User Manual v4.3):

    CO2(L) and GEN(L): each unit's values interpolated linearly between the load bin edges at load L, summed over units
    rate(h) = [CO2(L_h) - CO2(L_h - d)] / [GEN(L_h) - GEN(L_h - d)] x 907.18474 kg per short ton

with L_h the hour's regional fossil load and d a flat displacement of 0.5 percent of the year's mean load, as EPA's rates assume. The result is the CO2 the fossil fleet emits less per MWh it generates less when load in that hour falls a little: a short-run marginal rate. Texas (`avert:texas`) and California (`avert:california`) are held, the two grids the battery and generator tabs serve. Each is a single time zone; the RDF's hours are local standard time (24 every day; the fossil load peaks at 19:00 in Texas and 18:00 in California in July), so a Texas hour is UTC-6 and a California hour UTC-8.

**The check, before anything is written.** The same displacement in every hour of the year gives a rate per MWh of generation that must match EPA's published 2023 uniform EE rate for the region (section 1), brought from retail to generation by EPA's own ratio of its distributed to utility PV rates, to within 1 percent, or the table is refused. On 10 December 2026:

| Region | This computation, lb/MWh at generation | EPA's uniform EE rate, at retail | over EPA's distributed to utility PV ratio | Gap |
|---|---:|---:|---:|---:|
| Texas | 1,234.55 | 1,293.73 | 1.04616, so 1,236.65 | -0.17 percent |
| California | 947.13 | 1,037.04 | 1.09502, so 947.05 | +0.01 percent |

A second check comes from the generator tab (`docs/methods/battery_carbon.md`, section 7): weighted by the model's solar and wind output, the hour-of-day rates are within 0.8 percent of EPA's published utility PV and onshore wind rates in both regions.

**What the hours hold.** Means of the year: Texas 557.0, California 428.8 kg/MWh. California's hours run from 298 to 598 (the 1st and 99th percentiles); Texas's from 249 to 829, with 7 hours below zero, where the interpolated CO2 curve falls between two bin edges while generation rises. They are kept as AVERT's data give them; the pages use means over about thirty hours each (below), which smooth them.

## 3. What these rates are not

- **Fossil units only.** AVERT models the fossil fleet. An hour in which curtailed solar or wind, or hydro, answers a change in load is still given a fossil unit's rate, though the true marginal rate of such an hour is near zero. California curtailed at least 50 MWh of wind and solar in 3,180 hours of January to November 2026 (`caiso_curtailment_intervals`). A series that sees those hours, such as WattTime's, gives a battery that charges in them a very different figure (`battery_carbon.md`, section 7).
- **2023's fleet.** The rates are the 2023 fleet's, applied to the pages' later months by hour of day and month, not hour by hour.
- **Short-run.** A small change against the existing fleet. Not the build or retirement a large or lasting change can cause (a long-run marginal rate).

## 4. Files

- `warehouse/connectors/epa_avert.py` (three requests, none while the saved files are on the machine; raw under `warehouse/raw/epa_avert/`).
- `warehouse/derived/battery_carbon_marginal.py`, `warehouse/derived/generator_carbon_marginal.py`, and the worked records built by `warehouse/derived/decision_records.py` with the marginal reader: the site files that use the hourly table.
- `tests/test_session15802.py`.
