# The company lists' gaps, by niche (chain 950, session 28002)

Written by `warehouse/thesis/eval/company_lists.py --write`. Each list is `warehouse/thesis/lists/companies/<key>.json`; its schema and
validator are `warehouse/thesis/company_list.py`. A gap is a cell no held document fills: it is empty in the list, never guessed. A reader's
line is a lead, a thing to look for on 1 January, and fills nothing.

| Niche | Companies | Status held | Owner held | No owner applies | Round held | No round applies | Plants (owner held, developer or operator held) | Gaps: status | owner | round | plant | Missing (readers' leads) | Readers' leads on cells |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 US LNG export terminals | 24 | 23 | 10 | 8 | 2 | 14 | 19 (11, 7) | 1 | 4 | 8 | 8 | 4 | 53 |
| 02 Projects that leave the interconnection queue | 12 | 9 | 2 | 4 | 3 | 6 | 0 (0, 0) | 3 | 3 | 3 | 0 | 2 | 13 |
| 03 Public EV fast charging in the US | 15 | 14 | 2 | 6 | 1 | 10 | 0 (0, 0) | 1 | 6 | 4 | 0 | 2 | 31 |
| 04 Renewable natural gas for transport (D3 RINs) | 19 | 17 | 5 | 10 | 1 | 12 | 3 (3, 0) | 2 | 3 | 6 | 0 | 2 | 41 |
| 05 Geothermal power in the US | 21 | 21 | 5 | 7 | 5 | 13 | 6 (2, 4) | 0 | 4 | 3 | 4 | 5 | 38 |
| 06 Time to connect new power plants to the grid | 19 | 16 | 2 | 4 | 4 | 6 | 0 (0, 0) | 3 | 9 | 9 | 0 | 2 | 39 |
| 07 Curtailed wind and solar power and where the surplus goes | 18 | 14 | 2 | 6 | 5 | 10 | 3 (3, 0) | 4 | 5 | 3 | 0 | 5 | 47 |
| 08 US wood pellet production for export | 3 | 2 | 0 | 1 | 1 | 1 | 3 (1, 1) | 1 | 1 | 1 | 2 | 4 | 4 |
| 09 Uranium and enrichment for US reactors | 19 | 19 | 5 | 11 | 1 | 15 | 14 (6, 8) | 0 | 2 | 3 | 8 | 4 | 11 |
| **All nine** | **150** | **135** | **33** | **57** | **23** | **87** | **48 (26, 20)** | **15** | **37** | **40** | **22** | **30** | **277** |

## 01 US LNG export terminals (`lng.json`)

**Status not held (1).**

- Plaquemines Expansion: status: no try states it

**Owner not held (4).**

- Delfin Midstream Inc.: owner: no try's row names the owner in a form the list reads
- Louisiana LNG Infrastructure LLC: owner: lng_try5 names one, and its reader writes: Louisiana LNG row omits Stonepeak and Williams
- Plaquemines Expansion: owner: no try's row names the owner in a form the list reads
- Bechtel Energy Inc.: owner: no try's row names the owner in a form the list reads

**Latest round not held (8).**

- Delfin Midstream Inc.: round: lng_try5 gives one, and its reader writes: Delfin shown as not disclosed though its release states USD 5 billion
- Golden Pass LNG: round: no try gives a round with a date
- Cameron LNG, LLC: round: no try gives a round with a date
- Plaquemines Expansion: round: no try states the status, so whether a round applies is not known
- Bechtel Energy Inc.: round: no try gives a round with a date
- Sempra Infrastructure Partners, LP: round: no try gives a round with a date
- Cove Point LNG, LP: round: no try gives a round with a date
- Freeport LNG Development, L.P.: round: no try gives a round with a date

**A plant's owner not held (where a held report says who develops or runs it, the list holds that and says so) (8).**

- plant CP2 LNG: lng_try5 says Venture Global, Inc. develops it; who owns it is not held
- plant Rio Grande LNG terminal: lng_try5 says NextDecade Corporation develops it; who owns it is not held
- plant Louisiana LNG: lng_try5 says Louisiana LNG Infrastructure LLC develops it; who owns it is not held
- plant Texas LNG: lng_try5 says Glenfarne develops it; who owns it is not held
- plant Delfin FLNG 1: lng_try5 says Delfin Midstream Inc. develops it; who owns it is not held
- plant Lake Charles LNG export project: lng_try5 says Energy Transfer LP develops it; who owns it is not held
- plant Port Fourchon LNG export terminal: lng_try5 says Argent LNG, LLC develops it; who owns it is not held
- plant Alaska LNG: no stored try names it, so no held words say whose it is

**Companies a reader of the last try named as missing (leads) (4).**

- missing company (a reader's lead): Sempra and Port Arthur LNG are missing (lng_try5 a)
- missing company (a reader's lead): Alaska LNG is missing from Glenfarne's row (lng_try5 a)
- missing company (a reader's lead): Sempra and Port Arthur LNG are missing (lng_try5 b)
- missing company (a reader's lead): Alaska LNG is missing (lng_try5 b)

## 02 Projects that leave the interconnection queue (`queue.json`)

**Status not held (3).**

- GridUnity: status: no try states it
- Clearway Energy Group: status: queue_try2 says Subsidiary, and its reader writes: Clearway Energy Group is a 50/50 joint venture with a listed affiliate, not a subsidiary.
- PowerWorld Corporation: status: no try states it

**Owner not held (3).**

- GridUnity: owner: no try's row names the owner in a form the list reads
- Clearway Energy Group: owner: queue_try2 names one, and its reader writes: Clearway Energy Group is a 50/50 joint venture with a listed affiliate, not a subsidiary.
- PowerWorld Corporation: owner: no try's row names the owner in a form the list reads

**Latest round not held (3).**

- GridUnity: round: queue_try3 gives one, and its reader writes: GridUnity's latest round is a 2024 federal grant, not a round.
- Clearway Energy Group: round: no try states the status, so whether a round applies is not known
- PowerWorld Corporation: round: no try states the status, so whether a round applies is not known

**Companies a reader of the last try named as missing (leads) (2).**

- missing company (a reader's lead): PowerGEM and Paces may be missing. (queue_try3 a)
- missing company (a reader's lead): The company table is padded with grid operators, and PowerGEM is absent. (queue_try3 b)

No plant is counted by name in this niche's stored reports.

## 03 Public EV fast charging in the US (`ev.json`)

**Status not held (1).**

- BTC Power: status: no try states it

**Owner not held (6).**

- Revel: owner: no try's row names the owner in a form the list reads
- Voltera: owner: no try's row names the owner in a form the list reads
- LS Power: owner: no try's row names the owner in a form the list reads
- BTC Power: owner: no try's row names the owner in a form the list reads
- Alpitronic Americas: owner: no try's row names the owner in a form the list reads
- bp pulse: owner: no try's row names the owner in a form the list reads

**Latest round not held (4).**

- IONNA: round: ev_try5 gives one, and its reader writes: IONNA's latest round is Toyota's joining, not a round
- Voltera: round: no try gives a round with a date
- LS Power: round: no try gives a round with a date
- BTC Power: round: no try states the status, so whether a round applies is not known

**Companies a reader of the last try named as missing (leads) (2).**

- missing company (a reader's lead): Blink Charging absent (ev_try5 a)
- missing company (a reader's lead): Hardware makers absent; also operators Mercedes-Benz and Pilot with GM (ev_try5 b)

No plant is counted by name in this niche's stored reports.

## 04 Renewable natural gas for transport (D3 RINs) (`rng.json`)

**Status not held (2).**

- CalBioGas Hilmar LLC: status: no try states it
- Novilla RNG, LLC: status: no try states it

**Owner not held (3).**

- CalBioGas Hilmar LLC: owner: no try's row names the owner in a form the list reads
- Sagepoint Energy: owner: no try's row names the owner in a form the list reads
- Novilla RNG, LLC: owner: no try's row names the owner in a form the list reads

**Latest round not held (6).**

- MBL Bioenergy: round: no try gives a round with a date
- CE bp Renew Co, LLC: round: no try gives a round with a date
- CalBioGas Hilmar LLC: round: no try states the status, so whether a round applies is not known
- Sagepoint Energy: round: no try gives a round with a date
- BerQ RNG: round: no try gives a round with a date
- Novilla RNG, LLC: round: no try states the status, so whether a round applies is not known

**Companies a reader of the last try named as missing (leads) (2).**

- missing company (a reader's lead): Kinder Morgan, Ameresco, Chevron, Shell, fuel retailers and Cummins are missing (rng_try5 a)
- missing company (a reader's lead): Chevron, Kinder Morgan, Ameresco, U.S. Gain, GFL and Vanguard are missing (rng_try5 b)

## 05 Geothermal power in the US (`geo.json`)

**Owner not held (4).**

- Atlantica: owner: no try's row names the owner in a form the list reads
- Zanskar: owner: no try's row names the owner in a form the list reads
- Invenergy: owner: no try's row names the owner in a form the list reads
- Berkshire Hathaway Energy: owner: no try's row names the owner in a form the list reads

**Latest round not held (3).**

- Atlantica: round: no try gives a round with a date
- Zanskar: round: geo_try5 gives one, and its reader writes: Zanskar facility row omits an investor
- Invenergy: round: no try gives a round with a date

**A plant's owner not held (where a held report says who develops or runs it, the list holds that and says so) (4).**

- plant Cape Station: geo_try5 says Fervo Energy runs it; who owns it is not held
- plant The Geysers: geo_try5 says Calpine runs it; who owns it is not held
- plant Salton Sea plants: geo_try5 says Berkshire Hathaway Energy runs it; who owns it is not held
- plant Project Obsidian: geo_try5 says Quaise Energy develops it; who owns it is not held

**Companies a reader of the last try named as missing (leads) (5).**

- missing company (a reader's lead): Amazon, the buyer behind Zanskar's NV Energy deal, is missing (geo_try5 a)
- missing company (a reader's lead): Cyrq, Enel Green Power, TerraWave and drilling partners are missing (geo_try5 a)
- missing company (a reader's lead): Amazon, behind Zanskar's contract, is missing (geo_try5 b)
- missing company (a reader's lead): Cyrq, Controlled Thermal Resources, Eavor, Oriah and the hyperscaler buyers are missing (geo_try5 b)
- missing company (a reader's lead): Venture-stage Hephae and Critical Energy are missing (geo_try5 b)

## 06 Time to connect new power plants to the grid (`tc.json`)

**Status not held (3).**

- California ISO: status: no try states it
- AEP Texas: status: tc_try4 says Subsidiary, and its reader writes: AEP Texas's ticker cell is blank though its parent is listed.
- Avangrid: status: no try states it

**Owner not held (9).**

- PJM Interconnection, L.L.C.: owner: no try's row names the owner in a form the list reads
- California ISO: owner: no try's row names the owner in a form the list reads
- Grid United: owner: no try's row names the owner in a form the list reads
- AEP Texas: owner: tc_try4 names one, and its reader writes: AEP Texas's ticker cell is blank though its parent is listed.
- Avangrid: owner: no try's row names the owner in a form the list reads
- Pearl Street Technologies: owner: no try's row names the owner in a form the list reads
- ThinkLabs AI: owner: no try's row names the owner in a form the list reads
- GridUnity: owner: no try's row names the owner in a form the list reads
- Enverus: owner: no try's row names the owner in a form the list reads

**Latest round not held (9).**

- PJM Interconnection, L.L.C.: round: no try gives a round with a date
- California ISO: round: no try states the status, so whether a round applies is not known
- Grid United: round: no try gives a round with a date
- AEP Texas: round: no try states the status, so whether a round applies is not known
- Pattern Energy: round: no try gives a round with a date
- Avangrid: round: no try states the status, so whether a round applies is not known
- ThinkLabs AI: round: tc_try5 gives one, and its reader writes: ThinkLabs AI's Series A omits GE Vernova and other returning investors.
- GridUnity: round: no try gives a round with a date
- Enverus: round: no try gives a round with a date

**Companies a reader of the last try named as missing (leads) (2).**

- missing company (a reader's lead): Incumbent study-software makers are missing from the companies. (tc_try5 a)
- missing company (a reader's lead): Siemens, PowerGEM and Paces are missing. (tc_try5 b)

No plant is counted by name in this niche's stored reports.

## 07 Curtailed wind and solar power and where the surplus goes (`curt.json`)

**Status not held (4).**

- Arevon Energy: status: no try states it
- Google: status: no try states it
- BHE Montana: status: no try states it
- Black Hills Corp.: status: curt_try4 says Public, and its reader writes: Black Hills Corp. (BKH) row is wrong: renamed and now trading as HZN

**Owner not held (5).**

- Pacific Gas and Electric Company: owner: no try's row names the owner in a form the list reads
- Google: owner: no try's row names the owner in a form the list reads
- NV Energy: owner: no try's row names the owner in a form the list reads
- BHE Montana: owner: no try's row names the owner in a form the list reads
- Black Hills Corp.: owner: no try's row names the owner in a form the list reads

**Latest round not held (3).**

- Google: round: no try states the status, so whether a round applies is not known
- BHE Montana: round: no try states the status, so whether a round applies is not known
- Black Hills Corp.: round: no try states the status, so whether a round applies is not known

**Companies a reader of the last try named as missing (leads) (5).**

- missing company (a reader's lead): PacifiCorp and Portland General Electric have no rows (curt_try5 a)
- missing company (a reader's lead): PG&E, MCE, Clean Power Alliance, Sonoma Clean Power and Arevon have no rows (curt_try5 a)
- missing company (a reader's lead): No venture-backable company in the table (curt_try5 a)
- missing company (a reader's lead): Antora, Rondo, WeaveGrid and Leap have no rows (curt_try5 b)
- missing company (a reader's lead): Portland General Electric and PG&E Corporation are missing while Bright Horizon is listed (curt_try5 b)

## 08 US wood pellet production for export (`pellets.json`)

**Status not held (1).**

- Fram Renewable Fuels, LLC: status: no try states it

**Owner not held (1).**

- Fram Renewable Fuels, LLC: owner: no try's row names the owner in a form the list reads

**Latest round not held (1).**

- Fram Renewable Fuels, LLC: round: no try states the status, so whether a round applies is not known

**A plant's owner not held (where a held report says who develops or runs it, the list holds that and says so) (2).**

- plant Appling County Pellets and Hazlehurst Wood Pellets: pellets_try2 says Fram Renewable Fuels, LLC runs it; who owns it is not held
- plant Enviva's ten plants: pellets_try2's row of Enviva, LLC counts ten plants, from Southampton County, Virginia to Epes, Alabama, names none of them and does not say in words who owns them

**Companies a reader of the last try named as missing (leads) (4).**

- missing company (a reader's lead): Fram, about one percent of exports, is listed over larger makers (pellets_try2 a)
- missing company (a reader's lead): Foreign buyers and Highland Pellets have no rows (pellets_try2 a)
- missing company (a reader's lead): Other US makers such as Highland Pellets are missing (pellets_try2 b)
- missing company (a reader's lead): Foreign buyers (EPH, MGT Teesside, RWE, Orsted, Japanese traders) have no rows (pellets_try2 b)

## 09 Uranium and enrichment for US reactors (`uranium.json`)

**Owner not held (2).**

- General Matter: owner: no try's row names the owner in a form the list reads
- Urenco: owner: no try's row names the owner in a form the list reads

**Latest round not held (3).**

- Global Laser Enrichment: round: no try gives a round with a date
- General Matter: round: no try gives a round with a date
- ConverDyn: round: no try gives a round with a date

**A plant's owner not held (where a held report says who develops or runs it, the list holds that and says so) (8).**

- plant American Centrifuge Plant: uranium_try3 says Centrus Energy runs it; who owns it is not held
- plant Urenco USA enrichment plant: uranium_try3 says Urenco runs it; who owns it is not held
- plant Project IKE: uranium_try3 says Orano develops it; who owns it is not held
- plant Paducah Laser Enrichment Facility: uranium_try3 says Global Laser Enrichment develops it; who owns it is not held
- plant Paducah LEU and HALEU enrichment: uranium_try3 says General Matter develops it; who owns it is not held
- plant Pinyon Plain, La Sal and Pandora mines: uranium_try3 says Energy Fuels runs it; who owns it is not held
- plant Rosita plant: uranium_try3 says enCore Energy runs it; who owns it is not held
- plant Lost Creek operation: uranium_try3 says Ur-Energy runs it; who owns it is not held

**Companies a reader of the last try named as missing (leads) (4).**

- missing company (a reader's lead): LIS Technologies absent (uranium_try3 a)
- missing company (a reader's lead): Foreign suppliers Kazatomprom and TENEX have no row (uranium_try3 a)
- missing company (a reader's lead): Uranium Energy Corp's planned conversion business left out (uranium_try3 a)
- missing company (a reader's lead): Private enrichment start-ups absent (uranium_try3 b)

