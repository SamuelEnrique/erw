# How much of CAISO's curtailed solar output local congestion explains

Table: `caiso_curtailment_causes_monthly`. One area, the California Independent System Operator (CAISO). Unit: percent (`pct`).

## Source

`iso_curtailment_monthly` in the warehouse, which adds up CAISO's daily reports ([`curtailment.md`](curtailment.md)). CAISO gives each megawatt-hour of solar output it curtails one of two causes:

- **local**: the lines around the plant are too full to carry its power;
- **system**: the whole area has more power than it can use or send away.

## What is measured

| Variable | Meaning |
|---|---|
| `solar_local_share_pct` | The local part of the month's curtailed solar output |
| `solar_local_share_ytd_pct` | The same over the months of the year up to that one, weighted by their output |

The two causes ask for different remedies. More lines, or storage and new demand on the crowded side of a line, relieve local congestion. Exports, storage and new demand anywhere in the area relieve a surplus of the whole system.

## Span and gaps

April 2022 on. The table it is built from holds January to March 2022 with curtailed output and no cause, so those months have no row, and 2022 has no running share.

## Checks

The build stops when a month has two values, when a unit is not MWh, or when the two causes of a month do not add up to its curtailed solar output within half a percent. Every month from April 2022 to November 2026 adds up.

A share says nothing about the amount: in a month with little curtailment a high share is a small quantity. Read it beside `iso_curtailment_monthly`.

Built by `warehouse/derived/caiso_curtailment_causes.py` (session 31021).
