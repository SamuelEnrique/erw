# How Ask answers a question

Ask answers a question from the tables the site reads. This note says what it reads, how an answer is checked, and what it will not do. The full record of how it was built is kept with the code (`warehouse/chat/`, `site/lib/chat/`).

## What it reads

A Claude model from Anthropic reads the question and queries the warehouse's tables through six tools: one lists the tables, one describes a table, one computes a figure from a table's rows (a mean, a total, a highest or lowest value, over a period and a place), one compares two such figures, one ranks the hubs by a price measure, and one reads the written notes of a grid's page. It makes at most 12 queries for a question, within two minutes.

The tables cover:

- real-time and day-ahead power prices at the hubs of ERCOT, CAISO and SPP;
- hourly demand and generation by fuel for each US balancing authority, from the EIA's hourly grid monitor (EIA-930);
- monthly figures built from them: carbon intensity, curtailment and the price of power around the clock;
- the interconnection queues and fuel spot prices.

Hourly prices and demand cover about the last month. Monthly tables go back further, each to its own first month. The rows of MISO (paused while its terms are reviewed), NYISO and ISO-NE (a license is needed) are never read for an answer.

## Days and months

A question about "the last 7 days" is read as the seven complete operating days before today, in the grid's own time zone: Central time for ERCOT and SPP, Pacific time for CAISO. When two grids are compared, each is read on its own days. "Last month" is the last complete calendar month. The answer names the days it covers.

## How an answer is checked

A draft with a number that stands neither in the queries made for it, nor in their results, nor in your question is sent back. A number counts as found at the precision written or a coarser one. A figure written in USD per MWh must match a result in USD per MWh. A draft that fails is sent back once. If it fails again, no figure is shown: the answer says the warehouse does not hold that figure.

The check matches digits. It does not prove that the figure belongs to the place, the day or the unit the sentence names, so read the table beside it. Nor does it prove that the query was the right one for the question. The tables read, the publishers of the rows read and the day each table was last read are shown under every answer, so a reader can repeat the query.

## Limits

- At most 10 questions an hour from one address, and 20 a day for each review link.
- A question is logged with its time and outcome, never with an address or any other identifier.
- Ask states no estimate and no figure from outside the warehouse. A question the tables cannot answer is answered "not in the warehouse", with the nearest tables it holds.
