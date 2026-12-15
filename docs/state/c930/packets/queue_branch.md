# The writer's packet: Projects that leave the interconnection queue (United States), Way 1, chain 930

Built 2026-12-15T11:05:54Z by `runs/c930/packet.py` with no model call: Thesis Builder's own run (`warehouse/thesis/run.py`, execute_market) was called with a stand-in for the model, and each call its writer is given is below, word for word as the run built it. The run's paid research passes were not made (research: the market; research: companies, the last twelve months, open questions), so the notes hold nothing: this niche has no events store. The small call for the series' words was not made (the run goes on with the niche's own words, as when it fails). Calls B and C are built on placeholders of the answers before them, written "(your ...)": the writer fills them with its own answers to the calls before.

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
Niche: Projects that leave the interconnection queue. Write the scope (definition; what is in scope and out; the sub-segments; the terms a newcomer needs with their meanings), the trends, five where the series listed below allow (a short title; the claim in one or two sentences as the sources state it; what statistic measures it), the timing (is the market still being installed or already deploying, and the evidence sentences from the notes), and one sentence on the policy that bears on it. When the niche's parts stand at different stages (one done many times before and not now, one at its first projects), the stage is not clear from the sources, and the timing sentence says where each part stands. A sub-segment is defined by what it is, never by one plant's or one company's history. That policy sentence states what one page of the notes states: it does not join an order, a law or a rule to a programme unless a page itself says the one was made under the other, and it gives an order's or a law's number only as that page gives it. In timing's field changed, write what changed in the niche from 15 December 2025 to 15 December 2026, as the notes give it: at most ten events, newest first, each one sentence with its number as the source gives it, its date as YYYY-MM (or YYYY-MM-DD) taken from the cited source, and its sources; an event the notes do not date inside that span is left out, and so is one the notes date by its year alone. Take first the events an investor asks about: a company's listing or its largest round, a federal loan or award, a licence or permit, a construction start, a first operation, a supply or offtake agreement with a named buyer (the buyer, the MW and the plant), spread across the whole span, not the latest months alone (chain 825: the verdicts on run 1a6cba missed agreements of January and September); when the notes hold more than ten, the larger and the later stand. An event that more than one place of your answer tells (a row, a risk, an open question, the list of the year) has one state, the latest the notes give: where a later passage supersedes an earlier one (a filing later withdrawn, a pause later lifted, a plan later closed), every place gives the later state as a fact with its date, and none gives the earlier state as today's or hedges it ("a later source reports"). Say a fact once, in the place it belongs; do not repeat a sentence across places. An out-of-scope line names a neighbouring subject and why it is left out, never the geography again. In open_questions, name the three to six questions about this market that the sources leave open (what is not yet known, decided or proven), each as a question, with one sentence on why it is open and the sources that raise it. Each question is about the market as a whole: its supply, demand, prices, capacity, costs, or who buys and who pays, or what the year's largest event leaves open for them; never a regulator's next procedural step (a comment period, a final rule's wording, a hearing's date), the damages of one dispute, or one project's next decision. A question the notes themselves answer with a later count, decision or filing is not open: ask what that later fact leaves open instead. A forecast is never set against a later count of the same thing, and a figure is given with the month and year its source gives it for, never as "now". The report is neutral: it describes the market and never argues which company or approach will win, never ranks companies and never recommends an investment. In the report's own sentences write "datacenter" as one word, and money as USD before the figure with "per" for a rate (USD 600 per kW, USD 1.2 billion), never a dollar sign. In a sentence write a date in words (29 October 2026, October 2026), never as 2026-10-29; a field named date or as_of holds YYYY-MM-DD, YYYY-MM or YYYY and nothing else. Never write a market size, a growth rate to a future year or any forecast of a market's value, whoever published it. Never write "the notes", "the sources" or "the niche" as the subject of a sentence: state the fact itself. Write a body's or a program's name in full the first time (the Office of Energy Dominance Financing), never a bare abbreviation a reader could take for another body. A count of things (reactors, plants, units) changes by a number, never by a percent: write "one more than in 2025", never "up 1.1%". A trend's title and Fact say what its series measures and nothing more: when the series measures a neighbouring thing (generators' time in a queue, the whole fleet's capacity), say what it measures and never that it measures, governs or was caused by the niche's own subject; a title gives no cause and no comparison its series cannot show. Write up to five trends, each about a subject that one of the series listed below measures over the years (the generation, capacity, drilling, queue, demand, price or emissions of the activity the niche serves), where the notes support them; a development no listed series measures belongs in timing's changed events or in the capital rows, not in a trend. Start from the list: first choose the five listed series that bear most directly on this niche (its own activity first, then what it serves or depends on), then write each trend about what its series measures and what the notes say of it. A series that counts the niche's own subject (for a niche about loads, the loads approved, energized or requested; for a niche about uprates, the uprates) is named before any series of a neighbouring subject or of the whole fleet or market, and a trend is written on a neighbouring series only when no listed series of the niche's own subject is left without a trend. A trend that names no series id is deleted from the report, so every trend names one; when fewer than five listed series bear on the niche, write only as many trends as there are such series (three at least where the list allows). A trend's title says in plain words what is happening to its subject, and states no figure. No sentence of yours names a source by its id (S10, E2): the ids go in the sources fields only. In each trend's field series, write the id of the series that measures that trend's own subject, for example W3, or none. Never name a series that measures something other than the trend's subject: a trend about funding, research, patents or companies is never drawn with a generation, consumption or capacity series. Use each id once. Never state a number from this list: it names series, it is not a source. Below the list, each table says what its series count: write a trend, and a term of the scope, about exactly that (a queue of power plants waiting to connect is not a queue of datacenters; utilities' purchases of enrichment are not HALEU production), and where the series is a neighbour of the niche's own subject, say in the claim why it bears on the niche. The series marked "the niche's own series" measure this niche's own question (How many interconnection requests withdraw from the queues each year, and how many reach operation instead?): Write trend 1 on [W1], trend 2 on [W2], trend 3 on [W3]: each is a different measure of the niche's own question, and a run can draw it; write each of these trends even where the notes say little of it, about what its series shows over the years it holds (its rise or fall, its highest and lowest), and never on another series in its place. Write the trends on them, one trend a series and each on a different measure (the words after "the niche's own series:"; two series of one measure are one measure, and the second is not drawn), before any other series; a trend is written on an unmarked series only when every marked one has a trend. At most two trends are drawn from one table (the name in brackets after each series): a third trend on the same table is not drawn, so choose the marked series of the other tables before a third of one table. 

The series:
[W1] MW of interconnection requests withdrawn in the year, United States (Berkeley Lab's Queued Up file, by withdrawal date) (lbnl_interconnection_queue, MW, from the table's first event to the last ended year) (the niche's own series: US requests withdrawn)
[W2] MW of requests entering the interconnection queue in the year, United States, all technologies (interconnection_queue_summary, MW, 1995-01-01 to 2025-01-01) (the niche's own series: US MW entering)
[W3] projects that began operating in the year in Berkeley Lab's sample, United States (interconnection_durations_summary, count, 1999-01-01 to 2025-01-01) (the niche's own series: US projects reaching operation)
[W4] interconnection requests withdrawn in the year, United States (Berkeley Lab's Queued Up file, by withdrawal date) (lbnl_interconnection_queue, count, from the table's first event to the last ended year) (the niche's own series: US requests withdrawn)
[W5] interconnection agreements signed in the year, United States (interconnection_agreements_by_grid, count, 2002-01-01 to 2025-01-01)
[W6] interconnection agreements signed in the year, caiso (interconnection_agreements_by_grid, count, 2011-01-01 to 2025-01-01)
[W7] interconnection agreements signed in the year, west (interconnection_agreements_by_grid, count, 2013-01-01 to 2025-01-01)
[W8] interconnection agreements signed in the year, ercot (interconnection_agreements_by_grid, count, 2015-01-01 to 2025-01-01)
[W9] requests entering the interconnection queue in the year, United States, all technologies (interconnection_queue_summary, count, 1995-01-01 to 2025-01-01)
[W10] median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), United States (interconnection_durations_summary, month, 1999-01-01 to 2025-01-01)
[W11] MW of interconnection agreements signed in the year, United States (interconnection_agreements_by_grid, MW, 2002-01-01 to 2025-01-01)
[W12] MW of requests entering the interconnection queue in the year, us, other (interconnection_queue_summary, MW, 1995-01-01 to 2025-01-01)
[W13] requests entering the interconnection queue in the year, us, other (interconnection_queue_summary, count, 1995-01-01 to 2025-01-01)
[W14] MW of requests entering the interconnection queue in the year, us, gas (interconnection_queue_summary, MW, 1997-01-01 to 2025-01-01)
[W15] requests entering the interconnection queue in the year, us, gas (interconnection_queue_summary, count, 1997-01-01 to 2025-01-01)
[W16] MW of requests entering the interconnection queue in the year, us, wind (interconnection_queue_summary, MW, 1999-01-01 to 2025-01-01)
[W17] requests entering the interconnection queue in the year, us, wind (interconnection_queue_summary, count, 1999-01-01 to 2025-01-01)
[W18] MW of requests entering the interconnection queue in the year, us, solar (interconnection_queue_summary, MW, 2000-01-01 to 2025-01-01)
[W19] requests entering the interconnection queue in the year, us, solar (interconnection_queue_summary, count, 2000-01-01 to 2025-01-01)
[W20] MW of requests entering the interconnection queue in the year, us, offshore wind (interconnection_queue_summary, MW, 2005-01-01 to 2025-01-01)
[W21] requests entering the interconnection queue in the year, us, offshore wind (interconnection_queue_summary, count, 2005-01-01 to 2025-01-01)
[W22] MW of requests entering the interconnection queue in the year, us, solar battery (interconnection_queue_summary, MW, 2006-01-01 to 2025-01-01)
[W23] requests entering the interconnection queue in the year, us, solar battery (interconnection_queue_summary, count, 2006-01-01 to 2025-01-01)
[W24] MW of requests entering the interconnection queue in the year, us, battery (interconnection_queue_summary, MW, 2008-01-01 to 2025-01-01)
[W25] requests entering the interconnection queue in the year, us, battery (interconnection_queue_summary, count, 2008-01-01 to 2025-01-01)
[W26] MW of requests entering the interconnection queue in the year, southeast, all (interconnection_queue_summary, MW, 1997-01-01 to 2025-01-01)
[W27] requests entering the interconnection queue in the year, southeast, all (interconnection_queue_summary, count, 1997-01-01 to 2025-01-01)
[W28] MW of requests entering the interconnection queue in the year, southeast, gas (interconnection_queue_summary, MW, 1997-01-01 to 2025-01-01)
[W29] requests entering the interconnection queue in the year, southeast, gas (interconnection_queue_summary, count, 1997-01-01 to 2025-01-01)
[W30] MW of requests entering the interconnection queue in the year, southeast, other (interconnection_queue_summary, MW, 1997-01-01 to 2025-01-01)
[W31] requests entering the interconnection queue in the year, southeast, other (interconnection_queue_summary, count, 1997-01-01 to 2025-01-01)
[W32] MW of requests entering the interconnection queue in the year, west, all (interconnection_queue_summary, MW, 2000-01-01 to 2025-01-01)
[W33] requests entering the interconnection queue in the year, west, all (interconnection_queue_summary, count, 2000-01-01 to 2025-01-01)
[W34] MW of requests entering the interconnection queue in the year, west, gas (interconnection_queue_summary, MW, 2000-01-01 to 2025-01-01)
[W35] requests entering the interconnection queue in the year, west, gas (interconnection_queue_summary, count, 2000-01-01 to 2025-01-01)
[W36] MW of requests entering the interconnection queue in the year, west, wind (interconnection_queue_summary, MW, 2000-01-01 to 2025-01-01)
[W37] requests entering the interconnection queue in the year, west, wind (interconnection_queue_summary, count, 2000-01-01 to 2025-01-01)
[W38] MW of requests entering the interconnection queue in the year, caiso, all (interconnection_queue_summary, MW, 1999-01-01 to 2023-01-01)
[W39] requests entering the interconnection queue in the year, caiso, all (interconnection_queue_summary, count, 1999-01-01 to 2023-01-01)
[W40] MW of requests entering the interconnection queue in the year, ercot, all (interconnection_queue_summary, MW, 2001-01-01 to 2025-01-01)
[W41] requests entering the interconnection queue in the year, ercot, all (interconnection_queue_summary, count, 2001-01-01 to 2025-01-01)
[W42] MW of requests entering the interconnection queue in the year, ercot, wind (interconnection_queue_summary, MW, 2001-01-01 to 2025-01-01)
[W43] requests entering the interconnection queue in the year, ercot, wind (interconnection_queue_summary, count, 2001-01-01 to 2025-01-01)
[W44] MW of requests entering the interconnection queue in the year, west, other (interconnection_queue_summary, MW, 2001-01-01 to 2025-01-01)
[W45] requests entering the interconnection queue in the year, west, other (interconnection_queue_summary, count, 2001-01-01 to 2025-01-01)
[W46] MW of requests entering the interconnection queue in the year, ercot, gas (interconnection_queue_summary, MW, 2002-01-01 to 2025-01-01)
[W47] requests entering the interconnection queue in the year, ercot, gas (interconnection_queue_summary, count, 2002-01-01 to 2025-01-01)
[W48] median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), west (interconnection_durations_summary, month, 2004-01-01 to 2025-01-01)
[W49] projects that began operating in the year in Berkeley Lab's sample, west (interconnection_durations_summary, count, 2004-01-01 to 2025-01-01)
[W50] median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), southeast (interconnection_durations_summary, month, 1999-01-01 to 2025-01-01)
[W51] projects that began operating in the year in Berkeley Lab's sample, southeast (interconnection_durations_summary, count, 1999-01-01 to 2025-01-01)
[W52] MW of requests entering the interconnection queue in the year, caiso, gas (interconnection_queue_summary, MW, 1999-01-01 to 2021-01-01)
[W53] requests entering the interconnection queue in the year, caiso, gas (interconnection_queue_summary, count, 1999-01-01 to 2021-01-01)
[W54] MW of requests entering the interconnection queue in the year, caiso, other (interconnection_queue_summary, MW, 2000-01-01 to 2023-01-01)
[W55] requests entering the interconnection queue in the year, caiso, other (interconnection_queue_summary, count, 2000-01-01 to 2023-01-01)
[W56] MW of requests entering the interconnection queue in the year, caiso, wind (interconnection_queue_summary, MW, 2002-01-01 to 2023-01-01)
[W57] requests entering the interconnection queue in the year, caiso, wind (interconnection_queue_summary, count, 2002-01-01 to 2023-01-01)
[W58] MW of requests entering the interconnection queue in the year, ercot, other (interconnection_queue_summary, MW, 2002-01-01 to 2025-01-01)
[W59] requests entering the interconnection queue in the year, ercot, other (interconnection_queue_summary, count, 2002-01-01 to 2025-01-01)
[W60] requests in CAISO's interconnection queue that reached operation in the year (iso_queue_snapshot_summary, count, 2005-01-01 to 2026-01-01)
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
lbnl_interconnection_queue: U.S. interconnection queue requests, Berkeley Lab's Queued Up data file. # Shape: entities (docs/datastandard.md v0). One row per interconnection request; entity_type project; entity_id lbnl:<transmission provider entity>:<queue id> (a repeated pair takes its row number); status from q_status (operational is operating); status_date the online date (operating), the withdrawal date (withdrawn) or the request date; capacity_mw mw_1 + mw_2 + mw_3; Berkeley Lab's own fields after (ia_phase is IA_phase_clean, lbnl_entity is entity).
interconnection_queue_summary: the interconnection queue summarized by grid and technology. freq P1Y. Entity queue:<grid>:<technology>. By year entered (ts_utc the first day of that year): requests_entered, mw_entered and requests_ and mw_ for active, suspended, operating, withdrawn. By operation year: on_median_years_to_operation, on_requests_dated. For the whole file (ts_utc 2025-01-01): total_, past_ and median_years_to_operation. Definitions: docs/methods/interconnection_queue_summary.md.
interconnection_durations_summary: interconnection request to operation by grid and year of operation, 2026 edition (through 2025). entity lbnl_durations:<grid> (the seven ISOs, west, southeast, us); variables median_months, p25_months, p75_months (unit month: 30.4375 days), projects (count), mw (MW), median_months_5y and projects_5y (the five years ending ts_utc's year); ts_utc 1 January of the year the projects began operating; freq P1Y.
interconnection_agreements_by_grid: generation with a signed interconnection agreement by grid, fuel and year of agreement, 2026 edition (through 2025). entity interconnection_agreements:<grid> (the seven ISOs, west, southeast, us) or :<grid>:<fuel>; at ts_utc 2025-01-01 (the queue at the end of 2025) projects_signed, mw_signed, active_projects, active_mw, signed_share_pct; at each year of agreement projects_signed_in_year and mw_signed_in_year (requests that give an agreement date); freq P1Y.
iso_queue_snapshot_summary: the ISO interconnection queues summarized from their own snapshots: MW and requests by grid, status and fuel group; entered, completed and withdrawn by year; months from request to in-service (derived, session 2953). entity iso_queue:<grid>:<fuel group> (the snapshot, ts_utc its day) or iso_queue:<grid> (by year, freq P1Y); variables <status>_mw and _count; entered_, completed_, withdrawn_ (mw and count); in_service_dated; median_months_to_in_service (at 5 or more dated requests).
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
Niche: Projects that leave the interconnection queue. Geography: United States. The report's scope, already written: in scope: (your in-scope items). Sub-segments: (your sub-segments). Out of scope: (your out-of-scope items). A company or a capital row belongs in the report only when what it does is in that scope and in the geography (a maker of fuel is not in a report whose scope leaves fuel out; a company that builds elsewhere is not in a US report), and the companies cover every sub-segment the notes give a company for. A capital row is one award, loan or round that one named recipient received: never a program, an appropriation, a funding opportunity or a group of applicants; investors names who pays (for a federal award, the agency); and each award of a set is its own row. A company's latest round and its capital row say the same thing (the same date, amount and lead investors). An event that more than one place of your answer tells (a row, a risk, an open question, the list of the year) has one state, the latest the notes give: where a later passage supersedes an earlier one (a filing later withdrawn, a pause later lifted, a plan later closed), every place gives the later state as a fact with its date, and none gives the earlier state as today's or hedges it ("a later source reports"). Say a fact once, in the place it belongs; do not repeat a sentence across places. Capital: where money goes in this niche, from public sources only (programs, grants, loans, project finance, announced rounds), each row dated and cited. Incumbents: every company the notes name as active in the niche, the established ones and the newer ones, and never fewer private venture-backed companies than the notes name with a funding round: a reader of this table is a venture investor; each sub-segment the scope names has a company where the notes name one that works in it (for storage on a grid, the owners and operators of the batteries there and the makers whose systems they install), and a company a capital row names that builds, owns or operates in the niche has a row here too; kind is what the company is in the niche (for example "Reactor developer"); metric is "Role in the niche" and value is one line from the sources on what it does there, in words: a figure is written in it only when the figure is the point of the line and a cited passage gives it. status is Public when the notes say the company is listed on an exchange (then ticker is its ticker, else empty), Private when the notes say it is privately held or give it a venture round and no listing, or when a listing it filed or launched was postponed or withdrawn (say so in value, with the month), Subsidiary when the notes say another company owns it (name the owner in value), State-owned, Government or Nonprofit as the notes say, and "Not stated" when the notes do not say: never guess a status. latest_round, for a company that is not listed: its latest announced funding round exactly as the notes give it, in the form "Series B, USD 60 million, March 2026, led by <investor>" with only the parts the notes give, and latest_round_sources the sources that give it; empty for a listed company and when the notes give no round. In a capital row, amount holds one figure and its scale and nothing else (2.7 billion, up to 1.9 billion); what it is for goes in kind, and a row is one award or round to one recipient. A company a state owns (Orano, Urenco's state shareholders) is State-owned, never Public; a company listed outside the United States is Public with its exchange in ticker ("LSE: GTC"). The round's name is the source's own ("Series B", "growth equity", "financing"): never a remark of yours about it. value says what the company makes or does in the niche, never that a page names or lists it; a company of which the notes say nothing more than its name is left out. as_of is the date of the newest fact in the row. At most eighteen companies (when the notes name more, those the notes say most about, with every private venture-backed one that has a round) and at most twelve capital rows (the largest and the latest, private rounds among them). Where the notes give a company two rounds, latest_round is the later one; where two sources give one round, cite the company's release or the established press before a list or a blog. Risks: what could go wrong for the market as it stands on 15 December 2026, each cited: a risk that a later law, ruling or event in the notes has settled is not a risk (where the notes say a credit was kept to 2033, never ask whether it will be extended); not_known names the one thing still open today that a reader could look up. Write a lender's or an agency's name in full the first time. The report is neutral: it describes the market and never argues which company or approach will win, never ranks companies and never recommends an investment. In the report's own sentences write "datacenter" as one word, and money as USD before the figure with "per" for a rate (USD 600 per kW, USD 1.2 billion), never a dollar sign. In a sentence write a date in words (29 October 2026, October 2026), never as 2026-10-29; a field named date or as_of holds YYYY-MM-DD, YYYY-MM or YYYY and nothing else. Never write a market size, a growth rate to a future year or any forecast of a market's value, whoever published it. Never write "the notes", "the sources" or "the niche" as the subject of a sentence: state the fact itself. Write a body's or a program's name in full the first time (the Office of Energy Dominance Financing), never a bare abbreviation a reader could take for another body. A count of things (reactors, plants, units) changes by a number, never by a percent: write "one more than in 2025", never "up 1.1%". A trend's title and Fact say what its series measures and nothing more: when the series measures a neighbouring thing (generators' time in a queue, the whole fleet's capacity), say what it measures and never that it measures, governs or was caused by the niche's own subject; a title gives no cause and no comparison its series cannot show.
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
Niche: Projects that leave the interconnection queue

For each trend write the trend's Fact, two sentences at most. The first states the trend with its number: from the series when one is given (its latest value, the change from a year earlier, and one longer change: over five or ten years when the series' lines give it, else since its highest value, never from a first year decades back; each as the series' own lines give it; a monthly or weekly value is compared with the same period a year earlier, never with the period just before it), else from the cited passages. The second, only when the cited passages support it, says what they report this means for the niche, with their number; when a trend's block names the year's events of the month of its highest value, the second sentence names the event that bears on it (what happened, its date) as its line and passages give it, with their sources, and never sets a passage's other figure for the series' own measure beside the series' value. State each figure plainly, as a publisher would (what is counted, its value and unit, the period), and say exactly what the series counts, in the words of its table's description when one is given, never as something broader; never write the words "the series", "the passages", "the cited passages" or "the sources report", and write a date in words (19 June 2026), never as 2026-06-19. Take every number from the series or the cited passages only, never from the claim alone: a number that is not in them is not written. Write a series' values rounded to whole numbers with thousands separators (1,503,310), or to one decimal below 100, in the series' own unit; a price or a rate per unit (USD per Mcf, USD per MWh, cents per kWh) keeps the decimals its series gives (USD 6.95 per Mcf, never 7.0); compare its latest value with an earlier year it holds that is not zero. When a passage gives a figure for the same thing as the series in another unit or scope, write the series' figure and say what the series counts; never set two figures that disagree side by side. When a series is given, every value of its own measure in the Fact (each year's level, each change) is the series' value for that year; a passage's other value for the same measure and year, even one close to it, is not written. For each trend that has a series also write its title again, in title: at most twelve words, sentence case, no figure, saying what the series' own figures show and in the direction they show it. A title that says rising or growing over figures that fell or stood still is wrong; so is a title that names a subject the series does not count (datacenters over a series of generation projects, new reactors over a count of the operating fleet): name what is counted. For a trend with no series, title is empty. A yearly value is the value for that year ("in 2025"), never for its first day. A passage's count "since" a year or "so far" is as of the passage's own date: write it with that date, or leave it out; never as today's. Say what kind of thing a series counts (power plants, reactors, utilities' purchases), so that no reader takes a neighbouring measure for the niche's own. Then: timing, two sentences of evidence that the market is not clear from the sources: the stage is printed beside them, so never write "the market is ..." or name the stage; give the two facts that show it; capital, two sentences on where money goes, from the rows: the first on the largest public money (loans, awards, grants of a government) when the rows hold any, and nothing of public money when they hold none (a private equity firm's commitment and a bank's loan are private money), the second on the largest private rounds when the rows hold any, each with its amount and month; incumbents, one sentence on who the companies are and what kinds they fall into (write "companies", never the word "incumbents").

Trend 1: (your title of trend 1)
Claim (cited): (your claim of trend 1)
Cited passages: none
Series: MW of interconnection requests withdrawn in the year, United States (Berkeley Lab's Queued Up file, by withdrawal date) (MW), ERW: 2013: 65786.3; 2014: 57400.9; 2015: 59987.8; 2016: 66843.5; 2017: 86402.8; 2018: 93866.9; 2019: 144188.1; 2020: 176331.2; 2021: 127612.2; 2022: 130016.1; 2023: 211169.9; 2024: 338067.1; 2025: 429419; change from the period before, 2024 to 2025: 27% (27.0%), a difference of 91351.9; change over five years, 2020 to 2025: 144% (143.5%), a difference of 253087.8; change over ten years, 2015 to 2025: 616% (615.8%), a difference of 369431.2; highest value 429419 in 2025; lowest value 9830 in 2000; 26 values
What the series' table holds: U.S. interconnection queue requests, Berkeley Lab's Queued Up data file. # Shape: entities (docs/datastandard.md v0). One row per interconnection request; entity_type project; entity_id lbnl:<transmission provider entity>:<queue id> (a repeated pair takes its row number); status from q_status (operational is operating); status_date the online date (operating), the withdrawal date (withdrawn) or the request date; capacity_mw mw_1 + mw_2 + mw_3; Berkeley Lab's own fields after (ia_phase is IA_phase_clean, lbnl_entity is entity).

Trend 2: (your title of trend 2)
Claim (cited): (your claim of trend 2)
Cited passages: none
Series: MW of requests entering the interconnection queue in the year, United States, all technologies (MW), ERW: 2013: 84706.7; 2014: 126945.1; 2015: 148623; 2016: 213252.5; 2017: 244175.8; 2018: 319132.3; 2019: 364265; 2020: 380010.3; 2021: 577744.2; 2022: 681952.5; 2023: 861011.3; 2024: 536732.3; 2025: 549988.1; change from the period before, 2024 to 2025: 2% (2.5%), a difference of 13255.8; change over five years, 2020 to 2025: 45% (44.7%), a difference of 169977.8; change over ten years, 2015 to 2025: 270% (270.1%), a difference of 401365.1; highest value 861011.3 in 2023; lowest value 8749 in 1997; change since the highest value, 2023 to 2025: -36% (-36.1%), a difference of -311023.2; 29 values
What the series' table holds: the interconnection queue summarized by grid and technology. freq P1Y. Entity queue:<grid>:<technology>. By year entered (ts_utc the first day of that year): requests_entered, mw_entered and requests_ and mw_ for active, suspended, operating, withdrawn. By operation year: on_median_years_to_operation, on_requests_dated. For the whole file (ts_utc 2025-01-01): total_, past_ and median_years_to_operation. Definitions: docs/methods/interconnection_queue_summary.md.

Trend 3: (your title of trend 3)
Claim (cited): (your claim of trend 3)
Cited passages: none
Series: projects that began operating in the year in Berkeley Lab's sample, United States (count), ERW: 2013: 102; 2014: 108; 2015: 164; 2016: 180; 2017: 138; 2018: 152; 2019: 153; 2020: 227; 2021: 200; 2022: 176; 2023: 265; 2024: 335; 2025: 294; change from the period before, 2024 to 2025: -12% (-12.2%), a difference of -41; change over five years, 2020 to 2025: 30% (29.5%), a difference of 67; change over ten years, 2015 to 2025: 79% (79.3%), a difference of 130; highest value 335 in 2024; lowest value 49 in 2004; change since the highest value, 2024 to 2025: -12% (-12.2%), a difference of -41; 22 values
What the series' table holds: interconnection request to operation by grid and year of operation, 2026 edition (through 2025). entity lbnl_durations:<grid> (the seven ISOs, west, southeast, us); variables median_months, p25_months, p75_months (unit month: 30.4375 days), projects (count), mw (MW), median_months_5y and projects_5y (the five years ending ts_utc's year); ts_utc 1 January of the year the projects began operating; freq P1Y.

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
You pick, from a list of policy actions, those that bear directly on a niche, by event_id. Pick at most ten, the ones that bear on it most directly, and never two notices of the same docket or project (keep the newest). why_it_matters is at most sixteen words that say what the action does and to whom (the plant, the company or the rule it names), taken from its title, and never the title's own words in the same order: a plain statement, with no word of judgment (signals, demonstrates, momentum, validates, major). Leave fact empty. An action bears directly only when it names the niche's own subject: its technology, its product or the rule that governs it. An action about a neighbouring technology, another fuel, a single project elsewhere or the grid at large is not picked; three that bear on the niche are better than ten that pad, and none is an answer. An action that keeps things as they are (a licence renewed, ownership transferred in a merger, a plant's continued operation) is not picked unless the niche itself names renewals, ownership or that plant's restart. The report is neutral: it describes the market and never argues which company or approach will win, never ranks companies and never recommends an investment.
```

### Message

```text
Niche: Projects that leave the interconnection queue

Candidate policy actions (the ERW table policy_actions):
federalregister:2026-03943 | NRC notice 2026-02-27 | SMR, LLC; Pioneer Units 1 and 2; Phased Construction Permit Application-Limited Work Authorization
federalregister:2025-19675 | DOE rule 2025-10-28 | Energy Dominance Financing Amendments
federalregister:2026-02521 | NRC notice 2026-02-09 | Duke Energy Carolinas, LLC; Belews Creek; Belews Creek Early Site Permit Application
federalregister:2026-18516 | NRC notice 2026-09-11 | Virginia Electric and Power Company, (Doing Business as Dominion Energy Virginia); North Anna Site; Early Site Permit Renewal Application
doe:0bc976d9b4ef | DOE press_release 2026-09-21 | Energy Department Announces $99 Million for 21 Projects to Advance U.S. Geothermal Energy Development
federalregister:2026-10498 | FERC proposed_rule 2026-05-27 | Revisions to the Blanket Certificate Program
nrc:be1afcf8bf45 | NRC press_release 2026-06-17 | NRC Finalizes Fee Rule to Increase Cost Certainty and Lower Barriers for Nuclear Energy Projects
federalregister:2026-02422 | FERC notice 2026-02-06 | Great River Hydro, LLC; Notice of Availability of the Final Environmental Impact Statement for the Vernon, Bellows Falls, and Wilder Hydroelectric Projects
federalregister:2026-02423 | FERC notice 2026-02-06 | FirstLight MA Hydro LLC; Northfield Mountain LLC: Notice of Availability of the Final Environmental Impact Statement for the Turners Falls Hydroelectric and Northfield Mountain Pumped Storage Projects
federalregister:2026-07796 | NRC notice 2026-04-22 | NextEra Energy Duane Arnold, LLC; Duane Arnold Energy Center; Applications for Amendments to Renewed Facility License Involving Proposed No Significant Hazards Consideration Determination and Containi
doe:c918f92d8a97 | DOE press_release 2026-10-22 | Energy Department Announces Over $125 Million for 63 Projects Across 16 States to Lower Energy Costs, Expand Electricity Access, and Advance Economic Development for America’s Tribal Communities
federalregister:2026-20882 | FERC notice 2026-10-13 | Great Lakes Hydro America, LLC; Notice of Intent To Prepare an Environmental Impact Statement for the Penobscot Mills and Ripogenus Hydroelectric Projects, Schedule for Environmental Review, and Reque
federalregister:2026-04742 | NRC notice 2026-03-11 | Vistra Operations Company LLC, and Energy Harbor Nuclear Generation, LLC; Perry Nuclear Power Plant, Unit No. 1; Application for Amendment to Renewed Facility Operating License Involving Proposed No S
federalregister:2026-03626 | NRC notice 2026-02-24 | Constellation Energy Generation, LLC; Christopher M. Crane Clean Energy Center; Applications for Amendments to Renewed Facility License Involving Proposed No Significant Hazards Consideration Determin
federalregister:2026-07704 | NRC notice 2026-04-21 | Applications for Amendments to Facility Operating Licenses Involving Proposed No Significant Hazards Consideration Determination and Containing Sensitive Unclassified Non-Safeguards Information and Or
federalregister:2026-14314 | NRC notice 2026-07-16 | Eden Radioisotopes, LLC; Construction Permit Application
federalregister:2026-16115 | NRC notice 2026-08-07 | Energy Solutions, LLC; Application for Class A Low-Level Radioactive Waste Import License
federalregister:2025-21747 | NRC notice 2025-12-02 | Applications for Amendments to Facility Operating Licenses Involving Proposed No Significant Hazards Consideration Determination and Containing Sensitive Unclassified Non-Safeguards Information and Or
federalregister:2026-03379 | Interior notice 2026-02-20 | Deepwater Horizon Oil Spill Louisiana and Open Ocean Trustee Implementation Groups; Final Joint Restoration Plan and Environmental Assessment #1: Wetlands, Coastal, and Nearshore Habitats, Federally M
federalregister:2025-20902 | FERC notice 2025-11-25 | Authorizations for Certain Post-Licensing Activities at Hydroelectric Projects
federalregister:2026-16175 | FERC notice 2026-08-07 | PJM Interconnection, L.L.C., AEP Appalachian Transmission Company, Inc., AEP Indiana Michigan Transmission Company, Inc., AEP Kentucky Transmission Company, Inc., AEP Ohio Transmission Company, Inc., 
federalregister:2026-22395 | NRC notice 2026-11-03 | Application for Amendments to Facility Operating Licenses Involving Proposed No Significant Hazards Consideration Determination and Containing Sensitive Unclassified Non-Safeguards Information and Ord
federalregister:2026-01552 | NRC notice 2026-01-27 | Applications for Amendments to Facility Operating Licenses Involving Proposed No Significant Hazards Consideration Determination and Containing Sensitive Unclassified Non-Safeguards Information and Or
federalregister:2026-05685 | NRC notice 2026-03-24 | Applications for Amendments to Facility Operating Licenses Involving Proposed No Significant Hazards Consideration Determination and Containing Sensitive Unclassified Non-Safeguards Information and Or
federalregister:2026-10419 | NRC notice 2026-05-26 | University of Illinois Urbana-Champaign; Construction Permit Application
federalregister:2026-20432 | NRC notice 2026-10-06 | Applications for Amendments to Facility Operating Licenses Involving Proposed No Significant Hazards Consideration Determination and Containing Sensitive Unclassified Non-Safeguards Information and Or
federalregister:2025-23968 | NRC notice 2025-12-30 | Applications for Amendments to Facility Operating Licenses Involving Proposed No Significant Hazards Consideration Determination and Containing Sensitive Unclassified Non-Safeguards Information and Or
federalregister:2026-16309 | NRC notice 2026-08-11 | Application for Amendments to Facility Operating Licenses Involving Proposed No Significant Hazards Consideration Determination and Containing Sensitive Unclassified Non-Safeguards Information and Ord
federalregister:2026-03625 | NRC notice 2026-02-24 | Applications for Amendments to Facility Operating Licenses Involving Proposed No Significant Hazards Consideration Determination and Containing Sensitive Unclassified Non-Safeguards Information and Or
federalregister:2026-12062 | NRC notice 2026-06-16 | Applications for Amendments to Facility Operating Licenses Involving Proposed No Significant Hazards Consideration Determination and Containing Sensitive Unclassified Non-Safeguards Information and Or
federalregister:2026-14116 | NRC notice 2026-07-14 | Applications for Amendments to Facility Operating Licenses Involving Proposed No Significant Hazards Consideration Determination and Containing Sensitive Unclassified Non-Safeguards Information and Or
federalregister:2025-23643 | FERC notice 2025-12-23 | Authorizations for Certain Post-Licensing Activities at Hydroelectric Projects Notice Granting Extension of Time
federalregister:2026-13044 | Interior notice 2026-06-29 | Deepwater Horizon Oil Spill Mississippi Trustee Implementation Group Draft Restoration Plan 5 and Environmental Assessment: Nutrient Reduction and Birds
federalregister:2026-17775 | NRC notice 2026-09-01 | Perma-Fix Northwest Richland, Inc.; Export License Amendment Application
federalregister:2025-20866 | FERC notice 2025-11-25 | Battenkill Hydro Associates; Notice of Scoping Period Requesting Comments on Environmental Issues for the Proposed Upper and Middle Greenwich Hydroelectric Projects
federalregister:2026-18220 | NRC notice 2026-09-08 | Application for Amendment to Facility Operating License Involving Proposed No Significant Hazards Consideration Determination and Containing Sensitive Unclassified Non-Safeguards Information and Order
federalregister:2026-01474 | FERC notice 2026-01-27 | PJM Interconnection, L.L.C.; Notice Granting Motion To Hold Proceeding in Abeyance
federalregister:2026-17646 | NRC notice 2026-08-28 | UniTech Services Group LLC; Export License Renewal Application
federalregister:2026-15779 | FERC notice 2026-08-04 | PJM Interconnection, L.L.C.
federalregister:2026-22286 | NRC notice 2026-11-02 | Perma-Fix Northwest Richland, Inc.; Export License Renewal Application
```

### The answer's fields (its JSON schema, as a list)

- fact: string
- actions: a list of objects with
  - event_id: string
  - why_it_matters: string

Calls captured and not shown (a repeat or a check): write: facts, timing, capital, incumbents (again)

## The chart blocks the run prints under each drawn trend (made in code, copied as they are)

Trend 1:
Chart: MW of interconnection requests withdrawn in the year, United States (Berkeley Lab's Queued Up file, by withdrawal date) (MW), 26 values, 2000-01-01 to 2025-01-01; series id erw:lbnl_interconnection_queue|lbnl_withdrawn:US|withdrawn_mw
Source: Berkeley Lab, via ERW table lbnl_interconnection_queue (the capacity of the requests Berkeley Lab's Queued Up file marks withdrawn, summed by the year of their withdrawal date; a withdrawn request with no withdrawal date is counted in no year), retrieved 2 October 2026.
Values (period: value): 2000-01-01: 9830; 2001-01-01: 25057.9; 2002-01-01: 59004.8; 2003-01-01: 37350.1; 2004-01-01: 21742.8; 2005-01-01: 18003.2; 2006-01-01: 23676.1; 2007-01-01: 32119; 2008-01-01: 100240; 2009-01-01: 82755.4; 2010-01-01: 57858.7; 2011-01-01: 85228.5; 2012-01-01: 115586.9; 2013-01-01: 65786.3; 2014-01-01: 57400.9; 2015-01-01: 59987.8; 2016-01-01: 66843.5; 2017-01-01: 86402.8; 2018-01-01: 93866.9; 2019-01-01: 144188.1; 2020-01-01: 176331.2; 2021-01-01: 127612.2; 2022-01-01: 130016.1; 2023-01-01: 211169.9; 2024-01-01: 338067.1; 2025-01-01: 429419

Trend 2:
Chart: MW of requests entering the interconnection queue in the year, United States, all technologies (MW), 29 values, 1997-01-01 to 2025-01-01; series id erw:interconnection_queue_summary|queue:us:all|mw_entered
Source: Berkeley Lab, via ERW table interconnection_queue_summary, retrieved 2 October 2026.
Values (period: value): 1997-01-01: 8749; 1998-01-01: 29495; 1999-01-01: 107994; 2000-01-01: 127609.6; 2001-01-01: 167088.3; 2002-01-01: 59975.2; 2003-01-01: 61268.1; 2004-01-01: 59250.3; 2005-01-01: 90219; 2006-01-01: 161426.8; 2007-01-01: 274075.7; 2008-01-01: 264242.7; 2009-01-01: 108776.4; 2010-01-01: 120003.5; 2011-01-01: 125510; 2012-01-01: 90313.8; 2013-01-01: 84706.7; 2014-01-01: 126945.1; 2015-01-01: 148623; 2016-01-01: 213252.5; 2017-01-01: 244175.8; 2018-01-01: 319132.3; 2019-01-01: 364265; 2020-01-01: 380010.3; 2021-01-01: 577744.2; 2022-01-01: 681952.5; 2023-01-01: 861011.3; 2024-01-01: 536732.3; 2025-01-01: 549988.1

Trend 3:
Chart: projects that began operating in the year in Berkeley Lab's sample, United States (count), 22 values, 2004-01-01 to 2025-01-01; series id erw:interconnection_durations_summary|lbnl_durations:us|projects
Source: Berkeley Lab, via ERW table interconnection_durations_summary, retrieved 10 December 2026.
Values (period: value): 2004-01-01: 49; 2005-01-01: 63; 2006-01-01: 76; 2007-01-01: 96; 2008-01-01: 114; 2009-01-01: 97; 2010-01-01: 107; 2011-01-01: 122; 2012-01-01: 141; 2013-01-01: 102; 2014-01-01: 108; 2015-01-01: 164; 2016-01-01: 180; 2017-01-01: 138; 2018-01-01: 152; 2019-01-01: 153; 2020-01-01: 227; 2021-01-01: 200; 2022-01-01: 176; 2023-01-01: 265; 2024-01-01: 335; 2025-01-01: 294

