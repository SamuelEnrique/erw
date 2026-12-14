**Verdict: the sign holds, the size does not.** The page's arithmetic is right to the ton (+4,720.6 t and -9,942.4 t, recomputed here from EPA's and EIA's own files). At every short-run marginal rate this audit could apply to the dispatch (AVERT three ways, eGRID's non-baseload rate, Siler-Evans and others' hourly factors) the battery adds CO2, and the other published short-run estimates for ERCOT point the same way (the long-run ones do not: Craig and others, Cambium); it avoids CO2 only if hours priced above zero are also given no CO2 at the margin. But "about 9,900 t" is one point in a range for 100 MW: about 8,500 to 12,000 t a year at the latest published fossil rates, 14,000 to 15,000 t at the hourly rates measured in 2006 to 2011, and as little as 800 to 3,300 t if the hours it charges at a zero or negative price are met by surplus wind and solar. Almost all of it is the 14 percent lost in the round trip, and NREL's long-run rate puts it near zero.

# Audit of the battery tab's CO2 figures (chain 896, portable laptop window 3, sessions 18000 to 18010, 11 December 2026)

The figures audited: the battery tab (`/cost-of-power/battery`, internal view) for its default case, ERCOT at HB_HUBAVG, 100 MW, 4 hours, perfect foresight, 86 percent round trip, one cycle a day, the page's last twelve months as built on 10 December, local months November 2025 to October 2026 (364 days, 359 kept). It shows **4,721 t CO2 avoided at the grid's average hourly rate** (EIA-930) and **9,942 t added at the marginal rate** (EPA AVERT, 2023 fleet). The method is [`docs/methods/battery_carbon.md`](../methods/battery_carbon.md), sections 1 and 7, and [`docs/methods/avert_marginal.md`](../methods/avert_marginal.md).

Code: `runs/c896/audit.py`, `audit2.py`, `audit3.py`, `audit4.py` and `counts.py` with their printouts (`audit.out` and the others), on the branch `wip/c896-carbon`. No model was called. The EPA, NREL and CMU files were fetched once each from their public addresses and are not in git.

## 1. Both figures recomputed, without the site's code

| | The page | This audit | Inputs used here |
|---|---:|---:|---|
| Average rate, t per MW | 47.2056 | 47.2056 | `carbon_intensity_hourly` (eia930:ERCO, `intensity_demand`) read from the live set, read-only |
| Average rate, 100 MW | +4,721 t | +4,720.6 t | |
| Marginal rate, t per MW | -99.4235 | -99.4235 | AVERT's hourly rate computed here from EPA's own Texas regional data file for 2023, by this audit's own parser |
| Marginal rate, 100 MW | -9,942 t | -9,942.4 t | |

- **The AVERT rate, rebuilt from EPA's file.** The tables `epa_avert_*` are in neither the live set nor the Redivis draft, so the rate was computed again from EPA's regional data file (https://www.epa.gov/system/files/documents/2024-04/avert-rdf-2023-epa_netgen_pmvocnh3-texas-20240223-2023.xlsx, fetched 11 December 2026). The file holds 347 fossil units at 52 load-bin edges. The rate is AVERT's displacement: the change in summed CO2 over the change in summed generation when each hour's fossil load falls by 0.5 percent of the year's mean (154.8 MW). The ozone-season block is used for May to September. Over the year this gives 1,234.55 lb/MWh, as the method note says. The page's month and hour means match this audit's to 0.0001 kg/MWh in every hour.
- **EIA's rate.** The live set's hourly intensity matches the page's file to 0.0005 kg/MWh in all 8,640 hours both hold.
- **The dispatch.** The model's charge and discharge, from the public file, are the same in every hour as in the dollars' file of 26 November (`erw_2026_battery_dispatch.csv`).
- **The page's rules.** These were written again here: a day is left out when the battery moves energy in an hour with no EIA rate, which leaves out the same 5 days, 2 to 6 December 2025 (local). The energy stored at a day's end is taken out of that day's charge at its charge-weighted rate. With both rules the result is 359 days, charged 1,528.6246 MWh per MW, discharged 1,307.7937, and 7.9343 left at the days' ends.

**No fault in the page's arithmetic was found.** So there is no arithmetic row for window 1. Two rows on words are in section 5.

## 2. The method, tested

### 2.1 Where the marginal figure comes from: the losses, not the timing

A battery's figure is (discharge x rate at discharge) less (charge x rate at charge). It splits, to within 0.2 t per MW (the day-end energy is left out of the parts), into two parts:

- the losses: the energy lost, at the charging rate;
- the shifting: the energy delivered, times the gap between the discharge rate and the charge rate.

| t per MW | Losses | Shifting | Net (exact) |
|---|---:|---:|---:|
| Average rate (charge 261.28, discharge 339.82 kg/MWh, ratio 1.30) | -55.6 | +102.7 | +47.2 |
| AVERT, month x hour (charge 551.91, discharge 565.87, ratio 1.025) | -117.5 | +18.3 | -99.4 |
| One flat rate, AVERT's mean in these hours (557.5) | -118.7 | 0 | -118.7 |

- **AVERT barely changes from hour to hour.** Its means by hour of day run only from 538 to 583 kg/MWh, so the marginal figure is almost exactly the 14 percent loss priced at a fossil unit's rate of about 557 kg/MWh.
- **The round trip it would need.** Net of the day-end energy, the battery delivers 0.860 MWh for each MWh it draws, so it avoids CO2 only if the discharge rate is above 1.163 times the charge rate. At AVERT's ratio of 1.025 the page's other steps (89 and 92 percent, break-even 1.124 and 1.087) would fall short too, if their dispatch kept these hours (only the 86 percent dispatch was run here). The round trip would have to reach about 97.5 percent.
- **"The sign turns" is the losses showing through.** It is not the battery doing something different at the margin.

### 2.2 Is AVERT's rate right for ERCOT, and for these hours?

1. **The region and the clock: right.** The RDF's hourly fossil load follows EIA-930's Texas coal and gas generation of 2023 with a correlation of 0.9988 when its hours are read as UTC-6, against 0.98 an hour either way. The page maps them as UTC-6. The RDF's load is 1.028 times EIA's coal and gas.
2. **The year: 2023's fleet and 2023's load shape.** EPA publishes no later year: AVERT v4.3 with 2023 data is still the latest on https://www.epa.gov/avert/download-avert (updated 2 March 2026, as the reading agents read it). EPA's published Texas rates, as read by this chain's reading agents, fell from 2017 to 2022 and rose in 2023 (uniform energy efficiency: 1,387.6, 1,327.7, 1,281.7, 1,251.1, 1,273.9, 1,207.4, 1,293.7 lb/MWh; https://www.epa.gov/system/files/documents/2024-04/avert_emission_rates_04-11-24_0.xlsx).
   - **The fleet is close; the shape of fossil load is not.** In AVERT's units (2023: the RDF's own load; the page's year: EIA-930's Texas coal plus gas times 1.028), mean fossil load by standard hour went from 30 to 25 GW at 10:00, and from 25 to 30 GW at 02:00, between 2023 and the page's year. Solar took the middle of the day: EIA-930's Texas solar averaged 3.6 GW in 2023 and 9.3 GW in the page's year (`counts.out`).
   - **The page carries 2023's shape over.** It gives each hour 2023's mean for that month and hour, so 2023's load shape comes with it.
   - **AVERT's own method on this year's load.** Run AVERT's own curve (the 2023 fleet) at each hour's actual fossil load of the page's year (`audit2.py`, section B, EIA-930 Texas coal plus gas from the Redivis draft): **-85.3 t per MW, -8,530 t**, over 351 days. The page's way gives -97.8 t per MW over the same days.
3. **Hour of day by month, against the hour itself.** Each month and hour mean is taken over about 30 hours of 2023, whose spread within a cell averages 106 kg/MWh (standard deviation). The mean throws away any link between the battery's choice of hour and that hour's rate.
   - **The same year.** For the only months where the model's dispatch and AVERT's year coincide, November and December 2023 (`audit2.py`, section C), the rate of the very hour gives -11.7 t per MW, and the month and hour means give -14.9. The means overstate the addition by about a quarter there.
   - **The calendar hour.** Mapping each hour of the page's year to 2023's same calendar hour gives -92.6 t per MW (-9,262 t).
4. **Fossil only: the largest uncertainty.** AVERT puts a fossil unit at the margin in every hour. When wind or solar is being curtailed, or the price is at or below zero, extra load is met by spilling less, at no CO2.
   - **How much of the charging is at such prices.** The model's price is the hub average of ERCOT's real-time price. 8.4 percent of the battery's charge falls in hours priced at or below USD 0 (188 of the 8,616 hours kept), and another 14.5 percent at USD 0 to 10.
   - **The break-even.** The figure is zero if 11.8 percent of the charging energy was met at no CO2.
   - **Rate zero at prices at or below USD 0:** -33.4 t per MW (-3,339 t) at the page's rates; **-8.3 t per MW (-832 t)** with AVERT's curve at this year's load.
   - **Rate zero at or below USD 5:** +25.8 t per MW (+2,583 t avoided); at or below USD 10, +8,277 t; at or below USD 15, +23,269 t. These treat hours of positive prices as surplus, an assumption no data here supports.
   - **How reliable the price test is.** A zero price at the hub average is evidence of surplus at the margin, not proof at every node. The other way round, some curtailment happens behind West Texas congestion at prices the hub average does not show.
   - **How much ERCOT curtails.** The market monitor's 2025 report, as read by this chain's reading agents, gives 4.7 percent of wind and about 6 percent of solar curtailed in 2025 (https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf, pages 17 and 18).
   - **A fleet AVERT's 2023 data do not hold.** EIA-930 shows Texas's battery fleet itself charging at up to 11.6 GW in an hour of the page's year (10 September 2026, 14:00 UTC; `counts.out`).

### 2.3 The hours this dispatch uses

By standard hour (UTC-6), over the 359 days, in MWh per MW:

- **Charge:** 423 (27.6 percent) from midnight to 05:59, overnight, when Texas wind averaged 15.9 GW (11.1 GW from 07:00 to 15:59); 995 from 07:00 to 15:59, morning and midday, when Texas solar averaged 21.1 GW (EIA-930, the page's year; `counts.out`).
- **Discharge:** 1,073 of 1,308 from 16:00 to 22:59.
- **Reserves:** the battery is idle in energy in 5,039 of 8,616 hours, holding reserves that the model pays and never calls.
- **What the figure therefore covers.** It covers arbitrage only. The energy of regulation actually deployed is not in it (method note, section 1).

**An independent dispatch.** This audit's own energy-only program ran with the same prices, 4 hours, 86 percent and one cycle a day, and no reserves. It gives +63.9 t per MW at the average rate and -107.6 at AVERT's (-32.7 with rate zero at prices at or below USD 0). The sign does not come from the model's reserves.

### 2.4 The long-run rate

NREL's Cambium 2023 long-run marginal rate for ERCOT (Mid-case, combustion CO2, per MWh of end-use load, month and standard hour) counts the building and retiring of plants that a lasting change in load causes. Its hours run from 148 kg/MWh at 08:00 to 211 at 18:00 in 2026 (interpolated a fifth of the way from 2025 to 2030). On the page's dispatch it gives **-7.4 t per MW (-736 t) at its 2025 rates and -0.2 t per MW (-17 t) at 2026's** (`audit3.py`; https://data.nlr.gov/system/files/230/1707947178-Cambium23_LRMER_GEAregions_0.xlsx). NREL says its short-run rate is not for operational decisions (https://www.osti.gov/servlets/purl/2558937, page 19). Its short-run rate for ERCOT was not read.

## 3. Published marginal estimates for ERCOT

Read on 11 December 2026 by two reading agents of this chain, from the addresses given. Each figure is as they reported it from the page. Checked again by this audit itself: eGRID2023's ERCT line (733.9 and 1,242.7 lb/MWh, read from the PDF), Hittinger and Azevedo's abstract (104 to 407 kg/MWh of delivered energy, read from Europe PMC), and the three files its code uses: AVERT's data file, Cambium's workbook and Siler-Evans and others' spreadsheet. "If flat" is this audit's arithmetic: a single rate in every hour prices only the losses, 212.8966 MWh per MW.

| Source (data years) | ERCOT figure | What it means for this battery | Address |
|---|---|---|---|
| EPA eGRID2023, ERCT non-baseload (2023) | 563.7 kg/MWh (1,242.7 lb); the average 332.9 | If flat: -120.0 t per MW, -12,000 t | https://www.epa.gov/system/files/documents/2025-06/summary_tables_rev2.pdf (Table 1). No eGRID2024: https://www.epa.gov/egrid |
| EPA eGRID2022, ERCT non-baseload (2022) | 542.0 kg/MWh; the average 349.8 | If flat: -11,539 t | https://www.epa.gov/system/files/documents/2024-01/egrid2022_summary_tables.pdf |
| EPA AVERT, Texas, published rates (2023) | Utility PV 564.8, onshore wind 555.2, uniform EE 586.8 (at retail), PV plus 4-hour storage 564.3 kg/MWh | The page's hourly rates come from the same data; within 0.2 percent of EPA's annual rate | https://www.epa.gov/system/files/documents/2024-04/avert_emission_rates_04-11-24_0.xlsx |
| Siler-Evans, Azevedo and Morgan, ES&T 46(9), 2012 (CEMS 2006 to 2011, regression) | TRE 527 kg/MWh, 84 percent gas at the margin. By hour: 595 to 645 at hours 2 to 4, 479 to 510 at 9 to 15, 497 to 512 at 17 to 21 | On this dispatch, by their TRE hour-of-day factors: -14,075 to -14,771 t (2-sigma bounds -13,590 to -14,994; `audit4.py`), more than AVERT's, as their nights are dirtier than their evenings | https://watttime.org/wp-content/uploads/2023/11/Marginal-Emissions-Factors-for-the-US-Electricity-System_April-2012.pdf; data from https://www.cmu.edu/cedm/tools-for-cedm/marginal-emissions-factors-repository-mefr.html. The later CEDM updates could not be opened |
| Hittinger and Azevedo, ES&T 49(5), 2015 (abstract only) | Storage adds 104 to 407 kg CO2 per MWh delivered across 20 eGRID subregions; the ERCOT row was not read | The page's case adds 76.0 kg per MWh delivered: the same sign, below the range | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1021/es505027p (the article returned 403) |
| Carson and Novan, JEEM 66(3), 2013 (abstract only) | Arbitrage in Texas raises CO2 by 0.19 tons per MWh stored | The same sign. The page's case: 65.0 kg per MWh drawn | https://ideas.repec.org/a/eee/jeeman/v66y2013i3p404-423.html |
| Craig, Jaramillo and Hodge, ERL 13, 2018 (ERCOT dispatch and expansion model, 81 percent storage) | Storage raises CO2 in the 2015 system (gas to coal) and lowers it from 2025 to 2045 as wind grows; shown in a figure only | The sign turns over time in a model of the whole system | https://par.nsf.gov/servlets/purl/10073102 |
| Holland, Kotchen, Mansur and Yates, PNAS 119(8), 2022 (2010 to 2019, regression) | Texas 492 kg/MWh in 2019 (473 to 601 over the decade, no trend); by hour in 2018 to 2019, 540 to 567 at hours 1 to 5, 449 to 463 at 17 to 19 (time zone not stated) | Higher at night than at the evening peak: a larger addition than AVERT's | https://europepmc.org/article/PMC/PMC8872735 (supplement Tables S2, S6) |
| Callaway, Fowlie and McCormick, JAERE 5(1), 2018 (working paper of 2015 read; 2010 to 2012) | ERCOT 625 kg/MWh weighted (592 to 659), against an average of 445; summer 783 at hour 4, 507 at hour 17 | The same direction, on an older fleet with more coal | https://watttime.org/wp-content/uploads/2023/11/Location-location-location-The-variable-value-of-renewable-energy-and-demand-side-efficiency-resources_September-2015.pdf |
| Fell, Kaffine and Novan, AEJ: Policy 13(2), 2021 (working paper 2019; 2011 to 2015) | Wind displaces 0.598 tons CO2 per MWh uncongested, 0.550 congested | West Texas congestion cuts wind's CO2 value by only 8 percent on average | https://ageconsearch.umn.edu/record/283718/files/WP-2019-015.pdf (Table B.1) |
| Novan, AEJ: Policy, 2015 (working paper of 2011; 2007 to 2009); Kaffine, McBee and Lieskovsky, Energy Journal 34(1), 2013 (working paper of 2011) | Wind displaces 0.54 to 0.93 (mean 0.658), and 0.484, tons CO2 per MWh in ERCOT | The marginal rate was a fossil rate in most hours then | https://www.economics.uci.edu/files/news_events/2012/Novan_JMP.pdf; https://s3.amazonaws.com/windaction23/attachments/1862/KaffineAERE-1.pdf |
| Arciniegas and Hittinger, Energy 143, 2018 (2014 prices, 75 percent storage, CEDM factors) | In ERCT, pricing CO2 at USD 36 a ton cuts storage's emissions 30 percent for 11 percent of revenue; no per-MWh figure in the text | | https://par.nsf.gov/servlets/purl/10191800 |
| NREL Cambium 2023, long-run marginal (modeled, 2025 and 2030) | ERCOT 195.2 kg/MWh in 2025, 134.6 in 2030 (annual) | -736 t (2025), -17 t (2026) on this dispatch (section 2.4) | as in section 2.4 |
| WattTime, battery report, November 2025 | No ERCOT battery. Its CAISO battery avoids 7,677 t at marginal rates and adds 1,387 t at average rates | The opposite pattern, in another grid | https://watttime.org/wp-content/uploads/2025/11/WattTime-Analysis-MeasuringTheCarbonImpactOfBatteryEnergyStorageSystems-202511-vFinal.pdf |
| Tierra Climate and others, June 2024 (65 batteries, 2023), as reported, the study not read | 92 percent of ERCOT's batteries increased emissions in 2023 | The same sign, on the operation of real batteries | https://watttime.org/news-and-insights/is-battery-energy-storage-finally-living-up-to-its-promise-of-enabling-a-net-zero-grid/ |

**Not read:** the paper of Hittinger and Azevedo beyond its abstract, the later CEDM updates, Linn and Shih (2019), Cambium's short-run rate, and the Tierra Climate study itself.

**What the published estimates say together.**

- **The sign.** Every estimate from fossil plants' measured emissions (2006 to 2019) points the same way as AVERT: applied to this battery, each makes it add CO2. The studies of storage itself (Carson and Novan; Hittinger and Azevedo) found so directly, and the real batteries of 2023 did so too, as reported.
- **The size.** Those regression estimates put ERCOT's marginal rate higher at night than in the evening peak, which would make this battery's addition larger, not smaller. Their data end in 2011 to 2019. Texas coal still runs at night: 7.1 GW on average from midnight to 06:00 standard time in the page's year, against 5.9 GW in 2023 (EIA-930; `counts.out`). So the pattern may hold, but no estimate here measures it for 2025 or 2026.
- **The models that let the grid change.** The ones that let the fleet be built and retired (Craig and others; Cambium) find the effect near zero or turning to a saving as wind and solar grow.
- **What none of them measures.** None measures the hours of 2025 and 2026 when this battery charges on surplus wind and solar.

## 4. Does "adds about 9,900 tons a year at the marginal rate" hold?

**In one line: it holds as AVERT's figure and in sign, not in size.** 9,942 t is what EPA's fossil-only 2023 rates, averaged by month and hour, say of this dispatch. Read with this year's load, the same rates say 8,530 t (over 351 days). Credit the battery with surplus wind and solar in the hours it charges at a zero or negative price, an assumption and not a published rate, and they say 800 to 3,300 t. eGRID's flat non-baseload rate says 12,000 t; Siler-Evans and others' hourly factors of 2006 to 2011 say 14,000 to 15,000 t; the long-run rate says about zero.

**The most defensible sentence:**

> At the marginal rate, a 100 MW, 4-hour battery in ERCOT run for price most likely adds CO2 rather than avoiding it: about 8,500 to 12,000 t a year at the latest published fossil rates (9,900 t at EPA AVERT's hourly rates), because those rates barely differ between the hours it charges and the hours it discharges, so its 14 percent round-trip loss decides the sign. That is the sign Hittinger and Azevedo (2015) found for storage. The addition falls to 800 to 3,300 t if the hours it charges at a zero or negative price are met by wind or solar that would otherwise be curtailed, and the sign would turn back if about one eighth of its charging were.

Said shorter: "at the marginal rate the sign turns: it adds CO2, most likely several thousand tons a year for 100 MW, mostly its round-trip losses."

**Which rate a decision should rest on** stays Samuel's ruling (method note, section 7). This audit adds that the average row is not a measure of what the battery changes, and that the marginal row's size is uncertain by more than a factor of ten.

## 5. Rows for window 1 (words, not arithmetic; the battery tab is frozen to the end of 20 December)

Written to `docs/state/landing_request_window1.md` as CA1 and CA2:

- **CA1.** The page's marginal tip says "an hour when curtailed solar or hydro is on the margin" (`site/app/cost-of-power/battery/Scenarios.tsx:449`). In ERCOT it is wind and solar: the battery draws 27.6 percent of its charge between midnight and 06:00, standard time, when wind is high, and Texas has little hydro. To mend after 20 December.
- **CA2.** `docs/methods/battery_carbon.md` section 7 gives Hittinger and Azevedo (2015) as "260 kg CO2 per MWh it delivered" at "about 75 percent efficiency", from a news report. The paper's abstract gives a range, 104 to 407 kg per MWh delivered across 20 subregions, and a later paper (Craig and others, 2018) describes its storage as 90 percent efficient. The note should give the abstract's range beside the news report's average and say that the efficiency was not read in the paper.
