# Geothermal units started in the United States, by year

Table: `geothermal_additions_annual`. Units: megawatts of nameplate capacity (`MW`), and a count of units.

## Source

U.S. Energy Information Administration, *Preliminary Monthly Electric Generator Inventory* (Form EIA-860M), as the warehouse holds it: the list of generators in operation and the list of every generator retired. EIA's figures are in the public domain.

## What is measured

Every generating unit EIA gives the technology "Geothermal", in the year its operation began. Units that have since retired are counted in the year they started, so that an early year does not look smaller for what closed later.

| Variable | Meaning |
|---|---|
| `added_mw` | Nameplate capacity of the units that started in the year |
| `units` | How many units that is |

A year in which no unit started is 0: the two lists together hold every unit of a plant of 1 MW or more. The year under way at the month of the list is not written, since a part of a year beside whole ones reads as a fall.

## What it does and does not say

- It counts new units, among them units that replaced older ones at the same plant. It is not the change in capacity: units that closed are not taken off.
- Nameplate capacity is what a generator is built for. What a geothermal plant can deliver is less, since its pumps and fans take power: on the list of October 2026 the summer capacity of the units in operation is 66 percent of their nameplate.
- Heat used directly, heat pumps and wells that do not yet make power are not on EIA's list.

## Checks

- The build stops when a unit stands on both lists or twice on one, when a unit has no year, or when the list of units in operation holds no geothermal unit.

Built by `warehouse/derived/geothermal_additions.py` (session 31022).
