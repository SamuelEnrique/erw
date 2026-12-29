# What a generator earns: every number, step by step

**Session 208 (the owner's ruling of 12 October 2026): the hurdle rate's default is 12 percent**, Lazard's cost of equity ("40% equity at a 12% cost"): the NPV is to equity, after the debt payments, so equity's cost discounts it. From session 196 to 207 it was the weighted cost, 9.6 percent, which this note's worked figures below still carry as the record of those sessions; the datacenter page keeps 9.6. The debt share of this page's assets stays 60 percent, Lazard's generation structure (`lib/merchant.ts`); the battery page's is 20 since the same ruling (`battery_earns_algorithm.md`).

Energy Research Warehouse (ERW), session 183, 10 October 2026. Written for sign-off. Page: `/cost-of-power/seller`. This note is written from the code, not from the older notes: `warehouse/derived/merchant_revenue.py` (the model), `warehouse/derived/capture_price.py` (the capture price), `warehouse/derived/seller_hybrid.py` (the plant with a battery), `warehouse/derived/merchant_hubs.py` (the model at another hub, new in this session), and on the site `lib/merchant.ts`, `lib/seller2.ts`, `lib/capture.ts`, `lib/sellerhybrid.ts`, `lib/sellerhubs.ts` and `app/cost-of-power/seller/`. Where an older note and the code differ, section 9 says so. The older note, `docs/methods/cost_of_power.md` ("The seller's side", "Session 145", "Session 162"), stays as the record of why each piece was built.

Downloads, the default case hour by hour: [erw_2026_generator_hourly.csv](/seller/erw_2026_generator_hourly.csv), [the Stata do-file](/seller/erw_2026_generator_replication.do) and [its Python mirror](/seller/erw_2026_generator_replication.py). Section 8.

**The default case**, used for every example below: ERCOT, solar, 100 MW, priced at the hub average (`HB_HUBAVG`), fixed O&M USD 12.50 per kW a year, debt payments USD 7,078,769 a year. With the model's snapshot built on 4 October 2026 and the capture file built on 7 October 2026 the page shows: USD 59.85 per kW over the last twelve months (October 2025 to September 2026); a long-run average of USD 102.24 a year for 2023 to 2025 and USD 130.80 for the seven full years 2019 to 2025; a price received of USD 23.27 per MWh, USD 8.90 (27.7 percent) below the flat average of USD 32.17; debt covered 0.67 times. The worked figures below keep that build. The files were built again on 30 November 2026 (session 11808; the twelve months from November 2025 to October 2026: USD 58.54 per kW, a price received of USD 23.22 against a flat average of USD 32.49, debt covered 0.65 times, NPV USD -53.41 million at the defaults); from that build a hub other than the main one carries the carbon cost of CAISO's fuel in its peaker's run rule too, as the main hub does since session 298.

## 1. The order of computation

Four builders write four sets of files. None of them runs on a schedule today: each was run by hand on the data machine, on the date its file carries (section 10, item 3).

1. **The model** (`merchant_revenue.py`, built 4 October 2026). For each grid's main hub and each asset, per 1 MW: every local month's revenue, sales, energy, capture price, flat price and hours. It writes the table `merchant_revenue_monthly` and the page's snapshot `site/data/merchant_snapshot.json`, which also holds the hub's hourly prices and Henry Hub by hour (for the peaker at the reader's heat rate) and ERCOT's stress days.
2. **The capture price** (`capture_price.py`, built 7 October 2026). For every public hub and zone, both markets and both fuels: each local month's hours, sum of prices, sum of generation and sum of price times generation. It writes `site/data/seller/capture.json`.
3. **The plant with a battery** (`seller_hybrid.py`, built 9 October 2026). For ERCOT and CAISO: twelve months of the main hub's hourly day-ahead price and of the fleet's output per MW. It writes `site/data/seller/hybrid.json` and the yearly price files of "Your plant's profile" (`site/public/seller/prices/`).
4. **The model at another hub** (`merchant_hubs.py`, new, built 10 October 2026). Step 1 again with each other hub's own price. It writes `site/data/seller/hubs/`. Section 5.

**The page, on each request**, reads those files (and, for the battery beside the plant, the battery page's table through Supabase) and computes every number it shows with the libraries named above, scaling by the reader's MW. The contract and the pasted profile compute in the browser.

**The check.** `site/scripts/check-values.mjs` recomputes every number of the model with the same library from the snapshot and compares it with what the page printed (key `mr|<inputs>|<stat>`). `check-seller.mjs` and `check-seller-deeper.mjs` do the same for the capture price, the contract, the hybrid and the profile, in a real browser.

**Session 264, the check.** `check-seller.mjs` and `check-seller-face.mjs` read sections session 212 removed and are retired to `site/scripts/_retired/` (its README says why). The page's numbers are covered by `check-values.mjs`: the capture figures by `cap|<grid>|<hub>|<market>|<fuel>|<span>|<stat>` (the summary sentence and the headline now too, with the capture rate beside each capture price), the model's by `mr|iso=<grid>&...|<stat>`, and the income table and the headline's spans by `ms|iso=<grid>&...|<twelve, three or every>|<revenue, energy, capture, flat or rate>`, which the script recomputes from the snapshot's months by the rules of `site/lib/seller2.ts`. Every key names its grid; a key that does not, or that names a hub's model, is not recomputed and fails. 234 values on the four seller views, where there were 179. The review pack is `docs/reviews/packs/generator.md`.

## 2. The reader's inputs

All are in the address, each bounded and defaulted (`inputsOf` in `lib/merchant.ts`, and the page):

| Input | Default | Bounds | What it changes |
|---|---|---|---|
| `iso` | `ercot` | `ercot`, `caiso`, `nyiso`, `isone`, `spp`. MISO and PJM cannot be chosen; an address that names one opens ERCOT | the grid |
| `hub` | the grid's main hub | the grid's hubs and zones in the capture file; any other value opens the main hub | since this session, everything the model shows (section 5); before it, only the capture price and the contract |
| `asset` | `solar` | `solar`, `wind`, `battery`, `peaker` | which rows of the model; the cost defaults |
| `mw` | 100 | 1 to 5,000 | every US dollar figure is the per-MW figure times `mw`; per-kW and per-MWh figures do not move |
| `mwh` (battery) | 4 times `mw` | `mw` to 8 times `mw` | the battery is priced as the nearer of a 2-hour and a 4-hour battery (section 6, item 12) |
| `ds` | the default annual debt payment for the asset and size, rounded to a dollar | 0 to 1e10 | debt coverage only |
| `fom` | 12.5 (solar), 32.25 (wind), 11.2 or 22 (battery, 2 or 4 hours), 13.5 (peaker), USD per kW a year | 0 to 200 | debt coverage only |
| `hr`, `vom` (peaker) | 10.725 MMBtu per MWh, 4.25 USD per MWh | 6 to 16; 0 to 50 | the peaker's hours and margin, computed again from the hourly prices |
| `bmw`, `dur`, `strat` (solar and wind) | `mw`; 4 hours; perfect foresight | 1 to 5,000; 2, 4 or 8; `foresight` or `dayahead` | the battery beside the plant only |

**Session 195: `ds` and `fom` are scenario A's.** "Your plant" no longer holds annual debt payments and a fixed O&M. Scenario A of "Scenarios A and B" (section 11) holds the fixed O&M, and its annual debt payment is computed from its capital cost, debt share, interest rate and term; every coverage figure of the page reads the two from scenario A. In an address written before the session the two names are still read, once, as old names of scenario A's own assumptions (`battery_earns_algorithm.md`, section 11.1, "The block the three pages share"). Everything this note says of `ds` and `fom` below holds with "scenario A's annual debt payment for the size, rounded to a dollar" and "scenario A's fixed O&M" in their place.

Anything outside its bounds is clipped; anything unreadable takes the default. The contract's two terms (a share and a price) are not in the address: they live in the page's memory and are never sent.

**The debt default.** Annual debt payment = capital cost x 1,000 x MW x 60 percent x r / (1 - (1 + r)^-n), with r = 8 percent and n the asset's life. This is Lazard's own financing ("60% debt at an 8% interest rate", debt amortized over the economic life), on the midpoint of Lazard's capital cost range. For the default case: 1,375 x 1,000 x 100 x 0.60 = USD 82,500,000 of debt; the factor at 8 percent over 35 years is 0.0858033; the payment is USD 7,078,769 a year. Section 7 has every asset's figures.

## 3. The model, one hour at a time

Everything is per 1 MW of nameplate. Every result is linear in MW, so the page multiplies.

### 3.1 The price

The real-time price of the grid's main hub, by hour (`cost_of_power.prices_of` and `hourly`). An hour is the mean of its 15-minute prices and is written only when all four are present; an hour with a missing interval has no price and is in no figure. Tables: ERCOT `ercot_all_hub_prices_history` (the yearly history) then `iso_rtm_hub_prices` after its last hour; the other grids `iso_hub_prices_history` then `iso_rtm_hub_prices` (NYISO and ISO-NE: their zone tables). Main hubs: ERCOT hub average, CAISO SP15, NYISO New York City zone, ISO-NE Internal hub, SPP North hub.

The model's window begins at the later of the hub's first price and 1 July 2018 (EIA-930's generation by fuel begins then): ERCOT from July 2018, the other four from September 2024.

### 3.2 Solar and wind: the fleet's shape

- **Output in an hour, per MW** = the grid's whole solar (or wind) generation in that hour, from EIA-930's balancing authority workbook (columns `Adjusted SUN Gen` and `Adjusted WND Gen`; EIA's time is the hour's end, so the hour's start is one hour earlier), divided by the fuel's installed nameplate in that balancing authority in that month.
- **Installed nameplate of a month** (EIA-860M, `eia860m_operating_generators` and `eia860m_retired_generators`): the sum of nameplate MW of generators of that energy source whose operating month is on or before the month's first day and that are not retired, or retire after it. One figure a month, used for every hour of the month.
- **It is a fleet's shape, not a site's.** Every plant in the balancing authority, old and new, fixed and tracking, east and west, averaged. Curtailed energy is not in EIA-930's generation. A single plant's resource, curtailment, congestion and node price are not in it.
- **California:** EIA's hours from 1 November 2023 to 2 December 2025 sit one hour late and are read one hour earlier (`caiso_join.true_hours`, `docs/methods/eia930_caiso_break.md`).
- **Nothing is trimmed.** An hour in which the fleet produced more than the installed nameplate (EIA-860M lists some new plants after they start: 1,428 solar hours in ERCOT) is kept as it is, so the shape passes 1.0 there. An hour EIA reports below zero (a plant's own use at night: none in ERCOT, 4,197 solar hours in CAISO) is kept as it is, so it takes a little off energy and revenue. Both counts are on the page ("The fleet's hours as EIA reports them").
- **A month** of solar or wind uses the hours that hold both a price and a value of the fuel that is not blank:
  - energy per MW = the sum of output per MW;
  - revenue per MW = sales per MW = the sum of output per MW times the price;
  - capture price = sales over energy;
  - flat price = the mean price over the same hours;
  - capture rate = capture price over flat price, percent;
  - hours = the count of those hours.
- A month whose energy sums to zero or less writes no row (NYISO's solar: EIA-930 itemized none before 23 November 2026).

### 3.3 The battery (energy only)

One optimization for each local day whose every hour holds a price (`battery_day`), for a 2-hour and a 4-hour battery:

- hourly steps; in each hour the battery charges at full power, discharges at full power, or rests (a last step that only tops up or empties is allowed);
- round trip 86 percent, split evenly: charging 1 MWh from the grid stores 0.927 MWh, and taking 1 MWh out delivers 0.927 MWh;
- each day starts empty; at most one full cycle a day (the energy taken out of the battery is at most its usable energy);
- the day's prices are all known in advance: optimistic, but **not an upper bound**, since full-power steps, the hourly price and the empty start each day leave revenue out (on the same prices the battery page's own program earns 2.1 percent more at 4 hours: the audit of session 9841, `docs/reviews/generator-model-audit-2026-11-20.md`, finding 5);
- solved exactly by dynamic programming over (state of charge, energy cycled).

A month's battery figures are the sums of its solved days; its `hours` field is the count of days solved. Energy alone: ancillary services are on What a battery earns, which is the page to use for a battery.

### 3.4 The gas peaker

- It runs in each hour whose price is above its cost: Henry Hub (USD per MMBtu) x heat rate + variable O&M. Strictly above.
- Henry Hub is the day's spot price (`eia_fuel_spot_prices`, `eia:henry_hub`), or the last trading day's before a day without one. The day is the grid's local day.
- Margin = the sum over run hours of price less cost. Energy = the run hours (1 MWh per MW each). "Price while running" = sales over run hours.
- At the default heat rate and variable O&M the page reads the month's row. At any other, it computes the same rule again from the snapshot's hourly prices (rounded to the cent) and Henry Hub (rounded to a tenth of a cent).
- Not modeled: start cost, minimum run, ramp limits, outages, and the gas basis (a New York or New England plant pays more than Henry Hub in winter, so its margin is overstated). What the missing start cost can be worth (the audit of session 9841, `docs/reviews/generator-model-audit-2026-11-20.md`, finding 9): in ERCOT over the page's last twelve months the rule starts the plant 403 times for 1,772 run hours, a quarter of the runs one hour long, the median run earning about USD 25 per MW; at a start cost of USD 25, 50 or 100 per MW the margin of USD 48.15 per kW falls by 14, 23 or 36 percent. No figure of the page moves with this sentence.

### 3.5 Months, and which count

- A month is the grid's local calendar month (America/Chicago for ERCOT and SPP, America/Los_Angeles for CAISO, America/New_York for NYISO and ISO-NE). Its hours follow the clock changes: 743 or 745 in March and November.
- **A month is held** when the hours the asset used are at least 90 percent of the month's hours (a battery: the days solved of the month's days). A month under 90 percent is shown in grey and is in no figure.
- Each figure is rounded to four decimals in the snapshot.

## 4. Every number on the page, in the order the page shows it

**Session 212 (the owner's chain prompt of 12 October 2026): the page asks the battery page's three questions**, and this section's order is the page's order until then. What the page draws now: (1) "What did it earn?": the summary sentence (4.2), the three headline numbers (4.3), the revenue chart by year (4.8), the income table (4.9, under the heading "The last twelve months beside the long-run averages"), one sentence of what the model cannot see (below, "What the model cannot see"), the two CSV downloads, and the reader's own year (4.12). (2) "Is it worth building?": scenarios A and B (section 11), with the contract's share and price as two of their assumptions (11.1; 4.10 is how the contract was computed until this session). (3) "What matters most": the sensitivity chart (11.5) with one line on how to read it. Into the CSV downloads, computed as this section says: `/cost-of-power/seller/months.csv` holds every month (4.13, 4.15: revenue, energy, the capture price and rate, and each month's coverage at scenario A's costs); `/cost-of-power/seller/tables.csv` holds, in long form (table, row, column, value, note), the capture price at every hub (4.5), by year at the hub (4.6, both markets), every public hub by year (4.7), the plant with a battery beside it (4.11, both rows), the stress days (4.16) and the fleet's hours as EIA reports them (4.17). Gone outright: the premium chart (4.4; its figures are in the download and in the headline) and "Debt coverage" (4.14; the headline's coverage and the results table's row stay, and each month's coverage is in the download). The input panel's note (4.1) and the source line (4.18) are as they were. What the page computes is `site/app/cost-of-power/seller/model.ts`, shared with the two downloads, so a download is the page's own read and arithmetic. Each download takes the page's status: in review, a visitor is answered 404.

**Session 235 (the owner's task of 12 October 2026): the capture price is back on the page, the page is on the brand, and scenario B can be a PPA.** Session 212 had moved every capture table into the download; the owner ruled that wrong. What the page draws now, in order: (1) "What did it earn?": the summary sentence (4.2), the three headline numbers (4.3), the revenue chart by year (4.8), the income table (4.9), the one sentence of what the model cannot see, then **one chart and one table of the capture price (4.19, below)**, the two CSV downloads, and the reader's own year (4.12). (2) "Is it worth building?": scenarios A and B (section 11) with one button, "Make B a PPA", and one more row of results, the breakeven PPA price (11.3, 11.4). (3) "What matters most": as before. The two downloads stay as session 212 wrote them. The page takes its look from the brand (`site/components/Brand.tsx`, `site/app/tokens.css`; `docs/brand.md`): it writes no color, font or spacing of its own, and its two charts are the brand's bar chart (`site/components/tool/GroupedBars.tsx`, plain SVG, the series named on the chart, an incomplete year hatched), where the revenue chart was the chart library's with a legend box. No default and no other number moved.

<a id="capture"></a>

### 4.19 What it earned per MWh against the hub average: one chart and one table (session 235)

Inside "What did it earn?", under the income table. Both are `capView` in `site/app/cost-of-power/seller/model.ts`, built with the functions the download's `capture_last_twelve`, `capture_by_year` and `capture_hub_year` tables are written from (`twelve`, `years` and `yearCell` in `site/lib/capture.ts`), so the page and the download agree.

- **The chart**, at the hub chosen, in the market shown first for it (4.3): one pair of bars a calendar year and one for the last twelve months. The first bar is the capture price (4.3: sum(price x generation) / sum(generation) over the span's counted months), the second the hub average (sum(price) / hours over the same hours), both in USD per MWh. The percent written above a pair is the capture rate, `100 x capture price / hub average`, in whole percent. A year with fewer than twelve counted months is hatched and holds its counted months only. These are the figures of 4.6, drawn; the premium of chart 4.4 is the first bar less the second.
- **The table**, one row a hub or zone of the grid (ERCOT 14, CAISO 3, NYISO 11, ISO-NE 9, SPP 2), each in the market shown first for that hub (real time where it holds twelve counted months, else day-ahead; the row says which): the last twelve months' capture price, hub average and capture rate, as 4.5, then the capture rate of each calendar year the grid holds, as 4.7. A year with fewer than twelve counted months is grey, with its months on hover. A cell not held is a placeholder with its reason on hover (4.5, 4.7). The hub chosen is named in bold; another hub's name opens the page at that hub. The table shows the plant's own fuel; both fuels, both markets and each year's capture price at every hub are in `tables.csv`.
- **Check keys.** Each figure of a solar or a wind plant's table carries `cap|<grid>|<hub>|<market>|<fuel>|<span>|<stat>` (`<span>`: `l12` or a year; `<stat>`: `price`, `flat`, or `rate` in whole percent), which `site/scripts/check-values.mjs` recomputes from `site/data/seller/capture.json` with `stat` in `site/lib/capture.ts`. The chosen hub's last twelve months are the second headline number's figures (4.3).
- **A battery and a gas peaker** choose their hours, so the capture file's fleet shapes do not describe them. Their chart and table are this page's model solved at each hub (section 5): the price while selling (or running), `sum(capture x energy) / sum(energy)` over the span's held months, against the mean of the months' all-hours prices (4.9's capture price, flat price and capture rate, by year and by hub). A hub the model is not held at says so. These figures carry no key of the capture file.
- Default case (ERCOT solar, the hub average, real time): the last twelve months 23.27 against 32.17, a capture rate of 72 percent, the headline's own figures.

<a id="cannot-see"></a>

**What the model cannot see** (the one sentence under the income table says the first of these; the page's hover reasons and `cost_of_power.md` say the rest):

- The plant is the grid's whole fleet by the hour, scaled to the reader's size, not one site (3.2); it is paid the hub's price, not its own node's, and no basis is modeled.
- The output is what the fleet sold after curtailment (EIA-930's generation holds no curtailed energy), and the model stops nothing more: no clipped energy is recovered, and no negative-price clause applies: in an hour priced below zero the fleet still sells (3.1, 3.2). (Chain 1010, item GEN-12: the page and this line said "nothing is curtailed", which read as if the fleet's output were uncurtailed.)
- No capacity payment, no ancillary service, no renewable energy certificate, no tax credit: energy at the hub price alone (a battery's ancillary revenue is on What a battery earns).
- The peaker has no start cost, no minimum run and no outage; it runs in every hour the price is above fuel plus variable O&M (3.4).
- A contract (11.1) is a share of the energy at a fixed price (or a toll on a share of the capacity): no shape, no settlement point, no credit.
- The scenarios repeat one year of revenue over the project's life (11.6): not a forecast and not a valuation.

"The months" below are the model's months for the asset at the hub the page is priced at (the main hub by default; section 5), `m.revenue` and so on being per MW, and `MW` the reader's size.

### 4.1 The input panel's note

Lazard's capital cost, fixed O&M and life for the asset, the debt terms, and the default annual debt payment for the reader's size (section 2). For the default case: "capital 1,375 USD/kW (1,150 to 1,600), fixed O&M 12.5 USD/kW a year (11.00 to 14.00), life 35 years. Debt: 60 percent of the capital at 8 percent over the life, USD 7.08 million a year for 100 MW."

### 4.2 The summary sentence

"Over the last twelve months, Oct 2025 to Sep 2026, a merchant solar plant in ERCOT priced at the hub average earned USD 59.85 per kW. The long-run average of 2023 to 2025 was USD 102.24 a year, and of the 7 full years held (2019 to 2025) USD 130.80. At the hub average the price it received, weighted by generation, was USD 23.27 per MWh, USD 8.90 (27.7 percent) below the flat average of USD 32.17."

- **The last twelve months** (`lastTwelve` in `lib/seller2.ts`): the newest held month whose eleven months before it are all held. Revenue per kW = the sum of the twelve months' revenue per MW, over 1,000. Default: USD 59,852.26 per MW, so 59.85.
- **The long-run average of three years:** the newest full calendar year and the two before it, when all three are full (a year is full when its twelve months are held). The sum of their 36 months' revenue over 3, over 1,000. Default: 2023, 2024 and 2025 (183.72, 59.46 and 63.54), so 102.24.
- **The average of every full year held:** the same over every full calendar year. It is said only when more than three are held. Default: 2019 to 2025 (131.46, 62.44, 217.53, 197.43, 183.72, 59.46, 63.54), so 130.80. 2021 holds Winter Storm Uri.
- **The price received** and the flat average are the capture file's, at the hub chosen (4.3). They are not the model's capture price, which is in the spans table (4.9): section 9, item 1.

### 4.3 The three headline numbers

1. **Revenue, last twelve months, USD per kW** (the peaker: "Margin over fuel"). As 4.2. The note under it names the twelve months and the hub and market the figure is priced at.
2. **Price received at the hub, USD per MWh** (solar and wind). From the capture file, for the hub chosen, in the market shown first (below), over its last twelve months:
   - price received = sum(price x generation) / sum(generation);
   - flat average = sum(price) / hours, over the same hours;
   - the difference in USD per MWh, and as a percent of the flat average.
   Default: 23.27 against 32.17: -8.90, -27.7 percent; real time, October 2025 to September 2026, 8,736 hours and 80,832,584 MWh of fleet generation.
   For a battery or a peaker this place shows the model's own "price while selling" (or "while running") against the price of every hour, from 4.9.
3. **Debt coverage, last twelve months, times.** The newest held month whose eleven before it are held: (the twelve months' revenue for the reader's size, less twelve months of fixed O&M) over the annual debt payments. Fixed O&M for a year = `fom` x 1,000 x MW. Default: (5,985,226 - 1,250,000) / 7,078,769 = 0.67. Since session 195 `fom` and the debt payments are scenario A's, and the figure is computed in the browser as A is changed (`CoverHeadline` in `SellerScenarios.tsx`); at the defaults it is the same 0.67 on the same 7,078,769.

**The capture price, exactly** (`capture_price.py`, `lib/capture.ts`):

- **The price** of a hub and market by hour: every public hub and zone price table held, read by `price_compare.read_prices`; an hour of real time is the mean of its four 15-minute prices and is held only when all four are; where a market is held two ways (15-minute and hourly) the one that holds more hours is used whole.
- **The generation** is the grid's whole fleet of the fuel by hour (`mix_profile.hours_of`): EIA-930's hourly net generation by source from 2019, and for California, from the join of 16 December 2025, CAISO's own supply by fuel. An hour counts when the fuel's own value is not blank (the mix's stricter test of the whole hour is not applied; the owner ruled this on 7 October 2026). Generation below zero weighs nothing and the hour stays in the flat average.
- **A month counts** when the hours with both a price and generation are at least 95 percent of the month's hours. The last twelve months are the newest counted month and the eleven before it, when all twelve count. A month under 95 percent is in no figure.
- **The market shown first** for a hub: real time when the hub holds twelve counted months of it (for either fuel), else day-ahead when it holds twelve, else whichever it holds. Each figure says which. On the files of 7 October 2026 every main hub but ISO-NE's shows real time.
- **Why it is a fleet figure:** two hubs of one grid differ by their prices only; the weights are the same fleet.

### 4.4 The chart: premium or discount to the flat average, by year

For the hub chosen and the market shown first, one pair of bars a calendar year (solar, wind) and one for the last twelve months: the capture file's price received less its flat average over the year's counted months, USD per MWh. A year with fewer than twelve counted months is hatched and holds its counted months only. Hover gives the price, the flat average, the difference and the months. The line under the chart links to the curtailment page's free-energy section for the same hub.

### 4.5 Capture price at every hub, last twelve months

One row for each hub and zone of the grid: the price received and its difference from the flat average, solar and wind, as 4.3, in the market shown first on the page, with the other market under it in small type. A cell with no twelve counted months is a placeholder whose hover gives the reason (how many months count, and since when the price is held). A click on a hub's name opens the page at that hub.

### 4.6 By year at the hub

The numbers of chart 4.4 as a table: for each year and the last twelve months, the price received, the flat average, the difference and the percent, solar and wind. The other market is in a fold.

### 4.7 Capture price by hub and year

Every public hub and zone of the five grids (39) by calendar year 2019 to 2026 and the last twelve months, with a switch for the fuel and the market. A cell is the capture price of the year's counted months; hover gives the simple average over the same hours, the capture ratio, the hours used of the year's hours, the months counted and the source tables. MISO and PJM are rows of words, and since session 11405 so are ISO-NE and NYISO ("license needed": held for a license from 21 October 2026).

### 4.8 The chart: revenue by year, USD per kW

For each calendar year, the sum of the held months' revenue per MW, over 1,000. A year with fewer than twelve held months is hatched and holds those months only (default: 2018 with six months, 2026 with nine). Default: 45.27 (2018, six months), 131.46, 62.44, 217.53, 197.43, 183.72, 59.46, 63.54, and 47.04 (2026, nine months).

### 4.9 The last twelve months beside the long-run averages

Three spans (the last twelve months, the last three full years, every full year held) by five rows. For a span of months, with Y the number of years it covers (1, 3, or the count of full years):

| Row | Formula | Default: twelve months, three years, every year |
|---|---|---|
| Revenue, USD per kW | sum of revenue per MW / Y / 1,000 | 59.85, 102.24, 130.80 |
| Energy sold, MWh per MW | sum of energy per MW / Y | 2,580, 2,600, 2,422 |
| Capture price, USD per MWh | sum of sales / sum of energy | 23.20, 39.32, 54.00 |
| Price of every hour, USD per MWh | the mean of the months' flat prices, each month weighing the same | 32.10, 35.78, 54.90 |
| Capture rate, percent | capture price over that, x 100 | 72, 110, 98 |

The capture price here is the model's: the fleet's output per MW of nameplate, at the hub the page is priced at. It differs a little from the headline's price received (23.20 against 23.27): section 9, item 1.

### 4.10 With your contract (computed in the browser, never sent)

**Session 212: this panel and section are gone.** The contract is two assumptions of a scenario (11.1, the battery page's form since session 208): a share and a price, both 0 by default, in the address with the other assumptions, read by the scenario's coverage, NPV, IRR and sensitivity chart and by the headline's coverage. `SellerContract.tsx` stays on disk, undrawn. What follows is how the panel computed until then.

For solar and wind. The reader types a share of the energy (percent) and a price (USD per MWh).

- **Energy** = the model's energy per MW over the capture price's twelve months (every one of them must be held in the model), times MW.
- **The market's price** = the price received at the hub chosen (4.3).
- Contracted energy = share x energy x contract price. Market revenue on the rest = (1 - share) x energy x market price. Revenue with the contract = the two added. Revenue without it = energy x market price. The difference = with less without. Each total is also shown per MWh.
- The share is held between 0 and 100. Nothing is computed until both terms are valid numbers.
- A peaker and a battery have no contract here (a peaker runs only above its cost; a battery buys as well as sells). The battery page has its own.
- Not in it: settlement point and basis, shape, curtailment and negative-price clauses, credit, renewable energy certificates.

### 4.11 With a battery beside it (ERCOT and CAISO; solar and wind)

Always priced at the grid's main hub, whatever hub is chosen; the page says so when another hub is chosen. Two rows of four figures, USD for the reader's sizes.

**Row 1, energy at day-ahead prices** (`lib/sellerhybrid.ts`, on `hybrid.json`). Twelve months of local days; a day is solved only when every hour of its day-ahead price and of the fleet's output is held; a month counts with 90 percent of its days; the twelve are the newest counted month and the eleven before it. Default: 364 days, 1 left out.

- **Plant alone:** the sum over the days' hours of price x output. The output is the model's shape (3.2) times MW, with an hour below zero set to zero. Default: USD 6,328,531.
- **Battery alone:** the program below with no plant and a limit of its own. Default (100 MW, 4 hours): USD 5,388,107.
- **Co-optimized pair:** for each day, with price p, plant output g, battery power P, energy E = P x hours, and limit L:
  - maximize the sum of p x (g + discharge - charge);
  - charge between 0 and min(P, L + g); discharge between 0 and min(P, L - g), and none in an hour priced below zero;
  - state of charge = the running sum of 0.927 x charge less discharge / 0.927, between 0 and E, from empty each day;
  - at most one full cycle a day (the sum of discharge / 0.927 is at most E).
  L is the plant's capacity, or its highest hour of the twelve months when that is higher (default: 107.495 MW for a 100 MW plant, because the fleet's shape passes 1.0). The plant sells every hour, so the pair is the plant plus what the battery adds, and never less than the plant. Default: USD 11,637,889.
- **Added, not co-optimized: upper bound.** Plant alone plus battery alone. The pair is the same two assets under one more limit, so it is never above this figure. Default: USD 11,716,638; the difference, USD 78,749, is what sharing the interconnection costs.
- **The day's prices are known when the schedule is made:** an upper bound for a schedule made the day before. Energy only: no ancillary service, no capacity payment, no tax credit rule, no degradation, no outage.
- Under the table: the share of the battery's charging energy that the plant's own output covered in the same hour (default 60 percent: 94,554 of 157,005 MWh). At one hub price a MWh from the plant and a MWh from the grid cost the same, so this is an account, not a decision.

**Row 2, plant at real-time prices, battery with ancillary services** (session 145's figures, kept):

- **Plant alone:** the model's revenue (main hub, real time) over the battery page's last twelve months, times MW.
- **Battery alone:** the battery page's own last-twelve-months figure for that size, duration and strategy, read from `battery_stack_monthly` with the battery page's own query. Energy and ancillary services.
- **Co-optimized pair:** not modeled.
- **Added: upper bound.** The two added. It is on other prices than row 1 and holds ancillary revenue row 1 does not, so it is not a bound of row 1's pair by arithmetic; where row 1's pair comes out above it, the page marks it.

Other grids read "not modeled for this grid".

### 4.12 Your plant's profile (computed in the browser, never sent)

The reader pastes 8,760 hourly values (8,784 in a leap year) of a plant's output. Revenue = the sum of value x the main hub's day-ahead price of that hour of the year chosen, over the hours that hold a price; capture price = revenue over the energy of those hours; simple average = the mean price of those hours. With a battery (ERCOT and CAISO): 4.11's program on the days of 24 hours, local standard time, whose every hour holds a price, with the profile's highest hour as the limit. A wrong count, a gap, a value below zero or a value that is not a number is refused; nothing is repaired. Always the main hub.

### 4.13 Month by month

For the reader's size, over the held months (default: 99 months, July 2018 to September 2026):

- **The median month** and **the 10th-percentile month**: the held months sorted by revenue (ties by month); the month at position ceiling(0.5 x n) and ceiling(0.1 x n), counted from 1. Default: USD 550,485 (September 2018) and USD 240,213 (December 2020).
- **The year's average:** twelve times the mean held month. Default: USD 12,216,826.
- **The worst three months:** the three lowest. Default: February 2024 (USD 139,299), February 2026 (148,707), February 2023 (175,324).
- **The chart:** one bar a month; the dashed line is one twelfth of the annual debt payments; a month below it is in the accent color; a month under 90 percent held is grey.

### 4.14 Debt coverage

- **Monthly coverage** = (the month's revenue less one twelfth of a year's fixed O&M) over one twelfth of the annual debt payments. Counts of held months under 1.0 and under 1.25. Default: 62 and 71 of 99.
- **Trailing twelve months:** at each held month whose eleven before it are held, (the twelve months' revenue less a year's fixed O&M) over the annual debt payments. The newest, the lowest, and the counts of windows under 1.0 and 1.25. Default: 0.67 at September 2026; lowest 0.65; 33 and 36 of 88 windows.
- The chart is that series, with lines at 1.0 and 1.25.
- With debt payments of zero, no coverage is computed.

### 4.15 Every month (folded)

For each month: revenue, energy, capture price, flat price, capture rate, monthly coverage, and the share of the month held. A month not held is muted.

### 4.16 Stress days (folded, ERCOT only)

For Winter Storm Uri (7 to 24 February 2021), Winter Storm Elliott (19 to 29 December 2022) and the summer 2023 heat (1 August to 10 September 2023): the days are those of `event_window_daily` for the hub average, each marked as inside the event's window or as a baseline day (the same days or weekdays of earlier years).

- A day's revenue: solar and wind, the sum over the day's hours of output x price; battery, the day's optimum; peaker, the rule of 3.4 over the day's hours.
- Per day = the mean over the window's days; the window = their sum; a normal week = seven times the mean of the baseline days; the best day = the highest day of the window.
- Default: Uri USD 12,382,220 over 18 days (USD 687,901 a day; a normal week USD 61,313; best day 17 February 2021, USD 4,060,021); Elliott USD 135,772 over 11 days; the 2023 heat USD 10,557,599 over 41 days.
- The other grids' prices begin after these events, so they read "ERCOT only".

### 4.17 The fleet's hours as EIA reports them (folded)

The counts of 3.2: hours above installed nameplate and hours below zero, solar and wind, for the grid.

### 4.18 The source line

The tables read, the EIA-930 workbook, the dates the snapshot, the capture file and (at another hub) the hub's model were built, the cost source, and the three downloads of section 8.

### 4.20 The figures and their keys the subsections above do not name (session 409)

Each number `/cost-of-power/seller` shows carries its key (`site/components/Num.tsx`), which `site/scripts/check-values.mjs` checks against the live set and `site/scripts/check-methods.mjs` against this note (session 409). The keys the sections above do not name:

- `mr|<case>|ttm_last`: the debt coverage of the last trailing twelve months held, the headline "Debt coverage, last twelve months" (without a contract) and the first figure of the sentence on trailing twelve months under the monthly coverage: revenue less fixed O&M over the twelve months to the last month, over a year of debt payments.
- `price_years_by_window`, `generator_solar_year_<year>`, `generator_battery_year_<year>`, `generator_peaker_year_<year>` (the variable is the tool, the asset and the window, `generator_<asset>_<window>`): what the same plant earned in USD per kW in a window of price years at the main hub, in the line on its highest and its lowest whole year held (the peaker's as margin over fuel), and, when the "Price years" choice prices the scenarios on a window, in the sentence above them.

## 5. Another hub or zone (new in session 183)

**What was wrong.** Until this session, choosing another hub changed the capture price (4.3 to 4.6) and the contract (4.10) and nothing else: revenue, the months, debt coverage and the stress days stayed at the main hub. One page stood on two footings.

**What is true now.** The hub chosen prices everything the model shows: 4.2, 4.3, 4.8, 4.9, 4.10 (its energy), 4.13, 4.14, 4.15 and 4.16. The page writes the hub and the market beside the headline, in the sentence, under the year chart and in the months' title.

- **How.** `merchant_hubs.py` runs the model's own function (`merchant_revenue.build_iso`) with one thing changed: the hub's hourly price in place of the main hub's. The fleet's shape, the nameplate, the battery optimization, the peaker rule, Henry Hub, the 90 percent rule and the rounding are the same code. The page turns a hub's file into the record the model's library reads (`lib/sellerhubs.ts`), so every figure is computed by the same functions.
- **Which price.** The hub's prices are read as the capture price reads them (4.3), from 1 July 2018 where held.
- **Which market.** One market for each hub: the market the page shows the hub's capture price in (4.3). So the revenue and the capture price beside it are on one market, and the page says which ("real-time prices" or "day-ahead prices"). Day-ahead is used for ERCOT's four load zones that hold no real-time price (AEN, CPS, LCRA, RAYBN) and for SPP's South hub.
- **The main hub is unchanged.** It keeps the page's snapshot, so no number of a default page moved. As a check, the new builder is also run at each main hub at real-time prices and set beside the snapshot month by month; the result is in `site/data/seller/hubs/index.json` (`check`) and section 5.1.
- **What stays at the main hub, and says so:** the battery beside the plant (4.11: the battery page's model and the day-ahead pair are built for the main hub) and the pasted profile (4.12).
- **A hub with few months.** ISO-NE's zones hold public prices from 26 August 2026 only, so they show one held month and no twelve months. Nothing is filled.
- **A hub whose model is missing** (the capture file rebuilt and the hub files not): the page says "The model holds no month at this hub" and shows the main hub's figures under the main hub's name. A figure never stands under a hub it was not priced at.
- **The check keys** of a page priced at another hub carry the hub and its market (`mr|...&hub=HB_WEST&market=rt|...`), so no check can read them as the main hub's.

### 5.1 The figures

Built on 10 October 2026 from the tables of that day: 34 hubs and zones of five grids (ERCOT 13, CAISO 2, NYISO 10, ISO-NE 8, SPP 1) in 34 files of 12.6 MB together. 26 of them hold twelve months in a row.

**The check at the main hubs** (the new builder at real-time prices against the snapshot of 4 October; a month is compared when both hold the same hours of it):

| Grid | Months compared | Solar, wind, both batteries | Peaker |
|---|---|---|---|
| ERCOT | 99 | equal to the last decimal the snapshot holds | September 2026 differs by 0.19 percent; every other month equal |
| CAISO | 25 | equal | September 2026 differs by 0.41 percent |
| ISO-NE | 20 (batteries 18) | equal | equal |
| SPP | 25 | equal | September 2026 differs by 0.33 percent |
| NYISO | 6 compared, 17 not | within 0.01 percent | within 0.5 percent |

- **The peaker's September 2026:** Henry Hub's prices of 30 September to 6 October arrived after the snapshot was built, which had carried 29 September's price forward. A newer fact, not another rule. ISO-NE's September is not held, so it is not compared.
- **New York City:** the snapshot reads its real-time price from the hub history (15-minute prices, from September 2024); the capture price and this builder read the zone history (NYISO's own hourly figure, from 2019), which holds more hours. The two tables hold the same hours in 6 months and those agree; in 17 they hold different hours and are not compared. The page keeps the snapshot at New York City, so this difference is on no page; it is why section 10, item 16 recommends rebuilding the snapshot from the histories.
- **One price.** A month's flat price does not depend on the weights. In 3,708 hub-months where the model and the capture file use the same hours, the model's flat price equals the capture file's for that hub and market to USD 0.0001 per MWh (`site/scripts/test-seller-hubs.mjs`).
- **The two capture prices at a hub** (the model's and the capture file's, edge case 7) differ by under 1 percent in 40 of the 42 cases (hub and fuel) that hold the same twelve months in both; the other two are wind at NP15 (1.2 percent) and solar at SPP's South hub (4.7 percent; at SPP's main hub, the North hub, it is 5.5 percent), where the solar fleet grew fastest within the year.

**ERCOT, the default sizes, October 2025 to September 2026** (revenue in USD per kW; coverage of the default debt, times):

| Hub or zone | Market | Solar revenue | Solar coverage | Wind revenue | Wind coverage |
|---|---|---|---|---|---|
| Hub average (the main hub) | real time | 59.85 | 0.67 | 83.57 | 0.46 |
| Bus average | real time | 60.08 | 0.67 | 84.79 | 0.47 |
| Houston hub | real time | 69.99 | 0.81 | 89.97 | 0.52 |
| North hub | real time | 59.28 | 0.66 | 85.66 | 0.48 |
| South hub | real time | 62.62 | 0.71 | 86.41 | 0.48 |
| West hub | real time | 47.51 | 0.49 | 72.23 | 0.36 |
| Houston load zone | real time | 72.48 | 0.85 | 91.86 | 0.53 |
| North load zone | real time | 64.13 | 0.73 | 88.62 | 0.50 |
| South load zone | real time | 70.97 | 0.83 | 88.48 | 0.50 |
| West load zone | real time | 51.44 | 0.55 | 86.99 | 0.49 |
| AEN load zone | day-ahead | 80.13 | 0.96 | 103.23 | 0.63 |
| CPS load zone | day-ahead | 74.02 | 0.87 | 103.17 | 0.63 |
| LCRA load zone | day-ahead | 81.53 | 0.98 | 102.56 | 0.63 |
| RAYBN load zone | day-ahead | 66.57 | 0.76 | 96.28 | 0.57 |

Before this session every row of that table showed the first row's revenue and coverage. A day-ahead row is not comparable with a real-time row: the page says which market each is.

Elsewhere: CAISO solar earns USD 28.45 per kW at SP15 and 49.43 at NP15; SPP solar 101.62 at the North hub (real time) and 101.18 at the South hub (day-ahead); a 100 MW, 4-hour battery selling energy alone in ERCOT earns USD 58.53 per kW at the hub average and 70.75 at the West hub; a gas peaker 48.15 and 59.58.

**A gap found on the way.** The zone history holds 288 of the 744 hours of July 2026 of New York's real-time price, at every zone. So at every New York zone the last twelve months in real time are July 2025 to June 2026, in the capture price (as before this session) and in the model. New York City's default page runs to September 2026 because its snapshot reads another table. Section 10, item 19.

## 6. Edge cases, as the code handles them

1. **An hour with a missing 15-minute price** has no hourly price and is in no figure. It lowers the month's hours; under 90 percent the month is not held.
2. **A month enters the last twelve months before it ends.** A month is held at 90 percent of its hours, so a 31-day month counts from its 28th day, with its last days missing and its revenue low by them. Today the snapshot is built by hand and its newest held month (September 2026) is whole. If the builder is ever scheduled, a headline would move on the 28th. The same holds for the capture price at 95 percent (the 30th day of 31). Section 10, item 5.
3. **The first month.** ERCOT's model begins at 1 July 2018 00:00 UTC, which is 30 June in Texas: June 2018 holds five hours, is not held, and is in no figure.
4. **Clock changes.** Days of 23 and 25 hours are solved as they are (the battery, the pair). The pasted profile is in local standard time all year and its days are 24 hours.
5. **Output above nameplate and below zero** are kept in the model (3.2). In the capture price and in the pair of 4.11, an hour below zero is set to zero. So in California the model's solar energy is slightly lower than the capture file's weights.
6. **The 90 percent and the 95 percent.** The model holds a month at 90 percent of its hours; the capture price counts it at 95 percent. A month with 92 percent is in the revenue and not in the price received. On the files of today no month of the default case falls between the two.
7. **Two fleets of weights.** The model weighs an hour by output per MW of that month's nameplate; the capture price weighs by generation itself. A fleet that grows within the span weighs its later months more in the capture price. Default: 23.20 against 23.27.
8. **"Price of every hour" in the spans table** is the mean of the months' flat prices, each month weighing the same, not each hour (32.10 against the capture file's 32.17 for the same twelve months). Section 10, item 6.
9. **The peaker at the default and at another heat rate** are computed from different precision: the month's row (full precision) and the hourly arrays (prices to the cent). An hour priced within half a cent of the cost can fall on the other side. The difference is a few dollars a month per MW.
10. **Henry Hub on a weekend or holiday** is the last trading day's price. An hour with no Henry Hub at all (before the series begins) is not in the peaker.
11. **The peaker runs strictly above its cost.** At a price equal to cost it does not run.
12. **A battery longer than four hours** on this page is priced as a 4-hour battery: the model holds two durations, and `mwh / mw` at or under 3 takes the 2-hour figures, above 3 the 4-hour figures. The field accepts up to 8 hours, so a 100 MW, 800 MWh battery shows the 4-hour battery's revenue with the 4-hour battery's cost defaults. The panel's note says "Priced as a 4-hour battery". Section 10, item 7.
13. **The battery's month** is held by days: 90 percent of the month's days solved.
14. **New York's solar** has no figure anywhere: EIA-930 itemizes none.
15. **MISO** was in the snapshot (built before the pause was applied to this page) until 30 November 2026 (the owner's yes of 30 November 2026, item 2 of `docs/reviews/for-samuel-2026-11-30.md`), and was shown nowhere; `merchant_revenue.py` writes no held grid into it now, and an address that names MISO opens ERCOT.
16. **The median and the 10th percentile** are real months (nearest rank), not interpolated values.
17. **The contract's energy** needs all twelve of the capture price's months held in the model; otherwise the section reads "not held yet" with the reason.
18. **The battery beside the plant, row 2,** needs the plant's months held over the battery page's twelve months, which can differ from the plant's own last twelve months when one of the two tables is newer.
19. **Files built on different days.** The snapshot (4 October), the capture file (7 October), the hybrid file (9 October) and the hub files (10 October) were built from the tables of their day. Their whole months agree; their newest partial month differs and is in no headline.
20. <a id="below-zero"></a>**A price below zero.** Solar and wind sell every hour, also at a negative price: nothing is curtailed in the model. The pair's battery does not discharge at a negative price. What that costs (the audit of session 9841, `docs/reviews/generator-model-audit-2026-11-20.md`, finding 6): in ERCOT 0.7 percent of the default case's revenue; in California a fifth. The fleet's solar output per MW by hour (`site/data/seller/hybrid.json`) against SP15's real-time hourly price (`site/data/merchant_snapshot.json`), November 2025 to September 2026, eleven months: the plant earns USD 26.82 per kW and sells 611 MWh per MW below zero, 32.3 percent of its energy, for USD -5.49 per kW; one that stopped below zero earns 32.32 (+20.5 percent). The rule stays (decided by chain 795 on 29 November 2026) and the page says this in one sentence under the spans table, for California's solar. No figure moves.
21. <a id="fleet-check"></a>**Texas solar: the energy per MW is about a fifth too high (chain 1010, item GEN-01).** Section 3.2 divides the output of one set of plants by the nameplate of another. EIA-930's solar output is everything that reached the grid, and that counts plants generating before EIA-860M lists them as operating (EIA-860M keeps a plant on its planned list, as built but not yet in commercial operation, while EIA-923 already holds its output); the nameplate counts only the generators listed as operating at the start of the month. In ERCOT the gap is large. In 2025, 15.8 percent of the solar output in EIA's plant reports (EIA-923, 64.7 million MWh) was made by 26 plants in months before EIA-860M's first operating month for them, or by plants it does not list as operating at all. The check: take only the plants EIA-860M lists as operating from before a run of twelve months to after it and that report in every month of it (EIA-923), and divide their own net generation by their own nameplate. For 2025 that is 2,114 MWh per MW (169 plants, 22,193 MW) where the page's fleet gives 2,597; for November 2025 to October 2026, 2,124 (134 plants: in a year EIA has not closed, only the plants that report by the month are held) where the page gives 2,538. So the energy sold, and with it revenue per kW and every coverage figure of ERCOT solar, is too high; a month's capture price and capture rate are ratios over the same hours, and a scale that is the same for every hour of the month leaves them where they are. The page says so in one sentence under the spans table, for ERCOT solar: "Energy per MW is about a fifth too high here. The fleet's output counts plants that EIA does not yet list as operating, and the megawatts do not. EIA's plant reports give about 2,120 MWh per MW for these months, not 2,538." Both figures of the sentence are worked out when the page is drawn: EIA's from `site/data/seller_fleet_check.json` (written by `warehouse/derived/seller_fleet_check.py` from `eia923_plant_fuel_monthly` and the two EIA-860M tables; rounded to the nearest ten), the page's own from the months it holds; the words "about a fifth" stand from 17.5 to 22.5 percent, and the sentence is not drawn once the page's figure is within 5 percent of EIA's (`site/lib/seller/fleetcheck.ts`). When the page's last twelve months are newer than EIA-923's, the sentence names the newest twelve months EIA-923 holds. The mend is not made here: the fleet's shape is to be scaled, one factor a year and fuel, to the plants' own EIA-923 output over EIA-860M, which needs the table built again. Other grids and wind are not in the file, and this item says nothing of them.

## 7. Assumptions, their defaults and sources

| Assumption | Default | Source |
|---|---|---|
| Capital cost, USD per kW | solar 1,375; wind 2,100; battery 610 (2 hours) and 1,110 (4 hours); peaker 1,300 | Lazard, Levelized Cost of Energy+, June 2025: the midpoint of each range (1,150 to 1,600; 1,900 to 2,300; 340 to 880; 620 to 1,600; 1,150 to 1,450) |
| Fixed O&M, USD per kW a year | 12.5; 32.25; 11.2 and 22; 13.5 | the same, midpoints (11.00 to 14.00; 24.50 to 40.00; 3.0 to 8.2 and 3.0 to 8.0 per kWh times the hours; 10.00 to 17.00) |
| Life, years | 35; 30; 20; 30 | the same |
| Debt | 60 percent of capital at 8 percent, level payments over the life | Lazard's own financing |
| Annual debt payment, 100 MW | solar USD 7,078,769; wind 11,192,257; battery 3,727,791 (2 hours) and 6,783,357 (4 hours); peaker 6,928,540 | computed (section 2) |
| Battery round trip | 86 percent | Lazard LCOS v10.0, the low end of 92 to 86 percent |
| Battery cycles | at most one full cycle a day, each day from empty | the battery page's rule |
| Peaker heat rate and variable O&M | 10.725 MMBtu per MWh; 4.25 USD per MWh | Lazard, gas peaking new build, midpoints (10,275 to 11,175 Btu per kWh; 3.50 to 5.00) |
| Gas price | Henry Hub spot, no basis | EIA |
| A month held | 90 percent of its hours (model); 95 percent (capture price); 90 percent of its days (battery, pair) | the ERW's rules |
| Merchant only | no contract, hedge, capacity payment or ancillary service; no tax in the revenue, no outage, no curtailment (the scenarios' NPV is after federal income tax since chain 795) | by construction. Since session 212 a contract is two assumptions of each scenario (share and price, 0 by default); since session 353 the two tax credits are scenario inputs (0 by default); the scenarios' degradation is solar's 0.7 percent a year (the ATB, ruling 7a of 18 October 2026) and a battery's 2.6 (Lazard), wind's and the peaker's none (session 463 brought this row to the page) |

The reader can set the size, the debt payments, fixed O&M, the peaker's heat rate and variable O&M, the battery's size and duration, and the contract. In the "Your plant" panel the capital cost, debt share, rate and life are not inputs: they only set the default debt payment, which is an input. They are inputs of the two scenarios (section 11), which compute their own debt payment. Since session 195 the debt payments and fixed O&M are not inputs of "Your plant" either: scenario A holds them, and sets the headline.

## 8. The replication

**The files** (`site/public/seller/`, linked from the page's source line):

- `erw_2026_generator_hourly.csv`: the default case hour by hour. 72,384 hours from 1 July 2018 to the snapshot's last hour (3 October 2026), 100 local months, 4.4 MB, 16 provenance lines. Columns: `hour_utc`, `local_day`, `local_month`, `price_usd_mwh` (the hub average's real-time price of the hour), `solar_mwh` (the fleet's generation, EIA-930), `nameplate_mw` (the month's installed nameplate, EIA-860M), `in_last_twelve`. `-99999` in `solar_mwh` marks the 72 hours EIA left blank.
- `erw_2026_generator_replication.do`: the Stata do-file, to your rules (no line continuation; one empty line between commands outside loops and none inside; every variable destrung with force; the sentinel recoded variable by variable; real numbers as doubles). **It has never been run: Stata is not on the data machine.**
- `erw_2026_generator_replication.py`: its Python mirror, standard library only, step for step, printing the same 29 lines.

**One price column and one generation column are enough.** For ERCOT's hub average the capture price's hourly price and generation equal the model's on every one of the 67,943 hours it uses, and both last twelve months are October 2025 to September 2026. So the two capture prices of section 9, item 1 differ by the weights alone, and one CSV rebuilds both the model's numbers and the price received. The exporter (`warehouse/derived/generator_hourly_export.py`) reads the hours with the two builders' own functions and refuses to write unless the rows, as written, give the snapshot's months (100 of 100, to half a unit of its fourth decimal) and the capture file's months (94 of 94, to its rounding).

**What the do-file rebuilds, and what the page shows:**

| Number | Page | From the CSV |
|---|---|---|
| Revenue, last twelve months, USD per kW | 59.85 | 59.85 |
| Long-run average, 2023 to 2025; every full year, 2019 to 2025 | 102.24; 130.80 | 102.24; 130.80 |
| Price received; flat average; difference; percent | 23.27; 32.17; -8.90; -27.7 | the same (8,736 hours) |
| Annual debt payments; coverage, last twelve months | 7,078,769; 0.67 | the same |
| Months held; median month; 10th-percentile month | 99; 550,484.85 (September 2018); 240,213.49 (December 2020) | the same, to the cent |
| The year's average; the worst three months | 12,216,826.39; 139,298.97, 148,707.24, 175,323.73 | the same, to the cent |
| Months under 1.0 and 1.25; windows; lowest; windows under 1.0 and 1.25 | 62 and 71; 88; 0.65; 33 and 36 | the same |

The largest difference before rounding is 0.0000006 USD per MWh in the flat average: the page adds twelve month sums each rounded to the cent, the CSV adds the 8,736 hours.

**Session 264, added to the do-file and its mirror:** the capture rate (72 percent), the energy of the last twelve months (2,580 MWh per MW), the contract price for coverage of 1.25 (39.14), NPV at 12 percent (USD -74.16 million until session 298's ruling 7a, USD -76.66 million since) and the breakeven PPA price over the PPA term of 35 years (58.36), from `site/lib/seller/finance.ts` at its defaults by the annuity factor (the term, the PPA term and the life are equal and there was no degradation). The mirror prints them; the review pack's part 8 lists them line by line. Since chain 795 (decided by chain 795 on 29 November 2026) the breakeven PPA price is USD 61.50: the contract is paid on the energy the plant still makes, so the energy's annuity factor falls by the degradation, `(1 - ((1 - deg) / (1 + hurdle))^n) / (hurdle + deg)`, as the market revenue does in the NPV. Since the same chain both are after federal income tax at 21 percent: USD -52.61 million and USD 56.47 per MWh, the tax of each year in the do-file and the mirror as in `taxInYear`.

**Not in the do-file:** the other rows of the spans table, the capture price by year and at other hubs, the IRR (none at the defaults), the sensitivity chart, a contract other than the breakeven one, the battery beside the plant and the stress days. The CSV holds what the first two need.

**Run it** (session 463, in session 381's form: the reader's own copy of the three downloads, nothing else). Put the CSV, the do-file and the mirror in one folder and run `python erw_2026_generator_replication.py` there (standard library only) or `do erw_2026_generator_replication.do` in Stata. On 21 October 2026 the mirror, run from `site/public/seller/` with `python -I`, exited 0 and printed 34 lines; its figures against the page as built that day are in session 463's report (`archive/sessions/SESSION_463_REPORT.md`, "The replication against today's page").

**When the files go stale.** The CSV is written once. When the snapshot or the capture file is rebuilt, `tests/test_session183_replication.py` fails on the data machine, which is the alarm: run `python warehouse/derived/generator_hourly_export.py` and commit the CSV.

### 8.1 Run it (sessions 1489 and 1490, chain 158)

The package a reader runs is `replication/generator/` in the repository:

- `replicate.py` (Python, standard library): `python replication/generator/replicate.py [the CSV's path or its address]`. It reads only the public hourly file (`site/public/seller/erw_2026_generator_hourly.csv`, or the page's link) and `assumptions.json`, the page's eleven defaults with their sources. It recomputes the figures with the mirror above and prints each beside the figure the page shows for the same months (`page_figures.json`, read from a built page's data cells by session 582), with the difference and the tolerance. Exit 0 when every figure is inside it. On 6 November 2026: **13 of 13**.
- `replicate.do` (Stata): `cd replication/generator` then `do replicate.do`. The do-file of this section, reading the same public file and `assumptions.csv`, and ending with the headline figures beside the page's and the difference. Stata is not on the machine that wrote it, so the do-file has not been run; `tests/test_session1490.py` holds it to the house rules and to its two inputs.
- Change an assumption to see what it moves: at no degradation, NPV is USD -74.16 million, the figure before ruling 7a.
- The cross-check table against published figures is the section "Cross-checks" below; the decisions block is section 13.

## 9. Where the notes and the code differ

1. **Two capture prices on one page.** The headline's "price received" (4.3) is the capture file's; the spans table's "capture price" (4.9) is the model's. `cost_of_power.md` says so, and since session 5501 (14 November 2026, generator faults row 4) the page face does too, in a line under the spans table for solar and wind that names the two weighings and gives the four figures. They differ by the weights (edge case 7): 23.27 and 23.20 at the default; the price of every hour by edge case 8, 32.17 and 32.10.
2. `cost_of_power.md` ("The seller's side") says the other grids are held "from 2025-09". The snapshot holds them from September 2024 (26 months); the note's own later section says September 2024.
3. `cost_of_power.md` says day-ahead is shown first for New York City. Since session 149's zone history, New York City holds real time from 2019 and is shown in real time. ISO-NE's Internal hub is still day-ahead first.
4. `cost_of_power.md` ("Session 145", decision 5) says the hybrid is at the main hub whatever hub is chosen. True, and now said on the page when another hub is chosen.
5. `merchant_revenue.py`'s header says the battery is "full power or nothing". The code allows a partial last step (charge up to full, discharge down to empty or to the cycle limit).
6. No note said a battery longer than four hours is priced as a 4-hour battery (edge case 12).
7. No note said the spans table's "price of every hour" weighs months, not hours (edge case 8).
8. No note said negative output is kept in the model and set to zero in the capture price and the pair (edge case 5).
9. The page's words and the code agree.

## 10. What is left, for your ruling

From this tool's reports (145, 149, 162) and from this session. Each with a recommendation.

| # | Item | From | State and recommendation |
|---|---|---|---|
| 1 | The hours rule for the capture price | 145 | Closed: you ruled on 7 October 2026 that the page keeps it |
| 2 | SPP South and New York's zones had no year | 145 | Closed by session 149 (day-ahead and real time from 2019) |
| 3 | No builder of this page is scheduled: the snapshot (4 October), the capture file, the hybrid file and now the hub files age | 145, 149, 162 | Closed by session 204 (12 October 2026): `merchant_revenue`, `merchant_hubs`, `seller_hybrid` and `generator_hourly_export` are daily steps of the data machine in `warehouse/scheduled.py`, and the capture file is rebuilt by `warehouse/run_data_machine.sh` (built 12 November 2026); the model's snapshot was still dated 4 October 2026 on 13 November (session 5002 marked this row). The text as session 183 left it: Open. `warehouse/run_data_machine.sh` (session 149) holds the capture step and is registered nowhere. Recommend: add the snapshot, the hybrid and the hub files to that run, monthly (the hub files are 11 MB and should not be rewritten daily), once you register it |
| 4 | ISO-NE's zones hold weeks, not years | 145, 149 | Closed as ruled: ISO-NE's zone history is internal. The page shows what the public tables hold |
| 5 | A month enters the last twelve months at 90 percent (95 for the capture price) | new | Open. Recommend whole months only for the headline, as recommended for the battery page in session 178. Moves nothing today |
| 6 | "Price of every hour" weighs months, not hours | new | Open. Recommend weighing hours (32.10 becomes about 32.17 at the default). Moves one row of one table |
| 7 | A battery longer than four hours is priced as four | new | Open. Recommend limiting the field to 4 hours and pointing to What a battery earns, which holds 8 hours |
| 8 | Two capture prices on one page (9.1) | 145 | Open. Recommend one: build the capture file's weights into the model's months, or label the spans row "model". A wording change at least |
| 9 | The two rows of the hybrid table, and the label "upper bound" on row 2 | 162 | Open, your word. Recommend keeping both rows; row 2's label is true of its own two parts only, and the hover says so |
| 10 | The 17 yearly price files are public addresses while the page is in review | 162 | Open, your word. Recommend leaving them: public day-ahead prices of five main hubs, from public tables |
| 11 | The hybrid is a table, with no chart | 162 | Open. Recommend one chart of a day (prices, plant, charge, discharge) with a day picker; a session of its own |
| 12 | The pair is built for ERCOT and CAISO only | 162 | Open. Row 1 is energy only and needs no reserve prices, so it can be built for NYISO, ISO-NE and SPP. Recommend doing it; row 2 stays ERCOT and CAISO |
| 13 | The pair and the pasted profile are priced at the main hub | 145, 162 | Open. Recommend building both for the hub chosen when item 12 is done; it needs each hub's day-ahead hours in a file |
| 14 | The page on a phone | 162 | Closed this session: looked at 390 px (`check-seller-face.mjs`) |
| 15 | `docs/platform-tools.md` and older status documents | 145, 162 | Closed this session where they named the old address |
| 16 | The model at the main hub for New York begins in September 2024, while its zones' models begin in 2019 | new | Open. The zone history of session 149 holds New York City from 2019. Recommend rebuilding the snapshot's four short grids from the histories; it adds years to their default pages, so their long-run averages appear |
| 17 | ISO-NE's Internal hub: revenue in real time, price received in day-ahead | new | Open. Its real-time months do not all count at 95 percent. Recommend showing both in one market when item 16 is done |
| 18 | The do-file has never been run | new | Open. Stata is not on the data machine. Please run it once |
| 19 | New York's real-time zone history holds 288 of the 744 hours of July 2026 | new | Open. New York's price received, at every zone and at New York City, therefore ends in June 2026, while New York City's revenue (the snapshot, another table) ends in September 2026; each figure says its months. Filling the 19 days is a pull from NYISO: your approval, after your ruling on NYISO's terms (session 149) |
| 20 | `check-seller.mjs` read the battery page as a visitor, and expected the main hub's revenue at another hub | 166, 145 | Closed this session: it reads the battery page in the internal view (in review since session 166) and expects the hub's own model |

## 11. Scenarios A and B (session 186)

The section "Scenarios A and B" of the page, after "With your contract": eight assumptions, two scenarios on the same eight rows, and a sensitivity chart, as session 179 built them for the battery (`battery_earns_algorithm.md`, section 11.1). It is computed in the browser by `site/lib/seller/finance.ts` (pure arithmetic, no request) from figures the page already shows. Nothing above or below the section changed: an address with none of the parameters below shows the page as it was, with this block at its defaults.

**Session 195: the block is the one the three decision pages share**, described once in `battery_earns_algorithm.md`, section 11.1, "The block the three pages share": the panel, the two columns, the row in words, the chart, where the scenarios are held, the old names, and that nothing is sent. What it means on this page:

- **Scenario A sets the headline.** The third headline number, debt coverage over the last twelve months, is computed in the browser from scenario A's fixed O&M and A's annual debt payment for the size (`round(capex x 1000 x share x crf(rate, n) x MW)`, the page's own multiplication, so the default is 7,078,769 to the dollar). The first two headline numbers, revenue and the price received, do not depend on any of the eight assumptions, so they are scenario A's rows as they stand.
- **The sections that used the two fields follow A as well**: the line of one month of debt payments in "Month by month" (4.13), the whole of "Debt coverage" (4.14) and the coverage column of "Every month" (4.15), each with the check key it always had, written with A's `ds` and `fom`.
- **The sentence under the table states scenario A**, whichever scenario is in view.
- **Default case, before and after:** revenue 59.85 USD per kW, price received 23.27 USD per MWh, coverage 0.67 times on debt payments of USD 7,078,769. No number moved.
- **Checks.** `site/scripts/check-decisions-face.mjs`; `site/scripts/check-seller-scenarios.mjs`, part 8b; `tests/test_session195.py`.

### 11.1 The eight assumptions and their defaults

**Chain 795 (29 November 2026): fourteen.** The federal income tax rate (`w`, `aw` and `bw`) is the fourteenth assumption (the two tax credits of session 353 are the twelfth and thirteenth), after the hurdle rate in the page's order: 21 percent by default (Internal Revenue Code section 11, the federal statute alone), editable, 0 to 60, decided by chain 795 on 29 November 2026. The NPV, the IRR and the breakeven PPA price are after it (11.3); coverage and the contract price for coverage of 1.25 read no tax. At the default case (ERCOT solar, USD 59.85 per kW, the contract paid on the energy still made): NPV USD -766.62 per kW before tax, -526.10 after (USD -76.66 to -52.61 million for 100 MW); IRR none before and after; the breakeven PPA price USD 61.50 per MWh before, 56.47 after; the contract price for coverage of 1.25 (39.14) and coverage (0.67) read no tax. The 5-year table is used for every asset; a gas peaker's own is longer, so its early tax is too low (a peaker's breakeven toll at the CAISO case of section 12.4: USD 12.28 per kW-month before tax, 11.38 after). Where this note gives an NPV, an IRR or a breakeven PPA price with an older date, it is before tax and stands as the record of it.

**Session 212: ten.** The contract's share and price are the ninth and tenth, both 0 by default, so the default is fully merchant and every figure at a share of 0 is what it was. For solar and wind the contract is a share of the energy at a price per MWh; for a battery and a gas peaker, whose energy depends on the price, a toll on a share of the capacity in USD per kW-month (the battery page's form). The contract runs for the debt's years (session 264: the PPA term) and pays its price flat: income in year t is `contract + (1 - cshare) x R_t` while `t <= n`, and `R_t` after, where `contract = cshare x E x (1 - deg)^(t - 1) x cprice` for an energy contract as generated (chain 795; the last twelve months' `E` in every year until then, and for a flat block since) and `cshare x cprice x 12` for a toll (`E` the last twelve months' energy, MWh per kW, 11.2). Coverage is `(contract + (1 - cshare) x R - fom) / debt`. The breakeven contract price row (11.3) does not read the contract: it is the price for the whole of the energy. The sensitivity chart draws the two contract rows only when the scenario holds a contract (as session 211 on the battery). `site/lib/seller/finance.ts` (`Contract`, `contractYear`, `merchantShare`, `incomeInYear`); `site/scripts/test-seller-finance.mjs`, the session 212 block.

**Session 264: eleven.** The PPA term, years (`y`, `ay` and `by`), is the eleventh assumption: 1 to 40, whole, cut to the project life, its default the asset's life (35, 30, 20, 30 years: Lazard's economic life, the debt's own default term; no published PPA term is held). The contract now runs for its term, not the debt's years: income in year t is `contract + (1 - cshare) x R_t` while `t <= min(ppa, life)` (`contractYears`), and `R_t` after; the debt keeps its own `n`. At the defaults every figure is what it was. An older link that set a scenario's debt term and holds a contract now runs that contract for the life, not the shorter term: the PPA term is never read from the debt's, so that a shared address opens what the browser showed. With a contract the sensitivity chart draws three contract rows (share, price, PPA term; step 5 years).

| Assumption | Default | Source of the default | Bounds | Address (A, B) |
|---|---|---|---|---|
| Contract share, percent of the energy (a battery, a peaker: of the capacity) | 0 | no contract: fully merchant | 0 to 100 | `an`, `bn` |
| Contract price, USD per MWh (a battery, a peaker: USD per kW-month) | 0 | the reader's own term; no published price is held | 0 to 1,000 | `ap`, `bp` |

| Assumption | Default | Source of the default | Bounds | Address (A, B) |
|---|---|---|---|---|
| Capital cost, USD per kW | solar 1,375; wind 2,100; battery 610 (2 hours) and 1,110 (4 hours); peaker 1,300 | Lazard, Levelized Cost of Energy+, June 2025, the midpoint of each range (section 7) | 0 to 10,000 | `ac`, `bc` |
| Debt share, percent | 60 | Lazard: "60% debt at an 8% interest rate" (`cost_of_power.md`) | 0 to 100 | `as`, `bs` |
| Interest rate, percent a year | 8 | the same | 0 to 30 | `ar`, `br` |
| Term of the debt, years | the asset's life: 35; 30; 20; 30 | Lazard: "Economic life sets debt amortization schedule" | 1 to 40, whole | `at`, `bt` |
| Fixed O&M, USD per kW a year | 12.5; 32.25; 11.2 and 22; 13.5 | Lazard, the midpoint of each range (section 7) | 0 to 500 | `af`, `bf` |
| Degradation, percent a year | solar 0.7; a battery 2.6; wind and a gas peaker 0 | solar: NREL's Annual Technology Baseline 2025, 0.7 percent a year (ruling 7a of 18 October 2026; `SOLAR_DEG` in `site/lib/seller/finance.ts`). A battery: Lazard, Levelized Cost of Energy+, June 2025, LCOS v10.0, battery degradation of 2.6% per annum (session 196). Wind and a gas peaker: none held. Until the audit of session 9841 this row said 0 for solar, which the page stopped using on 18 October 2026 | 0 to 20 | `ad`, `bd` |
| Project life, years | 35; 30; 20; 30 | Lazard's life of each asset (section 7) | 1 to 40, whole | `al`, `bl` |
| Hurdle rate, percent a year | 12 | Lazard, the same report: "40% equity at a 12% cost": the NPV is to equity, so equity's cost discounts it (the owner's ruling of 12 October 2026, session 208; `HURDLE` in `site/lib/seller/finance.ts`). From session 196 to 207 the weighted cost, 0.6 x 8 + 0.4 x 12 = 9.6, which this row said until the audit of session 9841; until session 196, 8, none held | 0 to 40 | `ah`, `bh` |

- **The hurdle rate and a battery's degradation have a cited default since session 196** (the owner's ruling of 11 October 2026), as on the battery page (`battery_earns_algorithm.md`, section 11.1). Until then both had none and were to be confirmed by Samuel (sessions 179 and 186). The hurdle rate's default is Lazard's weighted cost, 9.6 percent, from "60% debt at an 8% interest rate and 40% equity at a 12% cost". A battery's degradation default is Lazard's 2.6 percent a year. **Solar, wind and a gas peaker still have no cited degradation rate, and the page says so**: their default stays none. What moved at the defaults: NPV only (solar USD -82.31 million to -78.43 million; wind -152.23 to -143.09; a 4-hour battery -75.13 to -79.57; a gas peaker -91.00 to -85.78). No headline number moved.
- **The address.** Each scenario's assumptions are two-letter parameters, the scenario's letter then the assumption's (`c` capital cost, `s` debt share, `r` interest rate, `t` term, `f` fixed O&M, `d` degradation, `l` life, `h` hurdle rate); `v=b` puts B in view. A parameter is written only when its value differs from the default, so no parameter means the defaults. The page's own parameters (section 2) work as before, but for `ds` and `fom`, which since session 195 are old names of scenario A's. A value outside its bounds is clipped; one that cannot be read takes the default. The address is rewritten in place (`history.replaceState`): a change sends no request. Show, the grid, the asset and "Reset the costs" carry the scenarios; a change of asset, or of a battery's duration, drops a typed capital cost, fixed O&M, term and life, whose defaults are the asset's. The links of the capture table open a hub afresh, as before, without the scenarios.
- **Scenario A sets the headline (session 195).** Until session 195 the scenarios did not read the "Your plant" panel's fixed O&M and annual debt payments, which set the headline coverage and the months' coverage: one idea in two places. Those two fields are gone. A scenario's fixed O&M is its own, and its debt payment is computed from its capital cost, debt share, interest rate and term; the page's coverage figures are scenario A's (0.67 times in the default case, before and after).
- **The scenarios do not read the contract typed in "Your contract".** Its terms stay on the reader's device and are never in the address, so a shared link could not carry them. (Until session 212; the contract is two of the scenarios' own assumptions since, in the address with the rest.)

### 11.2 What a scenario reads from the page

None of the eight assumptions is inside the model, so what a scenario reads is the page's own and is the same in A and B (the four rows of revenue, the capture price, the worst month and the battery beside it, and the energy the contract price is computed on):

- `R`: revenue of the last twelve months, USD per kW, at the hub and in the market the page is priced at (section 4.3, section 5). A gas peaker's is its margin over fuel, at the reader's heat rate and variable O&M.
- `E`: the energy of the same twelve months, MWh per kW (section 4.9's "Energy sold, MWh per MW", divided by 1,000).
- The capture price and its ratio. Solar and wind: the headline's price received at the hub chosen (section 4.3, from the capture file) over the flat average of the same hours, in percent. A battery and a peaker: the headline's price while selling or running, over the price of every hour (section 4.9's capture rate).
- The worst month: the lowest month of every month held, for the reader's size (section 4.13's first of "the worst three months").
- With and without the battery: the co-optimized pair and the plant alone, energy at day-ahead prices, for the reader's sizes (section 4.11's first row). Solar and wind in ERCOT and CAISO; elsewhere the row says "not modeled", with the reason on hover. It is priced at the grid's main hub whatever hub is chosen, as section 4.11 is.

### 11.3 The formulas

Per kW of nameplate; the page multiplies by `1,000 x MW` for the reader's size. `share`, `rate`, `deg` and `hurdle` are fractions here (the reader types percent). They are the battery page's formulas, and `site/scripts/test-seller-finance.mjs` holds the two libraries equal on 400 seeded cases.

- **Capital recovery factor.** `crf(i, n) = i / (1 - (1 + i)^-n)`; at `i = 0`, `1 / n`.
- **The debt's years.** `n = min(term, life)`: a term longer than the project life is cut to the life.
- **Annual debt payment.** `debt = capex x share x crf(rate, n)`. Default case (ERCOT solar): `1,375 x 0.6 x 0.085803 = 70.79` per kW, USD 7,078,769 for 100 MW, the page's own default.
- **Revenue in year t.** `R_t = R x (1 - deg)^(t - 1)`: the last twelve months repeated every year of the life, falling by the degradation rate each year after the first. An assumption, not a forecast.
- **Cash flows to equity.** `F_0 = -capex x (1 - share)`. For `t = 1 to life`: `F_t = R_t - fom - debt` while `t <= n`, and `F_t = R_t - fom` after, each less the year's federal income tax: `tax_t = tau x (R_t - fom - interest_t - dep_t)`, with `tau` the federal income tax rate (21 percent by default, Internal Revenue Code section 11; the field's letter is `w`, 0 to 60), `interest_t` the level loan's opening balance times the rate (0 after the debt's years), and `dep_t` the 5-year MACRS share (20, 32, 19.2, 11.52, 11.52 and 5.76 percent, the half-year convention, IRS Publication 946, table A-1) of the capital cost less half the investment credit (section 50(c)). A year's loss is used as it arises, a negative tax: the generous reading, since a plant with no other income would carry it forward. The 12 percent hurdle is a cost of equity, a return after tax, so the flows it discounts are after tax (decided by chain 795 on 29 November 2026, on the audit of 20 November, finding 1, branch of session 11408; before tax until then). 21 percent is the federal statute alone: no state income tax; Lazard's own after-tax figure for 60 percent debt at 8 percent and 40 percent equity at 12 percent, 7.7 percent, implies a combined rate of about 40 percent (`docs/reviews/cross-checks-external.md`, row D1). Bonus depreciation, and which plants the law since 2025 still counts as five-year property, are not read. At a rate of 0 every figure is the one before tax, to the last digit. With a contract `R_t` is the year's income (11.1); the two tax credits are not income. At the default case (ERCOT solar, USD 59.85 per kW, the contract paid on the energy still made): NPV USD -766.62 per kW before tax, -526.10 after (USD -76.66 to -52.61 million for 100 MW); IRR none before and after; the breakeven PPA price USD 61.50 per MWh before, 56.47 after; the contract price for coverage of 1.25 (39.14) and coverage (0.67) read no tax. The 5-year table is used for every asset; a gas peaker's own is longer, so its early tax is too low (a peaker's breakeven toll at the CAISO case of section 12.4: USD 12.28 per kW-month before tax, 11.38 after). By default no tax credit; no repowering, no residual value, no inflation.
- **NPV at the hurdle rate.** `NPV = sum over t = 0 to life of F_t / (1 + hurdle)^t`, to equity, after debt payments.
- **IRR.** The rate at which that sum is zero, by bisection between -99 percent and 1,000 percent a year. When the sum has the same sign at both ends no single rate does it (none, or, after tax, sometimes two) and the page says "none".
- **Debt coverage.** `(R - fom) / debt`. With no debt (`share = 0` or `capex = 0`) the page says "no debt".
- **The worst month's coverage.** `(M - fom / 12) / (debt / 12)`, with `M` the month's revenue per kW: the page's own monthly coverage (section 4.14) under the scenario's fixed O&M and debt.
- **The breakeven PPA price (session 235): the contract price at which NPV is zero.** `breakevenPpa` in `site/lib/seller/finance.ts`. The contract is on `s` percent of the plant: the scenario's own contract share when it holds one, else the whole plant (100). With the scenario's other assumptions held, NPV is a straight line in the contract price, so the price is exact: `price = -NPV(share s, price 0) / sum over t = 1 to n of (s x U_t x (1 - tau)) / (1 + hurdle)^t` (chain 795: a dollar of price is taxed like any income, so it is worth `1 - tau`, 0.79 at the default) (session 264: `n` is the PPA term), with `U_t = E x (1 - deg)^(t - 1)` (the last twelve months' energy, MWh per kW, falling by the degradation, `volumeFactor`; chain 795) for solar and wind as generated, `U_t = E` for a flat block, in USD per MWh, and `U_t = 12` for a battery and a gas peaker, a toll in USD per kW-month. The contract runs for the debt's `n` years (11.1) (session 264: for the PPA term, `min(ppa, life)` years, whose default is the life, so the default is unchanged), and the uncontracted share earns the market's revenue. It does not read the scenario's own contract price. Where NPV is already at or above zero with the contracted share paid nothing, the page says "none needed". Default case (ERCOT solar, hurdle 12 percent, the whole of the energy for 35 years): the price at which `-550 + sum over t = 1 to 35 of (price x 2.580 x 0.993^(t - 1) - 12.5 - 70.79 - tax_t) / 1.12^t` is zero, USD 56.47 per MWh (61.50 at a tax rate of 0; the price that keeps coverage at 1.25 is 39.14; the capture price of the last twelve months was 23.27). A contract of the shape "generated" is paid on the energy the plant makes in each year, in the flows and in the denominator; a block and a toll do not fall (decided by chain 795 on 29 November 2026, on the audit of 20 November, finding 4, branch of session 11408). Until then the contract was paid on the last twelve months' energy in every year, and the default case's breakeven read USD 58.36 (before tax).
- **"Make B a PPA" (session 235).** One button under the assumptions sets scenario B's contract share to 100 percent and its contract price to B's breakeven PPA price for the whole plant, rounded up to the cent (`asPpa`), and puts B in view. B's NPV is then zero or a few cents per kW above. It is a starting point to move to an offer in hand: no published contract price is held, and none is invented. A is not touched, and both scenarios still open as merchant: no default moved.
- **The contract price at which coverage reaches 1.25.**
  - Solar and wind, USD per MWh, a contract for the whole of the energy: solving `(price x E - fom) / debt = 1.25` gives `price = (1.25 x debt + fom) / E`. It does not depend on the market price. Default case: `(1.25 x 70.79 + 12.5) / 2.580 = 39.14`.
  - A battery and a gas peaker, USD per kW-month, a toll on the whole of the capacity: `toll = (1.25 x debt + fom) / 12`, the battery page's breakeven toll. Their energy depends on the price, so a price per MWh for a fixed energy is not defined for them (section 4.10 says the same of the contract).

### 11.4 The rows, and what differs

**Session 235: nine rows.** After the contract price at which coverage reaches 1.25 comes the breakeven PPA price (11.3): the contract price at which NPV at the hurdle rate is zero, with the share it is on and the debt's years under it. The two rows answer two questions: the first, what price keeps the lender whole (coverage 1.25, the whole of the energy); the second, what price makes the project worth building to equity (NPV zero at the hurdle rate).

Eight rows, the same for A and B: revenue last twelve months (USD per kW); the capture price and its ratio; the worst month (USD for the reader's size, with its month and its coverage under the scenario); debt coverage (with the annual debt payment); NPV at the hurdle rate (USD for the size, and per kW); IRR; the contract price at which coverage reaches 1.25; revenue with and without the battery beside it. Each column's header lists only the assumptions whose values differ between A and B, and nothing when none does. The last row says it in words: "B: capex USD 1,375 per kW against 1,500; hurdle rate 10 percent against 8." "Copy A to B" sets B to A. The sentence under the table states the NPV of the scenario in view at its hurdle rate.

The default case as the page stood on 11 October 2026 (ERCOT, 100 MW of solar, the hub average, October 2025 to September 2026): revenue USD 59.85 per kW; capture price USD 23.27 per MWh, 72.3 percent of 32.17; the worst month USD 139,299 (February 2024, of 99 months), coverage that month 0.06 times; debt coverage 0.67 times; NPV USD -78.43 million at 9.6 percent (USD -82.31 million at 8 percent, the default until session 196); IRR none; contract price USD 39.14 per MWh on 2,580 MWh a year per MW; USD 11.64 million with a 100 MW, 4-hour battery and USD 6.33 million without.

### 11.5 The sensitivity chart

For the scenario in view: each assumption is moved down and up by one stated step, the other seven held, and the NPV recomputed. The steps: capital cost USD 100 per kW; debt share 10 points; interest rate 1 point; term 5 years; fixed O&M USD 5 per kW a year; degradation 1 point; life 5 years; hurdle rate 1 point. A move that leaves the assumption's bounds is not drawn (degradation at 0 has no lower step). A term raised past the life is cut to the life, so that side does not move NPV at the defaults. The rows are sorted by the larger of the two moves. The two bars start at the scenario's own NPV (the vertical line). The colours are the site's first two categorical colours and carry no verdict; the same figures are in the table under the chart.

<a id="revenue-row"></a>**The revenue row (chain 1010, item GEN-10).** Every row above moves an assumption and holds the revenue at the last twelve months, so the chart had no row for the price year, the largest unknown of a merchant plant. One row is added: "Revenue, lowest to highest of the last three whole years". It holds every assumption and prices the scenario on the lowest and on the highest of the last three whole calendar years the page holds at the price point chosen, each year's own revenue per kW (the sum of its twelve held months; a peaker's is its margin over fuel). Its two bars start at the scenario's own NPV like the others, and it is sorted with them by the larger of its two moves; the line above the chart names the two years and their revenue. At the ERCOT solar default it is the longest bar: the three years are 2023 to 2025, and the page works the figures out from its own months (`sensitivity` in `site/lib/seller/finance.ts`, the `years` of `model.ts`). Three things it does not do. An energy contract keeps the last twelve months' energy. Where three whole years in a row are not held the row is not drawn, and the line says so. At a node the row is not drawn either: the node's basis is held for the last twelve months alone. The row is a range of three past years, not a forecast and not a probability.

### 11.6 What this block is not

It is not a forecast and not a valuation. It repeats one year of merchant revenue over the project's life: federal income tax and depreciation (chain 795), no state tax, by default no tax credit, no repowering, no residual value, no capacity payment. The pair with a battery is revenue only: a scenario holds the plant's costs, not the battery's. It states numbers for two sets of assumptions; it does not say which to choose.

### 11.7 Checks

Session 235: `site/scripts/test-seller-finance.mjs`, the session 235 block (the breakeven sets NPV to zero for the whole plant, at a share, with a term shorter than the life, at a hurdle rate of zero and as a toll; "Make B a PPA" moves two assumptions and no default); `site/scripts/check-seller-scenarios.mjs`, part 10b (the row, the button, the address, A unmoved, and the capture chart and table inside the first question); `tests/test_session235.py`.

`site/scripts/test-seller-finance.mjs` (hand cases, and the battery page's library on 400 seeded cases); `tests/test_session186.py` (a Python mirror of every formula above against the library to 1e-6, and the page's source); `site/scripts/check-seller-scenarios.mjs` (the page in a browser: the eight inputs and their Resets, the eight rows against the page's own figures, the address round trip, no request on a change, the chart's bars and hover, the four assets, 390 px).



<a id="caiso-depth"></a>

## 12. CAISO at ERCOT's depth (session 253)

13 October 2026, on the data machine. The page already holds CAISO: three hubs and zones (SP15, NP15, ZP26), from September 2024. This section sets CAISO's tables out as section 4 does for ERCOT, rebuilds them from the tables on the data machine, and puts them beside what CAISO's market monitor and Lawrence Berkeley National Laboratory publish. `python warehouse/analysis/generator_caiso_check.py` runs it again (no request; about a minute once EIA's workbook is read). The results of the run of 2026-10-13T11:09:38Z are kept in `docs/howitworks/computed/generator_caiso_check_2026-10-13.json` and `.csv`. No page file, table or default was changed.

**Session 273: solar in 2024, beside Berkeley Lab.** With 2024 held at SP15 and NP15, the row the section left "not computed: another year" can be read: the page's model, real time, 2024, solar at SP15 was paid USD 9.37 per MWh against a flat 29.39 (a capture rate of 31.9 percent); at NP15 27.52 against 38.47 (71.5 percent); day-ahead at SP15 12.02 against 32.73. Berkeley Lab's 2024: 8.62 for the solar profile at solar plants' nodes, against 29.67 for a flat block at the same nodes (29.1 percent) and 34.35 at all nodes. SP15 sits within USD 0.75 of Berkeley Lab's solar nodes on the captured price. Computed by `generator_caiso_check.py` with its year set to 2024 (`runs/session273/generator_2024/`, not in git).

### 12.1 What is held, and what the page's files say against a rebuild

- **Prices:** `iso_dam_hub_prices`, `iso_hub_prices_history`, `iso_rtm_hub_prices`, `iso_zone_prices_history`: CAISO's rows of them, its own public prices (OASIS). Real time from 2024-09-01; day-ahead from the same day (ZP26 from 2023-06-26). One whole calendar year is held: 2025. Session 273 (14 October 2026): SP15 and NP15 from 2023-07-14, both markets (OASIS's edge on the day), so 2024 is whole too; ZP26's real time stays from 2024-09-01 (the zone history's ceiling is nearly reached). CAISO's other prices (the three utilities' load aggregation points, any node) are not held.
- **Shape:** EIA-930 (`20261010T212714.959260Z_00002_CISO.xlsx`) over EIA-860M's installed nameplate in CAISO's balancing authority (vintage 2026-08), as for ERCOT. Gas: Henry Hub (1997-01-07 to 2026-10-06).
- **The page's files equal a rebuild from today's tables in every whole month.** Revenue per MW, month by month, to the cent:

| Hub | Market | The page's file | Months compared | Solar: months that differ | Wind | Gas peaker |
|---|---|---|---|---|---|---|
| SP15 | real time | `merchant_snapshot.json, built 2026-10-04T02:26:32Z` | 26 | 1 (2026-10) | 1 (2026-10) | 2 (2026-09, 2026-10) |
| NP15 | real time | `hubs/caiso/th_np15_gen_apnd.json, built 2026-10-10T20:17:02Z` | 26 | 1 (2026-10) | 1 (2026-10) | 1 (2026-10) |
| ZP26 | real time | `hubs/caiso/th_zp26_gen_apnd.json, built 2026-10-10T20:17:02Z` | 26 | 1 (2026-10) | 1 (2026-10) | 1 (2026-10) |

- October 2026 is the month under way (the page's files hold its first days; it is counted in no figure). The peaker's September 2026 at SP15 differs by Henry Hub prices that arrived after the snapshot of 4 October, as section 5.1 says of ERCOT.

### 12.2 Capture price and capture rate by hub and zone

The page's table of the price received (the capture file: the fleet's generation as weights; a month counts at 95 percent of its hours). USD per MWh; the rate is the capture price over the flat average of the same hours.

| Hub | Market | Fuel | 2025: capture price | Flat | Rate | Last twelve months (Oct 2025 to Sep 2026): capture price | Flat | Rate |
|---|---|---|---|---|---|---|---|---|
| SP15 | real time | solar | 14.51 | 31.19 | 46.5% | 13.86 | 28.53 | 48.6% |
| SP15 | real time | wind | 30.20 | 31.19 | 96.8% | 25.88 | 28.53 | 90.7% |
| SP15 | day-ahead | solar | 14.38 | 32.21 | 44.6% | 14.54 | 28.89 | 50.3% |
| SP15 | day-ahead | wind | 31.54 | 32.21 | 97.9% | 27.12 | 28.89 | 93.9% |
| NP15 | real time | solar | 26.86 | 37.27 | 72.1% | 23.87 | 32.70 | 73.0% |
| NP15 | real time | wind | 35.40 | 37.27 | 95.0% | 29.65 | 32.70 | 90.7% |
| NP15 | day-ahead | solar | 26.98 | 38.22 | 70.6% | 23.73 | 33.41 | 71.0% |
| NP15 | day-ahead | wind | 36.66 | 38.22 | 95.9% | 30.99 | 33.41 | 92.8% |
| ZP26 | real time | solar | 14.69 | 31.72 | 46.3% | 13.82 | 27.90 | 49.5% |
| ZP26 | real time | wind | 30.89 | 31.72 | 97.4% | 25.55 | 27.90 | 91.6% |
| ZP26 | day-ahead | solar | 13.99 | 32.50 | 43.0% | 14.32 | 29.00 | 49.4% |
| ZP26 | day-ahead | wind | 31.97 | 32.50 | 98.4% | 27.26 | 29.00 | 94.0% |

- **Solar is paid under half the average in the south and about seven tenths in the north.** 2025, real time: USD 14.51 against 31.19 at SP15 (46.5 percent); 26.86 against 37.27 at NP15 (72.1 percent). It is one fleet shape for the whole of CAISO at each hub's price: the two differ by their prices only.
- **Wind is paid within a tenth of the average at every hub.**
- ERCOT's solar over the same twelve months: 72 percent at the hub average (section 4.19).

### 12.3 Revenue, energy and the gas peaker, by the model

The model of section 3 (per MW installed; a month counts at 90 percent of its hours), real-time prices, 2025 and the last twelve months. A gas peaker by the page's rule: Henry Hub times 10.725 plus USD 4.25.

| Hub | Asset | 2025: revenue, USD per kW | Energy, MWh per MW | Capture price | Rate | Last twelve months: revenue | Energy | Capture price | Rate |
|---|---|---|---|---|---|---|---|---|---|
| SP15 | solar | 29.66 | 2,075 | 14.30 | 45.8% | 28.45 | 2,057 | 13.83 | 48.4% |
| SP15 | wind | 94.68 | 3,125 | 30.29 | 97.1% | 64.04 | 2,477 | 25.86 | 90.5% |
| SP15 | gas peaker | 30.05 | 2,969 | 49.64 | 159.2% | 43.22 | 2,294 | 55.51 | 194.2% |
| NP15 | solar | 55.44 | 2,075 | 26.73 | 71.7% | 49.43 | 2,057 | 24.03 | 73.6% |
| NP15 | wind | 111.04 | 3,125 | 35.53 | 95.3% | 74.35 | 2,477 | 30.02 | 91.9% |
| NP15 | gas peaker | 41.47 | 3,667 | 51.05 | 137.0% | 39.97 | 2,997 | 50.84 | 155.6% |
| ZP26 | solar | 30.10 | 2,080 | 14.48 | 45.6% | 28.46 | 2,063 | 13.80 | 49.5% |
| ZP26 | wind | 96.85 | 3,128 | 30.96 | 97.6% | 63.67 | 2,480 | 25.67 | 92.1% |
| ZP26 | gas peaker | 30.88 | 3,163 | 49.32 | 155.5% | 29.35 | 2,381 | 49.39 | 177.1% |

- **Wind's last twelve months hold 21 percent less energy per MW than 2025** (2,477 against 3,125 MWh). Two things are in it, and they are not separated. The denominator: EIA-860M lists SunZia Wind North and SunZia Wind South (3,650 MW, NM) in CAISO's balancing authority from 2026-05, so the installed wind nameplate goes from 6,344 MW in April 2026 to 9,994 MW in May; from May to September the fleet made 1,175 MWh per MW against 1,567 in the same months of 2025. And a weak winter before that plant was listed: 214 MWh per MW in January and February 2026 against 423 a year earlier. Whether EIA-930's wind for CAISO holds that plant's output from May was not checked. 2025 is the cleaner year for wind.
- **Session 307 (the pack's ruling 2c): EIA-930's wind for CAISO rises with SunZia, so it appears to hold that plant's output; no number here is changed.** From the tables held on the data machine: EIA-930's CAISO wind (`eia930_all_generation`, `eia930:CISO`) against CAISO's own (`caiso_fuel_supply`, `wind_mw`), hour by hour from 26 August to 14 October 2026 (1,176 hours), means 2,538 and 2,999 MW, ratio 0.846, correlation 0.991. Before SunZia, EIA-930 ran below CAISO's own by about the same share (by month, `generation_mix_hourly_profile` before 16 December 2025 against `caiso_fuel_supply_history` and `caiso_fuel_supply`): 0.77 to 0.96, September 0.905 in 2024 and 0.920 in 2025. **In September, EIA-930's CAISO wind went from 1,789 MW (2025) to 2,701 (2026), up 912 MW, and CAISO's own from 1,945 to 3,164, up 1,219 MW**: most of the rise is in EIA-930's figure, and the gap between the two grew from about 160 MW to about 460 MW. That fits a plant counted in both, but it is not proof: a windier September raises both, and EIA-930's hourly CAISO wind for May to August 2026 is not held (the window kept is 26 August on), so the step in May itself is not seen.
- Hours with solar output above nameplate, and below zero, over the 26 months held: 0 and 7,938 (night hours, as EIA reports them; section 3.2).

### 12.4 The inputs of the breakeven PPA price

Section 11.3's formulas with the page's defaults (60 percent debt at 8 percent over the asset's life; hurdle rate 12 percent; no degradation, tax or tax credit). With the debt's term equal to the life, a contract on the whole plant replaces the market in every year, so the two contract prices depend on costs and on the energy sold alone, not on the hub: one row a fuel and span. Coverage and NPV are merchant, at SP15 in real time.

| Asset | Span | Energy, MWh per MW a year | Capital cost, USD per kW | Fixed O&M | Debt payment, USD per kW a year | Merchant revenue at SP15 | Coverage | Contract price for coverage of 1.25 | Breakeven PPA price | NPV, merchant, USD per kW |
|---|---|---|---|---|---|---|---|---|---|---|
| solar | 2025 | 2,075 | 1,375 | 12.50 | 70.79 | 29.66 | 0.24 | USD 48.68 per MWh | USD 72.58 per MWh | -988.42 |
| solar | last twelve months | 2,057 | 1,375 | 12.50 | 70.79 | 28.45 | 0.23 | USD 49.09 per MWh | USD 73.19 per MWh | -998.33 |
| wind | 2025 | 3,125 | 2,100 | 32.25 | 111.92 | 94.68 | 0.56 | USD 55.09 per MWh | USD 79.50 per MWh | -1,238.70 |
| wind | last twelve months | 2,477 | 2,100 | 32.25 | 111.92 | 64.04 | 0.28 | USD 69.51 per MWh | USD 100.31 per MWh | -1,485.49 |
| gas peaker | 2025 | a toll: no energy term | 1,300 | 13.50 | 69.29 | 30.05 | 0.24 | USD 8.34 per kW-month | USD 12.28 per kW-month | -944.79 |
| gas peaker | last twelve months | a toll: no energy term | 1,300 | 13.50 | 69.29 | 43.22 | 0.43 | USD 8.34 per kW-month | USD 12.28 per kW-month | -838.75 |

- CAISO's solar fleet sold 2,075 MWh per MW in 2025 (ERCOT's: 2,580 over its last twelve months), so the same costs need a higher price: USD 72.58 per MWh for an NPV of zero against ERCOT's 58.36, both at no degradation, as this table is. At the page's own default for solar, 0.7 percent a year, with the contract paid on the energy still made (decided by chain 795 on 29 November 2026), they are USD 76.49 (2025), 77.13 (the last twelve months) and ERCOT's 61.50. Wind and the gas peaker hold no degradation, so their rows stand. All of these are before tax, as the table is. The page is after federal income tax at 21 percent since chain 795 (decided by chain 795 on 29 November 2026): at its own defaults solar's breakeven is USD 70.23 (2025) and 70.82 (the last twelve months), ERCOT's 56.47; wind's 73.95 and 93.31; the peaker's toll 11.38 per kW-month in both; and the merchant NPV per kW -711.12 and -718.55 (solar), -868.25 and -1,063.22 (wind), -678.09 and -594.32 (the peaker).
- NP15 and ZP26 differ from SP15 in revenue, coverage and NPV only (12.3); ZP26's energy differs by a few MWh because the months' hours with a price differ.

### 12.5 Beside published figures

Ours is 2025 at real-time prices unless the row says otherwise. Gap is ours less theirs. Their figures were read on 13 October 2026 from the documents themselves: the market monitor's report as session 246 fetched it; the two LBNL workbooks from `eta-publications.lbl.gov` (its robots file read first; `emp.lbl.gov` answered HTTP 403 to the ERW's reader and was not asked again). No file of theirs is copied into the repository.

| What | Ours | Theirs | Gap | Reason |
|---|---|---|---|---|
| A gas peaker at NP15, 2025, margin over fuel, USD per kW: the page's rule | 41.47, running 42.0 percent of the hours | 3.52 net, running 3.43 percent (a new combustion turbine, 15-minute prices and default energy bids; 4.41 and 3.65 in its two other scenarios) | +37.95 | The page's rule has no cost of carbon. California's allowance on the fuel (0.053165 tonnes per MMBtu at USD 29.89, USD 1.59 per MMBtu) alone takes the page's figure to 10.11 (7.6 percent of the hours). The rest is below |
| The same, run their way as far as the model can (heat rate 9.3, variable O&M USD 4.80, the allowance; gas still Henry Hub) | 16.32; revenue 83.85, costs 67.53; 15.2 percent | 3.52; revenue 23.25, costs 19.73; 3.43 percent | +12.80 | Their unit pays to start (50 MMBtu of gas and 1.5 MWh each time), runs at least an hour and at no less than half load (where its heat rate is 9,700), and is dispatched on a default energy bid with a 10 percent adder; ours runs any single hour priced a cent above its fuel. Their costs come to USD 65.7 per MWh run, ours to 50.8. Gas is not the reason on average: Henry Hub averaged USD 3.54 per MMBtu over our hours, their PG&E Citygate 3.40 and SoCal Citygate 3.60. Not separated further |
| A gas peaker at SP15, 2025, margin over fuel, USD per kW: the page's rule | 30.05, running 34.0 percent of the hours | 0.78 net, running 1.32 percent (a new combustion turbine, 15-minute prices and default energy bids; 1.17 and 0.84 in its two other scenarios) | +29.27 | The page's rule has no cost of carbon. California's allowance on the fuel (0.053165 tonnes per MMBtu at USD 29.89, USD 1.59 per MMBtu) alone takes the page's figure to 6.95 (5.3 percent of the hours). The rest is below |
| The same, run their way as far as the model can (heat rate 9.3, variable O&M USD 4.80, the allowance; gas still Henry Hub) | 11.27; revenue 57.35, costs 46.09; 10.4 percent | 0.78; revenue 8.99, costs 8.21; 1.32 percent | +10.49 | Their unit pays to start (50 MMBtu of gas and 1.5 MWh each time), runs at least an hour and at no less than half load (where its heat rate is 9,700), and is dispatched on a default energy bid with a 10 percent adder; ours runs any single hour priced a cent above its fuel. Their costs come to USD 71.0 per MWh run, ours to 50.6. Gas is not the reason on average: Henry Hub averaged USD 3.54 per MMBtu over our hours, their PG&E Citygate 3.40 and SoCal Citygate 3.60. Not separated further |
| Henry Hub, the 2025 average, USD per MMBtu (the peaker's fuel) | 3.54, the mean over the 8,735 hours of 2025 held at SP15 | 3.54 | -0.001 (3.539 against their two decimals) | The same series by two routes: EIA's daily spot price in `eia_fuel_spot_prices`, carried to each hour, and the market monitor's yearly average in its table of western hubs |
| Wind, 2025, the flat average price, USD per MWh | 31.19 at SP15, 37.27 at NP15, 31.72 at ZP26; the plain mean of SP15 and NP15 is 34.23 | 34.21: a flat profile at all power plants, CAISO, 2025 | 0.02 for the mean of the two hubs | Two hubs against every plant's node; the equal weight on the two hubs is ours, not theirs. Their dollars are 2025's, as ours |
| Wind, 2025, the price the fleet's shape received (energy only) | 30.29 at SP15, 35.53 at NP15, 30.96 at ZP26; mean of SP15 and NP15 32.91 | 32.97: the wind profile at all power plants; 31.21 at the wind plants' own nodes; 30.82 after curtailment | -0.06 against the profile at all plants; SP15 is -0.92 against the wind plants' nodes | The model prices the fleet at a hub: it sees their first step (the profile) and not the second and third (the plants' own nodes, curtailment), which take a further 2.15 off in their figures |
| Wind, 2025, capture rate | 97.1 percent at SP15, 95.3 at NP15 | 96.4 percent for the profile alone (32.97 over 34.21); 90.1 at the plants' nodes after curtailment | -0.1 points for the mean of the two hubs against the profile alone | The same. Their published value factor, 0.9551, also counts capacity value (USD 26.40 per MWh), which this page does not |
| Solar, the price the fleet's shape received (energy only) | 2025: 14.30 at SP15, 26.73 at NP15, against flat averages of 31.19 and 37.27 | 2024: 8.62 for the solar profile at solar plants' nodes, against 34.35 for a flat block at all nodes and 29.67 at solar nodes (2024 dollars) | not computed: no year is held by both | Their newest solar year is 2024; the ERW's CAISO prices begin in September 2024. A solar update for 2025 was not found on 13 October 2026. What their 2024 figures do show is the order of the steps: of the fall from 34.35 to 8.62, 4.68 is the solar plants' nodes against all nodes, 1.56 curtailment and 19.49 the profile. The page has the profile only, at a hub |
| Solar, capture rate | 2025: 45.8 percent at SP15, 71.7 at NP15 | 2024: 25.1 percent, energy only (8.62 over 34.35); their value factor with capacity value, 0.2931 | not computed: another year | The same. Their rate was 39.5 percent in 2023 and 29.3 in 2024 with capacity value: it falls by the year, so a 2025 figure of theirs would be the one to set beside ours |
| Solar, the breakeven PPA price (NPV zero at 12 percent) and the price for coverage of 1.25 | USD 72.58 and 48.68 per MWh, on 2,075 MWh per MW | USD 47.06: LevelTen's CAISO solar index, 2024; USD 27.45: LBNL's sample, West, contracts signed in 2024 (4 plants, 1,153 MW; 2024 dollars, levelized) | +25.52 and +1.62 against the index | Ours has no tax credit and returns 12 percent to equity on the whole fleet's output, old plants and new; a contract is priced with the credit on a new plant's output. Their two figures are themselves USD 19.61 apart: an index of offers against a sample of signed contracts. At the page's 0.7 percent degradation, with the contract paid on the energy still made (chain 795), ours is 76.49 and the gap +29.43 before tax, 70.23 and +23.17 after federal income tax at 21 percent (the page since chain 795) |
| Wind, the breakeven PPA price and the price for coverage of 1.25 | USD 79.50 and 55.09 per MWh on 2025's 3,125 MWh per MW (100.31 on the last twelve months' 2,477) | USD 78.2: LevelTen's CAISO wind index, 2025 (2025 dollars) | +1.30 (2025); +22.11 (last twelve months) | As for solar: no tax credit, 12 percent to equity, a fleet's output. The gap on the last twelve months is the energy term of 12.3, not a price. Ours in this row is before tax; after federal income tax at 21 percent, as the page is since chain 795, it is 73.95 (the gap -4.25) and 93.31 (+15.11) |

- Sources: CAISO Department of Market Monitoring, 2025 Annual Report on Market Issues and Performance, June 2026, section 1.3.2, Tables 1.5 and 1.6, pages 115 and 116, and its 2025 averages of the allowance price (section 1.2.7, page 96) and of gas (section 1.2.6, page 94) ([the report](https://www.caiso.com/documents/2025-annual-report-on-market-issues-and-performance.pdf)); Lawrence Berkeley National Laboratory, Land-Based Wind Energy Technology Update: 2026 Edition, August 2026, public data file, sheets "Value Relative to Flat Profile" and "LevelTen & Trio 2025 PPA Index" ([the workbook](https://eta-publications.lbl.gov/sites/default/files/2026-08/data_file_land-based_wind_energy_technology_update_2026_edition_public_0.xlsx)); Lawrence Berkeley National Laboratory, U.S. Utility-Scale Solar, 2025 Data Update, October 2025, public data file, sheets "Value Difference vs. Flat Block", "Annual Average PPA Price" and "LevelTen & Trio 2024 PPA Index" ([the workbook](https://eta-publications.lbl.gov/sites/default/files/2025-10/2025_utility-scale_solar_data_update.xlsx)).
- 10 of these 12 rows hold a gap; the two solar rows of another year hold none. Since session 257 the ten are also the last ten rows of the table of "Cross-checks" below, which the page counts (20, where it counted 10); the two solar rows wait for a year held by both. 12.6 is the list session 257 worked from.
- Not compared: a real California plant's settlement; the market monitor's combined cycle unit (the page has no combined cycle); LBNL's capacity value (the page counts none).

### 12.6 For the code machine: what CAISO lacks on the page beside ERCOT, and what to flip

| On the page for ERCOT | For CAISO today | What makes it equal | Where |
|---|---|---|---|
| "Checked against: 10 published figures (Lazard, the Annual Technology Baseline, EIA)": two of the ten are CAISO's (the ICE peak blocks at SP15 and NP15) | No figure of CAISO's market monitor or of LBNL is counted | Move the 10 rows of 12.5 that hold a gap into the table of "Cross-checks" (its five columns: the "What" and "Ours" cells join into "Our figure", and "Source and date" takes the links under the table; the two solar rows wait for a year held by both), then flip the count from 10 to 20 in three places | `site/app/cost-of-power/seller/page.tsx` line 299: `data-checked-against="10"` and "Checked against: 10 published figures (Lazard, the Annual Technology Baseline, EIA)" become 20 and "(Lazard, the Annual Technology Baseline, EIA, CAISO's market monitor, Berkeley Lab)"; `tests/test_session196.py`, `NOTES`, the generator's count; `site/scripts/check-cross-checks.mjs` reads the attribute and needs no edit |
| A gas peaker's cost is its fuel and variable O&M | The same rule, so California's carbon allowance is missing: USD 30.05 per kW at SP15 in 2025 where the rule with the allowance gives 6.95 and the market monitor's unit earned 0.78 | After a ruling (it moves every CAISO peaker figure): the allowance on the fuel for CAISO alone, `c = (g + allowance) * hr + vom` | `site/lib/merchant.ts`, `peakerOver`, the line `const c = g * hr + vom;`; the same line of the builder, `warehouse/derived/merchant_revenue.py`, `cost = x["hh"] * HEAT_RATE + VOM`, which is the data machine's. The allowance price by quarter is held in `carb_auction_allowance_prices` (license internal: the page may not read it until that is ruled) |
| The stress days in `tables.csv` (Uri, Elliott, the 2023 heat) | None: the snapshot holds `stress` for ERCOT alone, and `EVENTS` names ERCOT's three | The data machine writes CAISO's notice days (session 246's rule; `battery_stack_stress_daily` holds them) into the snapshot's `stress`; the page then needs their labels | `site/lib/merchant.ts`, `EVENTS` (two ids to add: `caiso_notices_20240904`, `caiso_notices_20250120`); the comment and section 4.16 say "ERCOT only". Nothing to flip until the snapshot holds them |
| 14 hubs and zones; July 2018 on; seven whole years | 3; September 2024 on; one whole year (session 273: SP15 and NP15 from July 2023, two whole years) | Not the page's to fix: a pull of CAISO's earlier prices and of its load aggregation points, for a ruling (the battery page waits on the same pull, session 246) | |
| Wind's shape over a steady fleet | From May 2026 the denominator holds 3,650 MW in New Mexico, and the last twelve months' energy is 2,477 MWh per MW against 2025's 3,125 | For a ruling: say it on the page, or hold the plant out of the denominator until EIA-930 is shown to count it | A sentence beside the wind figures when `x.iso === "caiso"`; the denominator is `merchant_revenue.capacity`, the data machine's |

- **Session 257 (13 October 2026) did the first row, and no other.** The ten rows are in "Cross-checks", the page says "Checked against: 20 published figures (Lazard, the Annual Technology Baseline, EIA, CAISO's market monitor, Berkeley Lab)", and `tests/test_session196.py` counts 20. The second and fifth rows wait for a ruling, the third for the snapshot (it holds `stress` for ERCOT alone, as read that day), the fourth for a pull.
- **No flag flips today.** The generator page has no "ready" flag by grid: CAISO's capture table, revenue, coverage and scenarios are drawn by the code that draws ERCOT's, from files that equal a rebuild (12.1). The one flip that needs no ruling is the first row, and it is three edits.

<!-- end of the session 253 section -->

## Session 353: tax credits, the settlement point and the PPA's shape (20 October 2026)

Three additions to "Is it worth building?", each with a default that leaves every figure as it was (the chain of 20 October, night; `check-values` and `check-seller-scenarios` at the defaults as before).

- **Two tax credits in Financing** (`lib/seller/finance.ts`, `itc` letter `i`, `ptc` letter `x`; 0 by default). The investment tax credit is a percent of the capital cost, received at year 0, against the equity paid in, as on the battery page (decided by chain 795 on 29 November 2026, on the audit of 20 November, finding 3; year 1 until then): `F_0 += itc x capex`. A 30 percent credit on the default solar plant (USD 1,375) is worth USD 412.50 per kW of NPV before tax (368.30 at year 1) and 380.53 after federal income tax at 21 percent, since half of it comes off the capital cost that is depreciated (chain 795). The production tax credit is USD per MWh on the last twelve months' energy, falling by the degradation rate, in each of the first ten years (`PTC_YEARS`, the credit's term under sections 45 and 45Y of the Internal Revenue Code): `F_t += ptc x E x (1 - deg)^(t - 1)` for `t <= 10`. Both reach NPV, IRR and the breakeven PPA price; **neither is counted in debt coverage** (a credit is a tax figure, not cash from the plant; the row says so when a scenario holds one). Offered for solar and wind (both), a battery (the investment credit) and not for a gas peaker; a credit not offered is held at 0 whatever an address says. The page holds no figure for whether a project qualifies or at what rate, so both stay the reader's own. At the default ERCOT solar case (100 MW, USD -52.61 million at 12 percent after tax, the contract paid on the energy still made), a production credit of USD 25 per MWh gives about USD -17.07 million and a breakeven PPA price of about 33.99 (against 56.47),
  and an investment credit of 30 percent about -14.56 million and 32.41; before tax, -76.66 million at first, -41.12 and 43.74 (against 61.50), and -35.41 and 40.89 (the library on 59.85 per kW and 2.580 MWh per kW; the page's own energy moves the second decimal).
- **The settlement point.** "Your plant" names its select "Settlement point" and groups the hubs apart from the load zones (ERCOT's `LZ_`, ISO-NE's `.Z.`, every NYISO zone). For ERCOT at the hub average, a solar, wind or gas plant can be priced **at a node** (`nb`, chosen under the form): the 10th percentile, the median or the 90th percentile of that class's nodes' mean daily basis to `HB_HUBAVG`, month by month, from `node_basis_summary` (session 358; `dam_<class>_basis_<p>`). Scenario A and B's twelve months move by `sum over the months of energy_m x basis_m`, per kW; the figures above the scenarios stay at the hub. The basis is **day-ahead** on real-time prices: the table holds the real-time basis from September 2026 only. Each month's basis is shown with its key. Not offered for a battery (it buys at its node as well as selling), at another hub, or under another window of price years (the basis is held from October 2025). At ERCOT solar, 100 MW: the 10th percentile, USD -6.13 per MWh weighted by the plant's energy, moves the twelve months by USD -15.83 per kW (NPV USD -62.31 million after tax, -88.94 before); the median, 0.07 and 0.17 (-52.51 and -76.53 million); the 90th, 5.69 and 14.69 (-43.61 and -65.27 million). Wind at the median: -3.31 per MWh, -10.01 per kW.
- **The node's basis is a mean over the day (chain 1010, item GEN-06).** Beside the node choice the page says: "This is the node's average over the whole day. A solar plant sells at midday, when nodes in the West sit lower." (the second sentence for solar only). The table's basis is each point's mean daily basis, every hour weighing the same, so it does not say what a plant that sells in a few hours is paid at its node. Checked on the hubs' own real-time hours, November 2025 to October 2026: the West hub stood USD 1.50 per MWh below the hub average over every hour and 5.08 below it from 10:00 to 16:00 Central; the West load zone 2.84 above it over every hour and 3.63 below it at midday. A basis weighed by a solar plant's own hours is not held; no figure of the page moves with these words.
- **The PPA's shape** (`ps`, solar and wind, under the form). "As generated" (the default) is every contract until now: the contracted share of the energy as it is made is paid the contract price (since chain 795 in every year of the contract on the energy the plant then makes, falling by the degradation) and the rest is in the market. "A flat block" is the same MWh a year spread flat over every hour and settled against the hub's average price of every hour over the same months (`flat`): the plant sells all its energy in the market, and in each contract year `income = share x E x price + R_t - share x E x flat`; coverage likewise. At the default solar case with the whole plant contracted at 56.47, NPV is about zero as generated and USD -12.12 million as a block; the block's breakeven price is 63.74 (before tax: 61.50, -14.65 million and 68.45): the shape's cost is the hub's flat price above the plant's capture price, less what a volume that does not fall is worth.

## Sessions 7520 and 7523: the page read as its reader (16 November 2026)

Chain 304, part B: the page read as a fund analyst underwriting a solar or a wind plant, for five cases ([the read](../reviews/generator-read-2026-11-16.md), 17 rows). What the page shows since, and from where. No figure the page drew before moved.

- **Hours priced below zero** (solar and wind only), a row of "The last twelve months beside the long-run averages" (`model.ts`, `belowZero`; `page.tsx`, `belowRow`). For each span, the count of hours whose price is below zero, `count over the span's held months of hours h with p_h < 0`, with `p_h` the model's own hourly price at the hub chosen (the mean of the hour's intervals, the price every figure of the span is priced at, `price[i0..i1)` of the snapshot or of the hub's file); a long-run span is that count over its years, a year. The hours priced and the span are on hover. ERCOT's West hub: 1,052 over October 2025 to September 2026, 737 a year 2023 to 2025, 715 a year 2019 to 2025; SP15: 1,185 over the twelve months and 959 in 2025. Month by month it equals `/curtailment`'s free energy file (`data/curtailment/free_energy.json`, "below zero") wherever both hold a whole month. The price alone: the fleet's energy in those hours is not in the page's files (the read, row 2, a data request).
- **Each year's own capture rate** on hover of a long-run "Capture rate, percent" (solar and wind). The long-run rate is the span's mean capture price over its mean price of every hour, `rate = mean_y(capture_y) / mean_y(flat_y)` (section 4, the spans table), so one year of high prices weighs most: ERCOT solar at the West hub reads 101 for 2023 to 2025, where the years' own rates are 140, 75 and 65 (the table's weighing; the capture chart's, by generation, reads 139, 75 and 66). The figure itself is unchanged.
- **A contract's own worst month.** In "Scenarios A and B", for a scenario holding an energy contract as generated, the row "The worst month" is the lowest of the months held of `(1 - share) x R_m + share x E_m x price`, with `R_m` the month's market revenue and `E_m` its energy for the reader's size, the contract counted as the coverage row counts it; its coverage is `monthCoverage` of that month. The market's lowest month is kept in the note. For 200 MW of solar at the West hub with the whole energy at USD 38: December 2018, USD 750,064, 0.46 times, where the market's is March 2026, USD 213,111, 0.00 times. A flat block is drawn as before (its monthly volume is not held). A scenario with no contract is as before.
- **Checks:** `site/scripts/test-seller-read.mjs` (the page drawn from its own files at five addresses; each figure recomputed from the snapshot, the hub file and the free energy file by the script's own arithmetic).

## 13. The decisions on the page (session 463)

Session 463, 21 October 2026 (chain 019). The page lists, at its foot, every modelling choice it makes, one line each, with the session that made it and the ruling where one exists (`site/lib/decisions.ts`, `GENERATOR_DECISIONS`, drawn by `site/components/tool/DecisionsBlock.tsx`, `data-decisions="463"`), the form of the datacenter page's (session 462). The list below is the same list, word for word; `tests/test_session463.py` holds the two to it. The source line's own sentence on the decisions of 18 October (session 298) stays where it is. No figure moved: the block is words, and no number of the page reads it.

1. The plant sells every MWh it makes at the hour's price at a hub or zone, merchant: no hedge, no capacity payment and no ancillary service, unless a scenario gives it a contract. (sessions 51 and 145)
2. A solar or wind plant has its grid's fleet shape: EIA-930's hourly generation of the fuel over EIA-860M's installed nameplate of the month. It is not a site's own resource, curtailment or node price, and nothing is trimmed. (sessions 51 and 145)
3. A battery beside nothing earns energy alone: each day from empty, at most one full cycle a day, 86 percent round trip (the low end of Lazard's range), with the day's prices known in advance, in full-power hourly steps, so its figure is optimistic but not an upper bound (the battery page's own program earns more on the same prices); What a battery earns is the page for a battery. (session 145)
4. The gas peaker runs in each hour whose price is strictly above Henry Hub times its heat rate plus variable O&M, with no start cost, minimum run or gas basis; where a grid's generators buy allowances (California) the fuel's carbon cost is added. (sessions 145 and 298; ruling 1a of 18 October 2026)
5. A month is held when 90 percent of its hours hold a price and the fuel (a battery: 90 percent of its days solved); the capture price counts a month at 95 percent. (sessions 145 and 183)
6. The hub or zone chosen prices everything the model shows; the main hub keeps the page's snapshot, so no default figure moved. The battery beside the plant and the pasted profile stay at the main hub, and say so. (session 183)
7. Wherever a capture price is stated, the capture rate (the capture price over the flat average of the same hours) stands beside it, from the same rows. (sessions 235 and 264)
8. One page in the battery page's layout: what it earned, whether it is worth building and what matters most; the capture price by hub and year is on the page, the folds are the two CSV downloads. (sessions 212 and 235)
9. Capital cost, fixed and variable O&M, the heat rate and the life default to the midpoints of Lazard's Levelized Cost of Energy+, June 2025. (sessions 145 and 186)
10. Debt is 60 percent of the capital at 8 percent, paid in level payments over the life: Lazard's own financing. (session 145)
11. Scenarios A and B are the block the three economics pages share; scenario A sets the headline. The contract's share and price are two of each scenario's assumptions, 0 by default, so the default plant is fully merchant. (sessions 186, 195 and 212)
12. The NPV is after federal income tax, discounted at 12 percent, Lazard's cost of equity. The tax rate is an assumption, 21 percent by default (the federal statute, no state tax), with 5-year depreciation on the capital cost less half the investment credit, and a loss used as it arises. (session 208; chain 795, 29 November 2026; the owner's ruling of 12 October 2026)
13. Solar loses 0.7 percent of its output a year (the Annual Technology Baseline) and a battery 2.6 percent (Lazard); wind and the peaker hold none, since no cited rate is held. (sessions 196 and 298; ruling 7a of 18 October 2026)
14. A PPA's term defaults to the plant's life. (session 264; ruling 5a of 18 October 2026)
15. A value typed outside its bounds is held at the bound, and a line says so. (session 264; ruling 8a of 18 October 2026)
16. The two CSV downloads are offered only where every publisher of the grid's prices allows redistribution (docs/licenses.md); a grid whose prices need a license gets the catalogue's words in their place. (session 264)
17. A plant with a battery beside it is optimized against the day-ahead prices behind one interconnection, beside the plant alone and the battery alone; the two added is kept as its own row and labelled an upper bound. (session 162)
18. The reader's own year of output is computed in the browser and never sent or stored. (session 162)
19. The scenarios are priced on the page's own last twelve months by default; another window is read from price_years_by_window, and a window a table does not hold is said, never computed. (session 352)
20. The investment and production tax credits are inputs, 0 by default and not counted in debt coverage; the ITC arrives at year 0, as on the battery page, the PTC for ten years on the plant's energy. (session 353)
21. A plant in ERCOT may be priced at a node: the 10th percentile, median or 90th percentile of its class's day-ahead basis to the hub average, on scenarios A and B only; the default is the hub. (session 353)
22. A PPA is paid as generated by default, on the energy the plant still makes each year (the last twelve months' energy falling by the degradation); a flat block of the same MWh is settled against the hub's average price of every hour. (session 353)
23. MISO is not priced while its publisher is paused (its terms forbid automated access), and PJM's prices come from a licensed source, none of it in a public table. (sessions 89 and 145)

Open choices stay in section 10; none of the lines above is a ruling this session made.

## 14. Negative prices and the credit election (internal view; chain 800, session 14100)

Samuel's part F of 6 December 2026: "forward work on the battery tool ..., then the generator tool, in the internal view only". Two things a solar or wind developer pays for that the page did not hold, built from files the page already reads. **No figure a visitor or a reviewer sees moved**: the section is drawn only when the request carries the internal view's cookie, and nothing above it reads it.

- **Where.** The arithmetic: `site/lib/generator/election.ts` (pure; its one import is the page's own finance, `site/lib/seller/finance.ts`: the debt payment, the interest schedule, the 5-year MACRS table, NPV and IRR, unchanged). The section: `site/app/cost-of-power/seller/GeneratorElection.tsx`, a server component, drawn by `page.tsx` under "Is it worth building?" after the scenarios as `{internal ? <GeneratorElection ... /> : null}`, where `internal` is `internalRequest()` (`site/lib/internalview.ts`, the proxy's own test of the httpOnly cookie against `INTERNAL_COSTS_TOKEN`). A request without the cookie, a reviewer's included, renders nothing of it, so none of it is in the HTML or the payload. Offered for solar and wind in ERCOT and CAISO (the grids whose fleet output the page holds hour by hour); elsewhere one line says so.
- **The hours.** `site/data/seller/hybrid.json` (`warehouse/derived/seller_hybrid.py`, the pair's file, built 30 November 2026): the main hub's day-ahead price and the fleet's output per MW of nameplate, hour by hour, over the fuel's twelve months (November 2025 to October 2026), the whole days only (`lib/sellerhybrid.ts`, `daysOf`, 364 days, 8,736 hours). Every hour sold reproduces the file's own check of the plant alone to 1e-4 (ERCOT solar: USD 62,117.70 per MW and 2,538.29 MWh per MW, the file's `check` row). These are **day-ahead** figures at the main hub over the pair's months, not the real-time figures of the rest of the page; the section says so.

### 14.1 Dispatch against negative prices

The page's plant sells every hour, also below zero (the generator audit of 20 November 2026, `docs/reviews/generator-model-audit-2026-11-20.md`, finding 6, open). Here the plant sells its output `g_h` in every hour whose price `p_h` is at or above a threshold `theta` and stops in every other:

- revenue `R = sum over h with p_h >= theta of p_h x g_h`, energy `E = sum of g_h` over the same hours, each over 1,000 per kW;
- `theta = -infinity`: the page's rule; `theta = 0`: a merchant plant with no credit (a MWh sold below zero loses money);
- a plant earning a production credit worth `v` USD on each MWh runs while the price after tax plus the credit is at or above zero, `(1 - tax) x p + v >= 0`, so `theta = -v / (1 - tax)` (`stopBelow`). `v` is the credit itself for an owner who uses it or carries it, and the sale price times it for a credit sold. Degradation scales the output and not the prices, so the dispatch of year 1 holds in every year.

| Grid, fuel | Every hour: USD per kW, MWh per kW | Energy sold below zero | Stopping below zero adds | Hours stopped |
|---|---|---|---|---|
| ERCOT solar | 62.12, 2.538 | 1.2 percent | 0.1 percent (62.16) | 54 |
| ERCOT wind | 91.12, 3.016 | 0.9 percent | 0.0 percent (91.15) | 54 |
| CAISO solar | 32.73, 2.051 | 28.7 percent | 12.9 percent (36.96) | 1,031 |
| CAISO wind | 66.82, 2.417 | 14.1 percent | 4.0 percent (69.46) | 1,032 |

The audit's figures for CAISO (a third of solar's energy, 20.5 percent to gain) are real-time over November 2025 to September 2026; these are day-ahead over the pair's twelve months, which the audit put at 27.7 and 12.4 percent over its months.

### 14.2 The credit election, after federal tax

To equity, at scenario A's assumptions as the address held them when the page was drawn (capital cost, debt share, rate and term, fixed O&M, degradation, life, hurdle rate and the federal rate, 21 percent by default, IRC 11(b)), merchant: a contract of scenario A is not applied here, and its own credit fields are read only to add a row at their values. Year 0 is the equity paid in, `-capex x (1 - share)`. In year `t`, income `R_t = R x (1 - deg)^(t-1)`, less fixed O&M, less the level debt payment while the debt lasts, less the tax, plus a credit where it is turned into cash. `taxable_t = R_t - fom - interest_t - depreciation_t`, depreciation by the page's 5-year MACRS table (half-year convention, IRS Publication 946, table A-1) on the capital cost less half an investment credit (IRC 50(c)), and no bonus allowance, as the page (the module takes one, IRC 168(k); the section does not offer it).

- **The credits.** The investment credit (IRC 48E): `rate x capex` at year 0, the page's and the battery page's convention. Its rate: 6 percent under 48E(a)(2)(A)(i), or 30 percent under 48E(a)(2)(A)(ii) with the prevailing wage and apprenticeship requirements met; 48E(a)(3)(A) adds 2 or 10 points in an energy community, and 48E(a)(3)(B), applying the rules of 48(a)(12), increases the credit by 2 or 10 points for domestic content. The production credit (IRC 45Y): 45Y(a)(1) makes it the kWh produced and sold times the applicable amount, here `v x E x (1 - deg)^(t-1)` in years 1 to 10, the 10-year period of 45Y(b)(1)(B) ("a facility shall only be treated as a qualified facility during the 10-year period beginning on the date the facility was originally placed in service"), `E` the energy of the credit's own dispatch. Its amount: "0.3 cents" per kWh under 45Y(a)(2)(A); the alternative amount, "1.5 cents", under 45Y(a)(2)(B), for a facility under 1 MW (alternating current), one whose construction began before 60 days after the guidance on 45Y(g)(9) and (g)(10), or one that meets (g)(9) and (g)(10) (prevailing wage and apprenticeship); both "Subject to subsection (g)(7)". These are 1992 dollars: 45Y(c)(1) raises them each calendar year by the inflation adjustment factor, the 0.3 cent amount rounded to the nearest multiple of 0.05 cent and the 1.5 cent amount to the nearest multiple of 0.1 cent, and 45Y(c)(3) defines the factor from the GDP implicit price deflator with 1992 as the base year. The year's adjusted amount, which the IRS publishes, is **not held in this repository**. So the section prices no production credit of its own: it gives the credit at which the two elections are worth the same, which the reader compares with the year's published amount. 45Y(g)(7) (energy community) and 45Y(g)(11) (domestic content) each raise it by 10 percent. A facility takes one of the two credits, not both.
- **Three owners.**
  - *A tax-paying owner* (the page's convention): `tax_t = 0.21 x taxable_t`, negative in a year of loss (the loss offsets the owner's other income), the credit cash in the year it arises.
  - *A project company alone*: a loss is carried forward and offsets at most 80 percent of a later year's taxable income (IRC 172(a)(2)); the tax is never negative; a credit offsets the tax down to the floor of IRC 38(c)(1) (25 percent of the tax above USD 25,000, per kW of the reader's size), oldest first, and lapses 22 years after the year it arose (IRC 39(a)(4)); an investment credit arises at year 0, where there is no tax, and is first used in year 1. What is never used is counted ("credit unused").
  - *The credit sold* (IRC 6418): losses as for the company alone; the credit sold in the year it arises at the price per dollar the address gives (`gq`, 0 to 1; no default, none is held), the proceeds not income (6418(b)); an investment credit still cuts the basis by half (6418(g)(3)). Drawn only when the address gives `gq`.
- **The breakeven production credit** (`breakevenPtc`): the `v` at which the production credit's NPV, at its own dispatch `theta = -v / (1 - tax)`, equals the 30 percent investment credit's at `theta = 0`, by bisection on USD 0 to 200 per MWh to 1e-6. NPV rises with `v` (a larger credit, and a dispatch that can only gain), so there is one root. No IRR is shown where the credit equals the equity paid in (a 40 percent credit on 60 percent debt leaves year 0 at zero).
- **The page's flows as a special case.** With a tax-paying owner, every hour sold and no credit, a 30 percent investment credit or a production credit of USD 25, the flows are `finance.ts`'s `flows` to 1e-9 (`site/scripts/test-generator-election.mjs`).

At the page's defaults (100 MW; solar USD 1,375 per kW, fixed O&M 12.50, 35 years, 0.7 percent degradation; wind USD 2,100, 32.25, 30 years; 60 percent debt at 8 percent over the life; 12 percent; 21 percent), a tax-paying owner, the plant stopping below zero, NPV to equity in USD per kW:

| Grid, fuel | No credit | Investment credit, 30 percent | The production credit that equals it, USD per MWh |
|---|---|---|---|
| ERCOT solar | -511.99 | -131.45 | 27.22 |
| ERCOT wind | -890.69 | -309.51 | 34.12 |
| CAISO solar | -666.38 | -285.84 | 35.97 |
| CAISO wind | -1,028.74 | -447.56 | 43.79 |

- **Read.** Below the breakeven the investment credit is worth more to a tax-paying owner; above it the production credit. CAISO's breakeven is higher than ERCOT's for the same fuel because its fleet makes fewer MWh per kW (solar 2.051 against 2.538, wind 2.417 against 3.016), so each MWh's credit must be larger to equal a credit on the same capital cost; the production credit's dispatch keeps the plant running down to USD -34.46 per MWh at ERCOT solar's breakeven (`27.22 / 0.79`), where the day-ahead hours hold no price that low.
- **A project company alone** has no taxable income in its life at these merchant revenues (the interest and the depreciation exceed the income less O&M in the early years, and the losses carried forward absorb the later ones), so a credit it cannot sell is lost: at ERCOT solar the whole USD 412.50 per kW of a 30 percent credit, and the NPV is the no-credit figure, USD -748.92 per kW after its losses are carried rather than used. This is why the transfer market and tax equity exist; the price of a credit sold is the reader's.
- **Whether a project qualifies** is not on this page. For wind and solar: 45Y(d)(4)(A), added by Pub. L. 119-21 (4 July 2025), reads "This section shall not apply with respect to any applicable facility placed in service after December 31, 2027" (the applicable facility, a wind or solar facility, defined in 45Y(d)(4)(B)), and 48E(e)(4)(A) says the same of qualified property that is part of an applicable facility (48E(e)(4)(C) leaves energy storage out). Those paragraphs hold no exception for a start of construction: it comes from the amendments' effective dates, Pub. L. 119-21 sections 70512 and 70513, under which the amendments apply to facilities whose construction begins after the date 12 months after 4 July 2025. Every 45Y and 48E citation in this section was read on 7 December 2026 at law.cornell.edu/uscode/text/26/45Y and /48E, as amended by Pub. L. 119-21.
- **Not modeled:** state income tax (the state's rate; the battery's module takes one), inflation (the audit's finding 2, a ruling), a contract with negative-price terms, the start-of-construction and placed-in-service dates, the tentative minimum tax, the 3-year credit carryback (it reaches no year of a new company).
- **Checks.** `site/scripts/test-generator-election.mjs` (hand-worked cases in its comments, the page's flows reproduced, the pair file's own check); `site/scripts/test-generator-election-render.mjs` (the page drawn without a build as a visitor, with a cookie that is not the token's digest, and as the internal view: only the last holds the section; the script loader, `site/scripts/alias-loader.mjs`, stands in for `next/headers` with the cookies a script sets, none by default); `tests/test_session14101_generator.py` (a Python mirror of this section on the same file, to 1e-6; the figures above while the file is the one of 30 November 2026; each statutory parameter's section; the internal-view gate).

## Sign-off

Session 463 added this block, which the note lacked (the generator pack's "Against roadmap item 2", session 381: "Samuel's signature, and a block to sign in"). Signing this note accepts, as the tool's rules: the fleet's shape for solar and wind; the battery's day from empty with one cycle and its 86 percent round trip, an upper bound; the peaker's run rule; the 90 percent month (95 for the capture price); the hub chosen pricing everything; Lazard's midpoints as the cost defaults and its financing as the debt; the 12 percent hurdle rate; the decisions of section 13. It leaves open the items of section 10 marked "Open".

- Signed off by:
- Date:
- Items of section 10 ruled, and how:

## Checks

- Session 186: section 11.7.
- `tests/test_session183.py`, `tests/test_session183_replication.py`, `site/scripts/test-seller-hubs.mjs`, `site/scripts/check-seller-face.mjs`; the earlier `tests/test_session51.py`, `test_session107.py`, `test_session145.py`, `test_session162.py`, `site/scripts/check-seller.mjs`, `check-seller-deeper.mjs`, `test-capture.mjs`, `test-hybrid.mjs` and `check-values.mjs`.
## Session 298: the owner's rulings of 18 October 2026 (the chain prompt of 19 October)

- **1a, the CAISO peaker's run rule counts California's allowance.** Where a grid's generators buy allowances, the snapshot carries the carbon cost of the fuel on its hour grid, `co2`, in USD per MMBtu: the settlement price of the latest current auction at or before the hour's local day (CARB, `carb_auction_allowance_prices`, quarterly, USD per tCO2) times 53.06 kg CO2 per MMBtu of natural gas (EPA, 40 CFR part 98, Table C-1). The peaker runs where `price > (Henry Hub + co2) x heat rate + variable O&M` (`site/lib/merchant.ts`, `peakerOver`); a grid with the series is always solved in the browser, so the rule holds at the default heat rate too. The series is written by `warehouse/derived/merchant_revenue.py` (`allowance`, `build_iso`; the monthly table's peaker figures for CAISO take it as well once the data machine reruns the builder) and, for this landing, by the same rule from the table held on the code machine into `site/data/merchant_snapshot.json` (18,288 hours, USD 1.37 to 1.72 per MMBtu). The allowance table is internal: the page shows the figures with the source in the panel's note; no settlement price and no hourly carbon cost is in a download. What moved at the defaults: the CAISO peaker's margin over fuel over the last twelve months (October 2025 to September 2026) from USD 43.19 to 19.66 per kW, its hours run from 2,294 to 624; ERCOT is unchanged (no allowance).
- **4a and 4d:** `check-seller-deeper.mjs` is retired to `site/scripts/_retired/` with the other two, as session 264 did them.
- **5a:** the PPA term's default is the asset's life (`defaultsOf`, `ppa: costs.life`), as built since session 264: nothing moved.
- **6a:** Potomac Economics' 2024 State of the Market Report for ERCOT is a cross-check row (below): the net revenues of a new combustion turbine averaged USD 68 per MWh in 2024 against a cost of new entry of 102 to 106 (page 80, Figure 56); the page counts 21 published figures.
- **7a:** solar's degradation default is the ATB's 0.7 percent a year (`SOLAR_DEG` in `site/lib/seller/finance.ts`; wind and the peaker still hold none). The default solar case's NPV moved from USD -74.16 million to -76.66 million (the row below, and the page's decisions line in its source line).

<a id="cross-checks"></a>

## Cross-checks

Session 196, 11 October 2026. The page's numbers are reproducible from its tables; here they stand beside what others publish, so that a reader sees each gap and its reason. Every published figure was read on 11 October 2026 from the address given, after the host's robots file and terms; no file of theirs is copied, the figure is quoted and the source linked. "Gap" is ours less theirs. A gap is not an error to be closed: most rows compare one modeled plant with a fleet, or a cost with a market's revenue, and the reason says which. Session 463 inserted thirteen rows of session 448's reading of Lazard and the ATB (21 October 2026, `docs/reviews/cross-checks-external.md`) before them, read that day after each host's robots file and terms. The last ten rows are CAISO's (session 257, 13 October 2026): the ten comparisons of section 12.5 that hold a gap, in this table's columns, word for word. They were read on 13 October 2026 by sessions 246 and 253 from the documents themselves, after each host's robots file; for Berkeley Lab's host no terms page was read, which session 253 left for a ruling.

| Our figure | Published figure | Source and date | Gap | Reason |
|---|---|---|---|---|
| Solar in ERCOT, the contract price at which coverage reaches 1.25 times: USD 39.14 per MWh | Levelized cost of energy, utility-scale solar, unsubsidized: USD 38 to 78 per MWh | [Lazard, *Levelized Cost of Energy+*, June 2025](https://www.lazard.com/media/uounhon4/lazards-lcoeplus-june-2025.pdf), LCOE v18.0, page 8 | +1.14 to -38.86: inside the range, at its low end | Ours covers the debt payments 1.25 times and the fixed O&M, on 60 percent debt, over the ERCOT fleet's 2,580 MWh a year per MW, and nothing else. Lazard's cost also returns 12 percent on the equity and pays taxes, over a range of sites and costs |
| Wind in ERCOT, the same contract price: USD 56.85 per MWh | Levelized cost of energy, onshore wind: USD 37 to 86 per MWh | the same | +19.85 to -29.15: inside the range | As above, over the fleet's 3,028 MWh a year per MW |
| A gas peaker, the toll at which coverage reaches 1.25 times: USD 8.34 per kW-month | Levelized cost of energy, gas peaking: USD 149 to 251 per MWh | the same | not stated | Not one unit: ours is a fixed charge for capacity, Lazard's a cost per MWh at its own hours of running and fuel price (USD 3.45 per MMBtu). No hours are assumed here to turn one into the other |
| Capital cost, solar: USD 1,375 per kW | USD 1,490 per kW of AC capacity in 2024 (1,620 in 2023) | [Annual Technology Baseline 2025, utility-scale PV](https://atb.nlr.gov/electricity/2025/utility-scale_pv) | -115, 7.7 percent | Ours is the midpoint of Lazard's 1,150 to 1,600. The ATB's is the modeled price of one 100 MW (DC) tracking plant, stated per kW of AC at 1.32 kW of modules to a kW of inverter |
| Capital cost, wind: USD 2,100 per kW | USD 1,968 per kW, the 2023 market average turbine | [Annual Technology Baseline 2025, land-based wind](https://atb.nlr.gov/electricity/2025/land-based_wind) | +132, 6.7 percent | Ours is the midpoint of Lazard's 1,900 to 2,300, a 2025 report; the ATB's is the market average of 2023 |
| Fixed O&M, solar: USD 12.50 per kW a year | USD 24.66 per kW of AC a year in 2024: 10.88 for the system, 11.41 for property, 2.38 for administration | [Annual Technology Baseline 2025, utility-scale PV](https://atb.nlr.gov/electricity/2025/utility-scale_pv) | -12.16 | Lazard's 11 to 14 is near the ATB's system part alone; the ATB adds land and property costs and administration |
| Fixed O&M, wind: USD 32.25 per kW a year | USD 43 per kW a year, all operating costs | [Annual Technology Baseline 2025, land-based wind](https://atb.nlr.gov/electricity/2025/land-based_wind) | -10.75 | The ATB counts every operating cost as fixed; Lazard's range is 24.50 to 40.00 |
| Degradation, solar: 0.7 percent a year (session 298; none until then) | 0.7 percent a year | [Annual Technology Baseline 2025, utility-scale PV](https://atb.nlr.gov/electricity/2025/utility-scale_pv) | 0 | The owner's ruling 7a of 18 October 2026 (session 298): the page's solar default is the ATB's rate, a yearly cut to revenue (the model itself has no loss of output with age). What moved at the defaults of the default solar case (ERCOT, 100 MW, October 2025 to September 2026, USD 59.85 per kW): NPV from USD -74.16 million to -76.66 million (-741.60 to -766.62 per kW); no IRR either way. Wind and the gas peaker still hold none |
| ERCOT gas peaker, 2024: a margin over fuel of USD 34.01 per MWh run (USD 71.59 per kW-year over 2,105 MWh per MW), the hub's real-time price against Henry Hub at 10.725 MMBtu per MWh and USD 4.25 per MWh of variable O&M (session 298) | the net revenues of a new combustion turbine in ERCOT "averaged only $68 per MWh" in 2024, against a cost of new entry of USD 102 to 106 per MWh | [Potomac Economics, 2024 State of the Market Report for the ERCOT Electricity Markets, June 2025, page 80, "1. Interpreting Single-Year Net Revenues" and Figure 56](https://www.potomaceconomics.com/wp-content/uploads/2025/06/2024-State-of-the-Market-Report.pdf) | -33.99 per MWh | Potomac's net revenue is energy at generation-weighted real-time settlement point prices (gas at Katy or Waha, not Henry Hub) plus ancillary services, for a combustion turbine of its own heat rate that sells in every hour it is profitable; ours is the hub's energy alone on a one-hour rule, with no start cost, no ancillary revenue and the Henry Hub price, so it sits below. Both say the same of 2024: well short of the cost of new entry (the owner's ruling 6a of 18 October 2026) |
| SP15, day-ahead, the peak block, January to September 2026: USD 24.04 per MWh over 166 delivery periods (a day, or two or three days sold as one) (NP15: 34.35 over 73 periods) | USD 23.97, ICE's "SP15 EZ Gen DA LMP Peak" (NP15: 34.58) | [EIA, Wholesale Electricity and Natural Gas Market Data, the 2026 file of ICE hub prices](https://www.eia.gov/electricity/wholesale/) | +0.07 (NP15: -0.23); by month -0.77 to +0.83 (NP15: -2.10 to +1.40) | ICE's index is the volume-weighted price of trades made the day before for the peak block; ours is the mean of the cleared hourly day-ahead price over the same block (hours ending 7 to 22 Pacific, Monday to Saturday, NERC holidays out) on the same delivery days. A traded expectation against the cleared price: SP15's months agree within USD 1, single days differ by about USD 3 |
| New England's internal hub, day-ahead, the peak block, January to September 2026, over 157 delivery days: held: license needed | USD 78.55, ICE's "Nepool MH DA LMP Peak" | [EIA, Wholesale Electricity and Natural Gas Market Data, the 2026 file of ICE hub prices](https://www.eia.gov/electricity/wholesale/) | not given: it would give the price back | The same, with hours ending 8 to 23 Eastern, Monday to Friday. January's cold days were traded above where the day-ahead market cleared |
| Solar defaults: capital USD 1,375 per kW, fixed O&M USD 12.50 per kW a year, life 35 years | Lazard, utility-scale solar PV: total capital cost USD 1,150 to 1,600 per kW; fixed O&M USD 11.00 to 14.00; facility life 35 years | [Lazard, *Levelized Cost of Energy+*, June 2025](https://www.lazard.com/media/uounhon4/lazards-lcoeplus-june-2025.pdf), LCOE v18.0, page 34, read 21 October 2026 (session 448) | 0 at each midpoint (capital +225 to -225; O&M +1.50 to -1.50); life 0 | The page takes the midpoint of each Lazard range; the code cites the report without its page, which is page 34. The ATB recovers capital over 30 years for every technology (its Financial Cases and Methods) |
| Wind defaults: capital USD 2,100 per kW, fixed O&M USD 32.25 per kW a year, life 30 years | Lazard, onshore wind: USD 1,900 to 2,300 per kW; fixed O&M USD 24.50 to 40.00; facility life 30 years | [Lazard, *Levelized Cost of Energy+*, June 2025](https://www.lazard.com/media/uounhon4/lazards-lcoeplus-june-2025.pdf), LCOE v18.0, page 35, read 21 October 2026 (session 448) | 0 at each midpoint (capital +200 to -200; O&M +7.75 to -7.75); life 0 | Midpoints of Lazard's ranges, page 35. The ATB's figures for the same items are in the rows above (USD 1,968 per kW and USD 43 a year) |
| Gas peaker defaults: capital USD 1,300 per kW, fixed O&M USD 13.50 per kW a year, life 30 years | Lazard, gas peaking (new build): USD 1,150 to 1,450 per kW; fixed O&M USD 10.00 to 17.00; facility life 30 years | [Lazard, *Levelized Cost of Energy+*, June 2025](https://www.lazard.com/media/uounhon4/lazards-lcoeplus-june-2025.pdf), LCOE v18.0, page 37, read 21 October 2026 (session 448) | 0 at each midpoint (capital +150 to -150; O&M +3.50 to -3.50); life 0 | Midpoints of Lazard's ranges, page 37. The ATB's figures for a combustion turbine sit in its interactive chart, not in its page's text, and were not read |
| Gas peaker: heat rate 10.725 MMBtu per MWh, variable O&M USD 4.25 per MWh | Lazard, gas peaking: heat rate 10,275 to 11,175 Btu per kWh; variable O&M USD 3.50 to 5.00 per MWh | [Lazard, *Levelized Cost of Energy+*, June 2025](https://www.lazard.com/media/uounhon4/lazards-lcoeplus-june-2025.pdf), LCOE v18.0, page 37, read 21 October 2026 (session 448) | 0 at each midpoint (+0.45 to -0.45 MMBtu; +0.75 to -0.75 USD) | The code's comment calls these Lazard's gas peaking midpoints; page 37 confirms both ranges |
| Gas price: Henry Hub, the 2025 mean over 8,735 hours, USD 3.54 per MMBtu (the peaker's fuel, read hour by hour) | Lazard's gas price for every gas-fired LCOE: USD 3.45 per MMBtu | [Lazard, *Levelized Cost of Energy+*, June 2025](https://www.lazard.com/media/uounhon4/lazards-lcoeplus-june-2025.pdf), LCOE v18.0, page 8 note 3 and page 37, read 21 October 2026 (session 448) | +0.09 | Lazard holds one price for every year of a plant's life; the page reads the price of each hour, so a year's mean is the comparable figure |
| Solar in ERCOT: 2,580 MWh sold per MW over the last twelve months, a capacity factor of 29.5 percent | Lazard's regional capacity factor for solar in ERCOT: 24 percent; utility-scale PV: 20 to 30 percent; ATB: 19.4 percent (class 10) to 31.5 percent (class 1), 2023 | [Lazard, *Levelized Cost of Energy+*, June 2025](https://www.lazard.com/media/uounhon4/lazards-lcoeplus-june-2025.pdf), Cost of Firming Intermittency, page 30, and LCOE v18.0, page 34; [Annual Technology Baseline 2025, utility-scale PV](https://atb.nlr.gov/electricity/2025/utility-scale_pv), read 21 October 2026 (session 448) | +5.5 points against Lazard's ERCOT figure; inside both ranges | Ours is the ERCOT fleet's own output over its installed capacity in EIA-930 (2,580 / 8,760 hours); Lazard's ERCOT figure is its assumed plant in that region. Why the fleet runs higher was not tested here |
| Wind in ERCOT: 3,028 MWh sold per MW over the last twelve months, a capacity factor of 34.6 percent | Lazard's regional capacity factor for wind in ERCOT: 34 percent; onshore wind: 30 to 55 percent; ATB, the 2023 market average turbine: 43 percent | [Lazard, *Levelized Cost of Energy+*, June 2025](https://www.lazard.com/media/uounhon4/lazards-lcoeplus-june-2025.pdf), page 30 and page 35; [Annual Technology Baseline 2025, land-based wind](https://atb.nlr.gov/electricity/2025/land-based_wind), read 21 October 2026 (session 448) | +0.6 points against Lazard's ERCOT figure; -8.4 against the ATB's turbine | The ATB's 43 percent is the 2023 market average turbine, new; the fleet's turbines are of every age. Why they differ was not tested further here |
| CAISO: solar sold 2,075 MWh per MW in 2025 (23.7 percent), wind 3,125 (35.7 percent) | Lazard's regional capacity factors for CAISO: solar 27 percent, wind 33 percent | [Lazard, *Levelized Cost of Energy+*, June 2025](https://www.lazard.com/media/uounhon4/lazards-lcoeplus-june-2025.pdf), Cost of Firming Intermittency, page 30, read 21 October 2026 (session 448) | -3.3 points (solar); +2.7 points (wind) | Ours is the CAISO fleet in 2025 from CAISO's own supply by fuel and EIA-930; Lazard's figures are its assumed plants in that region. Why the fleet differs was not tested here |
| ERCOT gas peaker, 2024: 2,105 MWh per MW under the page's rule, a capacity factor of 24.0 percent (8,784 hours) | Lazard, gas peaking: capacity factor 15 to 10 percent | [Lazard, *Levelized Cost of Energy+*, June 2025](https://www.lazard.com/media/uounhon4/lazards-lcoeplus-june-2025.pdf), LCOE v18.0, page 37, read 21 October 2026 (session 448) | +9.0 to +14.0 points | The page runs the peaker in every hour the price clears its fuel and variable cost, with no start cost, minimum run or outage; a real peaker runs less. The CAISO rows above show the same against CAISO's own study |
| ERCOT gas peaker, the toll at which coverage reaches 1.25 times: USD 8.34 per kW-month | ERCOT's net cost of new entry for a gas peaker, as Lazard quotes it: USD 9.92 per kW-month | [Lazard, *Levelized Cost of Energy+*, June 2025](https://www.lazard.com/media/uounhon4/lazards-lcoeplus-june-2025.pdf), Cost of Firming Intermittency, page 30 note 1, read 21 October 2026 (session 448) | -1.58 | Net CONE is a new peaker's full capital and operating cost less its expected market revenue; our toll pays the debt 1.25 times and the fixed O&M at Lazard's midpoints and leaves equity only the margin above the debt. The two are near because both price a new peaker's fixed cost per kW-month |
| Cost of capital: debt at 8 percent, equity at 12 percent (every asset) | ATB: utility PV and land-based wind, term debt 6.5 percent and after-tax equity returns 8.0 percent; natural gas, 7.5 and 8.5 percent | [Annual Technology Baseline 2025, Financial Cases and Methods](https://atb.nlr.gov/electricity/2025/financial_cases_&_methods), "Financial Assumptions by Technology", read 21 October 2026 (session 448) | +1.5 and +4.0 points (solar, wind); +0.5 and +3.5 points (gas) | The page follows Lazard's LCOE structure, 60 percent debt at 8 percent and equity at 12 percent (page 8); the ATB's rates are after tax and for a project selling under a PPA, the gas plant quasi-merchant |
| Debt coverage target: 1.25 times (the contract price and the toll are solved for it) | ATB debt service coverage: utility PV 1.275, land-based wind 1.375, natural gas 1.45 | [Annual Technology Baseline 2025, Financial Cases and Methods](https://atb.nlr.gov/electricity/2025/financial_cases_&_methods), "Financial Assumptions by Technology", read 21 October 2026 (session 448) | -0.025 (solar); -0.125 (wind); -0.20 (gas) | A higher target raises the contract price at which a lender is paid; the contract price rises by the change in the target times the yearly debt payment, over the energy sold |
| Tax credits: none by default (investment and production credits are inputs, session 353) | ATB 2025: utility-scale PV, investment credit 40 percent (38.4 after transfer); land-based wind, production credit USD 33 per MWh (32.0 after transfer), 2023 to 2029 | [Annual Technology Baseline 2025, Financial Cases and Methods](https://atb.nlr.gov/electricity/2025/financial_cases_&_methods), tax credit table, read 21 October 2026 (session 448) | -40 points (solar); USD -33 per MWh (wind) | No credit is the page's ruled default, and Lazard's comparison figures above are unsubsidized; the ATB's values are what a reader who sets the inputs would look for |
| CAISO: A gas peaker at NP15, 2025, margin over fuel, USD per kW: the page's rule: 41.47, running 42.0 percent of the hours | 3.52 net, running 3.43 percent (a new combustion turbine, 15-minute prices and default energy bids; 4.41 and 3.65 in its two other scenarios) | [CAISO Department of Market Monitoring, *2025 Annual Report on Market Issues and Performance*, June 2026](https://www.caiso.com/documents/2025-annual-report-on-market-issues-and-performance.pdf), section 1.3.2, Tables 1.5 and 1.6, pages 115 and 116; read 13 October 2026 | +37.95 | The page's rule has no cost of carbon. California's allowance on the fuel (0.053165 tonnes per MMBtu at USD 29.89, USD 1.59 per MMBtu) alone takes the page's figure to 10.11 (7.6 percent of the hours). The rest is below |
| CAISO: A gas peaker at NP15, 2025, run their way as far as the model can (heat rate 9.3, variable O&M USD 4.80, the allowance; gas still Henry Hub): 16.32; revenue 83.85, costs 67.53; 15.2 percent | 3.52; revenue 23.25, costs 19.73; 3.43 percent | the same | +12.80 | Their unit pays to start (50 MMBtu of gas and 1.5 MWh each time), runs at least an hour and at no less than half load (where its heat rate is 9,700), and is dispatched on a default energy bid with a 10 percent adder; ours runs any single hour priced a cent above its fuel. Their costs come to USD 65.7 per MWh run, ours to 50.8. Gas is not the reason on average: Henry Hub averaged USD 3.54 per MMBtu over our hours, their PG&E Citygate 3.40 and SoCal Citygate 3.60. Not separated further |
| CAISO: A gas peaker at SP15, 2025, margin over fuel, USD per kW: the page's rule: 30.05, running 34.0 percent of the hours | 0.78 net, running 1.32 percent (a new combustion turbine, 15-minute prices and default energy bids; 1.17 and 0.84 in its two other scenarios) | the same | +29.27 | The page's rule has no cost of carbon. California's allowance on the fuel (0.053165 tonnes per MMBtu at USD 29.89, USD 1.59 per MMBtu) alone takes the page's figure to 6.95 (5.3 percent of the hours). The rest is below |
| CAISO: A gas peaker at SP15, 2025, run their way as far as the model can (heat rate 9.3, variable O&M USD 4.80, the allowance; gas still Henry Hub): 11.27; revenue 57.35, costs 46.09; 10.4 percent | 0.78; revenue 8.99, costs 8.21; 1.32 percent | the same | +10.49 | Their unit pays to start (50 MMBtu of gas and 1.5 MWh each time), runs at least an hour and at no less than half load (where its heat rate is 9,700), and is dispatched on a default energy bid with a 10 percent adder; ours runs any single hour priced a cent above its fuel. Their costs come to USD 71.0 per MWh run, ours to 50.6. Gas is not the reason on average: Henry Hub averaged USD 3.54 per MMBtu over our hours, their PG&E Citygate 3.40 and SoCal Citygate 3.60. Not separated further |
| CAISO: Henry Hub, the 2025 average, USD per MMBtu (the peaker's fuel): 3.54, the mean over the 8,735 hours of 2025 held at SP15 | 3.54 | [the same report](https://www.caiso.com/documents/2025-annual-report-on-market-issues-and-performance.pdf), section 1.2.6, page 94; read 13 October 2026 | -0.001 (3.539 against their two decimals) | The same series by two routes: EIA's daily spot price in `eia_fuel_spot_prices`, carried to each hour, and the market monitor's yearly average in its table of western hubs |
| CAISO: Wind, 2025, the flat average price, USD per MWh: 31.19 at SP15, 37.27 at NP15, 31.72 at ZP26; the plain mean of SP15 and NP15 is 34.23 | 34.21: a flat profile at all power plants, CAISO, 2025 | [Lawrence Berkeley National Laboratory, *Land-Based Wind Energy Technology Update: 2026 Edition*, August 2026, public data file](https://eta-publications.lbl.gov/sites/default/files/2026-08/data_file_land-based_wind_energy_technology_update_2026_edition_public_0.xlsx), sheet "Value Relative to Flat Profile"; read 13 October 2026 | 0.02 for the mean of the two hubs | Two hubs against every plant's node; the equal weight on the two hubs is ours, not theirs. Their dollars are 2025's, as ours |
| CAISO: Wind, 2025, the price the fleet's shape received (energy only): 30.29 at SP15, 35.53 at NP15, 30.96 at ZP26; mean of SP15 and NP15 32.91 | 32.97: the wind profile at all power plants; 31.21 at the wind plants' own nodes; 30.82 after curtailment | the same | -0.06 against the profile at all plants; SP15 is -0.92 against the wind plants' nodes | The model prices the fleet at a hub: it sees their first step (the profile) and not the second and third (the plants' own nodes, curtailment), which take a further 2.15 off in their figures |
| CAISO: Wind, 2025, capture rate: 97.1 percent at SP15, 95.3 at NP15 | 96.4 percent for the profile alone (32.97 over 34.21); 90.1 at the plants' nodes after curtailment | the same | -0.1 points for the mean of the two hubs against the profile alone | The same. Their published value factor, 0.9551, also counts capacity value (USD 26.40 per MWh), which this page does not |
| CAISO: Solar, the breakeven PPA price (NPV zero at 12 percent) and the price for coverage of 1.25: USD 72.58 and 48.68 per MWh, on 2,075 MWh per MW | USD 47.06: LevelTen's CAISO solar index, 2024; USD 27.45: LBNL's sample, West, contracts signed in 2024 (4 plants, 1,153 MW; 2024 dollars, levelized) | [Lawrence Berkeley National Laboratory, *U.S. Utility-Scale Solar, 2025 Data Update*, October 2025, public data file](https://eta-publications.lbl.gov/sites/default/files/2025-10/2025_utility-scale_solar_data_update.xlsx), sheets "LevelTen & Trio 2024 PPA Index" and "Annual Average PPA Price"; read 13 October 2026 | +25.52 and +1.62 against the index | Ours has no tax credit and returns 12 percent to equity on the whole fleet's output, old plants and new; a contract is priced with the credit on a new plant's output. Their two figures are themselves USD 19.61 apart: an index of offers against a sample of signed contracts. At the page's 0.7 percent degradation, with the contract paid on the energy still made (chain 795), ours is 76.49 and the gap +29.43 before tax, 70.23 and +23.17 after federal income tax at 21 percent (the page since chain 795) |
| CAISO: Wind, the breakeven PPA price and the price for coverage of 1.25: USD 79.50 and 55.09 per MWh on 2025's 3,125 MWh per MW (100.31 on the last twelve months' 2,477) | USD 78.2: LevelTen's CAISO wind index, 2025 (2025 dollars) | [Lawrence Berkeley National Laboratory, *Land-Based Wind Energy Technology Update: 2026 Edition*, public data file](https://eta-publications.lbl.gov/sites/default/files/2026-08/data_file_land-based_wind_energy_technology_update_2026_edition_public_0.xlsx), sheet "LevelTen & Trio 2025 PPA Index"; read 13 October 2026 | +1.30 (2025); +22.11 (last twelve months) | As for solar: no tax credit, 12 percent to equity, a fleet's output. The gap on the last twelve months is the energy term of 12.3, not a price. Ours in this row is before tax; after federal income tax at 21 percent, as the page is since chain 795, it is 73.95 (the gap -4.25) and 93.31 (+15.11) |

- A battery among this page's assets: its cross-checks are the battery page's (`battery_earns_algorithm.md`, "Cross-checks").
- Not compared: ERCOT's hubs. EIA's 2026 file holds no ERCOT hub; it holds SP15, NP15, the New England hub, and hubs of two operators this project sends no request to and reads no row of.
