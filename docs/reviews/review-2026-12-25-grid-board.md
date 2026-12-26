# The Grid and the price board: for Samuel

Neither page is finished. You asked for ten passes each; the grid has nine and the board six, stopped at your word to save the allowance. Both work, pass their checks and are pushed to `wip/c1001-front`. Nothing has landed and no visitor sees them.

| | The Grid | The price board |
|---|---|---|
| Address, on a local server | `/design/grid` | `/design/board` |
| Passes done | 9 of 10 | 6 of 10 |
| Last graphics editor: would you run it? | No | No |
| Last trader: would you keep it? | Yes | No |
| Stills | `design-2026-12-24/stills/grid_p9_1440.jpg`, `grid_p9_390.jpg` | `design-2026-12-24/stills/board_p6_1440.jpg`, `board_p6_390.jpg` |
| Every pass, with what is left to mend | `design-2026-12-24/grid_passes.md` | `design-2026-12-24/board_passes.md` |

## Known to be wrong or misleading now

1. **Grid: the country's batteries.** The Lower 48 is shown taking 1.9 GW to charge, which is one region set off against another. The regions' own charging adds up to more.
2. **Grid: California's batteries.** They are shown giving 2.9 GW and taking 1.9, which batteries cannot do. At least 1.0 GW of that band is other plants. The headline's 26% and the 29.1 GW of use without charging will both move a little.
3. **Board, on the phone:** Texas's day-ahead price of 24 December stands beside its real-time price of 23 December. Each is dated, but a reader will subtract them. The desktop table pairs them rightly.
4. **Board: Treasury yields are headed "Price"**, and liquefied gas is "Dollars a thousand" without saying cubic feet.

## For Samuel's ruling

1. **The live `/grid` page draws too much nuclear power in the Southwest.** It gives 60.4 TWh for 2019. Palo Verde, the only nuclear plant there, is rated at 4,003 MW in winter and makes about 31 TWh in a full year. The figure is as EIA publishes it. The new page leaves that year out and says why. Should the live page do the same?
2. **California's reported use counts its batteries' charging.** In the hours they charge hard, its reports miss by about what they take; in idle hours they nearly balance. Growth since 2019 is about 4% without charging, not the 9% reported. The live page carries the reported figures. Should it say so?
3. **Disputed borders.** For the Mid-Atlantic and the Midwest, one side reports 0.8 GW for the week and the other 1.9. The new page prints both. Keep that?
4. **The opening story of the grid.** The page leads with the week (California took in 5.9 GW). An editor would lead with the yearly fall in what the Southwest sends California, from 4.8 GW in 2019 to 2.8 so far in 2026. Which?

## Gaps in the warehouse that the pages show

- **Weather:** the daily file on this machine ends on 27 September 2026, so the 8% to 11% fall in the East's use against last year is not explained.
- **Heating prices by state** stop at 19 October, though EIA's survey runs from October to March.
- **Monthly world prices** stop at September. Gas storage is of 11 December.
- **Reserve prices** stop at 30 October for Texas and 3 October for the Plains. Texas's summer peaks are of 2025.
- **Day-ahead prices for 25 December** were held for only three of the hubs shown.
- **Peak and off-peak, heat rate and coal margin** are held for three hubs only. There are no local gas hubs and no forwards.
- **Canada to New England** nets to almost nothing in 2026 by New England's reports. Check that against the new line from Quebec.
- **To check:** a dip in Mont Belvieu propane in late October, a 24% weekly rise in Los Angeles diesel, and the grade of the lithium price.

## Also to know

- The grid shows the week of 13 to 19 December, the same as the home page. The board's prices are of 25 December, the home page's of 23 December.
- Prices from New York, New England, the Midwest and the Mid-Atlantic grids are not shown. Their demand, generation and flows are EIA's and are.
- The whole site's type check and build were not run on this machine; only the pages' own files were checked. A landing must run both.
