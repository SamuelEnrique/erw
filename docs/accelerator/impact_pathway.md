# The impact pathway, as evidence (chain 900, 14 December 2026)

What a decision the ERW informs does to CO2, and how many such decisions are made a year, from the tables the ERW holds
and the public documents named beside each figure. Every number below is printed by
[`runs/c900/impact_pathway.py`](../../runs/c900/impact_pathway.py), run on the data machine on 14 December 2026; its
output is [`runs/c900/impact_pathway.out`](../../runs/c900/impact_pathway.out), and the label in brackets after each
figure is the output line it comes from. Nothing is typed in but the stated variables in section 0. No figure comes from
a model's memory, and no model was called.

The share of a decision the ERW could claim is written `s` and shown at three values. It is never assumed.

## 0. The stated variables

| Variable | Value | Why it is stated, not measured |
|---|---|---|
| Load factor of a large load | 80 percent: 1 GW uses 7,008,000 MWh a year [A0] | The tables hold no measured load factor for a load not yet built. Tons scale in proportion. |
| Average rate | The mean of every hour of 2025 of EIA-930's consumed intensity (`carbon_intensity_hourly`, `intensity_demand`) [A2] | A flat load's tons at the average rate are this mean times its energy. 2025 is the latest whole year held. |
| Marginal rate | EPA AVERT v4.3, 2023 uniform energy-efficiency rate of the grid's region (`epa_avert_co2_rates_annual`) [A2] | A flat load added is the mirror of AVERT's uniform reduction of demand. 2023 is the latest year EPA publishes. |
| Grid to AVERT region | EPA's own apportionment of each state's sales (AVERT User Manual v4.3, Table 6; https://www.epa.gov/system/files/documents/2024-04/avert_user_manual_v4_3.pdf, the copy saved 10 December 2026, read again 14 December 2026) [A2] | AVERT's regions are groups of balancing authorities; the manual names the state shares, not a grid table. |
| Displaced rate for curtailed energy used | Low 0; base AVERT 2023 rate for the resource (utility PV, onshore wind); high AVERT 2023 uniform rate [C1, C3] | No table holds the marginal rate in the hours a grid curtails. |
| The ERW's share of a decision | `s` = 0.01, 0.1 and 1 [G0] | Not measured; never assumed. |

## 1. Tons per decision

### 1a. A large load sited in one grid or another, per GW a year

The rate of each grid held [A2]:

| Grid | Balancing authority (EIA-930) | Average, 2025 (kg/MWh) | Hours held | AVERT region (Table 6) | Marginal, 2023 (kg/MWh) |
|---|---|---|---|---|---|
| ERCOT | ERCO | 314.6 | 8,664 | Texas (86% of Texas's sales) | 586.8 |
| CAISO | CISO | 190.0 | 8,616 | California (100%) | 470.4 |
| SPP | SWPP | 421.7 | 7,680 | Central (Kansas 100%, Oklahoma 95%) | 789.2 |
| MISO | MISO | 452.9 | 8,712 | Midwest (Wisconsin 100%; Illinois's MISO part, 35%) | 776.4 |
| PJM | PJM | 333.2 | 8,640 | Mid-Atlantic (Pennsylvania, New Jersey, Maryland 100%; Illinois's PJM part, 65%) | 618.3 |
| NYISO | NYIS | 257.9 | 8,688 | New York (100%) | 475.4 |
| ISO-NE | ISNE | 236.4 | 8,758 | New England (the six states, 100%) | 483.0 |

Tons a year that 1 GW at an 80 percent load factor moves by being sited in the lower grid of a pair rather than the
higher [A3]:

| Pair | At the average rate (t a year) | Lower | At the marginal rate (t a year) | Lower |
|---|---|---|---|---|
| CAISO or SPP | 1,623,685 | CAISO | 2,233,938 | CAISO |
| SPP or NYISO | 1,147,428 | NYISO | 2,199,073 | NYISO |
| SPP or ISO-NE | 1,298,694 | ISO-NE | 2,145,264 | ISO-NE |
| CAISO or MISO | 1,842,173 | CAISO | 2,144,803 | CAISO |
| MISO or NYISO | 1,365,916 | NYISO | 2,109,938 | NYISO |
| MISO or ISO-NE | 1,517,181 | ISO-NE | 2,056,129 | ISO-NE |
| ERCOT or SPP | 750,157 | ERCOT | 1,417,989 | ERCOT |
| ERCOT or MISO | 968,645 | ERCOT | 1,328,854 | ERCOT |
| SPP or PJM | 620,053 | PJM | 1,197,228 | PJM |
| MISO or PJM | 838,541 | PJM | 1,108,093 | PJM |
| CAISO or PJM | 1,003,632 | CAISO | 1,036,709 | CAISO |
| PJM or NYISO | 527,375 | NYISO | 1,001,845 | NYISO |
| PJM or ISO-NE | 678,641 | ISO-NE | 948,036 | ISO-NE |
| ERCOT or CAISO | 873,528 | CAISO | 815,949 | CAISO |
| ERCOT or NYISO | 397,271 | NYISO | 781,084 | NYISO |
| ERCOT or ISO-NE | 548,537 | ISO-NE | 727,275 | ISO-NE |
| ERCOT or PJM | 130,104 | ERCOT | 220,761 | ERCOT |
| SPP or MISO | 218,488 | SPP | 89,135 | MISO |
| CAISO or ISO-NE | 324,991 | CAISO | 88,673 | CAISO |
| NYISO or ISO-NE | 151,265 | ISO-NE | 53,809 | NYISO |
| CAISO or NYISO | 476,256 | CAISO | 34,865 | CAISO |

- Over the 21 pairs, per GW a year at the marginal rate: smallest 34,865 t, median 1,036,709 t, largest 2,233,938 t. At
  the average rate: smallest 130,104 t, median 750,157 t, largest 1,842,173 t [A4].
- In 2 of the 21 pairs the lower grid is not the same at the two rates: SPP or MISO, and NYISO or ISO-NE [A5].
- What these figures do not see. AVERT's rate is short-run and fossil-only: it does not count what a new load causes to
  be built, and it gives a fossil rate in hours when a non-fossil resource is on the margin. The two rates are of
  different years (2025 average, 2023 marginal). A choice of site inside one grid, which is most siting choices, moves
  nothing at this resolution: AVERT gives one rate a region.

### 1b. The four worked records on Decisions, at both rates

From `site/data/decisions/worked.json` and `worked_marginal.json` (`warehouse/derived/decision_records.py`, built
10 December 2026) [B0]. The script recomputes records 2 and 4 from the hourly sums the files carry; each equals the figure
chain 840 reported on 10 December.

| Record | At the average rate | At the marginal rate | Sign |
|---|---|---|---|
| 1. 100 MW 2-hour battery, HB_WEST [B1] | 2,473 t avoided | 5,392 t added | turns |
| 1. 100 MW 2-hour battery, HB_HOUSTON [B1] | 791 t avoided | 4,995 t added | turns |
| 2. 300 MW flat load, CAISO less ERCOT, 8,352 common hours [B2] | -415,005 t | -324,124 t | same |
| 3. 50 MW in CAISO's curtailment hours, flat less flexible [B3] | 8,058.0 t | 125.5 t | same, 98 percent smaller |
| 4. 300 MW in Texas, gas on site less the grid, 8,664 hours, EIA's tested fleet heat rate (10,975 Btu/kWh), the page's default since chain 870 [B4] | +718,432 t | +60,612 t | same |
| 4. the same, EIA AEO2026's new aeroderivative (9,447 Btu/kWh), the page's other choice [B4] | +508,296 t | -149,524 t | turns |

The page prints record 2's difference as 415,006 t and record 4's as 718,431 t, rounding each side before it
subtracts; record 1's hub difference at the marginal rate it prints as 397 t (398 t in section 3, from the unrounded
per-MW figures). Whether record 4's sign turns depends on the heat rate the reader chooses.

Record 3's marginal figure is near zero because AVERT gives CAISO's curtailment hours a fossil rate (428.0 kg/MWh in
those hours against 428.8 flat) [B3]: it cannot see that the margin in those hours is spilled solar.

### 1c. Curtailed energy held, used, at a stated displaced rate

`iso_curtailment_monthly`, 2025 [C0, C1]:

| Grid | Fuel | Curtailed, 2025 (MWh) | AVERT 2023 rate for the resource (kg/MWh) | AVERT 2023 uniform (kg/MWh) |
|---|---|---|---|---|
| CAISO | solar | 3,482,323 | 430.6 (California, utility PV) | 470.4 |
| CAISO | wind | 283,305 | 429.3 (California, onshore wind) | 470.4 |
| SPP | solar | 107,902 | 735.3 (Central, utility PV) | 789.2 |
| SPP | wind | 13,389,378 | 730.1 (Central, onshore wind) | 789.2 |

**Correction, 24 December 2026.** SPP's two rows, and every sum below that holds them, counted a part of SPP's curtailment twice
(`docs/methods/curtailment.md`, "SPP"). SPP's 2025 is 11,507,106 MWh of wind and 93,236 of solar. CAISO and SPP together are then
15,365,970 MWh, not 17,262,908; the base is about 10.09 million t, not 11.48, and the high about 10.93, not 12.42. The figures here
stand as they were written until the document is worked again.

- CAISO and SPP curtailed 17,262,908 MWh in 2025. Used in full: low 0 t (taken by a load that would not otherwise
  exist), base 11,475,924 t (AVERT's rate for the resource), high 12,422,906 t (AVERT's uniform rate, as if delivered
  flat) [C3].
- ERCOT is not counted. ERCOT publishes no curtailment figure; the ERW's estimate (`ercot_wind_solar_hsl_daily`, output
  below the High Sustained Limit) is held from 19 September 2026 only, and is a different measure [C2].
- SPP's curtailment stays internal on the site until it matches its market monitor (part D of this chain); the 2025 sum
  above is SPP's own published figure as the table holds it.

### 1d. The battery's default case, at both rates

100 MW, 4 hours, foresight dispatch, 86 percent round trip, one cycle a day (`site/data/battery_carbon.json` and
`battery_carbon_marginal.json`) [D1]:

| Grid | Months | At the average rate | At the marginal rate |
|---|---|---|---|
| ERCOT | November 2025 to October 2026 | 4,721 t avoided | 9,942 t added |
| CAISO | December 2025 to November 2026 | 3,394 t avoided | 6,067 t added |

At the marginal rate the battery adds CO2 in both grids: AVERT's rate differs little between the hours it charges and
the hours it discharges, so the energy lost in the round trip decides the sign (`docs/methods/battery_carbon.md`,
section 7).

## 2. How many such decisions a year

Each figure from a table held, with the publisher's address; or from a public document read today from the ERW's saved
copy.

- **Large load asking to connect, ERCOT.** `ercot_large_load_status` (ERCOT, Large Load Interconnection Status Update;
  license public; retrieved 13 December 2026) [E0]:
  - Approved to energize: 6,874 MW on 28 May 2025, 8,927 MW on 19 June 2026, 1,938 MW a year over the 387 days [E3]
    (https://www.ercot.com/files/docs/2026/06/18/June-19-LLWG-Report.pptx) [E1].
  - Observed simultaneous peak of the approved loads, 19 June 2026: 3,675 MW [E1].
  - New requests: ERCOT's March 2026 report to TAC, page 3: "ERCOT has recently received 137 new LLI submissions.
    Preliminary review indicates these total approximately 140,000 MW" (https://www.ercot.com/files/docs/2026/03/12/March-TAC-Report.pdf,
    retrieved 13 December 2026, read 14 December 2026) [E2]. A request is not a built facility.
- **Large load asking one utility inside ERCOT: Oncor.** Not a table that leaves the data machine: Oncor's quarterly
  earnings releases (SEC Form 8-K, Exhibit 99.1, read today; internal table `oncor_lci_queue`,
  `runs/c900/oncor_queue.py read`) [E6]. At the end of the third quarter of 2026, "Oncor’s active transmission LC&I
  interconnection queue included 795 requests", which "included approximately 293 gigawatts from data centers and
  approximately 19 gigawatts of load from various other industrial sectors"
  (https://www.sec.gov/Archives/edgar/data/1193311/000119312526448721/d159004dex991.htm). On 31 March 2025 the same
  releases gave 506 requests and 156 GW from data centers. These are requests to one utility, a stock rather than a
  flow, and they overlap ERCOT's own figures above: they are not added to them.
- **Large load asking to connect, California (CAISO's utilities).** Not a table held: two decks of the California
  Energy Commission, read today from copies fetched today after its robots file (14 December 2026; addresses and sha256
  in `runs/c900/raw_cec/manifest.csv`; reprinted by `runs/c900/cec_read.py`) [E4]:
  - "In December 2025, utilities operating in CAISO reported" data-center capacity requests of 23,278 MW: 5,086 MW
    signed agreements, 9,587 MW active applications and 8,604 MW inquiries (the three add to 23,277; the deck prints
    23,278) (https://www.energy.ca.gov/sites/default/files/2026-08/Data_Center_Data_Collection_and_Forecasting_ada.pdf,
    slide 5).
  - Applications without inquiries, PG&E 5,808 MW (December 2024) and 10,080 MW (summer 2025); SCE 963 MW and 143 MW
    (https://www.energy.ca.gov/sites/default/files/2025-11/2025_IEPR_Preliminary_Data_Center_Forecast_ada.pdf, slide 7).
  - Requested capacity, not load: the CEC's method takes a data center's peak as about 67 percent of its requested
    capacity (the same deck) and weights each status by a confidence level.
  - PG&E alone, by its quarterly earnings slides (SEC Form 8-K exhibits, read today; internal table
    `pge_data_center_pipeline`, `runs/c900/pge_slides.py`): a data-center pipeline of 5,500 MW (4 February 2025),
    10,000 MW (June 2025), 7,250 MW (December 2025) and 12,870 MW (September 2026), of which 240 MW in construction
    (https://www.sec.gov/Archives/edgar/data/1004980/000100498026000056/q326earningspresentation.htm) [E5].
- **Large load, other grids.** No grid but ERCOT is held as a measured public series of requests. NYISO's load queue is
  held but needs NYISO's written permission, so no figure of it is given here. Utilities' own printed totals are held
  (`utility_large_load_queue_totals`, 35 rows, each with its document) but their definitions differ and are not added.
- **Storage entering the queues.** `interconnection_queue_summary` (LBNL, Queued Up, 2026 edition, requests through
  2025; license public; built 20 November 2026) [F0], standalone battery MW entering each year [F2]:

  | Grid | 2022 | 2023 | 2024 | 2025 | Mean a year |
  |---|---|---|---|---|---|
  | CAISO | 377 | 90,770 | 0 | 0 | 22,787 |
  | ERCOT | 25,743 | 36,780 | 40,771 | 24,731 | 32,006 |
  | SPP | 4,219 | 20,448 | 4,019 | 19,091 | 11,944 |
  | MISO | 34,456 | 540 | 29,884 | 26,395 | 22,819 |
  | PJM | 17,752 | 5,499 | 20 | 9,401 | 8,168 |
  | NYISO | 14,342 | 18,841 | 39,630 | 210 | 18,256 |
  | ISO-NE | 4,851 | 12,948 | 11,797 | 5 | 7,400 |
  | United States | 151,270 | 238,408 | 157,429 | 104,394 | 162,875 |

  On the mean, 1,629 batteries of 100 MW a year entered the US queues [F3]. Active battery MW in the queues at the end of
  2025: CAISO 109,820, ERCOT 165,315, SPP 30,842, MISO 54,937, PJM 29,009, NYISO 11,071, ISO-NE 6,841, United States
  544,128 [F1]. CAISO's entries come in clusters (2023), so a single year misleads.
- **Curtailed energy.** CAISO and SPP, 2025: 17,262,908 MWh (section 1c) [C3].

## 3. Low, base and high, and what a gigaton a year would take

Low, base and high tons per decision are the smallest, median and largest marginal pair differences of section 1a
[G0]. Every total is at `s` = 1 and then at the two smaller shares.

| Count of decisions | Low | Base | High |
|---|---|---|---|
| ERCOT's approvals to energize, 1.9 GW a year [G1] | 67,554 t a year | 2,008,747 t | 4,328,518 t |
| the same at s = 0.1 | 6,755 t | 200,875 t | 432,852 t |
| ERCOT's recent requests, 140 GW, if all were built, t a year thereafter [G1] | 4,881,046 t | 145,139,324 t | 312,751,281 t |
| the same at s = 0.1 | 488,105 t | 14,513,932 t | 31,275,128 t |

- **Batteries.** The choice between record 1's two Texas hubs moves 398 t a year at the marginal rate and 1,682 t at
  the average rate. Times the 1,629 batteries of 100 MW a year entering the queues: 647,478 to 2,740,067 t a year at
  `s` = 1 [G3].
- **Curtailed energy.** CAISO's and SPP's 2025 curtailment, used in full: low 0, base 11,475,924, high 12,422,906 t a
  year at `s` = 1 [G4].

**A gigaton a year, plainly.** At the base tons per GW (1,036,709 t), a gigaton a year takes 965 GW of large load a year
whose grid the ERW decides outright (`s` = 1); 9,646 GW at `s` = 0.1. At the high figure (2,233,938 t per GW) it takes
448 GW a year at `s` = 1; at the low figure (34,865 t per GW) 28,682 GW [G2]. ERCOT approved about 1.9 GW a year to
energize [E3] and received about 140 GW of requests in its recent wave [E2]; California's utilities reported 23.3 GW of
data-center capacity requests in December 2025 [E4]. At the battery line's marginal
figure (398 t a choice), a gigaton a year takes 2,515,533 battery hub choices a year [G3]; curtailed energy used in full gives
about one eighty-seventh of a gigaton at the base rate [G4]. None of the decisions counted here reaches a gigaton a year
on the tables held.

## 4. What would change these figures

- A marginal rate that sees curtailment hours and what new load causes to be built (a long-run rate) is not held; the
  marginal figures here are short-run and fossil-only.
- A measured load factor for large loads (ERCOT's observed peak over approved MW is one input, [E1] and [E3], but not an
  energy figure).
- Measured requests for grids other than ERCOT in a public series (California's is two dated totals, [E4]).
- The ERW's share `s`: no table measures it.

## Reproduce

```
python runs/c900/impact_pathway.py --root <the data machine's checkout> > runs/c900/impact_pathway.out
```

Tables read: `carbon_intensity_hourly`, `epa_avert_co2_rates_annual`, `iso_curtailment_monthly`,
`ercot_wind_solar_hsl_daily`, `ercot_large_load_status`, `interconnection_queue_summary`; files read:
`site/data/decisions/worked.json`, `worked_marginal.json`, `site/data/battery_carbon.json`,
`battery_carbon_marginal.json`. California's request figures [E4]: `python runs/c900/cec_read.py` (no request; reads the
saved text of the CEC's decks); PG&E's [E5]: `python runs/c900/pge_slides.py table` (no request; reads the saved slides). Oncor's [E6]: `python runs/c900/oncor_queue.py read` (no request; reads the saved releases). Each table's license and last run are printed on the output's first line for it
([A1], [C0], [C2], [E0], [F0]).
