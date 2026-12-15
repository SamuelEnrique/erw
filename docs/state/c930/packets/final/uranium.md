# The writer's packet: Uranium and enrichment for US reactors (United States), Way 1, chain 930

Built 2026-12-15T19:36:53Z by `runs/c930/packet.py` with no model call: Thesis Builder's own run (`warehouse/thesis/run.py`, execute_market) was called with a stand-in for the model, and each call its writer is given is below, word for word as the run built it. The run's paid research passes were not made (research: the market; research: companies, the last twelve months, open questions), so the notes hold nothing: this niche has no events store. The small call for the series' words was not made (the run goes on with the niche's own words, as when it fails). Calls B and C are built on placeholders of the answers before them, written "(your ...)": the writer fills them with its own answers to the calls before.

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
Niche: Uranium and enrichment for US reactors. Write the scope (definition; what is in scope and out; the sub-segments; the terms a newcomer needs with their meanings), the trends, five where the series listed below allow (a short title; the claim in one or two sentences as the sources state it; what statistic measures it), the timing (is the market still being installed or already deploying, and the evidence sentences from the notes), and one sentence on the policy that bears on it. When the niche's parts stand at different stages (one done many times before and not now, one at its first projects), the stage is that its parts stand at different stages, and the timing sentence says where each part stands. A sub-segment is defined by what it is, never by one plant's or one company's history. What is out of scope never takes out a step that a trend's measure counts (a wait from request to operation counts the permits and the building). The timing sentence never says that a thing happened in every year a series runs: it says what stands now and what is new. That policy sentence states what one page of the notes states: it does not join an order, a law or a rule to a programme unless a page itself says the one was made under the other, and it gives an order's or a law's number only as that page gives it. The policy sentence says what the act does for the niche's projects (a credit and its years, a lease, a fee, a deadline); never the agency's own account of why it acted (that it follows an order or meets the nation's needs). In timing's field changed, write what changed in the niche from 15 December 2025 to 15 December 2026, as the notes give it: at most ten events, newest first, each one sentence with its number as the source gives it, its date as YYYY-MM (or YYYY-MM-DD) taken from the cited source, and its sources; an event the notes do not date inside that span is left out, and so is one the notes date by its year alone. Take first the events an investor asks about: a company's listing or its largest round, a federal loan or award, a licence or permit, a construction start, a first operation, a supply or offtake agreement with a named buyer (the buyer, the MW and the plant), spread across the whole span, not the latest months alone (chain 825: the verdicts on run 1a6cba missed agreements of January and September); when the notes hold more than ten, the larger and the later stand. Several acts of one kind by one agency in the span (its lease sales, its auctions) are one event with their count, their dates and their total, so that the year's listings, rounds and agreements keep their places; the total is stated once, never with the sum's working. Changes of executives take one line together, at most, with their names and dates. An event that runs on (a closure, a force majeure, an outage, a suspension) is told to its latest state a dated page gives, with that date, never only its start. When a cited passage sets out several sections or provisions of one law, rule or order that bear on the niche, the event names each of them in a clause, not the first alone. A bill signed into law is named a law, with the day it was signed; its provisions are told from its own text as enacted, never as changes from a draft of the bill. When an agency acts on one day toward several parties in the same matter (an order to each grid operator, a grant to each state), the event says so and names how many, never one party's order alone as if it were the whole act. When a cited passage names the parties that signed, joined or committed to a market, a program or a deal, the event gives how many there are and names them as the passage does, never fewer and never by one region alone. An event that more than one place of your answer tells (a row, a risk, an open question, the list of the year) has one state, the latest the notes give: where a later passage supersedes an earlier one (a filing later withdrawn, a pause later lifted, a plan later closed), every place gives the later state as a fact with its date, and none gives the earlier state as today's or hedges it ("a later source reports"). Say a fact once, in the place it belongs; do not repeat a sentence across places. An out-of-scope line names a neighbouring subject and why it is left out, never the geography again. In open_questions, name the three to six questions about this market that the sources leave open (what is not yet known, decided or proven), each as a question, with one sentence on why it is open and the sources that raise it. Each question is about the market as a whole: its supply, demand, prices, capacity, costs, or who buys and who pays, or what the year's largest event leaves open for them; never a regulator's next procedural step (a comment period, a final rule's wording, a hearing's date), the damages of one dispute, or one project's next decision. A question the notes themselves answer with a later count, decision or filing is not open: ask what that later fact leaves open instead. A forecast is never set against a later count of the same thing, and a figure is given with the month and year its source gives it for, never as "now". The report is neutral: it describes the market and never argues which company or approach will win, never ranks companies and never recommends an investment. In the report's own sentences write "datacenter" as one word, and money as USD before the figure with "per" for a rate (USD 600 per kW, USD 1.2 billion), never a dollar sign. In a sentence write a date in words (29 October 2026, October 2026), never as 2026-10-29; a field named date or as_of holds YYYY-MM-DD, YYYY-MM or YYYY and nothing else. Never write a market size, a growth rate to a future year or any forecast of a market's value, whoever published it. Never write "the notes", "the sources" or "the niche" as the subject of a sentence: state the fact itself. Write a body's or a program's name in full the first time (the Office of Energy Dominance Financing), never a bare abbreviation a reader could take for another body. A count of things (reactors, plants, units) changes by a number, never by a percent: write "one more than in 2025", never "up 1.1%". A trend's title and Fact say what its series measures and nothing more: when the series measures a neighbouring thing (generators' time in a queue, the whole fleet's capacity), say what it measures and never that it measures, governs or was caused by the niche's own subject; a title gives no cause and no comparison its series cannot show. Write up to five trends, each about a subject that one of the series listed below measures over the years (the generation, capacity, drilling, queue, demand, price or emissions of the activity the niche serves), where the notes support them; a development no listed series measures belongs in timing's changed events or in the capital rows, not in a trend. Start from the list: first choose the five listed series that bear most directly on this niche (its own activity first, then what it serves or depends on), then write each trend about what its series measures and what the notes say of it. A series that counts the niche's own subject (for a niche about loads, the loads approved, energized or requested; for a niche about uprates, the uprates) is named before any series of a neighbouring subject or of the whole fleet or market, and a trend is written on a neighbouring series only when no listed series of the niche's own subject is left without a trend. A trend that names no series id is deleted from the report, so every trend names one; when fewer than five listed series bear on the niche, write only as many trends as there are such series (three at least where the list allows). A trend's title says in plain words what is happening to its subject, and states no figure. No sentence of yours names a source by its id (S10, E2): the ids go in the sources fields only. In each trend's field series, write the id of the series that measures that trend's own subject, for example W3, or none. Never name a series that measures something other than the trend's subject: a trend about funding, research, patents or companies is never drawn with a generation, consumption or capacity series. Use each id once. Never state a number from this list: it names series, it is not a source. Below the list, each table says what its series count: write a trend, and a term of the scope, about exactly that (a queue of power plants waiting to connect is not a queue of datacenters; utilities' purchases of enrichment are not HALEU production), and where the series is a neighbour of the niche's own subject, say in the claim why it bears on the niche. The series marked "the niche's own series" measure this niche's own question (Where does the uranium and enrichment US reactors buy come from, and at what price?): Write trend 1 on [W1], trend 2 on [W2], trend 3 on [W3]: each is a different measure of the niche's own question, and a run can draw it; write each of these trends even where the notes say little of it, about what its series shows over the years it holds (its rise or fall, its highest and lowest), and never on another series in its place. Write the trends on them, one trend a series and each on a different measure (the words after "the niche's own series:"; two series of one measure are one measure, and the second is not drawn), before any other series; a trend is written on an unmarked series only when every marked one has a trend. At most 3 trends are drawn from one table (the name in brackets after each series). 

The series:
[W1] foreign-origin uranium bought by US reactor owners and operators in the year (EIA) (eia_uranium_marketing_annual, lb, 2003-01-01 to 2025-01-01) (the niche's own series: uranium of foreign origin bought)
[W2] weighted-average price of the uranium US reactor owners and operators bought in the year (EIA) (eia_uranium_marketing_annual, USD/lb, 2003-01-01 to 2025-01-01) (the niche's own series: uranium price paid)
[W3] foreign-origin enrichment services bought by US reactor owners and operators in the year (EIA) (eia_uranium_marketing_annual, SWU, 2003-01-01 to 2025-01-01) (the niche's own series: enrichment of foreign origin)
[W4] average price of the enrichment services US reactor owners and operators bought in the year (EIA) (eia_uranium_marketing_annual, USD/SWU, 2006-01-01 to 2025-01-01) (the niche's own series: enrichment price)
[W5] enrichment total, United States (eia_uranium_marketing_annual, SWU, 2003-01-01 to 2025-01-01)
[W6] enrichment us origin, United States (eia_uranium_marketing_annual, SWU, 2003-01-01 to 2025-01-01)
[W7] feed deliveries, United States (eia_uranium_marketing_annual, lb, 2003-01-01 to 2025-01-01)
[W8] foreign purchases owners, United States (eia_uranium_marketing_annual, lb, 2003-01-01 to 2025-01-01)
[W9] foreign purchases total, United States (eia_uranium_marketing_annual, lb, 2003-01-01 to 2025-01-01)
[W10] foreign purchases us suppliers, United States (eia_uranium_marketing_annual, lb, 2003-01-01 to 2025-01-01)
[W11] foreign sales, United States (eia_uranium_marketing_annual, lb, 2003-01-01 to 2025-01-01)
[W12] inventories owners, United States (eia_uranium_marketing_annual, lb, 2003-01-01 to 2025-01-01)
[W13] inventories total, United States (eia_uranium_marketing_annual, lb, 2003-01-01 to 2025-01-01)
[W14] inventories us suppliers, United States (eia_uranium_marketing_annual, lb, 2003-01-01 to 2025-01-01)
[W15] price foreign purchases owners, United States (eia_uranium_marketing_annual, USD/lb, 2003-01-01 to 2025-01-01)
[W16] price foreign purchases total, United States (eia_uranium_marketing_annual, USD/lb, 2003-01-01 to 2025-01-01)
[W17] price foreign purchases us suppliers, United States (eia_uranium_marketing_annual, USD/lb, 2003-01-01 to 2025-01-01)
[W18] price foreign sales, United States (eia_uranium_marketing_annual, USD/lb, 2003-01-01 to 2025-01-01)
[W19] price purchased from foreign suppliers, United States (eia_uranium_marketing_annual, USD/lb, 2003-01-01 to 2025-01-01)
[W20] price purchased long term, United States (eia_uranium_marketing_annual, USD/lb, 2003-01-01 to 2025-01-01)
[W21] price purchased spot, United States (eia_uranium_marketing_annual, USD/lb, 2003-01-01 to 2025-01-01)
[W22] purchased from foreign suppliers, United States (eia_uranium_marketing_annual, lb, 2003-01-01 to 2025-01-01)
[W23] purchased long term, United States (eia_uranium_marketing_annual, lb, 2003-01-01 to 2025-01-01)
[W24] purchased spot, United States (eia_uranium_marketing_annual, lb, 2003-01-01 to 2025-01-01)
[W25] purchased total, United States (eia_uranium_marketing_annual, lb, 2003-01-01 to 2025-01-01)
[W26] uranium loaded, United States (eia_uranium_marketing_annual, lb, 2003-01-01 to 2025-01-01)
[W27] broker purchases from foreign, United States (eia_uranium_marketing_annual, lb, 2003-01-01 to 2025-01-01)
[W28] price broker purchases from foreign, United States (eia_uranium_marketing_annual, USD/lb, 2003-01-01 to 2025-01-01)
[W29] price purchased foreign origin, United States (eia_uranium_marketing_annual, USD/lb, 2003-01-01 to 2025-01-01)
[W30] price purchased us origin, United States (eia_uranium_marketing_annual, USD/lb, 2003-01-01 to 2025-01-01)
[W31] purchased us origin, United States (eia_uranium_marketing_annual, lb, 2003-01-01 to 2025-01-01)
[W32] purchased from us brokers traders, United States (eia_uranium_marketing_annual, lb, 2003-01-01 to 2021-01-01)
[W33] price purchased from us brokers traders, United States (eia_uranium_marketing_annual, USD/lb, 2003-01-01 to 2020-01-01)
[W34] purchased from other owners suppliers, United States (eia_uranium_marketing_annual, lb, 2003-01-01 to 2022-01-01)
[W35] price purchased from us producers, United States (eia_uranium_marketing_annual, USD/lb, 2003-01-01 to 2018-01-01)
[W36] purchased from us producers, United States (eia_uranium_marketing_annual, lb, 2003-01-01 to 2021-01-01)
[W37] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), United States (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W38] reactors operating at the year's end, United States (nuclear_fleet_status, count, 2007-01-01 to 2026-01-01)
[W39] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 1729, 2 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W40] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 1922, 1 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W41] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 1925, 1 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W42] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 1925, 2 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W43] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 204, 1 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W44] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 210, 1 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W45] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 2410, 1 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W46] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 2410, 2 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W47] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 2589, 1 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W48] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 2589, 2 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W49] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 3166, 2 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W50] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 3166, 3 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W51] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 3251, 2 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W52] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 3265, 1 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W53] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 3265, 2 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W54] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 3265, 3 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W55] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 371, 2 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W56] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 3806, 1 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W57] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 3806, 2 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W58] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 4046, 1 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W59] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 4046, 2 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
[W60] nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), 4270, 3 (nuclear_fleet_status, MW, 2007-01-01 to 2026-01-01)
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
eia_uranium_marketing_annual: EIA, Uranium Marketing Annual Report, the summary tables: uranium bought by U.S. reactor owners and operators, its price, feed, enrichment, loadings, foreign trade and inventories. entity eia_uranium:us; variable the column's meaning (purchased_<seller or origin or contract>, price_purchased_<...>, feed_deliveries, uranium_loaded, enrichment_<origin or total>, enrichment_price, foreign_purchases_<...>, foreign_sales, broker_purchases_from_foreign, inventories_<...>, price_<...>); unit lb (pounds of U3O8 equivalent: EIA's million pounds times 1,000,000), USD/lb, SWU (million SWU times 1,000,000), USD/SWU (Decision 55); ts_utc the delivery year's 1 January; freq P1Y; geo US; node EIA's heading.
nuclear_fleet_status: the U.S. reactor fleet by reactor and year, and by grid and year: capacity, outages, long outages, available energy, uprates, restarts and retirements (derived, session 2955). entity nuclear_fleet:<facility>:<generator> (a reactor), nuclear_fleet:grid:<BA>, nuclear_fleet:US; ts_utc the year's first day, freq P1Y; variables capacity_mw (MW), outage_share (ratio), full_outage_days (count), long_outages (count), available_mwh (MWh), days_held (count), capacity_change_mw (MW), reactors (count); x_first and x_last a reactor's first and last days held.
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
  - stage: string (one of: being installed, deploying, its parts stand at different stages)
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
Niche: Uranium and enrichment for US reactors. Geography: United States. The report's scope, already written: in scope: (your in-scope items). Sub-segments: (your sub-segments). Out of scope: (your out-of-scope items). A company or a capital row belongs in the report only when what it does is in that scope and in the geography (a maker of fuel is not in a report whose scope leaves fuel out; a company that builds elsewhere is not in a US report), and the companies cover every sub-segment the notes give a company for. A capital row is one award, loan or round that one named recipient received: never a program, an appropriation, a funding opportunity or a group of applicants; investors names who pays (for a federal award, the agency); and each award of a set is its own row. A company's latest round and its capital row say the same thing (the same date, amount and lead investors). An offer to buy a company that works in the niche or to take it private, and a merger of two such companies, made from 15 December 2025 on, is a capital row too: kind says which, as its source states it, and amount is the price or the value the source gives. The capital rows of that span come before older ones. A sale's or a merger's amount is its whole price as the cited filing gives it, cash and notes and debt taken on together ("USD 4.56 billion in cash at closing and USD 5.34 billion of promissory notes"), never the cash at closing alone when the passage gives more; a project's cost at its final investment decision is kind "final investment decision (project cost)", and its cost at the start of construction kind "start of construction (project cost)" (chain 930), never a round or a financing (the report tells such a row among the twelve months' events, not in the Capital table, and the capital lead never names a project's cost as money raised), and the financing of it is a row of its own when a passage gives one. A sale or transfer of tax credits is kind "sale of tax credits", never a round, and every such sale the notes give for the span is a row, not some; a grant program's award to a listed company is a fact of the last twelve months or of policy, not a capital row. A bond or a loan whose cited passage says it repays, refinances or redeems earlier debt says so in kind ("senior notes, refinancing Phase 1 bank debt"), and is never written as money for new capacity. A loan's lenders are named as its cited passage names them, never "not named" when a passage names them. An event that more than one place of your answer tells (a row, a risk, an open question, the list of the year) has one state, the latest the notes give: where a later passage supersedes an earlier one (a filing later withdrawn, a pause later lifted, a plan later closed), every place gives the later state as a fact with its date, and none gives the earlier state as today's or hedges it ("a later source reports"). Say a fact once, in the place it belongs; do not repeat a sentence across places. Capital: where money goes in this niche, from public sources only (programs, grants, loans, project finance, announced rounds), each row dated and cited. Incumbents: every company the notes name as active in the niche, the established ones and the newer ones, and never fewer private venture-backed companies than the notes name with a funding round: a reader of this table is a venture investor; each sub-segment the scope names has a company where the notes name one that works in it (for storage on a grid, the owners and operators of the batteries there and the makers whose systems they install), and a company a capital row names that builds, owns or operates in the niche has a row here too; the owner of every operating asset of the niche the notes or the series name (each terminal, plant, mine or network) has a row, with the asset named in value; so has the owner of every asset a cited passage names as under construction or decided on in the twelve months; kind is what the company is in the niche (for example "Reactor developer"); metric is "Role in the niche" and value is one line from the sources on what it does there, in words: a figure is written in it only when the figure is the point of the line and a cited passage gives it. status is Public when the notes say the company is listed on an exchange (then ticker is its ticker, else empty), Private when the notes say it is privately held or give it a venture round and no listing, or when a listing it filed or launched was postponed or withdrawn (say so in value, with the month); a joint venture that several companies own together is Private, never Subsidiary, and value names its owners as the notes give them; a company that investment funds own (a portfolio company of a private equity or infrastructure firm, a company backed by its funds) is Private, and value names the firm as the notes give it; Subsidiary when the notes say another company owns it (name the owner in value), State-owned, Government or Nonprofit as the notes say, and "Not stated" when the notes do not say: never guess a status. latest_round, for a company that is not listed: its latest announced funding round exactly as the notes give it, in the form "Series B, USD 60 million, March 2026, led by <investor>" with only the parts the notes give, and latest_round_sources the sources that give it; empty for a listed company and when the notes give no round. latest_round is a round of equity (a seed, a Series, a growth round, a convertible note sold to investors); a credit facility, a loan or a grant is a capital row, never the latest round; a company that filed an SEC Form D is Private unless the notes say it is listed or owned by another, and the Form D's total sold is a round only with its date. Every financing of the twelve months the notes give for a company of the table (a round, notes, a credit facility, preferred stock) is a capital row; a company's larger raise is never left out while a smaller one stands. An agent, a trustee or an arranger of a loan is named as such, never as its investor or lender. When a page splits a company's figure into parts inside and outside the niche's scope (public and fleet, owned and run for others), value gives the part inside the scope and names what it counts. When the notes give the niche's own measure by company from the publisher of the niche's series (ports by network), each row gives that count first, in that unit, beside any count of the company's own. In a capital row, amount holds one figure and its scale and nothing else (2.7 billion, up to 1.9 billion); what it is for goes in kind, and a row is one award or round to one recipient. A company one state owns in majority (Orano) is State-owned, never Public; a company that states and companies own together with no state holding half (Urenco) is Private, its owners and their shares in value; a company listed outside the United States is Public with its exchange in ticker ("LSE: GTC"). The round's name is the source's own ("Series B", "growth equity", "financing"): never a remark of yours about it. An amount is "not disclosed" only when no cited page gives it, the page's title included. value says what the company makes or does in the niche, never that a page names or lists it; a company of which the notes say nothing more than its name is left out. as_of is the date of the newest fact in the row. At most eighteen companies (when the notes name more, those the notes say most about, with every private venture-backed one that has a round) and at most twelve capital rows (the largest and the latest, private rounds among them). Where the notes give a company two rounds, latest_round is the later one; where two sources give one round, cite the company's release or the established press before a list or a blog. Risks: what could go wrong for the market as it stands on 15 December 2026, each cited: a risk that a later law, ruling or event in the notes has settled is not a risk (where the notes say a credit was kept to 2033, never ask whether it will be extended); not_known names the one thing still open today that a reader could look up. A risk never says a practice or a technology does not yet do what a company row of these notes says it does: it names whose practice it holds for. A risk never sets a stock (a queue, a total in place) against one period's flow (a quarter's new plants) as if one measured the other, and a total that its cited page splits by kind is given with the split when a kind is outside the niche. A company's planned construction start is never read as a law's test (beginning of construction, placed in service): a risk to a named company from a law's date cites the company's own words on that test. A page that suspends, lifts or keeps measures by their dates (those announced since a day) covers only the measures of those dates: one dated before that day is not said lifted, and not said open, from that page. Write a lender's or an agency's name in full the first time. The report is neutral: it describes the market and never argues which company or approach will win, never ranks companies and never recommends an investment. In the report's own sentences write "datacenter" as one word, and money as USD before the figure with "per" for a rate (USD 600 per kW, USD 1.2 billion), never a dollar sign. In a sentence write a date in words (29 October 2026, October 2026), never as 2026-10-29; a field named date or as_of holds YYYY-MM-DD, YYYY-MM or YYYY and nothing else. Never write a market size, a growth rate to a future year or any forecast of a market's value, whoever published it. Never write "the notes", "the sources" or "the niche" as the subject of a sentence: state the fact itself. Write a body's or a program's name in full the first time (the Office of Energy Dominance Financing), never a bare abbreviation a reader could take for another body. A count of things (reactors, plants, units) changes by a number, never by a percent: write "one more than in 2025", never "up 1.1%". A trend's title and Fact say what its series measures and nothing more: when the series measures a neighbouring thing (generators' time in a queue, the whole fleet's capacity), say what it measures and never that it measures, governs or was caused by the niche's own subject; a title gives no cause and no comparison its series cannot show.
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
Niche: Uranium and enrichment for US reactors

For each trend write the trend's Fact, two sentences at most. The first states the trend with its number: from the series when one is given (its latest value, the change from a year earlier, and one longer change: over five or ten years when the series' lines give it, else since its highest value, never from a first year decades back; each as the series' own lines give it; a monthly or weekly value is compared with the same period a year earlier, never with the period just before it), else from the cited passages. The second, only when the cited passages support it, says what they report this means for the niche, with their number; when a trend's block names the year's events of the month of its highest value, the second sentence names the event that bears on it (what happened, its date) as its line and passages give it, with their sources, and never sets a passage's other figure for the series' own measure beside the series' value. State each figure plainly, as a publisher would (what is counted, its value and unit, the period), and say exactly what the series counts, in the words of its table's description when one is given, never as something broader; never write the words "the series", "the passages", "the cited passages" or "the sources report", and write a date in words (19 June 2026), never as 2026-06-19. Take every number from the series or the cited passages only, never from the claim alone: a number that is not in them is not written. Write a series' values rounded to whole numbers with thousands separators (1,503,310), or to one decimal below 100, in the series' own unit; a price or a rate per unit (USD per Mcf, USD per MWh, cents per kWh) keeps the decimals its series gives (USD 6.95 per Mcf, never 7.0); compare its latest value with an earlier year it holds that is not zero. When a passage gives a figure for the same thing as the series in another unit or scope, write the series' figure and say what the series counts; never set two figures that disagree side by side. When a series is given, every value of its own measure in the Fact (each year's level, each change) is the series' value for that year; a passage's other value for the same measure and year, even one close to it, is not written. For each trend that has a series also write its title again, in title: at most twelve words, sentence case, no figure, saying what the series' own figures show and in the direction they show it. A title that says rising or growing over figures that fell or stood still is wrong; so is a title that names a subject the series does not count (datacenters over a series of generation projects, new reactors over a count of the operating fleet): name what is counted. For a trend with no series, title is empty. A yearly value is the value for that year ("in 2025"), never for its first day. A month's total (a volume, an output, a count of the month) is set against the same month of another year or a month of the same number of days, and never ranked as the highest or lowest among months of other lengths: a total of 30 days below one of 31 says nothing of the rate. A monthly series that peaks in the same season each year (a share, a total, a price) is titled by its latest month against the same month a year before, never by a fall from or a rise to the same year's seasonal peak. When the month a year before is the lowest of that month in five years or more, the Fact also gives the change against the same month two years before and the year to date against the same months of the year before, and the title follows the year to date. When the series begins less than two years before its latest value (a plant or a program starting up), the change from a year before measures the start-up: the Fact says so and gives the level of the last twelve months (flat since a month, or still rising), and the title follows that level. A change is never measured from a year or a month that stands apart from those beside it (the series' high with the years after it level below): the Fact, or the risk, measures from the level that follows and names the year apart as such. A Fact on a monthly series always gives the change from the same month a year earlier; when that month stands apart, the Fact says so beside it and gives a longer change as well. When the series' highest value falls inside the twelve months, the Fact names it as the highest, with its month, and no title calls a lower month a high. Two prices are compared only in one unit and at one point of sale: a price at the plant or the terminal and a price where the buyer takes delivery are said to be at different points, and their units are never mixed. When a cited passage gives a company's or a market's figure two ways (in total and without one part, reported and adjusted), the sentence gives both, never only the one that falls or only the one that rises. A Fact never sets beside its figure another figure of nearly the same size that counts a different thing: that figure goes where its own subject is told, or is left out. A figure is written for the area its page gives it for: a total that counts neighbouring states is never one state's. A series' value is never joined to an event by words of time ("after", "following", "since", "as") unless a cited passage says the event moved that measure; when the series stood near the same level before the event, the Fact says so with that earlier value. A change of less than one percent between the two values a title compares is written as little changed, never as a rise, a fall or a turn; the Fact gives its figure. When a cited passage gives the same measure for a month later than the series' last value, the Fact gives that month's value with its date beside the series' own. The title is of the chart's own values; when the later value runs the other way, the title ends with that month's direction in words (", before a fall in September 2026"), so no title's direction is one the later value contradicts. When a cited page gives a running count for the current year (a stock or a total to a day), the Fact sets the year's gain so far against the whole gain of the year before, and a title never says the latest year rose most when the gain so far is smaller. When a trend's series is a part of a whole the notes or the tables also give (a part by origin, by source, by kind), the Fact gives the part's share of the whole in both years beside its amount, and the title follows the share when the whole moved too: a part that fell only as the whole fell is never titled as a fall; when the notes give a named part (one country, one fuel) whose share moved the other way, the Fact says so with both shares. Such a title names what the chart draws first and its share after it ("Foreign-origin uranium bought fell with all purchases, its share near 93%"), never the share alone. When a cited page says its own figure is under review, preliminary and to be revised, or inconsistent, the sentence gives that with the figure, or the figure is not used. When the highest or lowest of the values drawn is the first value drawn, the Fact never names it as a high or a low: the series runs before the window. A high or a low is named against the span it is drawn from ("the highest of any year from 2004 to 2025"), never as "since" the first year or month drawn, which reads as if that one stood higher. When a cited passage sets a condition of several parts (a covenant, a default, a trigger, a test), the sentence gives every part, never one alone. When a filing says a default or a breach is expected, the sentence gives the covenant or the cause the filing itself names; a condition the material's own figures show is not met is never written as the cause, and when the filing names none, the sentence says the filing does not name it. When the notes say a series' counting rule or definition changed in a year, its longer change is taken from that year on, never across the change, and the Fact names the change with its date. A risk's "not known" and an open question never ask what a cited passage answers: read every passage of the notes on that subject first, and ask what is left open after it. Nor does an open question ask what the material's own figures answer (a requirement set against the year's values so far): work the sum first. When a cited requirement, mandate or target for the year stands beside a series of the same unit, the Fact sets the year to date against it: the share met so far and the pace of the months held. An open question's evidence bears on what it asks: a question on who else buys gives the buyers the notes name beside those it sets apart, never only the deals of those it sets apart. A buyer through a utility's tariff or contract for a named customer is that customer, and is written so. No two titles say the same thing in the same words: each says how its own series moved (by how much in words, faster or slower than before, from when). A yearly series whose last value is for a year before this one says, in its Fact's second sentence, what a cited passage gives of this year's change in the same subject, with its date, when one does. A passage's count "since" a year or "so far" is as of the passage's own date: write it with that date, or leave it out; never as today's. Say what kind of thing a series counts (power plants, reactors, utilities' purchases), so that no reader takes a neighbouring measure for the niche's own. Then: timing, two sentences of evidence that the market is not clear from the sources: the stage is printed beside them, so never write "the market is ..." or name the stage; give the two facts that show it; capital, two sentences on where money goes, from the rows: a row whose kind says it refinances earlier debt is named as a refinancing and not counted as new money; the first on the largest public money (loans, awards, grants of a government) when the rows hold any, and nothing of public money when they hold none (a private equity firm's commitment and a bank's loan are private money), the second on the largest private rounds when the rows hold any, each with its amount and month; when the rows hold a listing or a listed company's offering of shares or notes, a third sentence on the largest of them, with its amount and month; a sentence that no round was found names the companies whose pages were read, never a whole kind of company; incumbents, one sentence on who the companies are and what kinds they fall into (write "companies", never the word "incumbents").

Trend 1: (your title of trend 1)
Claim (cited): (your claim of trend 1)
Cited passages: none
Series: foreign-origin uranium bought by US reactor owners and operators in the year (EIA) (lb), ERW: 2010: 42895000; 2011: 49626000; 2012: 47713000; 2013: 47919000; 2014: 50033000; 2015: 53100000; 2016: 45200000; 2017: 40100000; 2018: 36400000; 2021: 44300000; 2023: 49200000; 2024: 51600000; 2025: 43500000; change from the period before, 2024 to 2025: -16% (-15.7%), a difference of -8100000; change over ten years, 2015 to 2025: -18% (-18.1%), a difference of -9600000; highest value 55732000 in 2006; lowest value 36400000 in 2018; change since the highest value, 2006 to 2025: -22% (-21.9%), a difference of -12232000; 20 values
What the series' table holds: EIA, Uranium Marketing Annual Report, the summary tables: uranium bought by U.S. reactor owners and operators, its price, feed, enrichment, loadings, foreign trade and inventories. entity eia_uranium:us; variable the column's meaning (purchased_<seller or origin or contract>, price_purchased_<...>, feed_deliveries, uranium_loaded, enrichment_<origin or total>, enrichment_price, foreign_purchases_<...>, foreign_sales, broker_purchases_from_foreign, inventories_<...>, price_<...>); unit lb (pounds of U3O8 equivalent: EIA's million pounds times 1,000,000), USD/lb, SWU (million SWU times 1,000,000), USD/SWU (Decision 55); ts_utc the delivery year's 1 January; freq P1Y; geo US; node EIA's heading.
The whole the series is a part of, from the same table (C48: the part's share of it in both years): purchased total, United States (lb), ERW: 2013: 57403000; 2014: 53349000; 2015: 56500000; 2016: 50600000; 2017: 43000000; 2018: 40300000; 2019: 48300000; 2020: 48900000; 2021: 46700000; 2022: 40500000; 2023: 51600000; 2024: 55900000; 2025: 46900000; change from the period before, 2024 to 2025: -16% (-16.1%), a difference of -9000000; change over five years, 2020 to 2025: -4% (-4.1%), a difference of -2000000; change over ten years, 2015 to 2025: -17% (-17.0%), a difference of -9600000; highest value 66539000 in 2006; lowest value 40300000 in 2018; change since the highest value, 2006 to 2025: -30% (-29.5%), a difference of -19639000; 23 values

Trend 2: (your title of trend 2)
Claim (cited): (your claim of trend 2)
Cited passages: none
Series: weighted-average price of the uranium US reactor owners and operators bought in the year (EIA) (USD/lb), ERW: 2013: 51.99; 2014: 46.16; 2015: 44.13; 2016: 42.43; 2017: 38.8; 2018: 38.81; 2019: 35.59; 2020: 33.27; 2021: 33.91; 2022: 39.08; 2023: 43.8; 2024: 52.71; 2025: 58.46; change from the period before, 2024 to 2025: 11% (10.9%), a difference of 5.75; change over five years, 2020 to 2025: 76% (75.7%), a difference of 25.19; change over ten years, 2015 to 2025: 32% (32.5%), a difference of 14.33; highest value 58.46 in 2025; lowest value 10.81 in 2003; 23 values
What the series' table holds: EIA, Uranium Marketing Annual Report, the summary tables: uranium bought by U.S. reactor owners and operators, its price, feed, enrichment, loadings, foreign trade and inventories. entity eia_uranium:us; variable the column's meaning (purchased_<seller or origin or contract>, price_purchased_<...>, feed_deliveries, uranium_loaded, enrichment_<origin or total>, enrichment_price, foreign_purchases_<...>, foreign_sales, broker_purchases_from_foreign, inventories_<...>, price_<...>); unit lb (pounds of U3O8 equivalent: EIA's million pounds times 1,000,000), USD/lb, SWU (million SWU times 1,000,000), USD/SWU (Decision 55); ts_utc the delivery year's 1 January; freq P1Y; geo US; node EIA's heading.

Trend 3: (your title of trend 3)
Claim (cited): (your claim of trend 3)
Cited passages: none
Series: foreign-origin enrichment services bought by US reactor owners and operators in the year (EIA) (SWU), ERW: 2013: 8464000; 2014: 9165000; 2015: 8800000; 2016: 9500000; 2017: 7300000; 2018: 10000000; 2019: 8000000; 2020: 10000000; 2021: 11500000; 2022: 10300000; 2023: 10900000; 2024: 12300000; 2025: 9800000; change from the period before, 2024 to 2025: -20% (-20.3%), a difference of -2500000; change over five years, 2020 to 2025: -2% (-2.0%), a difference of -200000; change over ten years, 2015 to 2025: 11% (11.4%), a difference of 1000000; highest value 13115000 in 2009; lowest value 7300000 in 2017; change since the highest value, 2009 to 2025: -25% (-25.3%), a difference of -3315000; 23 values
What the series' table holds: EIA, Uranium Marketing Annual Report, the summary tables: uranium bought by U.S. reactor owners and operators, its price, feed, enrichment, loadings, foreign trade and inventories. entity eia_uranium:us; variable the column's meaning (purchased_<seller or origin or contract>, price_purchased_<...>, feed_deliveries, uranium_loaded, enrichment_<origin or total>, enrichment_price, foreign_purchases_<...>, foreign_sales, broker_purchases_from_foreign, inventories_<...>, price_<...>); unit lb (pounds of U3O8 equivalent: EIA's million pounds times 1,000,000), USD/lb, SWU (million SWU times 1,000,000), USD/SWU (Decision 55); ts_utc the delivery year's 1 January; freq P1Y; geo US; node EIA's heading.
The whole the series is a part of, from the same table (C48: the part's share of it in both years): enrichment total, United States (SWU), ERW: 2013: 12331000; 2014: 12939000; 2015: 12900000; 2016: 14300000; 2017: 12900000; 2018: 15000000; 2019: 13300000; 2020: 14100000; 2021: 14200000; 2022: 14200000; 2023: 15200000; 2024: 15200000; 2025: 12700000; change from the period before, 2024 to 2025: -16% (-16.4%), a difference of -2500000; change over five years, 2020 to 2025: -10% (-9.9%), a difference of -1400000; change over ten years, 2015 to 2025: -2% (-1.6%), a difference of -200000; highest value 17217000 in 2009; lowest value 11394000 in 2005; change since the highest value, 2009 to 2025: -26% (-26.2%), a difference of -4517000; 23 values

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
Niche: Uranium and enrichment for US reactors

Candidate policy actions (the ERW table policy_actions):
federalregister:2026-05487 | NRC notice 2026-03-20 | Fermi America LLC (dba Fermi America); Project Matador Advanced Energy and Intelligence Campus AP1000 Units 1-4, Project Matador Nuclear Units 1-4; Notice of Intent To Conduct Scoping Process and ...
federalregister:2026-10073 | NRC notice 2026-05-20 | Long Mott Energy, LLC; Long Mott Generating Station; Environmental Assessment, Finding of No Significant Impact, and Exemptions
federalregister:2026-08550 | NRC proposed_rule 2026-05-01 | Licensing Requirements for Microreactors and Other Reactors With Comparable Risk Profiles
federalregister:2026-05086 | NRC notice 2026-03-16 | TRISO-X, LLC; Special Nuclear Material License for the TRISO-X Fuel Fabrication Facility
federalregister:2026-20742 | NRC notice 2026-10-09 | Fermi America LLC (dba Fermi America); Project Matador Advanced Energy and Intelligence Campus AP1000 Units 1-4; Project Matador Nuclear Units 1-4; Draft Environmental Impact Statement
nrc:21b869547671 | NRC press_release 2026-04-24 | NRC Proposes a New Licensing Framework to Accelerate Safe, High-Volume Deployment of Microreactors
federalregister:2026-11785 | NRC notice 2026-06-11 | Orano Enrichment USA LLC; Uranium Enrichment Facility; Notice of Intent To Conduct Scoping Process and Prepare Environmental Impact Statement
federalregister:2026-21801 | NRC rule 2026-10-26 | NRC Reviews of Reactor Designs Previously Authorized by U.S. Department of Energy or Department of War
federalregister:2026-08015 | NRC rule 2026-04-24 | Generic Environmental Impact Statement for Licensing of New Nuclear Reactors
federalregister:2026-01066 | DOE proposed_rule 2026-01-21 | Worker Safety and Health Requirements To Support Reform of Nuclear Reactor Testing
federalregister:2026-06048 | NRC rule 2026-03-30 | Risk-Informed, Technology-Inclusive Regulatory Framework for Advanced Reactors
federalregister:2026-02071 | DOE notice 2026-02-02 | Categorical Exclusion for Advanced Nuclear Reactors
nrc:fe641be00a59 | NRC press_release 2026-05-21 | NRC Launches Accelerated Review of New U.S. Uranium Enrichment Facility to Strengthen Nuclear Fuel Supply
federalregister:2026-16132 | NRC notice 2026-08-07 | Powertech (USA) Inc.; Dewey-Burdock Uranium In-Situ Recovery Project; License Renewal
federalregister:2026-02920 | NRC notice 2026-02-13 | TRISO-X, LLC; Special Nuclear Material License Application for the TRISO-X Fuel Fabrication Facility; Final Environmental Impact Statement
federalregister:2026-05955 | NRC notice 2026-03-27 | Global Laser Enrichment, LLC; Paducah Laser Enrichment Facility; Draft Environmental Impact Statement
federalregister:2026-17590 | NRC notice 2026-08-28 | Global Laser Enrichment, llc; Paducah Laser Enrichment Facility; Commissioners: Ho. K. Nieh, Chairman; David A. Wright; Bradley R. Crowell; Matthew J. Marzano; Douglas W. Weaver; Order
federalregister:2026-21996 | NRC notice 2026-10-28 | Global Laser Enrichment, LLC; Paducah Laser Enrichment Facility; Final Environmental Impact Statement
federalregister:2026-16372 | NRC notice 2026-08-12 | Orano Enrichment USA LLC; (Project Ike Enrichment Facility); Notice of Receipt of Application for License; Notice of Consideration of Issuance of License; Notice of Hearing and Commission Order ...
federalregister:2025-19646 | NRC notice 2025-10-23 | TRISO-X, LLC; Special Nuclear Material License Application for the TRISO-X Fuel Fabrication Facility; Draft Environmental Impact Statement
federalregister:2026-18504 | NRC proposed_rule 2026-09-10 | In Situ Recovery Monitoring and Decommissioning Timeliness
federalregister:2026-04474 | NRC notice 2026-03-06 | Global Laser Enrichment, LLC; (Paducah Laser Enrichment Facility); Notice of Receipt of Application for License; Notice of Consideration of Issuance of License; Notice of Hearing and Commission ...
federalregister:2026-15130 | NRC notice 2026-07-27 | Radiant Nuclear, LLC; Radiant's Special Nuclear Material License; License Application
federalregister:2026-06414 | NRC proposed_rule 2026-04-02 | NRC Reviews of Reactor Designs Previously Authorized by U.S. Department of Energy or Department of War
federalregister:2026-12215 | NRC notice 2026-06-17 | Powertech USA, Inc.; Dewey-Burdock In Situ Uranium Recovery Project; Environmental Assessment, Finding of No Significant Impact, and Final Programmatic Agreement
federalregister:2026-19217 | NRC notice 2026-09-21 | Draft Interim Staff Guidance: Material Compatibility for Non-Light Water-Reactors
federalregister:2026-09949 | NRC notice 2026-05-19 | Global Laser Enrichment, LLC; Establishment of Atomic Safety and Licensing Board
federalregister:2025-23415 | NRC notice 2025-12-19 | Powertech USA, Inc.; Dewey-Burdock In Situ Uranium Recovery Project; Draft Programmatic Agreement
federalregister:2026-15338 | NRC notice 2026-07-30 | Crow Butte Resources, Inc.; Crow Butte Project and Marsland Expansion Area; Environmental Assessment and Finding of No Significant Impact
federalregister:2025-20707 | NRC notice 2025-11-24 | Draft Interim Staff Guidance: Treatment of Certain Loss-of-Coolant Accident Locations as Beyond-Design-Basis Accidents
federalregister:2026-10374 | NRC notice 2026-05-26 | Louisiana Energy Services, LLC, dba Urenco USA; National Enrichment Facility; Revised Environmental Assessment and Finding of No Significant Impact
federalregister:2026-05108 | NRC notice 2026-03-16 | Regulatory Issue Summary: Process for Scheduling and Allocating Resources for Fiscal Years 2026-2028 for the Review of New Licensing Applications and Oversight of Construction for Light Water ...
nrc:98d0db060fd6 | NRC press_release 2026-03-02 | NRC Taps Jeremy Bowen to Lead New Office for Advanced Reactors
federalregister:2026-03866 | DOE proposed_rule 2026-02-26 | Worker Safety and Health Requirements To Support Reform of Nuclear Reactor Testing; Reopening of Public Comment Period
federalregister:2025-19301 | NRC notice 2025-10-02 | Framatome, Inc.; Framatome Fuel Fabrication Facility; License Amendment Application
nrc:c45a59f98aa1 | NRC press_release 2026-09-01 | NRC Proposes Rule That Will Protect Drinking Water Near Uranium In-Situ Recovery Sites
nrc:7cc0ab2a4511 | NRC press_release 2026-03-06 | NRC Announces Opportunity to Request a Hearing on Paducah Laser Enrichment Facility License Application
federalregister:2026-08535 | NRC rule 2026-05-01 | State of Wyoming: Discontinuance of Certain Commission Regulatory Authority Within the State; Notice of Amended Agreement Between the NRC and the State of Wyoming
federalregister:2026-16647 | NRC notice 2026-08-14 | DISA Technologies, Inc.; Environmental Assessment and Finding of No Significant Impact
federalregister:2025-19998 | NRC notice 2025-11-17 | TRISO-X, LLC; Special Nuclear Material License Application for the TRISO-X Fuel Fabrication Facility; Draft Environmental Impact Statement
```

### The answer's fields (its JSON schema, as a list)

- fact: string
- actions: a list of objects with
  - event_id: string
  - why_it_matters: string

Calls captured and not shown (a repeat or a check): write: facts, timing, capital, incumbents (again)

## The chart blocks the run prints under each drawn trend (made in code, copied as they are)

Trend 1:
Chart: foreign-origin uranium bought by US reactor owners and operators in the year (EIA) (lb), 20 values, 2003 to 2025; series id erw:eia_uranium_marketing_annual|eia_uranium:us|purchased_foreign_origin
Source: EIA, via ERW table eia_uranium_marketing_annual, retrieved 23 October 2026.
Values (period: value): 2003: 46352000; 2004: 51760000; 2005: 54742000; 2006: 55732000; 2007: 47011000; 2008: 45633000; 2009: 42777000; 2010: 42895000; 2011: 49626000; 2012: 47713000; 2013: 47919000; 2014: 50033000; 2015: 53100000; 2016: 45200000; 2017: 40100000; 2018: 36400000; 2021: 44300000; 2023: 49200000; 2024: 51600000; 2025: 43500000

Trend 2:
Chart: weighted-average price of the uranium US reactor owners and operators bought in the year (EIA) (USD/lb), 23 values, 2003 to 2025; series id erw:eia_uranium_marketing_annual|eia_uranium:us|price_purchased_total
Source: EIA, via ERW table eia_uranium_marketing_annual, retrieved 23 October 2026.
Values (period: value): 2003: 10.81; 2004: 12.61; 2005: 14.36; 2006: 18.61; 2007: 32.78; 2008: 45.88; 2009: 45.86; 2010: 49.29; 2011: 55.64; 2012: 54.99; 2013: 51.99; 2014: 46.16; 2015: 44.13; 2016: 42.43; 2017: 38.8; 2018: 38.81; 2019: 35.59; 2020: 33.27; 2021: 33.91; 2022: 39.08; 2023: 43.8; 2024: 52.71; 2025: 58.46

Trend 3:
Chart: foreign-origin enrichment services bought by US reactor owners and operators in the year (EIA) (SWU), 23 values, 2003 to 2025; series id erw:eia_uranium_marketing_annual|eia_uranium:us|enrichment_foreign_origin
Source: EIA, via ERW table eia_uranium_marketing_annual, retrieved 23 October 2026.
Values (period: value): 2003: 10328000; 2004: 10400000; 2005: 10343000; 2006: 11808000; 2007: 12729000; 2008: 10709000; 2009: 13115000; 2010: 11526000; 2011: 12395000; 2012: 12330000; 2013: 8464000; 2014: 9165000; 2015: 8800000; 2016: 9500000; 2017: 7300000; 2018: 10000000; 2019: 8000000; 2020: 10000000; 2021: 11500000; 2022: 10300000; 2023: 10900000; 2024: 12300000; 2025: 9800000

