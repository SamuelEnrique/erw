# Window 1 (chain 820): carbon on the battery decision, Decisions, and Texas by place and hour

Desktop window 1, sessions 15000 on, 10 December 2026. Everything here is in the internal view only. Open it first at `/internal/open`; no reviewer path reaches any of it.

## Where to click

1. **CO2 on the battery decision.** `/cost-of-power/battery` (internal view): "Is it worth building?". The scenarios table has a row "CO2 avoided, last twelve months", for A, B and B less A. The hover on "CO2 method" says the rate is the grid's average, not its marginal. Change scenario B's round trip or cycles and B's tons move.
2. **Record this comparison.** On the same tab, under the table. It keeps A and B, as set, in this browser only. Then follow "Decisions".
3. **Decisions.** `/internal/decisions`, also listed on `/internal/pages`, the new internal index. It shows the three worked records, then any you made in this browser, and a count. "Copy the citation line" copies a record in one line.
4. **Texas by zone and hour.** `/curtailment` with Texas chosen (internal view): the section "Texas by zone and hour (internal view)". Three tables: by zone, by month for all of ERCOT, by hour of the day and zone.
5. **CO2 on the generator tab.** `/cost-of-power/seller` with solar or wind (internal view): "Is it worth building?" has a row "CO2 of its output, last twelve months". It is the same for A and B, which differ in money, not output.

## The three worked records (built from real rows, nothing typed)

Built 10 December 2026 by `warehouse/derived/decision_records.py` into `site/data/decisions/worked.json`. Figures for your read: modeled, not savings, and no record says which option is better.

1. **A 100 MW, 2-hour battery at two Texas places, after tax** (November 2025 to October 2026, foresight dispatch, 30 percent credit, 12 percent hurdle):
   - A, HB_WEST: NPV after tax USD -2,675,429; revenue USD 6,450,584 in the year; IRR 9.63 percent; 637.23 t CO2 avoided (4 days left out).
   - B, HB_HOUSTON: NPV USD -7,196,025; revenue USD 5,560,661; IRR 5.10 percent; 500.89 t.
   - B less A: USD -4,520,597 and -136.34 t.
2. **A 300 MW flat load in Texas against California** (November 2025 to October 2026, the hub's real-time price, the grid's average rate):
   - A, ERCOT LZ_NORTH: USD 89,539,548 (USD 34.07 per MWh); 790,891 t (96 hours missing). Wait: not measured here; the measured figures held are stated beside it.
   - B, CAISO SP15: USD 78,066,879 (USD 29.71 per MWh); 350,865 t (312 hours missing). Wait: not held.
3. **A 50 MW flexible load in California in the curtailment hours against the same energy flat** (January to November 2026):
   - A, in the 3,078 hours used of 3,180 with at least 50 MWh curtailed: 153,900 MWh, USD 2,070,725 (USD 13.46 per MWh), 11,731.6 t (76.2 kg per MWh).
   - B, the same energy flat at 19.1991 MW: USD 4,461,256 (USD 28.99 per MWh), 19,789.6 t (128.6 kg per MWh).

## The hand checks

- A lender's read of the after-tax model, one project and one year by hand: equal to the cent ([aftertax_read.md](aftertax_read.md)).
- One day of battery CO2 by hand (20 August 2026): 48.318 kg per MW, as the builder has it (`docs/methods/battery_carbon.md`).
- The replication: Python gives 45.0214 t per MW for the default case. The Stata do-file is written and was not run (no Stata on this machine).
- Against a published study: WattTime, November 2025 (BESS 3, Victorville). Its figure has the same sign as the ERW's at the marginal rate and the opposite sign at the average rate. The two reasons are written in the method note.

- The generator tab's tons: the builder refuses unless each month's output per MW equals the page's own snapshot; the output-weighted rate times the energy gives the tons (ERCOT solar 246.1118 kg per MWh times 2,521.6303 MWh is 620.60 t per MW). Each fleet's rate lies below its grid's plain mean over the same months (ERCOT 304.3, CAISO 138.4 kg per MWh).
- Texas curtailment, one day again from its zip (27 August 2026): wind 1,946.4 MWh dispatched below a limit of 185,411.7 MWh, solar 2,508.5 MWh below 295,813.6 MWh, equal to the stored day file; a test repeats it on this machine. All 208 day files hold only their own operating day.
- Texas curtailment against a published figure: none covers February to August 2026, so the 10 percent check cannot be run and the table stays internal. Its shares (wind 4.8, solar 6.1 percent of the limit) fall inside S&P Global's 2020 to 2025 ranges, as quoted (wind 4.0 to 4.9, solar 5.4 to 8.0 percent of uncurtailed output), a different measure.

## What did not get done

- California curtailment by place: CAISO's reports carry the ISO's totals only, with no place.
- Texas curtailment for 2025 and from September 2026: not on this machine (question 1).
- The Stata replication was not run (no Stata on this machine).

## Questions (yes or no; each has a default that holds after 24 hours)

1. Pull ERCOT's 60-day SCED disclosure from September 2026 onward (new requests, about 1.6 GB a month)? Default: no.
2. Make the Texas zones table public, though no published figure covers its months? Default: no, it stays internal.
