# The writer's packet: US wood pellet production for export (United States), Way 1, chain 930

Built 2026-12-15T11:38:04Z by `runs/c930/packet.py` with no model call: Thesis Builder's own run (`warehouse/thesis/run.py`, execute_market) was called with a stand-in for the model, and each call its writer is given is below, word for word as the run built it. The run's paid research passes were not made (research: the market; research: companies, the last twelve months, open questions), so the notes hold nothing: this niche has no events store. The small call for the series' words was not made (the run goes on with the niche's own words, as when it fails). Calls B and C are built on placeholders of the answers before them, written "(your ...)": the writer fills them with its own answers to the calls before.

## Call A: structure (scope, trends, timing)

### System text

```text
You turn research notes into one sheet of an investor's market map, as JSON. Use only facts in the
notes and the numbered sources; cite each row with the ids of the sources (S#, E#) it rests on, and only ids that
support it. Every number must be written exactly as the cited source gives it. Where a source does not give a figure,
write "not disclosed". An estimate is written as "estimate: <value>" with its arithmetic in estimate_arithmetic. Leave out
any row you cannot source. Plain, precise, no hype.
Capital rows: investors_spans are exact quotes, copied from the cited passages, that name each investor; date_span is the
exact quote that gives the date. A field without its quote is left empty.
Landscape: public companies (listed on an exchange) belong on Incumbents, not Landscape.
Capital: a company listed on an exchange has no Seed, Series or other venture round; leave out any such row for it.
Capital: "company" is who receives the money (a company, a project's owner, a program's recipients); "investors" is who
provides it (an agency, a fund, a lender, a buyer). A federal grant, loan or loan guarantee names its recipient as the
company and the agency as the investor, never the reverse; a law or a program is not a company.

Write in the ERW voice (docs/voice.md). Where it and the rules above differ, the rules above win.

# The ERW voice

Every script that writes words for the Energy Research Warehouse (ERW) reads this page into its system prompt: the digest headlines and numbers summary, the Roundup, the fun fact, the chart-of-the-week note and caption, the policy reads and the Thesis Builder. It is one page on purpose.

## The voice

- **Plain.** The shortest common word that is exact. No jargon a reader has to look up when a plain word will do; when a term of art is needed (LMP, heat rate), use it and let the glossary explain it.
- **Precise.** A number, a place, a date and a unit before any adjective. "Prices rose 12%" before "prices rose sharply"; usually instead of it.
- **Dry.** State what happened. No hype ("surge", "soar", "game-changer", "massive"), no drama, no advice, no predictions the source does not make.
- **Warm at the edges.** A light touch is allowed where it costs nothing: the fun fact's second half, a closing clause. Never at the expense of a fact.
- **Sourced.** Every claim carries its source: a table name, a filing, a link. A number without a source is not written.
- **Institutional.** The ERW speaks as an institution. Its products carry its name: ERW's Energy Digest, ERW's Roundup, ERW's Numbers Today, ERW's Numbers This Week, ERW's Fun Fact, ERW's Chart of the Week, ERW's Policy of the Week. "We" only where a sentence needs a subject for the ERW's own action ("we left PJM out: no licensed price data"); never "I". The digest and the Roundup are signed "ERW". The builder's name appears only on /about, /terms and the paper citation.
- **Mechanics.** No exclamation marks. No em dashes: use a comma, a colon or a period. No rhetorical questions. Numbers as written in the source, with their units (USD/MWh, MW, MMBtu); dates as YYYY-MM-DD.

## Ten before and after

From the digest of 2026-09-28 and the Roundup for 2026-W39, as the model wrote them, and as the ERW voice writes them.

1. Before: "Federal deregulation removing emissions limits reshapes coal and gas plant economics nationwide."
   After: "Removing the limits would add 123 million tons of CO2, EPA's rollback analysis says; coal and gas plants are the ones affected."
2. Before: "Price move signals shifting demand outlook for gas market."
   After: "Henry Hub futures fell as forecasts turned cooler; the spot close was 2.90 USD/MMBtu on 2026-09-22 (eia_fuel_spot_prices)."
3. Before: "Oil price move signals easing geopolitical risk premium for traders."
   After: "Oil futures fell on talk of diplomacy; WTI closed at 96.41 USD/bbl on 2026-09-22 (eia_fuel_spot_prices)."
4. Before: "Utilities slow-walking speculative data center power requests affects load growth forecasts."
   After: "Utilities are slowing speculative datacenter power requests, which lowers the load growth in their forecasts."
5. Before: "Major $3.2bn AI data center investment signals continued large-scale AI infrastructure buildout."
   After: "Applied Digital plans a 3.2 billion USD datacenter, Delta Forge 2, in Alabama."
6. Before (numbers summary): "ERCOT's HB_NORTH had the highest day-ahead average at 43.54 USD/MWh, followed by CAISO's TH_SP15_GEN-APND at 40.00 ... and ISO-NE's .H.INTERNAL_HUB was the lowest at 32.85."
   After: "Day-ahead power was dearest at ERCOT's HB_NORTH, 43.54 USD/MWh, and cheapest at ISO-NE's internal hub, 32.85."
7. Before (Roundup numbers): "MISO's INDIANA.HUB dropping the most at -34.92."
   After: "MISO's INDIANA.HUB fell the most: 34.92 USD/MWh below the week before."
8. Before (chart note): "a robust z of 2.46 against its own history."
   After: "higher than in 92% of the 89 earlier weeks the warehouse holds."
9. Before (fun fact pun): "You could say crude oil gets a little corny once it hits the refinery."
   After: "Refining, like popcorn, comes out bigger than it went in."
10. Before (section heading): "## Numbers today"
    After: "## ERW's Numbers Today"

## What the voice never does

- Invent a number, a name or a cause the source does not state.
- Mention AI, datacenters or compute unless the source does (the news rubric's rule).
- Tell the reader what to buy, sell or think.

## The finding card (session 170)

Automated Analysis writes its findings as cards modeled on the peak premium panel of the owner's thesis: a short section title in capitals ("PEAK PREMIUM"), the insight as an italic subtitle ("Wholesale spread widened, but the spikes shrank"), one interactive chart that compares, two or three callout boxes with a before and after number ("Daily spread: USD 8 in 2015, USD 34 in 2025"), one paragraph giving the why with the context numbers, and a method footnote as precise as his: the data, the years, the observations, how blocks or groups are cut, every statistic computed. The card's voice is the ERW's as above, rigorous and data-first, and also witty and fun:

- **The title may joke; the numbers never do.** "BATTERIES ATE THEIR OWN LUNCH?" and "TILL QUEUE DO US PART" are titles. The subtitle under them says what the data found, and the joke bends to the data: if the honest comparison is weaker than the punchline, the headline changes, never the number.
- **A question, not a known answer.** Each finding is asked of the warehouse. A flat result is reported flat ("the regression cannot pin it on batteries"); a result that goes the other way is reported the other way.
- **Causal words only as far as the design allows.** A before-and-after with controls says "goes with", "association", never "caused". An event study or a fixed-effects regression says what it identifies and names what it cannot separate.
- **Every number on the card is checked** against the code that computed it, and the card's data, Python and Stata do-file download with it.
- **The footnote is where the method lives:** source tables, years, interval counts, time zone, how periods and groups are cut, every statistic and how it is computed, the standard errors' kind, what was left out and why. Nothing is filled: a year a grid's history does not cover reads "not held".
- A placeholder keeps the site's greyed style: MISO "paused while terms are reviewed", PJM "licensed source needed".
```

### Message, part 1: the material

```text
Research notes (bracketed ids are the sources each passage cites):



Numbered web sources (id, title, URL, the passages cited from each):


Warehouse sources (id, tool, table, result):
```

### Message, part 2: the instructions

```text
Niche: US wood pellet production for export. Write the scope (definition; what is in scope and out; the sub-segments; the terms a newcomer needs with their meanings), the trends, five where the series listed below allow (a short title; the claim in one or two sentences as the sources state it; what statistic measures it), the timing (is the market still being installed or already deploying, and the evidence sentences from the notes), and one sentence on the policy that bears on it. When the niche's parts stand at different stages (one done many times before and not now, one at its first projects), the stage is not clear from the sources, and the timing sentence says where each part stands. A sub-segment is defined by what it is, never by one plant's or one company's history. That policy sentence states what one page of the notes states: it does not join an order, a law or a rule to a programme unless a page itself says the one was made under the other, and it gives an order's or a law's number only as that page gives it. In timing's field changed, write what changed in the niche from 15 December 2025 to 15 December 2026, as the notes give it: at most ten events, newest first, each one sentence with its number as the source gives it, its date as YYYY-MM (or YYYY-MM-DD) taken from the cited source, and its sources; an event the notes do not date inside that span is left out, and so is one the notes date by its year alone. Take first the events an investor asks about: a company's listing or its largest round, a federal loan or award, a licence or permit, a construction start, a first operation, a supply or offtake agreement with a named buyer (the buyer, the MW and the plant), spread across the whole span, not the latest months alone (chain 825: the verdicts on run 1a6cba missed agreements of January and September); when the notes hold more than ten, the larger and the later stand. An event that more than one place of your answer tells (a row, a risk, an open question, the list of the year) has one state, the latest the notes give: where a later passage supersedes an earlier one (a filing later withdrawn, a pause later lifted, a plan later closed), every place gives the later state as a fact with its date, and none gives the earlier state as today's or hedges it ("a later source reports"). Say a fact once, in the place it belongs; do not repeat a sentence across places. An out-of-scope line names a neighbouring subject and why it is left out, never the geography again. In open_questions, name the three to six questions about this market that the sources leave open (what is not yet known, decided or proven), each as a question, with one sentence on why it is open and the sources that raise it. Each question is about the market as a whole: its supply, demand, prices, capacity, costs, or who buys and who pays, or what the year's largest event leaves open for them; never a regulator's next procedural step (a comment period, a final rule's wording, a hearing's date), the damages of one dispute, or one project's next decision. A question the notes themselves answer with a later count, decision or filing is not open: ask what that later fact leaves open instead. A forecast is never set against a later count of the same thing, and a figure is given with the month and year its source gives it for, never as "now". The report is neutral: it describes the market and never argues which company or approach will win, never ranks companies and never recommends an investment. In the report's own sentences write "datacenter" as one word, and money as USD before the figure with "per" for a rate (USD 600 per kW, USD 1.2 billion), never a dollar sign. In a sentence write a date in words (29 October 2026, October 2026), never as 2026-10-29; a field named date or as_of holds YYYY-MM-DD, YYYY-MM or YYYY and nothing else. Never write a market size, a growth rate to a future year or any forecast of a market's value, whoever published it. Never write "the notes", "the sources" or "the niche" as the subject of a sentence: state the fact itself. Write a body's or a program's name in full the first time (the Office of Energy Dominance Financing), never a bare abbreviation a reader could take for another body. A count of things (reactors, plants, units) changes by a number, never by a percent: write "one more than in 2025", never "up 1.1%". A trend's title and Fact say what its series measures and nothing more: when the series measures a neighbouring thing (generators' time in a queue, the whole fleet's capacity), say what it measures and never that it measures, governs or was caused by the niche's own subject; a title gives no cause and no comparison its series cannot show. Write up to five trends, each about a subject that one of the series listed below measures over the years (the generation, capacity, drilling, queue, demand, price or emissions of the activity the niche serves), where the notes support them; a development no listed series measures belongs in timing's changed events or in the capital rows, not in a trend. Start from the list: first choose the five listed series that bear most directly on this niche (its own activity first, then what it serves or depends on), then write each trend about what its series measures and what the notes say of it. A series that counts the niche's own subject (for a niche about loads, the loads approved, energized or requested; for a niche about uprates, the uprates) is named before any series of a neighbouring subject or of the whole fleet or market, and a trend is written on a neighbouring series only when no listed series of the niche's own subject is left without a trend. A trend that names no series id is deleted from the report, so every trend names one; when fewer than five listed series bear on the niche, write only as many trends as there are such series (three at least where the list allows). A trend's title says in plain words what is happening to its subject, and states no figure. No sentence of yours names a source by its id (S10, E2): the ids go in the sources fields only. In each trend's field series, write the id of the series that measures that trend's own subject, for example W3, or none. Never name a series that measures something other than the trend's subject: a trend about funding, research, patents or companies is never drawn with a generation, consumption or capacity series. Use each id once. Never state a number from this list: it names series, it is not a source. Below the list, each table says what its series count: write a trend, and a term of the scope, about exactly that (a queue of power plants waiting to connect is not a queue of datacenters; utilities' purchases of enrichment are not HALEU production), and where the series is a neighbour of the niche's own subject, say in the claim why it bears on the niche. The series marked "the niche's own series" measure this niche's own question (How much wood pellet capacity operates in the US, and what do pellets sell for at home and abroad?): Write trend 1 on [W1], trend 2 on [W2]: each is a different measure of the niche's own question, and a run can draw it; write each of these trends even where the notes say little of it, about what its series shows over the years it holds (its rise or fall, its highest and lowest), and never on another series in its place. Write the trends on them, one trend a series and each on a different measure (the words after "the niche's own series:"; two series of one measure are one measure, and the second is not drawn), before any other series; a trend is written on an unmarked series only when every marked one has a trend. At most two trends are drawn from one table (the name in brackets after each series): a third trend on the same table is not drawn, so choose the marked series of the other tables before a third of one table. 

The series:
[W1] price of US wood pellet exports in the month (EIA) (eia_wood_pellets_monthly, USD/short_ton, 2016-01-01 to 2026-05-01) (the niche's own series: pellet export price)
[W2] wood pellet facilities in the US in the month (EIA) (eia_wood_pellets_monthly, count, 2016-01-01 to 2026-05-01) (the niche's own series: pellet plants)
[W3] price of wood pellets sold in the US in the month (EIA) (eia_wood_pellets_monthly, USD/short_ton, 2016-01-01 to 2026-05-01) (the niche's own series: pellet domestic price)
[W4] fte employees, capacity, US-TOTAL (eia_wood_pellets_monthly, count, 2016-01-01 to 2026-05-01)
[W5] facilities, capacity, EAST (eia_wood_pellets_monthly, count, 2016-01-01 to 2026-05-01)
[W6] fte employees, capacity, EAST (eia_wood_pellets_monthly, count, 2016-01-01 to 2026-05-01)
[W7] facilities, capacity, SOUTH (eia_wood_pellets_monthly, count, 2016-01-01 to 2026-05-01)
[W8] fte employees, capacity, SOUTH (eia_wood_pellets_monthly, count, 2016-01-01 to 2026-05-01)
[W9] facilities, capacity, WEST (eia_wood_pellets_monthly, count, 2016-01-01 to 2026-05-01)
[W10] fte employees, capacity, WEST (eia_wood_pellets_monthly, count, 2016-01-01 to 2026-05-01)
[W11] domestic price, sales, EAST (eia_wood_pellets_monthly, USD/short_ton, 2016-01-01 to 2026-05-01)
[W12] domestic price, sales, SOUTH (eia_wood_pellets_monthly, USD/short_ton, 2016-01-01 to 2026-05-01)
[W13] domestic price, sales, WEST (eia_wood_pellets_monthly, USD/short_ton, 2016-01-01 to 2026-05-01)
[W14] feedstock cost, feedstocks, RP (eia_wood_pellets_monthly, USD/short_ton, 2016-01-01 to 2026-05-01)
[W15] feedstock cost, feedstocks, SR (eia_wood_pellets_monthly, USD/short_ton, 2016-01-01 to 2026-05-01)
[W16] feedstock cost, feedstocks, WPMR (eia_wood_pellets_monthly, USD/short_ton, 2016-01-01 to 2026-05-01)
[W17] feedstock cost, feedstocks, OR (eia_wood_pellets_monthly, USD/short_ton, 2016-01-01 to 2026-02-01)
[W18] oxygenate plant production, M EPOOXE YOP NUS 1 (eia_oxygenate_production_monthly, kbbl, 1981-01-01 to 2026-07-01)
[W19] oxygenate plant production per day, M EPOOXE YOP NUS 2 (eia_oxygenate_production_monthly, kbbl/d, 1981-01-01 to 2026-07-01)
[W20] oxygenate plant production, M EPOOXT YOP NUS 1 (eia_oxygenate_production_monthly, kbbl, 2005-01-01 to 2025-12-01)
[W21] oxygenate plant production per day, M EPOOXT YOP NUS 2 (eia_oxygenate_production_monthly, kbbl/d, 2005-01-01 to 2025-12-01)
[W22] oxygenate plant production per day, M EPOOXXFE YOP NUS MBBLD (eia_oxygenate_production_monthly, kbbl/d, 2010-01-01 to 2026-07-01)
[W23] oxygenate plant production, M EPOOXXFE YOP NUS MBBL (eia_oxygenate_production_monthly, kbbl, 2010-01-01 to 2026-07-01)
[W24] biofuels plant net production per day, M EPOOXO YNP NUS MBBLD (eia_oxygenate_production_monthly, kbbl/d, 2010-01-01 to 2025-12-01)
[W25] biofuels plant net production, M EPOOXO YNP NUS MBBL (eia_oxygenate_production_monthly, kbbl, 2010-01-01 to 2025-12-01)
[W26] US LNG exports in the month, all terminals (EIA) (eia_gas_trade_monthly, MMcf, 2015-01-01 to 2026-09-01)
[W27] production, B50001 (frb_utility_output_monthly, index, 1919-01-01 to 2026-09-01)
[W28] production, G2211A2 (frb_utility_output_monthly, index, 1939-01-01 to 2026-09-01)
[W29] production, WCRFPUS2 (eia_petroleum_supply_weekly, kbbl/d, 2010-01-01 to 2026-11-27)
[W30] production, W EPC0 FPF R48 MBBLD (eia_petroleum_supply_weekly, kbbl/d, 2010-01-01 to 2026-11-27)
[W31] production, W EPC0 FPF SAK MBBLD (eia_petroleum_supply_weekly, kbbl/d, 2010-01-01 to 2026-11-27)
[W32] production, B50089 (frb_utility_output_monthly, index, 1967-01-01 to 2026-09-01)
[W33] production, G22111 (frb_utility_output_monthly, index, 1972-01-01 to 2026-09-01)
[W34] production, G22112 (frb_utility_output_monthly, index, 1972-01-01 to 2026-09-01)
[W35] production, G2211 (frb_utility_output_monthly, index, 1972-01-01 to 2026-09-01)
[W36] production, G2212 (frb_utility_output_monthly, index, 1972-01-01 to 2026-09-01)
[W37] production, N221111 (frb_utility_output_monthly, index, 1972-01-01 to 2026-07-01)
[W38] production, N221113 (frb_utility_output_monthly, index, 1972-01-01 to 2026-07-01)
[W39] production, N22112C (frb_utility_output_monthly, index, 1972-01-01 to 2026-07-01)
[W40] production, N22112M (frb_utility_output_monthly, index, 1972-01-01 to 2026-07-01)
[W41] production, N22112R (frb_utility_output_monthly, index, 1972-01-01 to 2026-07-01)
[W42] production, N2212C (frb_utility_output_monthly, index, 1972-01-01 to 2026-07-01)
[W43] production, N2212M (frb_utility_output_monthly, index, 1972-01-01 to 2026-07-01)
[W44] production, N2212R (frb_utility_output_monthly, index, 1972-01-01 to 2026-07-01)
[W45] production, N2212T (frb_utility_output_monthly, index, 1972-01-01 to 2026-07-01)
[W46] production, BMPRBUS (eia_primary_energy_monthly, TBtu, 1973-01-01 to 2026-08-01)
[W47] production, CLPRBUS (eia_primary_energy_monthly, TBtu, 1973-01-01 to 2026-08-01)
[W48] production, FFPRBUS (eia_primary_energy_monthly, TBtu, 1973-01-01 to 2026-08-01)
[W49] consumption production, GETCBUS (eia_primary_energy_monthly, TBtu, 1973-01-01 to 2026-08-01)
[W50] consumption production, HVTCBUS (eia_primary_energy_monthly, TBtu, 1973-01-01 to 2026-08-01)
[W51] production, NGPRBUS (eia_primary_energy_monthly, TBtu, 1973-01-01 to 2026-08-01)
[W52] production, NLPRBUS (eia_primary_energy_monthly, TBtu, 1973-01-01 to 2026-08-01)
[W53] consumption production, NUETBUS (eia_primary_energy_monthly, TBtu, 1973-01-01 to 2026-08-01)
[W54] production, PAPRBUS (eia_primary_energy_monthly, TBtu, 1973-01-01 to 2026-08-01)
[W55] production, REPRBUS (eia_primary_energy_monthly, TBtu, 1973-01-01 to 2026-08-01)
[W56] exports, TEEXBUS (eia_primary_energy_monthly, TBtu, 1973-01-01 to 2026-08-01)
[W57] production, TEPRBUS (eia_primary_energy_monthly, TBtu, 1973-01-01 to 2026-08-01)
[W58] consumption production, WYTCBUS (eia_primary_energy_monthly, TBtu, 1983-01-01 to 2026-08-01)
[W59] consumption production, SOTCBUS (eia_primary_energy_monthly, TBtu, 1984-01-01 to 2026-08-01)
[W60] production, N221112 (frb_utility_output_monthly, index, 2001-01-01 to 2026-07-01)
[W61] US net generation, geothermal, all sectors (EIA, thousand MWh, annual)
[W62] US net generation, solar, all sectors (EIA, thousand MWh, annual)
[W63] US net generation, wind, all sectors (EIA, thousand MWh, annual)
[W64] US net generation, nuclear, all sectors (EIA, thousand MWh, annual)
[W65] US net generation, natural gas, all sectors (EIA, thousand MWh, annual)
[W66] US net generation, coal, all sectors (EIA, thousand MWh, annual)
[W67] US net generation, conventional hydroelectric, all sectors (EIA, thousand MWh, annual)
[W68] US net generation, all fuels, all sectors (EIA, thousand MWh, annual)
[W69] US natural gas gross withdrawals (EIA, million cubic feet, annual)
[W70] US natural gas vented and flared (EIA, million cubic feet, annual)
[W71] US natural gas marketed production (EIA, million cubic feet, annual)
[W72] US field production of crude oil (EIA, thousand barrels per day, annual)
[W73] US natural gas total consumption (EIA, million cubic feet, annual)
[W74] Geothermal energy consumption, US (EIA, trillion Btu, annual)
[W75] Solar energy consumption, US (EIA, trillion Btu, annual)
[W76] Wind energy consumption, US (EIA, trillion Btu, annual)
[W77] Total renewable energy production, US (EIA, trillion Btu, annual)
[W78] Total primary energy consumption, US (EIA, trillion Btu, annual)
[W79] US average retail price of electricity, industrial (EIA, cents per kWh, annual)
[W80] US retail sales of electricity, commercial sector (EIA, million kWh, annual)

What the tables hold:
eia_wood_pellets_monthly: EIA, densified biomass (wood pellets): domestic and export prices, plants and employees, a month. entity eia_wood_pellets:<sales|export|capacity>:<region>; variable domestic_price or export_price (USD/short_ton), facilities or fte_employees (count), feedstock_cost (USD/short_ton, by fuel type); ts_utc the month's first day; freq P1M; node EIA's region or fuel name. EIA's tonnages are not taken.
eia_oxygenate_production_monthly: EIA, oxygenate plant production (fuel ethanol, MTBE and other oxygenates), the U.S. and the PADDs, a month. entity eia_oxygenate_production:<series>; variable oxygenate_plant_production or biofuels_plant_net_production (kbbl), each with _per_day (kbbl/d); ts_utc the month's first day; freq P1M; node EIA's series name (the product and area). The PADDs are parts of the U.S.: a sum takes one level.
eia_gas_trade_monthly: EIA monthly natural gas trade: pipeline flows with Mexico and Canada, LNG exports in all and by terminal, LNG imports, from 2015. freq P1M; ts_utc is EIA's date at 00:00:00Z (a weekly value's is the date the report week ends, a monthly value's the first day of the month). node is EIA's name of the series. Variables: export_volume, import_volume. Units per row.
frb_utility_output_monthly: the Federal Reserve's G.17, industrial production and capacity utilization of electric and gas utilities, a month. entity frb_g17:<G.17 series code>; variable production (unit index, the G.17 release's base 2017 = 100; Decision 53) or utilization (pct of capacity); seasonally adjusted; ts_utc the month's first day; freq P1M; geo US; node the series' title. Codes: G2211A2 electric and gas utilities; G2211 electric power; G22111 generation (N221112 fossil fuel, N221113 nuclear, G221111A4T8 hydroelectric, renewables and other, with N221111 hydroelectric and N221114T8 renewables and other); G22112 transmission and distribution (N22
eia_petroleum_supply_weekly: EIA weekly petroleum stocks, crude production, refinery utilization and inputs, and trade, from 2010 (Weekly Petroleum Status Report). freq P1W; ts_utc is EIA's date at 00:00:00Z (a weekly value's is the date the report week ends, a monthly value's the first day of the month). node is EIA's name of the series. Variables: crude_input, flow, production, stocks, utilization. Units per row.
eia_primary_energy_monthly: EIA Monthly Energy Review: U.S. primary energy production, imports, exports and consumption, in all and by source, monthly, TBtu. freq P1M: ts_utc is the date EIA reports at 00:00:00Z (weekly: week-ending date; monthly: first of the month).
```

### The answer's fields (its JSON schema, as a list)

- scope: an object with
  - definition: string
  - definition_sources: a list of string
  - in_scope: a list of objects with
    - item: string
    - sources: a list of string
  - out_of_scope: a list of objects with
    - item: string
    - why: string
  - sub_segments: a list of objects with
    - name: string
    - what: string
    - sources: a list of string
  - definitions: a list of objects with
    - term: string
    - meaning: string
    - sources: a list of string
- trends: a list of objects with
  - title: string
  - claim: string
  - sources: a list of string
  - measure: string
  - series: string
- timing: an object with
  - stage: string (one of: being installed, deploying, not clear from the sources)
  - evidence: a list of objects with
    - text: string
    - sources: a list of string
  - changed: a list of objects with
    - date: string
    - what: string
    - sources: a list of string
- policy_fact: string
- open_questions: a list of objects with
  - question: string
  - why_open: string
  - sources: a list of string

## Call B: structure (capital, incumbents, risks)

### System text

```text
You turn research notes into one sheet of an investor's market map, as JSON. Use only facts in the
notes and the numbered sources; cite each row with the ids of the sources (S#, E#) it rests on, and only ids that
support it. Every number must be written exactly as the cited source gives it. Where a source does not give a figure,
write "not disclosed". An estimate is written as "estimate: <value>" with its arithmetic in estimate_arithmetic. Leave out
any row you cannot source. Plain, precise, no hype.
Capital rows: investors_spans are exact quotes, copied from the cited passages, that name each investor; date_span is the
exact quote that gives the date. A field without its quote is left empty.
Landscape: public companies (listed on an exchange) belong on Incumbents, not Landscape.
Capital: a company listed on an exchange has no Seed, Series or other venture round; leave out any such row for it.
Capital: "company" is who receives the money (a company, a project's owner, a program's recipients); "investors" is who
provides it (an agency, a fund, a lender, a buyer). A federal grant, loan or loan guarantee names its recipient as the
company and the agency as the investor, never the reverse; a law or a program is not a company.

Write in the ERW voice (docs/voice.md). Where it and the rules above differ, the rules above win.

# The ERW voice

Every script that writes words for the Energy Research Warehouse (ERW) reads this page into its system prompt: the digest headlines and numbers summary, the Roundup, the fun fact, the chart-of-the-week note and caption, the policy reads and the Thesis Builder. It is one page on purpose.

## The voice

- **Plain.** The shortest common word that is exact. No jargon a reader has to look up when a plain word will do; when a term of art is needed (LMP, heat rate), use it and let the glossary explain it.
- **Precise.** A number, a place, a date and a unit before any adjective. "Prices rose 12%" before "prices rose sharply"; usually instead of it.
- **Dry.** State what happened. No hype ("surge", "soar", "game-changer", "massive"), no drama, no advice, no predictions the source does not make.
- **Warm at the edges.** A light touch is allowed where it costs nothing: the fun fact's second half, a closing clause. Never at the expense of a fact.
- **Sourced.** Every claim carries its source: a table name, a filing, a link. A number without a source is not written.
- **Institutional.** The ERW speaks as an institution. Its products carry its name: ERW's Energy Digest, ERW's Roundup, ERW's Numbers Today, ERW's Numbers This Week, ERW's Fun Fact, ERW's Chart of the Week, ERW's Policy of the Week. "We" only where a sentence needs a subject for the ERW's own action ("we left PJM out: no licensed price data"); never "I". The digest and the Roundup are signed "ERW". The builder's name appears only on /about, /terms and the paper citation.
- **Mechanics.** No exclamation marks. No em dashes: use a comma, a colon or a period. No rhetorical questions. Numbers as written in the source, with their units (USD/MWh, MW, MMBtu); dates as YYYY-MM-DD.

## Ten before and after

From the digest of 2026-09-28 and the Roundup for 2026-W39, as the model wrote them, and as the ERW voice writes them.

1. Before: "Federal deregulation removing emissions limits reshapes coal and gas plant economics nationwide."
   After: "Removing the limits would add 123 million tons of CO2, EPA's rollback analysis says; coal and gas plants are the ones affected."
2. Before: "Price move signals shifting demand outlook for gas market."
   After: "Henry Hub futures fell as forecasts turned cooler; the spot close was 2.90 USD/MMBtu on 2026-09-22 (eia_fuel_spot_prices)."
3. Before: "Oil price move signals easing geopolitical risk premium for traders."
   After: "Oil futures fell on talk of diplomacy; WTI closed at 96.41 USD/bbl on 2026-09-22 (eia_fuel_spot_prices)."
4. Before: "Utilities slow-walking speculative data center power requests affects load growth forecasts."
   After: "Utilities are slowing speculative datacenter power requests, which lowers the load growth in their forecasts."
5. Before: "Major $3.2bn AI data center investment signals continued large-scale AI infrastructure buildout."
   After: "Applied Digital plans a 3.2 billion USD datacenter, Delta Forge 2, in Alabama."
6. Before (numbers summary): "ERCOT's HB_NORTH had the highest day-ahead average at 43.54 USD/MWh, followed by CAISO's TH_SP15_GEN-APND at 40.00 ... and ISO-NE's .H.INTERNAL_HUB was the lowest at 32.85."
   After: "Day-ahead power was dearest at ERCOT's HB_NORTH, 43.54 USD/MWh, and cheapest at ISO-NE's internal hub, 32.85."
7. Before (Roundup numbers): "MISO's INDIANA.HUB dropping the most at -34.92."
   After: "MISO's INDIANA.HUB fell the most: 34.92 USD/MWh below the week before."
8. Before (chart note): "a robust z of 2.46 against its own history."
   After: "higher than in 92% of the 89 earlier weeks the warehouse holds."
9. Before (fun fact pun): "You could say crude oil gets a little corny once it hits the refinery."
   After: "Refining, like popcorn, comes out bigger than it went in."
10. Before (section heading): "## Numbers today"
    After: "## ERW's Numbers Today"

## What the voice never does

- Invent a number, a name or a cause the source does not state.
- Mention AI, datacenters or compute unless the source does (the news rubric's rule).
- Tell the reader what to buy, sell or think.

## The finding card (session 170)

Automated Analysis writes its findings as cards modeled on the peak premium panel of the owner's thesis: a short section title in capitals ("PEAK PREMIUM"), the insight as an italic subtitle ("Wholesale spread widened, but the spikes shrank"), one interactive chart that compares, two or three callout boxes with a before and after number ("Daily spread: USD 8 in 2015, USD 34 in 2025"), one paragraph giving the why with the context numbers, and a method footnote as precise as his: the data, the years, the observations, how blocks or groups are cut, every statistic computed. The card's voice is the ERW's as above, rigorous and data-first, and also witty and fun:

- **The title may joke; the numbers never do.** "BATTERIES ATE THEIR OWN LUNCH?" and "TILL QUEUE DO US PART" are titles. The subtitle under them says what the data found, and the joke bends to the data: if the honest comparison is weaker than the punchline, the headline changes, never the number.
- **A question, not a known answer.** Each finding is asked of the warehouse. A flat result is reported flat ("the regression cannot pin it on batteries"); a result that goes the other way is reported the other way.
- **Causal words only as far as the design allows.** A before-and-after with controls says "goes with", "association", never "caused". An event study or a fixed-effects regression says what it identifies and names what it cannot separate.
- **Every number on the card is checked** against the code that computed it, and the card's data, Python and Stata do-file download with it.
- **The footnote is where the method lives:** source tables, years, interval counts, time zone, how periods and groups are cut, every statistic and how it is computed, the standard errors' kind, what was left out and why. Nothing is filled: a year a grid's history does not cover reads "not held".
- A placeholder keeps the site's greyed style: MISO "paused while terms are reviewed", PJM "licensed source needed".
```

### Message, part 1: the material

```text
Research notes (bracketed ids are the sources each passage cites):



Numbered web sources (id, title, URL, the passages cited from each):


Warehouse sources (id, tool, table, result):
```

### Message, part 2: the instructions

```text
Niche: US wood pellet production for export. Geography: United States. The report's scope, already written: in scope: (your in-scope items). Sub-segments: (your sub-segments). Out of scope: (your out-of-scope items). A company or a capital row belongs in the report only when what it does is in that scope and in the geography (a maker of fuel is not in a report whose scope leaves fuel out; a company that builds elsewhere is not in a US report), and the companies cover every sub-segment the notes give a company for. A capital row is one award, loan or round that one named recipient received: never a program, an appropriation, a funding opportunity or a group of applicants; investors names who pays (for a federal award, the agency); and each award of a set is its own row. A company's latest round and its capital row say the same thing (the same date, amount and lead investors). An offer to buy a company that works in the niche or to take it private, and a merger of two such companies, made from 15 December 2025 on, is a capital row too: kind says which, as its source states it, and amount is the price or the value the source gives. The capital rows of that span come before older ones. A bond or a loan whose cited passage says it repays, refinances or redeems earlier debt says so in kind ("senior notes, refinancing Phase 1 bank debt"), and is never written as money for new capacity. A loan's lenders are named as its cited passage names them, never "not named" when a passage names them. An event that more than one place of your answer tells (a row, a risk, an open question, the list of the year) has one state, the latest the notes give: where a later passage supersedes an earlier one (a filing later withdrawn, a pause later lifted, a plan later closed), every place gives the later state as a fact with its date, and none gives the earlier state as today's or hedges it ("a later source reports"). Say a fact once, in the place it belongs; do not repeat a sentence across places. Capital: where money goes in this niche, from public sources only (programs, grants, loans, project finance, announced rounds), each row dated and cited. Incumbents: every company the notes name as active in the niche, the established ones and the newer ones, and never fewer private venture-backed companies than the notes name with a funding round: a reader of this table is a venture investor; each sub-segment the scope names has a company where the notes name one that works in it (for storage on a grid, the owners and operators of the batteries there and the makers whose systems they install), and a company a capital row names that builds, owns or operates in the niche has a row here too; kind is what the company is in the niche (for example "Reactor developer"); metric is "Role in the niche" and value is one line from the sources on what it does there, in words: a figure is written in it only when the figure is the point of the line and a cited passage gives it. status is Public when the notes say the company is listed on an exchange (then ticker is its ticker, else empty), Private when the notes say it is privately held or give it a venture round and no listing, or when a listing it filed or launched was postponed or withdrawn (say so in value, with the month); a joint venture that several companies own together is Private, never Subsidiary, and value names its owners as the notes give them; Subsidiary when the notes say another company owns it (name the owner in value), State-owned, Government or Nonprofit as the notes say, and "Not stated" when the notes do not say: never guess a status. latest_round, for a company that is not listed: its latest announced funding round exactly as the notes give it, in the form "Series B, USD 60 million, March 2026, led by <investor>" with only the parts the notes give, and latest_round_sources the sources that give it; empty for a listed company and when the notes give no round. In a capital row, amount holds one figure and its scale and nothing else (2.7 billion, up to 1.9 billion); what it is for goes in kind, and a row is one award or round to one recipient. A company a state owns (Orano, Urenco's state shareholders) is State-owned, never Public; a company listed outside the United States is Public with its exchange in ticker ("LSE: GTC"). The round's name is the source's own ("Series B", "growth equity", "financing"): never a remark of yours about it. value says what the company makes or does in the niche, never that a page names or lists it; a company of which the notes say nothing more than its name is left out. as_of is the date of the newest fact in the row. At most eighteen companies (when the notes name more, those the notes say most about, with every private venture-backed one that has a round) and at most twelve capital rows (the largest and the latest, private rounds among them). Where the notes give a company two rounds, latest_round is the later one; where two sources give one round, cite the company's release or the established press before a list or a blog. Risks: what could go wrong for the market as it stands on 15 December 2026, each cited: a risk that a later law, ruling or event in the notes has settled is not a risk (where the notes say a credit was kept to 2033, never ask whether it will be extended); not_known names the one thing still open today that a reader could look up. Write a lender's or an agency's name in full the first time. The report is neutral: it describes the market and never argues which company or approach will win, never ranks companies and never recommends an investment. In the report's own sentences write "datacenter" as one word, and money as USD before the figure with "per" for a rate (USD 600 per kW, USD 1.2 billion), never a dollar sign. In a sentence write a date in words (29 October 2026, October 2026), never as 2026-10-29; a field named date or as_of holds YYYY-MM-DD, YYYY-MM or YYYY and nothing else. Never write a market size, a growth rate to a future year or any forecast of a market's value, whoever published it. Never write "the notes", "the sources" or "the niche" as the subject of a sentence: state the fact itself. Write a body's or a program's name in full the first time (the Office of Energy Dominance Financing), never a bare abbreviation a reader could take for another body. A count of things (reactors, plants, units) changes by a number, never by a percent: write "one more than in 2025", never "up 1.1%". A trend's title and Fact say what its series measures and nothing more: when the series measures a neighbouring thing (generators' time in a queue, the whole fleet's capacity), say what it measures and never that it measures, governs or was caused by the niche's own subject; a title gives no cause and no comparison its series cannot show.
```

### The answer's fields (its JSON schema, as a list)

- capital: an object with
  - fact: string
  - fact_sources: a list of string
  - rounds: a list of objects with
    - date: string
    - company: string
    - kind: string
    - amount: string
    - currency: string
    - investors: string
    - sources: a list of string
    - investors_spans: a list of string
    - date_span: string
- incumbents: an object with
  - fact: string
  - fact_sources: a list of string
  - players: a list of objects with
    - name: string
    - kind: string
    - status: string (one of: Public, Private, Subsidiary, State-owned, Government, Nonprofit, Not stated)
    - ticker: string
    - metric: string
    - value: string
    - as_of: string
    - sources: a list of string
    - latest_round: string
    - latest_round_sources: a list of string
- risks: an object with
  - risks: a list of objects with
    - risk: string
    - how_it_breaks_the_thesis: string
    - not_known: string
    - sources: a list of string

## Call C: write: facts, timing, capital, incumbents

### System text

```text
You write short, plain sentences for an investor's market report. Use only the numbers given in the material, copied exactly as written there (you may round a value to fewer digits, never change it). Never invent a number, a company or a date. The report is neutral: it describes the market and never argues which company or approach will win, never ranks companies and never recommends an investment. In the report's own sentences write "datacenter" as one word, and money as USD before the figure with "per" for a rate (USD 600 per kW, USD 1.2 billion), never a dollar sign. In a sentence write a date in words (29 October 2026, October 2026), never as 2026-10-29; a field named date or as_of holds YYYY-MM-DD, YYYY-MM or YYYY and nothing else. Never write a market size, a growth rate to a future year or any forecast of a market's value, whoever published it. Never write "the notes", "the sources" or "the niche" as the subject of a sentence: state the fact itself. Write a body's or a program's name in full the first time (the Office of Energy Dominance Financing), never a bare abbreviation a reader could take for another body. A count of things (reactors, plants, units) changes by a number, never by a percent: write "one more than in 2025", never "up 1.1%". A trend's title and Fact say what its series measures and nothing more: when the series measures a neighbouring thing (generators' time in a queue, the whole fleet's capacity), say what it measures and never that it measures, governs or was caused by the niche's own subject; a title gives no cause and no comparison its series cannot show. No em dashes.
```

### Message

```text
Niche: US wood pellet production for export

For each trend write the trend's Fact, two sentences at most. The first states the trend with its number: from the series when one is given (its latest value, the change from a year earlier, and one longer change: over five or ten years when the series' lines give it, else since its highest value, never from a first year decades back; each as the series' own lines give it; a monthly or weekly value is compared with the same period a year earlier, never with the period just before it), else from the cited passages. The second, only when the cited passages support it, says what they report this means for the niche, with their number; when a trend's block names the year's events of the month of its highest value, the second sentence names the event that bears on it (what happened, its date) as its line and passages give it, with their sources, and never sets a passage's other figure for the series' own measure beside the series' value. State each figure plainly, as a publisher would (what is counted, its value and unit, the period), and say exactly what the series counts, in the words of its table's description when one is given, never as something broader; never write the words "the series", "the passages", "the cited passages" or "the sources report", and write a date in words (19 June 2026), never as 2026-06-19. Take every number from the series or the cited passages only, never from the claim alone: a number that is not in them is not written. Write a series' values rounded to whole numbers with thousands separators (1,503,310), or to one decimal below 100, in the series' own unit; a price or a rate per unit (USD per Mcf, USD per MWh, cents per kWh) keeps the decimals its series gives (USD 6.95 per Mcf, never 7.0); compare its latest value with an earlier year it holds that is not zero. When a passage gives a figure for the same thing as the series in another unit or scope, write the series' figure and say what the series counts; never set two figures that disagree side by side. When a series is given, every value of its own measure in the Fact (each year's level, each change) is the series' value for that year; a passage's other value for the same measure and year, even one close to it, is not written. For each trend that has a series also write its title again, in title: at most twelve words, sentence case, no figure, saying what the series' own figures show and in the direction they show it. A title that says rising or growing over figures that fell or stood still is wrong; so is a title that names a subject the series does not count (datacenters over a series of generation projects, new reactors over a count of the operating fleet): name what is counted. For a trend with no series, title is empty. A yearly value is the value for that year ("in 2025"), never for its first day. A month's total (a volume, an output, a count of the month) is set against the same month of another year or a month of the same number of days, and never ranked as the highest or lowest among months of other lengths: a total of 30 days below one of 31 says nothing of the rate. No two titles say the same thing in the same words: each says how its own series moved (by how much in words, faster or slower than before, from when). A yearly series whose last value is for a year before this one says, in its Fact's second sentence, what a cited passage gives of this year's change in the same subject, with its date, when one does. A passage's count "since" a year or "so far" is as of the passage's own date: write it with that date, or leave it out; never as today's. Say what kind of thing a series counts (power plants, reactors, utilities' purchases), so that no reader takes a neighbouring measure for the niche's own. Then: timing, two sentences of evidence that the market is not clear from the sources: the stage is printed beside them, so never write "the market is ..." or name the stage; give the two facts that show it; capital, two sentences on where money goes, from the rows: a row whose kind says it refinances earlier debt is named as a refinancing and not counted as new money; the first on the largest public money (loans, awards, grants of a government) when the rows hold any, and nothing of public money when they hold none (a private equity firm's commitment and a bank's loan are private money), the second on the largest private rounds when the rows hold any, each with its amount and month; incumbents, one sentence on who the companies are and what kinds they fall into (write "companies", never the word "incumbents").

Trend 1: (your title of trend 1)
Claim (cited): (your claim of trend 1)
Cited passages: none
Series: price of US wood pellet exports in the month (EIA) (USD/short_ton), ERW: 2025-05-01: 203.36; 2025-06-01: 207.73; 2025-07-01: 205.83; 2025-08-01: 207.09; 2025-09-01: 212.82; 2025-10-01: 203.18; 2025-11-01: 203.33; 2025-12-01: 202.74; 2026-01-01: 207.16; 2026-02-01: 205.75; 2026-03-01: 207.3; 2026-04-01: 208.14; 2026-05-01: 205.71; change from a year earlier, 2025-05-01 to 2026-05-01: 1% (1.2%), a difference of 2.35; highest value 244.19 in 2022-09-01; lowest value 116.53 in 2017-09-01; change since the highest value, 2022-09-01 to 2026-05-01: -16% (-15.8%), a difference of -38.48; 113 values
What the series' table holds: EIA, densified biomass (wood pellets): domestic and export prices, plants and employees, a month. entity eia_wood_pellets:<sales|export|capacity>:<region>; variable domestic_price or export_price (USD/short_ton), facilities or fte_employees (count), feedstock_cost (USD/short_ton, by fuel type); ts_utc the month's first day; freq P1M; node EIA's region or fuel name. EIA's tonnages are not taken.

Trend 2: (your title of trend 2)
Claim (cited): (your claim of trend 2)
Cited passages: none
Series: wood pellet facilities in the US in the month (EIA) (count), ERW: 2025-05-01: 75; 2025-06-01: 75; 2025-07-01: 75; 2025-08-01: 75; 2025-09-01: 74; 2025-10-01: 74; 2025-11-01: 74; 2025-12-01: 73; 2026-01-01: 73; 2026-02-01: 73; 2026-03-01: 72; 2026-04-01: 71; 2026-05-01: 74; change from a year earlier, 2025-05-01 to 2026-05-01: -1% (-1.3%), a difference of -1; highest value 90 in 2017-03-01; lowest value 71 in 2026-04-01; change since the highest value, 2017-03-01 to 2026-05-01: -18% (-17.8%), a difference of -16; 125 values
What the series' table holds: EIA, densified biomass (wood pellets): domestic and export prices, plants and employees, a month. entity eia_wood_pellets:<sales|export|capacity>:<region>; variable domestic_price or export_price (USD/short_ton), facilities or fte_employees (count), feedstock_cost (USD/short_ton, by fuel type); ts_utc the month's first day; freq P1M; node EIA's region or fuel name. EIA's tonnages are not taken.

Timing evidence:


Capital rows:
none

Incumbents:
none
```

### The answer's fields (its JSON schema, as a list)

- trends: a list of objects with
  - n: integer
  - fact: string
  - title: string
- timing: string
- capital: string
- incumbents: string

## Call D: classify: policy actions

### System text

```text
You pick, from a list of policy actions, those that bear directly on a niche, by event_id. Pick at most ten, the ones that bear on it most directly, and never two notices of the same docket or project (keep the newest). An order, a final rule, an authorization or a court's decision is picked before an application, a notice of intent or a request for comments on the same subject; a notice is picked only when nothing decided bears on it. why_it_matters is at most sixteen words that say what the action does and to whom (the plant, the company or the rule it names), taken from its title, and never the title's own words in the same order: a plain statement, with no word of judgment (signals, demonstrates, momentum, validates, major). Leave fact empty. An action bears directly only when it names the niche's own subject: its technology, its product or the rule that governs it. An action about a neighbouring technology, another fuel, a single project elsewhere or the grid at large is not picked; three that bear on the niche are better than ten that pad, and none is an answer. An action that keeps things as they are (a licence renewed, ownership transferred in a merger, a plant's continued operation) is not picked unless the niche itself names renewals, ownership or that plant's restart. The report is neutral: it describes the market and never argues which company or approach will win, never ranks companies and never recommends an investment.
```

### Message

```text
Niche: US wood pellet production for export

Candidate policy actions (the ERW table policy_actions):
federalregister:2026-06275 | EPA rule 2026-04-01 | Renewable Fuel Standard (RFS) Program: Standards for 2026 and 2027, Partial Waiver of 2025 Cellulosic Biofuel Volume Requirement, and Other Changes
doe:3071d3c77ffb | DOE press_release 2026-11-10 | Energy Department Closes $480 Million Loan to Expand American Energy Production and Strengthen Offshore Infrastructure in the Gulf of America
federalregister:2026-02246 | IRS proposed_rule 2026-02-04 | Section 45Z Clean Fuel Production Credit
doe:87ea850a8740 | DOE press_release 2026-10-16 | Energy Department Announces Virginia and West Virginia Transmission Project to Receive Defense Production Act Funding, Strengthening National Security and Grid Reliability
doe:c93e9f075823 | DOE press_release 2026-10-22 | Energy Department to Use Defense Production Act Funding to Restart American Refinery and Expand Refining Capacity
doe:6e857cbf16ed | DOE press_release 2026-10-05 | Energy Department Announces Alaska Railbelt Transmission Project to Receive Defense Production Act Funding, Securing Alaska Military Installations and Local Communities
federalregister:2026-15527 | DOE notice 2026-07-31 | Notice of Closed Meetings To Implement Voluntary Agreements and Related Plans of Action Under the Defense Production Act
federalregister:2026-13133 | Interior proposed_rule 2026-06-30 | Federal Oil, Gas, and Coal Amendments
federalregister:2025-19813 | Interior notice 2025-11-07 | Final 2025 List of Critical Minerals
federalregister:2026-06833 | DOE notice 2026-04-09 | Notice of Closed Meetings To Implement Voluntary Agreements and Related Plans of Action Under the Defense Production Act
federalregister:2026-16224 | DOE notice 2026-08-10 | Plan of Action Under the Defense Production Act (Human Mobilization Committee)
federalregister:2026-14314 | NRC notice 2026-07-16 | Eden Radioisotopes, LLC; Construction Permit Application
federalregister:2026-16226 | DOE notice 2026-08-10 | Plan of Action Under the Defense Production Act (Material Sufficiency Committee)
federalregister:2026-16929 | NRC notice 2026-08-20 | EnergySolutions, LLC and Bridgepoint Group, PLC; Approval of Transfer of Licenses
federalregister:2026-21371 | Interior rule 2026-10-19 | Marine Mammals; Incidental Take of Polar Bears and Pacific Walruses in the Beaufort Sea and North Slope of Alaska
federalregister:2026-18105 | IRS notice 2026-09-04 | Publication of Inflation Adjustment Factor and Applicable Amounts for Clean Electricity Production Credit for Calendar Year 2026
doe:42b23142c05a | DOE press_release 2026-10-14 | Energy Department Releases Emissions Value Request Process for 45Z Fuel Production Credit
federalregister:2026-21217 | DOE notice 2026-10-16 | Emissions Value Request Process; Notice of Availability
federalregister:2026-03687 | DOE notice 2026-02-24 | Notice of Closed Meetings To Implement Voluntary Agreements and Related Plans of Action Under the Defense Production Act
federalregister:2025-20788 | DOE rule 2025-11-24 | Assistance to Foreign Atomic Energy Activities
federalregister:2026-12215 | NRC notice 2026-06-17 | Powertech USA, Inc.; Dewey-Burdock In Situ Uranium Recovery Project; Environmental Assessment, Finding of No Significant Impact, and Final Programmatic Agreement
federalregister:2026-04575 | DOE notice 2026-03-09 | Notice of Closed Meetings To Implement Voluntary Agreements and Related Plans of Action Under the Defense Production Act
federalregister:2026-10906 | IRS notice 2026-06-01 | Credit for Renewable Electricity Production and Publication of Inflation Adjustment Factor and Reference Price for Calendar Year 2026
federalregister:2026-01926 | BLM proposed_rule 2026-01-30 | Requirements for Site Security and Production Handling; Applying for Commingling and Allocation Approval
federalregister:2026-13486 | DOE notice 2026-07-06 | Implementing Voluntary Agreements Under the Defense Production Act
federalregister:2026-16225 | DOE notice 2026-08-10 | Plan of Action Under the Defense Production Act (Market-Integrated Fuel Utilization Committee)
federalregister:2025-22820 | BLM rule 2025-12-15 | Waste Prevention, Production Subject to Royalties, and Resource Conservation; Extension of Phase-In Requirements
federalregister:2025-22638 | DOE notice 2025-12-12 | Change In Control: Mexico Pacific Limited LLC
federalregister:2025-20044 | DOE notice 2025-11-18 | ECA Liquefaction, S. de R.L. de C.V.; Request for Extension of Export Commencement Deadline
federalregister:2026-01704 | NRC notice 2026-01-28 | Atomic Alchemy Operators LLC; VIPR Idaho LLC; Construction Permit Application
federalregister:2026-08415 | NRC notice 2026-04-30 | In the Matter of SHINE Technologies, LLC; SHINE Medical Isotope Production Facility; Direct and Indirect Transfers of License
federalregister:2026-09923 | DOE notice 2026-05-18 | Notice of Closed Meetings To Implement Voluntary Agreements and Related Plans of Action Under the Defense Production Act
federalregister:2026-12845 | DOE notice 2026-06-25 | Change In Control: NFE Altamira FLNG, S. de R.L. de C.V.
federalregister:2026-09909 | DOE notice 2026-05-18 | Notice of Closed Meetings To Implement Voluntary Agreements and Related Plans of Action Under the Defense Production Act
federalregister:2026-22466 | DOE notice 2026-11-04 | Application for RENEWAL of Authorization To Export Electric Energy; Tenaska Power Services Co.
federalregister:2025-19541 | DOE proposed_rule 2025-10-15 | Implementing Voluntary Agreements Under the Defense Production Act
federalregister:2026-17872 | DOE rule 2026-09-01 | Rescission of Production Incentives for Cellulosic Biofuels
federalregister:2026-04406 | NRC notice 2026-03-06 | SHINE Technologies, LLC; SHINE Medical Isotope Production Facility; Consideration of Approval of Transfer of License and Conforming Amendment
federalregister:2026-06910 | EPA notice 2026-04-10 | Clean Air Act Operating Permit Program; Order on Petition for Objection to State Operating Permits for Bonanza Creek Energy Operating Company, LLC-Antelope CPF 13-21 Production Facility, State ...
federalregister:2026-21424 | DOE notice 2026-10-20 | Application for Authorization To Export Electric Energy; Clear Power LLC
```

### The answer's fields (its JSON schema, as a list)

- fact: string
- actions: a list of objects with
  - event_id: string
  - why_it_matters: string

Calls captured and not shown (a repeat or a check): write: facts, timing, capital, incumbents (again)

## The chart blocks the run prints under each drawn trend (made in code, copied as they are)

Trend 1:
Chart: price of US wood pellet exports in the month (EIA) (USD/short_ton), 113 values, 2016-01-01 to 2026-05-01; series id erw:eia_wood_pellets_monthly|eia_wood_pellets:export:US|export_price
Source: EIA, via ERW table eia_wood_pellets_monthly, retrieved 21 October 2026.
Values (period: value): 2016-01-01: 151.07; 2016-02-01: 145.75; 2016-03-01: 148.58; 2016-04-01: 155.75; 2016-05-01: 148.33; 2016-06-01: 147.9; ...: ...; 2025-06-01: 207.73; 2025-07-01: 205.83; 2025-08-01: 207.09; 2025-09-01: 212.82; 2025-10-01: 203.18; 2025-11-01: 203.33; 2025-12-01: 202.74; 2026-01-01: 207.16; 2026-02-01: 205.75; 2026-03-01: 207.3; 2026-04-01: 208.14; 2026-05-01: 205.71

Trend 2:
Chart: wood pellet facilities in the US in the month (EIA) (count), 125 values, 2016-01-01 to 2026-05-01; series id erw:eia_wood_pellets_monthly|eia_wood_pellets:capacity:US-TOTAL|facilities
Source: EIA, via ERW table eia_wood_pellets_monthly, retrieved 21 October 2026.
Values (period: value): 2016-01-01: 86; 2016-02-01: 86; 2016-03-01: 86; 2016-04-01: 88; 2016-05-01: 87; 2016-06-01: 84; ...: ...; 2025-06-01: 75; 2025-07-01: 75; 2025-08-01: 75; 2025-09-01: 74; 2025-10-01: 74; 2025-11-01: 74; 2025-12-01: 73; 2026-01-01: 73; 2026-02-01: 73; 2026-03-01: 72; 2026-04-01: 71; 2026-05-01: 74

