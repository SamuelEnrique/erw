# `eia923_fuel_receipts`

One delivery of fuel to one power plant in one month, with its supplier, quantity, quality and cost, from Form EIA-923 Schedule 2 (Fuel Receipts and Costs).

| | |
|---|---|
| Shape | events (eia923 family; tier source) |
| Keys | event_id |
| Time | event_date is the receipt month's first day (a month, not a day). |
| Span | 2025-01-01T00:00:00Z to 2025-12-01T00:00:00Z (event) |
| Rows | 36,733 in the staged file; 36,733 in coverage.csv; 36,733 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T06:29:28Z to 2026-10-23T06:29:28Z (each row's retrieved_at); header: Retrieved: 20261023T064121Z (UTC) by warehouse/connectors/eia923_receipts.py |
| Revisions | A run reads the years given with --years and writes the table whole; a row repeated with every field the same is kept once. |
| Staged from | this machine's warehouse/output |
| Units | MMBtu per unit; MW; cents per MMBtu; pct by weight; ppm; the row's currency per MWh, unless the table's file says otherwise; x_quantity_unit |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-923, Schedule 2, fuel receipts and costs, https://www.eia.gov/electricity/data/eia923/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-923"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia923_receipts.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-923, Schedule 2, fuel receipts and costs. Via the Energy Research Warehouse (ERW), table `eia923_fuel_receipts`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: eia923r:<plant id>:<year>-<month>:<first 12 characters of the SHA-1 of the row's fields> (EIA gives a delivery no id). Type: text. for example eia923r:10017:2025-01:068e11ce2ce0, eia923r:10017:2025-01:373b1c107139, eia923r:10017:2025-01:4eac3ed05b46; more than 5000 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Here: The receipt month's first day. Type: date. values: 2025-01-01, 2025-02-01, 2025-03-01, 2025-04-01, 2025-05-01, 2025-06-01, 2025-07-01, 2025-08-01, 2025-09-01, 2025-10-01, 2025-11-01, 2025-12-01 (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: Always fuel_receipt. Type: text. values: fuel_receipt (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Here: The supplier as EIA names it (the same as x_supplier). Type: text. for example 101 COAL,INC., 4TH GEN FUELS LLC, ACADIA PIPELINE PARTNERS; 679 distinct values (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Here: Not filled. Type: empty. no cell holds a value (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Here: Not filled. Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Here: Not filled: the cost is in cents per MMBtu, kept in x_fuel_cost. Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Here: Not filled. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia923:fuel_receipts (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia923/xls/f923_2025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T06:29:28Z (read 2026-11-20). |
| `x_quantity_unit` | The unit of x_quantity by fuel group: short_ton (coal and petroleum coke), bbl barrels (petroleum) or Mcf thousand cubic feet (gas) | none | Type: text. values: Mcf, bbl, short_ton (read 2026-11-20). An empty cell: never empty. |
| `x_month` | The receipt month, 1 to 12 | none | Type: integer. values: 1, 10, 11, 12, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: never empty. The source's name: MONTH. |
| `x_plant_id` | EIA's plant identifier | none | Type: integer. lowest 3, highest 67766; 967 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_plant_name` | The plant's name as EIA writes it | none | Type: text. for example A B Brown, AES Alamitos Energy Center, AES Alamitos LLC; 967 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_plant_state` | The plant's state, two-letter postal code | none | Type: text. for example AK, AL, AR; 49 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_purchase_type` | EIA's purchase type of the receipt: C contract, NC new contract, S spot purchase (T is not in EIA's layout) | none | Type: text. values: C, NC, S, T (read 2026-11-20). An empty cell: EIA gives none (1 row). The source's name: Purchase Type. |
| `x_contract_expiration_date` | The contract's expiry as EIA gives it, month and two-digit year (1225 is December 2025); a dot where EIA gives none | none | Type: text. for example ., 1025, 1026; 123 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_energy_source` | EIA's energy source code of the fuel (BIT bituminous coal, NG natural gas, DFO distillate fuel oil and the others) | none | Type: text. values: BIT, DFO, LIG, NG, PC, RC, RFO, SUB, WC (read 2026-11-20). An empty cell: never empty. |
| `x_fuel_group` | EIA's fuel group: Coal, Natural Gas, Petroleum or Petroleum Coke | none | Type: text. values: Coal, Natural Gas, Petroleum, Petroleum Coke (read 2026-11-20). An empty cell: never empty. |
| `x_coalmine_type` | EIA's coal mine type: P preparation plant, S surface, U underground (F is not in EIA's layout) | none | Type: text. values: F, P, S, U (read 2026-11-20). An empty cell: Not a coal delivery, or EIA gives none. The source's name: Coalmine Type. |
| `x_coalmine_state` | The coal mine's state code, or EIA's country code for a foreign mine (CL, which EIA's layout lists as Columbia; IM is not in the layout) | none | Type: text. values: AK, AL, CL, CO, IL, IM, IN, KY, MD, MS, MT, ND, NM, OH, PA, TX, UT, VA, WV, WY (read 2026-11-20). An empty cell: Not a coal delivery, or EIA gives none. The source's name: Coalmine State. |
| `x_coalmine_county` | The county where the coal is removed from the mine, as EIA's county FIPS code | none | Type: text. for example 0, 1, 103; 66 distinct values (read 2026-11-20). An empty cell: Not a coal delivery, or EIA gives none. The source's name: Coalmine County. |
| `x_coalmine_msha_id` | The coal mine's identifier at the Mine Safety and Health Administration (MSHA), as EIA gives it | none | Type: text. for example 0103376, 0103523, 0502838; 184 distinct values (read 2026-11-20). An empty cell: Not a coal delivery, or EIA gives none. |
| `x_coalmine_name` | The coal mine's name, as EIA gives it | none | Type: text. for example #1, #1 PLANT, #77; 195 distinct values (read 2026-11-20). An empty cell: Not a coal delivery, or EIA gives none. |
| `x_supplier` | The fuel's supplier as EIA names it (also in parties) | none | Type: text. for example 101 COAL,INC., 4TH GEN FUELS LLC, ACADIA PIPELINE PARTNERS; 679 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_quantity` | The quantity of fuel received, in the unit of x_quantity_unit | x_quantity_unit | Unit: x_quantity_unit. Type: integer. lowest 1, highest 13863179; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_average_heat_content` | The fuel's heat content per unit of quantity | MMBtu per unit | Unit: MMBtu per unit. Type: number. lowest 0.0, highest 30.312; 3311 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_average_sulfur_content` | The fuel's sulfur content | pct by weight | Unit: pct by weight. Type: number. lowest 0.0, highest 6.58; 480 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_average_ash_content` | The fuel's ash content | pct by weight | Unit: pct by weight. Type: number. lowest 0.0, highest 73.0; 460 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_average_mercury_content` | The fuel's mercury content | ppm | Unit: ppm. Type: number. lowest 0.0, highest 0.49; 124 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_fuel_cost` | EIA's FUEL_COST: all costs of purchase and delivery to the plant | cents per MMBtu | Unit: cents per MMBtu. Type: text. for example -10.4, -101.2, -101.4; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: FUEL_COST. |
| `x_regulated` | Whether the plant is a regulated electric utility (REG) or a non-regulated independent power plant or nonutility plant (UNR) | none | Type: text. values: REG, UNR (read 2026-11-20). An empty cell: never empty. The source's name: Regulated. |
| `x_operator_name` | The plant's operator as EIA names it | none | Type: text. for example AES Alamitos Energy, LLC, AES Alamitos LLC, AES Huntington Beach Energy, LLC; 525 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_operator_id` | EIA's identifier of the plant's operator | none | Type: integer. lowest 7, highest 67826; 525 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_reporting_frequency` | The plant's reporting frequency: M monthly respondent, A annual respondent | none | Type: text. values: A, M (read 2026-11-20). An empty cell: never empty. The source's name: Reporting Frequency. |
| `x_primary_transportation_mode` | How the fuel was carried over the longest distance: RR rail, RV river barge, GL Great Lakes, TP tidewater piers and coastal ports, WT other waterways, TR truck, TC tramway or conveyor, SP slurry pipeline, PL pipeline | none | Type: text. values: GL, PL, RR, RV, TC, TP, TR, WT (read 2026-11-20). An empty cell: EIA gives none. The source's name: Primary Transportation Mode. |
| `x_secondary_transportation_mode` | How the fuel was carried over the second longest distance, the same codes as the primary mode (RR rail, RV river barge, GL Great Lakes, TR truck, TC tramway or conveyor, PL pipeline, WT other waterways) | none | Type: text. values: GL, PL, RR, RV, TC, TR, WT (read 2026-11-20). An empty cell: No second mode given. The source's name: Secondary Transportation Mode. |
| `x_natural_gas_supply_contract_type` | EIA's natural gas supply contract type: F firm or I interruptible (the layout defines the two codes under Natural Gas Transportation Service) | none | Type: text. values: F, I (read 2026-11-20). An empty cell: Not a gas delivery, or EIA gives none. The source's name: Natural Gas Supply Contract Type. |
| `x_natural_gas_delivery_contract_type` | EIA's natural gas delivery (transport) contract type: F firm or I interruptible (the layout defines the two codes under Natural Gas Transportation Service, the contract for gas capacity service) | none | Type: text. values: F, I (read 2026-11-20). An empty cell: Not a gas delivery, or EIA gives none. The source's name: Natural Gas Delivery Contract Type. |
| `x_moisture_content` | The fuel's moisture content; a dot where EIA gives none | pct by weight | Unit: pct by weight. Type: text. for example ., 1.79, 10; 1659 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_chlorine_content` | The fuel's chlorine content; a dot where EIA gives none | ppm | Unit: ppm. Type: text. for example ., 0, 10; 202 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_balancing_authority_code` | The balancing authority (the grid operator of the area) of the plant, EIA's code | none | Type: text. for example AECI, AVA, AVRN; 49 distinct values (read 2026-11-20). An empty cell: EIA gives none. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia923_fuel_receipts.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
