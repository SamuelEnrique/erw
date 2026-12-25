# EIA energy-related CO2 emissions by state, sector and fuel, a year

Energy Research Warehouse (ERW), method note written in session 675 (chain 043) for tables first written on 21 or 22 October 2026.

Tables: `eia_co2_state_annual`

Connector: `warehouse/connectors/eia_co2_state.py` (session 530).

## Publisher and report

U.S. Energy Information Administration (EIA), State Energy-Related Carbon Dioxide Emissions; the report's page is `https://www.eia.gov/environment/emissions/state/`. Since session 30103 (25 December 2026) the figures are read from EIA's State Energy Data System (SEDS), through its API v2, route `seds`, 24 series a state (four fuels by six sectors):

`https://api.eia.gov/v2/seds/data/?frequency=annual&data[]=value&facets[seriesId][]=<each>&start=1970`

in pages of 5,000 records, sorted by year, state and series, 3 seconds apart; a 429 or a 5xx is asked once more after 60 seconds. The key is read from `EIA_API_KEY` and redacted in every `source_url`. The source code stays `eia:co2-emissions/co2-emissions-aggregates`, and so do the entity ids and names.

**Why the route changed.** Until then the table came from the route `co2-emissions/co2-emissions-aggregates`, which stands at 2022. EIA's page says these figures are now part of SEDS, which gives every year again. No year of the old route is joined to the new ones. Set against the table read on 21 October 2026, 66,144 rows are in both:

- 71 percent differ only by rounding: SEDS gives three decimals of a million metric tons, so 1,000 t.
- The U.S. total moves by 0.47 percent at most (2004), U.S. industry by 2.7 percent (2004).
- 2,003 rows move by more than 1 percent and 0.1 million metric tons.

**What the U.S. now holds that the states do not.** SEDS counts the country's net imports of coal coke in the U.S. coal and all-fuel figures, for industry and for all sectors. No state has them, so for those four series the states do not add up to the U.S.

## Vintage and revision rule

- Years 1970 to 2024 as SEDS gave them on 25 December 2026. `vintage` is empty.
- Written with `ip.write_snapshot`: a run replaces the whole table, so a year EIA revises is replaced at the next run.
- Ceiling: 17 requests a run (about 14 pages from 1970). A page an earlier run saved in `warehouse/raw/eia_co2_state/` is reused unless `--fresh`; `--offline` asks nothing.

## Shape and columns

Series shape: `entity, variable, ts_utc, value, unit, freq, geo, market, node, source, source_url, retrieved_at, vintage`.

- `entity`: `eia_co2:<state>:<sectorId>:<fuelId>`, EIA's codes, for example `eia_co2:AK:EC:CO`.
  - Sectors: `CC` commercial, `EC` electric power, `IC` industrial, `RC` residential, `TC` transportation, and `TT` all sectors.
  - Fuels: `CO` coal, `NG` natural gas, `PE` petroleum, and `TO` all fuels.
  - States: the 50 states, DC and `US` (52 codes); 1,248 entities.
- `variable`: `co2` only, unit `tCO2`: EIA's million metric tons of CO2 times 1,000,000.
- `ts_utc`: the year's 1 January; `freq` `P1Y`; `geo` `US-<state>`, or `US` for the U.S.; `market` empty.
- `node`: EIA's names joined, for example "Alaska, Electric Power carbon dioxide emissions, Coal".

From the header: 68,640 records of EIA's, 68,640 with a value.

## Using the levels

`TT` and `TO` are EIA's own totals. A sum takes one level and leaves `TT` and `TO` out; adding the totals to the parts counts the same emissions twice.

## License

ERW verdict: public. Header: "License: public (a work of the U.S. government; cite "U.S. Energy Information Administration, State Energy-Related Carbon Dioxide Emissions")."

## Cross-check

None in the connector. It checks its own reading: the rows read must equal EIA's `total`; a unit other than million metric tons of CO2 stops the run; a series or a state it did not ask for stops it, and so does a sector and fuel with no figure at all; an (entity, variable, ts_utc) given twice stops it.

## What it does not hold

- A blank has no row; nothing is filled (none was blank in this run).
- No year after 2024, the latest SEDS gave.
- No other gas and no emissions outside energy use: energy-related CO2 only.
- No fuel finer than coal, natural gas and petroleum, and no plant or utility figures.
