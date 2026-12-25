# The price board, pass by pass (chain 1001, sessions 43700 on)

The page: `site/app/design/board`, a preview route. Every price the live `/board` holds and may show: 1,114, from main's `site/data/board.json` built 25 December 2026, 16:05 UTC.
Held grids' prices (ISO-NE, MISO, NYISO, PJM: 78 rows) are dropped by the builder, not hidden by the page. Each pass: stills at 1440 and 390, three fresh readers, each alone, the worst things mended.

Pass 0 (the first draft, before any reader): `stills/board_p0_1440.jpg`, `stills/board_p0_390.jpg`.

## Pass 1

Before: `stills/board_p0_1440.jpg`, `stills/board_p0_390.jpg`. After: `stills/board_p1_1440.jpg`, `stills/board_p1_390.jpg`.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | The power table contradicts itself and its headline: $27.88 less $17.41 is not minus $2.89; days are mixed | No |
| Trader | The same: the price is the 25th's, the margins the 24th's; "I could not quote it without rebuilding it" | No |
| Designer | The same; then the phone's eight labels stamped on all eleven hubs | (not asked) |

Mended:

1. **Every power row is of true days and subtracts.** The left half of the table is the last day every hub holds (24 December); the right half is each grid's last day with real-time prices, with that same day's day-ahead
   price beside it. A hub with a newer price prints it under its name. The builder works out the day's week and year changes from the price's own history and stops if they differ from the board's where the two share a day;
   the page stops if a difference does not subtract; the browser check reads every row and subtracts it again. The peak table and the hub spreads are dated the same way.
2. **The opening chart starts both lines at zero on 15 December,** so the headline's 12% and 18% can be read at its right edge; it used to say minus 19% beside "Oil rose".
3. **What is old stands apart.** Reserves held only to October (Texas, the Plains) have their own table, headed "Not updated since October"; the page says at the top that 238 of 1,114 prices have had no new figure for some time.
4. The states: one price, one colour, at round breaks; the headline changes with the choice. The colours run light to dark blue: red on this page is a fall and nothing else.
5. The phone shows a hub's price, week, year and real time; one box shows the rest. Prices carry a dotted line, as things that open. A minus never leaves its figure. The small lines say what stretch they cover.
6. Storage has its change in the week and its distance from the five-year average (worked out from the same series). Notes: gas is priced at Henry Hub everywhere, Japan's price is a contract average, there are no futures.

Not changed: local gas prices (SoCal, PG&E, Waha), TTF and JKM are not in the warehouse with a right to show them; Southern California's coal margin stays, because the page holds every price, with a note that it is only a sum.
