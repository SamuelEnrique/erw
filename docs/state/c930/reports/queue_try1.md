Written in chain 930 (lab-desktop window 2) by an agent of this session from Thesis Builder's writer packet (Way 1: only what the tool gives its writer), not by the tool's writer.

# Projects that leave the interconnection queue
Run c930-queue-try1 | geography United States | built 2026-12-15T10:31:58Z | 3 sources cited

## Scope and definitions
Definition: Interconnection requests that leave a queue, either marked withdrawn and dated by their withdrawal date, or reaching operation and dated by their online date. [E1, E2, E3]
In scope:
- The capacity, in MW, of US interconnection requests that Berkeley Lab's Queued Up file marks withdrawn, summed by the year of their withdrawal date [E1]
- Requests withdrawn from CAISO's interconnection queue, counted by the queue's own withdrawal date [E2]
- Requests in CAISO's interconnection queue that reached operation, counted by year [E3]
Out of scope:
- Requests entering the queue: they count what joins a queue, not what leaves it.
- Interconnection agreements signed: they count requests that sign an agreement, not requests that leave a queue.
- Months from request to operation: they measure how long the requests that reached operation waited, not how many requests left.
- Electricity generation and fuel production: they measure the output of plants and fields, not requests in a queue.
Sub-segments:
- Withdrawn requests: requests a queue marks withdrawn, dated by their withdrawal date [E1, E2]
- Requests reaching operation: requests that leave a queue because the project began operating, dated by its online date [E1, E3]
Terms:
- Interconnection request: one entry in a transmission provider's interconnection queue, identified by the provider and its queue id; Berkeley Lab's file holds one row per request [E1]
- Queued Up: Berkeley Lab's data file of US interconnection queue requests [E1]
- Capacity of a request: the MW Berkeley Lab's file gives a request, summed from its three MW fields [E1]
- Withdrawal date: the date a queue gives for a request's withdrawal; a withdrawn request with no withdrawal date is counted in no year [E1]
- Queue snapshot: a queue as it stood on one day; CAISO's requests entered, completed and withdrawn by year are summarized from such snapshots [E2, E3]
- Completed request: a request that CAISO's queue records as having reached operation, counted in the year it did [E3]

## Trends

### 1. Capacity of US interconnection requests withdrawn each year is rising
Fact: Requests that Berkeley Lab's Queued Up file marks withdrawn in the United States came to 429,419 MW in 2025, counted by year of withdrawal, the highest of the 26 years held: 27% more than the 338,067 MW of 2024 and 144% more than the 176,331 MW of 2020. [E1]
Chart: MW of interconnection requests withdrawn in the year, United States (Berkeley Lab's Queued Up file, by withdrawal date) (MW), 26 values, 2000-01-01 to 2025-01-01; series id erw:lbnl_interconnection_queue|lbnl_withdrawn:US|withdrawn_mw
Source: Berkeley Lab, via ERW table lbnl_interconnection_queue (the capacity of the requests Berkeley Lab's Queued Up file marks withdrawn, summed by the year of their withdrawal date; a withdrawn request with no withdrawal date is counted in no year), retrieved 2 October 2026.
Values (period: value): 2000-01-01: 9830; 2001-01-01: 25057.9; 2002-01-01: 59004.8; 2003-01-01: 37350.1; 2004-01-01: 21742.8; 2005-01-01: 18003.2; 2006-01-01: 23676.1; 2007-01-01: 32119; 2008-01-01: 100240; 2009-01-01: 82755.4; 2010-01-01: 57858.7; 2011-01-01: 85228.5; 2012-01-01: 115586.9; 2013-01-01: 65786.3; 2014-01-01: 57400.9; 2015-01-01: 59987.8; 2016-01-01: 66843.5; 2017-01-01: 86402.8; 2018-01-01: 93866.9; 2019-01-01: 144188.1; 2020-01-01: 176331.2; 2021-01-01: 127612.2; 2022-01-01: 130016.1; 2023-01-01: 211169.9; 2024-01-01: 338067.1; 2025-01-01: 429419

### 2. Requests withdrawn each year from CAISO's interconnection queue have fallen
Fact: CAISO's interconnection queue recorded 50 requests withdrawn in 2025, by its own withdrawal date: seven more than the 43 of 2024 and 48 fewer than the 98 of 2020, with the highest, 191, in 2012. [E2]
Chart: requests withdrawn from CAISO's interconnection queue in the year, by the queue's own withdrawal date (count), 20 values, 2006-01-01 to 2025-01-01; series id erw:iso_queue_snapshot_summary|iso_queue:caiso|withdrawn_count
Source: CAISO, ERCOT and SPP, via ERW table iso_queue_snapshot_summary, retrieved 6 November 2026.
Values (period: value): 2006-01-01: 6; 2007-01-01: 27; 2008-01-01: 180; 2009-01-01: 37; 2010-01-01: 75; 2011-01-01: 135; 2012-01-01: 191; 2013-01-01: 94; 2014-01-01: 61; 2015-01-01: 93; 2016-01-01: 85; 2017-01-01: 98; 2018-01-01: 50; 2019-01-01: 114; 2020-01-01: 98; 2021-01-01: 88; 2022-01-01: 109; 2023-01-01: 43; 2024-01-01: 43; 2025-01-01: 50

### 3. Requests reaching operation in CAISO's interconnection queue have risen from a low
Fact: In 2025, 16 requests in CAISO's interconnection queue reached operation: one more than the 15 of 2024 and 13 more than the 3 of 2020, with the highest, 23, in 2014. [E3]
Chart: requests in CAISO's interconnection queue that reached operation in the year (count), 20 values, 2005-01-01 to 2025-01-01; series id erw:iso_queue_snapshot_summary|iso_queue:caiso|completed_count
Source: CAISO, ERCOT and SPP, via ERW table iso_queue_snapshot_summary, retrieved 6 November 2026.
Values (period: value): 2005-01-01: 4; 2006-01-01: 5; 2008-01-01: 1; 2009-01-01: 9; 2010-01-01: 10; 2011-01-01: 1; 2012-01-01: 11; 2013-01-01: 19; 2014-01-01: 23; 2015-01-01: 20; 2016-01-01: 17; 2017-01-01: 9; 2018-01-01: 9; 2019-01-01: 10; 2020-01-01: 3; 2021-01-01: 19; 2022-01-01: 14; 2023-01-01: 12; 2024-01-01: 15; 2025-01-01: 16

## Capital

## Policy

## Risks

Open questions:

## Companies

## Timing
Stage: not clear from the sources.
Evidence:
The last twelve months:

## References
- E1 (erw): ERW table lbnl_interconnection_queue
- E2 (erw): ERW table iso_queue_snapshot_summary
- E3 (erw): ERW table iso_queue_snapshot_summary
