# The writer's packet: Time to connect new power plants to the grid (United States), Way 1, chain 930

Built 2026-12-15T19:35:49Z by `runs/c930/packet.py` with no model call: Thesis Builder's own run (`warehouse/thesis/run.py`, execute_market) was called with a stand-in for the model, and each call its writer is given is below, word for word as the run built it. The run's paid research passes were not made (research: the market; research: companies, the last twelve months, open questions), so the notes hold only the events store's block (`runs/c905/events/events_time-to-connect-new-power-plants-to-the-grid-united-states.json`) and its pages as numbered sources. The small call for the series' words was not made (the run goes on with the niche's own words, as when it fails). Calls B and C are built on placeholders of the answers before them, written "(your ...)": the writer fills them with its own answers to the calls before.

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
The year's events (20, found by the events stage on 2026-12-14). Each line was read on the primary page it cites: a company's own release, an agency's, a regulator's or a grid operator's own page, an SEC filing or the established press. Rank 1 is what a principal opens the report for. Where a line and a later passage differ on one fact, the line stands:
- 2026-12 | rank 1 | law, tax guidance or tariff | President Donald Trump signed the Bipartisan American Affordability and Jobs Act into law, which includes Section 2110 directing FERC to start a rulemaking requiring utilities to use computing technologies such as artificial intelligence to expedite interconnection studies. [S20, S21]
- 2026-11-20 | rank 1 | order or decision of a regulator, a commission, a governor or a court | The Federal Energy Regulatory Commission approved the Midcontinent Independent System Operator's plan for clearing its legacy interconnection queue, including a chance for developers to withdraw nonviable projects without penalty. [S19]
- 2026-06 | rank 1 | order or decision of a regulator, a commission, a governor or a court | The Public Utility Commission of Texas approved ERCOT Planning Guide Revision Request 145, which establishes the Batch Zero interconnection process for large loads of 75 MW or more. [S12]
- 2026-06-09 | rank 1 | order or decision of a regulator, a commission, a governor or a court | The Federal Energy Regulatory Commission approved PJM Interconnection's proposed expedited interconnection track. [S15]
- 2025-12-18 | rank 1 | order or decision of a regulator, a commission, a governor or a court | The Federal Energy Regulatory Commission issued an order on a show cause proceeding on co-location arrangements, directing compliance filings, establishing a paper hearing and granting in part and denying in part a complaint. [S1]
- 2026-11-17 | rank 2 | loan, guarantee, award or programme | The U.S. Department of Energy's Office of Energy Dominance Financing offered a conditional commitment of up to USD 2.8 billion for Wyoming Intertie, a 106-mile transmission project in southeastern Wyoming under development by Grid United. [S18]
- 2026-11-11 | rank 2 | construction, first operation or restart step | Tapestry completed the first deployment of its HyperQ AI platform for PJM Interconnection's Cycle 1 interconnection review. [S22]
- 2026-07-08 | rank 2 | loan, guarantee, award or programme | The Department of Energy closed a USD 3.26 billion loan to AEP Texas to help fund nearly 100 transmission projects like reconductoring existing lines and building new infrastructure. [S17]
- 2026-06 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The Federal Energy Regulatory Commission issued an order on rehearing, clarification, compliance filing and paper hearing regarding co-located load and eligible customers taking transmission service on behalf of co-located load in PJM. [S13]
- 2026-06-05 | rank 2 | construction, first operation or restart step | Pattern Energy's SunZia wind and transmission projects, combined the largest clean energy infrastructure project in U.S. history, are delivering power to California customers. [S14]
- 2026-05 | rank 2 | record or published count | ERCOT reported tracking 438 GW of Large Load Interconnection requests and 452 GW of Generation Interconnection requests. [S10]
- 2026-05-12 | rank 2 | market design or grid operator's rule | The California ISO found the need for 38 transmission projects, an estimated billion of investment at full buildout over the next years, in its revised draft 2025-2026 transmission plan. [S11]
- 2026-04-16 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The Federal Energy Regulatory Commission accepted in part PJM Interconnection's compliance filing on clarifying that aspects of its generator interconnection process apply to interconnection customers seeking to serve co-located load. [S9]
- 2026-02-12 | rank 2 | market design or grid operator's rule | The PJM Interconnection's board approved a transmission expansion plan. [S8]
- 2026-01 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The Federal Energy Regulatory Commission approved the Southwest Power Pool's High Impact Large Load initiative, establishing protocols intended to accelerate interconnection of large loads and associated new generating resources. [S2]
- 2026-01 | rank 2 | construction, first operation or restart step | Avangrid began operations scheduled on the New England Clean Energy Connect transmission line, a 1,200 MW HVDC line connecting Québec to New England. [S3, S4]
- 2026-01 | rank 2 | order or decision of a regulator, a commission, a governor or a court | A judge granted the Empire Wind project a preliminary injunction allowing construction to resume off New York's coast. [S5]
- 2026-01-22 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The Federal Energy Regulatory Commission upheld its decisions approving temporary fast-track generator interconnection processes for the Midcontinent Independent System Operator and the Southwest Power Pool. [S7]
- 2026-01-13 | rank 2 | order or decision of a regulator, a commission, a governor or a court | A federal judge ruled that Ørsted can resume construction of its nearly complete, 704-megawatt Revolution Wind project off the coast of Rhode Island. [S6]
- 2026-06-30 | rank 3 | loan, guarantee, award or programme | The U.S. Department of Energy completed an environmental review of a proposed federal loan guarantee to Interstate Power and Light Company for the Bobcat Energy Center in Marshall County, Iowa. [S16]




Numbered web sources (id, title, URL, the passages cited from each):
S1 | 193 FERC ¶ 61,217 UNITED STATES OF AMERICA | https://www.ferc.gov/sites/default/files/2025-12/E-1%20EL25-49-000.pdf | cited: ORDER ON SHOW CAUSE PROCEEDING, DIRECTING COMPLIANCE FILINGS,

ESTABLISHING PAPER HEARING, AND GRANTING IN PART AND DENYING

IN PART COMPLAINT

(Issue... | PJM Interconnection, L.L.C. PJM Interconnection, L.L.C. ORDER ON SHOW CAUSE PROCEEDING, DIRECTING COMPLIANCE FILINGS, ESTABLISHING PAPER HEARING, AND GRANTING IN PART AND DENYING IN PART COMPLAINT (Issued December 18, 2025) On March 24, 2025, PJM Interconnection, L.L.C. EL25-49-000, to comply with t
S2 | FERC to Act on Large Load Interconnection Docket by June 2026 | https://www.ferc.gov/news-events/news/ferc-act-large-load-interconnection-docket-june-2026 | cited: - Approving the Southwest Power Pool’s High Impact Large Load (HILL) initiative in January 2026, establishing new protocols intended to accelerate the...
S3 | Finally, New England’s clean-energy transmission line… | https://www.canarymedia.com/articles/transmission/new-england-clean-energy-connect-come-online | cited: Avangrid, the developer of the transmission line, told Maine utility regulators earlier this month that **operations are scheduled to begin on Jan. 16... | 12 January 2026

As soon as this Friday, the New England Clean Energy Connect transmission line could begin commercial operations.


S4 | National Transmission Needs Study Draft for Consultation and Public Comment July 2026 | https://www.energy.gov/documents/national-transmission-needs-study-draft-july-2026 | cited: Part of the investment portfolio includes the **New England Clean Energy Connect project, a 1,200 MW high-voltage direct current (HVDC) line connectin...
S5 | Trump's plan to stall offshore wind projects hits more legal snags | https://www.axios.com/2026/01/15/trump-offshore-wind-court | cited: A judge on Thursday handed the Trump administration another setback in its quest to thwart offshore wind projects, **granting the Empire Wind project ...
S6 | Judge blocks Trump’s latest pause on a major offshore… | https://www.canarymedia.com/articles/offshore-wind/judge-blocks-trump-revolution-orsted-order | cited: (Ørsted)

A federal judge has ruled that Ørsted can resume the construction of its nearly complete, 704-megawatt Revolution Wind project off the coast... | A federal judge has ruled that Ørsted can resume the construction of its nearly complete, 704-megawatt Revolution Wind project off the coast of Rhode Island.
S7 | FERC upholds MISO, SPP fast-track generator reviews | https://www.utilitydive.com/news/ferc-miso-spp-fast-track-generator-eras/810343/ | cited: Among various decisions, the Federal Energy Regulatory Commission on Jan. 22, 2026, upheld its decisions approving temporary fast-track **generator in... | Among various decisions, the Federal Energy Regulatory Commission on Jan. 22, 2026, upheld its decisions approving temporary fast-track generator inte...
S8 | PJM board approves $11.8B transmission expansion plan | https://www.utilitydive.com/news/pjm-rtep-transmission-expansion-plan-dominion-nextera-exelon/812311/ | cited: The PJM Interconnection’s board on Feb. 12, 2026, approved a transmission expansion plan that includes Dominion Energy’s Virginia utility building **r... | The PJM Interconnection’s board on Feb. 12, 2026, approved a transmission expansion plan that includes Dominion Energy’s Virginia utility building rou...
S9 | 195 FERC ¶ 61,211 UNITED STATES OF AMERICA | https://www.ferc.gov/sites/default/files/2026-06/EL26-67-000.pdf | cited: conditions.45 Additionally, the Commission found that PJM’s behind the meter generation rules were no longer just and reasonable.46 The Commission directed PJM to file a compliance filing to revise its Tariff: (1) to set forth specific terms and conditions that an interconnection customer in PJM see | apply to interconnection customers seeking to serve co-located load was **accepted in part** on **April 16, 2026**.  | PJM Interconnection, L.L.C. Interconnection Customers Serving Electrically Proximate Large Load and Co- Located Load ................................................................................................................ In particular, stakeholders have expressed concerns that large loads a
S10 | PUBLIC Item 8: Interconnection and Grid Analysis Update Jeff Billo Vice | https://www.ercot.com/files/docs/2026/05/24/8-Interconnection-and-Grid-Analysis-Update.pdf | cited: Item 8: Interconnection and Grid Analysis Update

Board of Directors Meeting

June 1-2, 2026

• ERCOT is tracking ~438 GW of Large Load Interconnectio... | Item 8: Interconnection and Key Takeaways Grid Analysis Update • ERCOT is tracking ~438 GW of Large Load Interconnection requests and ~452 GW of Jeff Billo Generation Interconnection requests. Large Load Interconnection Requests PUBLIC ERCOT is tracking 438 GW of Large Load Interconnection Requests 
S11 | revised-draft-2025-2026-transmission-plan-may- ... | https://www.caiso.com/documents/revised-draft-2025-2026-transmission-plan-may-2026.pdf | cited: The ISO is not

**REVISED DRAFT 2025-2026 ISO TRANSMISSION PLAN MAY 12, 2026**

To achieve these outcomes, the ISO has found the need for 38 transmiss...
S12 | ~* TEX>~ PUBL~ 4 Filing Receipt Filed Date - 2026-07-20 11:38:56 AM | https://interchange.puc.texas.gov/Documents/58317_18_1666954.PDF | cited: **In June 2026, the PUCT approved ERCOT Planning Guide Revision Request (PGRR) 145**, · In February 2026, the PUCT initiated a rulemaking under Projec... | Electric generation that was

In June 2026, the PUCT approved ERCOT Planning Guide Revision Request (PGRR) 145,

which establishes the "Batch Zero" in... | Enhanced ERCOT's transmission planning processes In June 2026, the PUCT approved ERCOT Planning Guide Revision Request (PGRR) 145, which establishes the "Batch Zero" interconnection process for large loads-i.e., loads that are 75 MW or more in size.
S13 | 195 FERC ¶ 61,209 UNITED STATES OF AMERICA | https://www.ferc.gov/sites/default/files/2026-06/EL25-49-002_0.pdf | cited: ER26-1479-000

AD24-11-001

EL25-20-001

(consolidated)

ORDER ON REHEARING, CLARIFICATION, COMPLIANCE FILING, AND PAPER

HEARING

(Issued June 18, 20... | - 3 -

Co-Located Load and Eligible Customers taking transmission service on behalf of

Co-Located Load.^**2**

The Commission directed PJM to file, w...
S14 | Massive SunZia Wind Project Starts Commercial Operation - RTO Insider | https://www.rtoinsider.com/133829-massive-sunzia-wind-project-starts-commercial-operation/ | cited: Jun 5, 2026 | Elaine Goodman Pattern Energy’s SunZia wind and transmission projects - which combined are the largest clean energy infrastructure proje... | Pattern Energy’s massive SunZia wind and transmission projects are now delivering power to California customers. Pattern Energy’s massive SunZia wind and transmission projects are now delivering power to California customers. Massive SunZia Wind Project Starts Commercial Operation Pattern Energy’s m
S15 | FERC approves PJM fast-track review for ‘shovel-ready’ power projects | https://www.utilitydive.com/news/ferc-pjm-fast-track-expedited-interconnection-eit/822479/ | cited: **The Federal Energy Regulatory Commission on June 9, 2026, approved the PJM Interconnection’s proposal for an “expedited interconnection track” proce... | Published June 10, 2026

The Federal Energy Regulatory Commission on June 9, 2026, approved the PJM Interconnection’s proposal for an “expedited inter... | - Under the process, PJM will consider up to 10 interconnection requests a year on a fast-track basis for new or uprated capacity resources of at leas...
S16 | 1 Department of Energy Washington, DC 20585 June 30, 2026 | https://www.energy.gov/documents/ipl-bobcat-energy-center-environmental-review-completion-letter | cited: Initiation of Environmental Review for a Proposed **Federal Loan** Guarantee to Interstate Power and Light Company for the Bobcat Energy · Center in M... | Department of Energy, Office of Energy Dominance Financing Completion of Environmental Review for a Proposed Federal Loan Guarantee to Interstate Power and Light Company for the Bobcat Energy Center in Marshall County, Iowa Dear Mr. As provided in the letter dated April 16, 2026, the United States D
S17 | DOE closes $3.26 billion transmission loan to AEP Texas | https://www.latitudemedia.com/news/doe-3-26-billion-transmission-loan-aep-texas/ | cited: July 8, 2026

The Department of Energy said today that it closed a $3.26 billion loan to AEP Texas to help fund nearly 100 transmission projects like ... | DOE closes $3.26 billion transmission loan to AEP Texas DOE closes $3.26 billion transmission loan to AEP Texas The Department of Energy said today that it closed a $3.26 billion loan to AEP Texas to help fund nearly 100 transmission projects like reconductoring existing lines and building new infra
S18 | DOE Offers $2.8B Conditional Loan for 1.8-GW Wyoming Link Between Eastern and Western Grids | https://www.powermag.com/doe-offers-2-8b-conditional-loan-for-1-8-gw-wyoming-link-between-eastern-and-western-grids/ | cited: **DOE** Offers $2.8B Conditional **Loan** for 1.8-GW Wyoming Link Between Eastern and Western Grids

# DOE Offers $2.8B Conditional Loan for 1.8-GW Wy... | The DOE’s Office of Energy Dominance Financing (EDF) announced the conditional commitment on Nov. 17 for the up-to-1,800-MW project, under development... | Department of Energy (DOE) has offered up to $2.8 billion in conditional financing for Wyoming Intertie, a proposed 106-mile transmission project Department of Energy (DOE) has offered up to $2.8 billion in conditional financing for Wyoming Intertie, a proposed 106-mile transmission project DOE Offe
S19 | FERC approves MISO plan to speed legacy interconnection study process | https://www.utilitydive.com/news/ferc-miso-interconnection-queue-study/875449/ | cited: The Federal Energy Regulatory Commission on Nov. 20, 2026, **approved the Midcontinent Independent System Operator’s plan for clearing out its legacy ... | The Federal Energy Regulatory Commission on Nov. 20, 2026, approved the Midcontinent Independent System Operator’s plan for clearing out its legacy in...
S20 | Trump signs BAAJA into law: BESS, renewables, oil, and gas industries all claim victory | https://www.energy-storage.news/trump-signs-baaja-into-law-bess-renewables-oil-and-gas-industries-all-claim-victory/ | cited: **BAAJA signed into law by Trump** Signed by the President on 3 December, the bill was passed by the Senate on 19 November and by the House of Represe...
S21 | Bipartisan American Affordability and Jobs Act (BAAJA) of 2026: Summary of All Sections | https://www.congress.gov/crs-product/R49506 | cited: ** Section 2110 would direct FERC to initiate a rulemaking within one year after enactment of BAAJA to require utilities to share and employ, as appro... | Section 2111 would direct FERC and DOE to publish a reference specification identifying data needed to fully automate interconnection studies, includi...
S22 | Google-backed Tapestry completes deployment of HyperQ AI platform for PJM's Cycle 1 interconnection review - DCD | https://www.datacenterdynamics.com/en/news/google-backed-tapestry-completes-deployment-of-hyperq-ai-platform-for-pjms-cycle-1-interconnection-review/ | cited: Google-backed energy software company Tapestry has completed the first deployment of its HyperQ AI platform for **PJM Interconnection’s Cycle 1** wind... | According to the company, its platform successfully reviewed site control documentation for 220GW of proposed generation in less than a day. Tapestry ... | Google-backed Tapestry completes deployment of HyperQ AI platform for PJM's Cycle 1 interconnection review Google-backed energy software company Tapestry has completed the first deployment of its HyperQ AI platform for PJM Interconnection’s Cycle 1 window, the grid operator's reformed interconnectio

Warehouse sources (id, tool, table, result):
```

### Message, part 2: the instructions

```text
Niche: Time to connect new power plants to the grid. Write the scope (definition; what is in scope and out; the sub-segments; the terms a newcomer needs with their meanings), the trends, five where the series listed below allow (a short title; the claim in one or two sentences as the sources state it; what statistic measures it), the timing (is the market still being installed or already deploying, and the evidence sentences from the notes), and one sentence on the policy that bears on it. When the niche's parts stand at different stages (one done many times before and not now, one at its first projects), the stage is that its parts stand at different stages, and the timing sentence says where each part stands. A sub-segment is defined by what it is, never by one plant's or one company's history. What is out of scope never takes out a step that a trend's measure counts (a wait from request to operation counts the permits and the building). The timing sentence never says that a thing happened in every year a series runs: it says what stands now and what is new. That policy sentence states what one page of the notes states: it does not join an order, a law or a rule to a programme unless a page itself says the one was made under the other, and it gives an order's or a law's number only as that page gives it. The policy sentence says what the act does for the niche's projects (a credit and its years, a lease, a fee, a deadline); never the agency's own account of why it acted (that it follows an order or meets the nation's needs). In timing's field changed, write what changed in the niche from 15 December 2025 to 15 December 2026, as the notes give it: at most ten events, newest first, each one sentence with its number as the source gives it, its date as YYYY-MM (or YYYY-MM-DD) taken from the cited source, and its sources; an event the notes do not date inside that span is left out, and so is one the notes date by its year alone. Take first the events an investor asks about: a company's listing or its largest round, a federal loan or award, a licence or permit, a construction start, a first operation, a supply or offtake agreement with a named buyer (the buyer, the MW and the plant), spread across the whole span, not the latest months alone (chain 825: the verdicts on run 1a6cba missed agreements of January and September); when the notes hold more than ten, the larger and the later stand. Several acts of one kind by one agency in the span (its lease sales, its auctions) are one event with their count, their dates and their total, so that the year's listings, rounds and agreements keep their places; the total is stated once, never with the sum's working. Changes of executives take one line together, at most, with their names and dates. An event that runs on (a closure, a force majeure, an outage, a suspension) is told to its latest state a dated page gives, with that date, never only its start. When a cited passage sets out several sections or provisions of one law, rule or order that bear on the niche, the event names each of them in a clause, not the first alone. A bill signed into law is named a law, with the day it was signed; its provisions are told from its own text as enacted, never as changes from a draft of the bill. When an agency acts on one day toward several parties in the same matter (an order to each grid operator, a grant to each state), the event says so and names how many, never one party's order alone as if it were the whole act. When a cited passage names the parties that signed, joined or committed to a market, a program or a deal, the event gives how many there are and names them as the passage does, never fewer and never by one region alone. The notes open with "The year's events": take timing's changed from that list first, every line of rank 1, then the lines of rank 2, each as the line's own sentence with its date and its sources as the list gives them, before any other event of the notes; with that list the most is twelve events, not ten, and a line of rank 1 is never left out for a later event of lower rank. An event that more than one place of your answer tells (a row, a risk, an open question, the list of the year) has one state, the latest the notes give: where a later passage supersedes an earlier one (a filing later withdrawn, a pause later lifted, a plan later closed), every place gives the later state as a fact with its date, and none gives the earlier state as today's or hedges it ("a later source reports"). Say a fact once, in the place it belongs; do not repeat a sentence across places. An out-of-scope line names a neighbouring subject and why it is left out, never the geography again. In open_questions, name the three to six questions about this market that the sources leave open (what is not yet known, decided or proven), each as a question, with one sentence on why it is open and the sources that raise it. Each question is about the market as a whole: its supply, demand, prices, capacity, costs, or who buys and who pays, or what the year's largest event leaves open for them; never a regulator's next procedural step (a comment period, a final rule's wording, a hearing's date), the damages of one dispute, or one project's next decision. A question the notes themselves answer with a later count, decision or filing is not open: ask what that later fact leaves open instead. A forecast is never set against a later count of the same thing, and a figure is given with the month and year its source gives it for, never as "now". The report is neutral: it describes the market and never argues which company or approach will win, never ranks companies and never recommends an investment. In the report's own sentences write "datacenter" as one word, and money as USD before the figure with "per" for a rate (USD 600 per kW, USD 1.2 billion), never a dollar sign. In a sentence write a date in words (29 October 2026, October 2026), never as 2026-10-29; a field named date or as_of holds YYYY-MM-DD, YYYY-MM or YYYY and nothing else. Never write a market size, a growth rate to a future year or any forecast of a market's value, whoever published it. Never write "the notes", "the sources" or "the niche" as the subject of a sentence: state the fact itself. Write a body's or a program's name in full the first time (the Office of Energy Dominance Financing), never a bare abbreviation a reader could take for another body. A count of things (reactors, plants, units) changes by a number, never by a percent: write "one more than in 2025", never "up 1.1%". A trend's title and Fact say what its series measures and nothing more: when the series measures a neighbouring thing (generators' time in a queue, the whole fleet's capacity), say what it measures and never that it measures, governs or was caused by the niche's own subject; a title gives no cause and no comparison its series cannot show. Write up to five trends, each about a subject that one of the series listed below measures over the years (the generation, capacity, drilling, queue, demand, price or emissions of the activity the niche serves), where the notes support them; a development no listed series measures belongs in timing's changed events or in the capital rows, not in a trend. Start from the list: first choose the five listed series that bear most directly on this niche (its own activity first, then what it serves or depends on), then write each trend about what its series measures and what the notes say of it. A series that counts the niche's own subject (for a niche about loads, the loads approved, energized or requested; for a niche about uprates, the uprates) is named before any series of a neighbouring subject or of the whole fleet or market, and a trend is written on a neighbouring series only when no listed series of the niche's own subject is left without a trend. A trend that names no series id is deleted from the report, so every trend names one; when fewer than five listed series bear on the niche, write only as many trends as there are such series (three at least where the list allows). A trend's title says in plain words what is happening to its subject, and states no figure. No sentence of yours names a source by its id (S10, E2): the ids go in the sources fields only. In each trend's field series, write the id of the series that measures that trend's own subject, for example W3, or none. Never name a series that measures something other than the trend's subject: a trend about funding, research, patents or companies is never drawn with a generation, consumption or capacity series. Use each id once. Never state a number from this list: it names series, it is not a source. Below the list, each table says what its series count: write a trend, and a term of the scope, about exactly that (a queue of power plants waiting to connect is not a queue of datacenters; utilities' purchases of enrichment are not HALEU production), and where the series is a neighbour of the niche's own subject, say in the claim why it bears on the niche. The series marked "the niche's own series" measure this niche's own question (How long does a new power plant wait from its interconnection request to operation, and how much capacity enters and leaves the wait?): Write trend 1 on [W1], trend 2 on [W2], trend 3 on [W3]: each is a different measure of the niche's own question, and a run can draw it; write each of these trends even where the notes say little of it, about what its series shows over the years it holds (its rise or fall, its highest and lowest), and never on another series in its place. Write the trends on them, one trend a series and each on a different measure (the words after "the niche's own series:"; two series of one measure are one measure, and the second is not drawn), before any other series; a trend is written on an unmarked series only when every marked one has a trend. At most two trends are drawn from one table (the name in brackets after each series): a third trend on the same table is not drawn, so choose the marked series of the other tables before a third of one table. 

The series:
[W1] median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), United States (interconnection_durations_summary, month, 1999-01-01 to 2025-01-01) (the niche's own series: median months to operation)
[W2] MW of requests entering the interconnection queue in the year, United States, all technologies (interconnection_queue_summary, MW, 1995-01-01 to 2025-01-01) (the niche's own series: MW entering the queue)
[W3] median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), ERCOT (interconnection_durations_summary, month, 2012-01-01 to 2025-01-01) (the niche's own series: ERCOT median months to operation)
[W4] power capacity, battery grid scale (desnz_uk_storage_annual, MW, 1996-01-01 to 2025-01-01)
[W5] median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), west (interconnection_durations_summary, month, 2004-01-01 to 2025-01-01)
[W6] median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), southeast (interconnection_durations_summary, month, 1999-01-01 to 2025-01-01)
[W7] median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), CAISO (interconnection_durations_summary, month, 2005-01-01 to 2025-01-01)
[W8] power uprates the NRC has approved in total, United States (nrc_license_actions, count, from the table's first event to the last ended year)
[W9] megawatts thermal of power uprates the NRC has approved in total, United States (nrc_license_actions, MWt, from the table's first event to the last ended year)
[W10] MW of interconnection agreements signed in the year, United States (interconnection_agreements_by_grid, MW, 2002-01-01 to 2025-01-01)
[W11] interconnection agreements signed in the year, United States (interconnection_agreements_by_grid, count, 2002-01-01 to 2025-01-01)
[W12] oxygenate plant production, M EPOOXE YOP NUS 1 (eia_oxygenate_production_monthly, kbbl, 1981-01-01 to 2026-07-01)
[W13] oxygenate plant production per day, M EPOOXE YOP NUS 2 (eia_oxygenate_production_monthly, kbbl/d, 1981-01-01 to 2026-07-01)
[W14] oxygenate plant production, M EPOOXT YOP NUS 1 (eia_oxygenate_production_monthly, kbbl, 2005-01-01 to 2025-12-01)
[W15] oxygenate plant production per day, M EPOOXT YOP NUS 2 (eia_oxygenate_production_monthly, kbbl/d, 2005-01-01 to 2025-12-01)
[W16] oxygenate plant production per day, M EPOOXXFE YOP NUS MBBLD (eia_oxygenate_production_monthly, kbbl/d, 2010-01-01 to 2026-07-01)
[W17] oxygenate plant production, M EPOOXXFE YOP NUS MBBL (eia_oxygenate_production_monthly, kbbl, 2010-01-01 to 2026-07-01)
[W18] biofuels plant net production per day, M EPOOXO YNP NUS MBBLD (eia_oxygenate_production_monthly, kbbl/d, 2010-01-01 to 2025-12-01)
[W19] biofuels plant net production, M EPOOXO YNP NUS MBBL (eia_oxygenate_production_monthly, kbbl, 2010-01-01 to 2025-12-01)
[W20] oxygenate plant production, M EPOOXE YOP R20 1 (eia_oxygenate_production_monthly, kbbl, 2004-01-01 to 2026-07-01)
[W21] oxygenate plant production per day, M EPOOXE YOP R20 2 (eia_oxygenate_production_monthly, kbbl/d, 2004-01-01 to 2026-07-01)
[W22] oxygenate plant production, M EPOOXE YOP R30 1 (eia_oxygenate_production_monthly, kbbl, 2004-01-01 to 2026-07-01)
[W23] oxygenate plant production per day, M EPOOXE YOP R30 2 (eia_oxygenate_production_monthly, kbbl/d, 2004-01-01 to 2026-07-01)
[W24] oxygenate plant production, M EPOOXE YOP R40 1 (eia_oxygenate_production_monthly, kbbl, 2004-01-01 to 2026-07-01)
[W25] oxygenate plant production per day, M EPOOXE YOP R40 2 (eia_oxygenate_production_monthly, kbbl/d, 2004-01-01 to 2026-07-01)
[W26] oxygenate plant production, M EPOOXE YOP R50 1 (eia_oxygenate_production_monthly, kbbl, 2004-01-01 to 2026-07-01)
[W27] oxygenate plant production per day, M EPOOXE YOP R50 2 (eia_oxygenate_production_monthly, kbbl/d, 2004-01-01 to 2026-07-01)
[W28] oxygenate plant production, M EPOOXE YOP R10 1 (eia_oxygenate_production_monthly, kbbl, 2004-01-01 to 2026-07-01)
[W29] oxygenate plant production per day, M EPOOXE YOP R10 2 (eia_oxygenate_production_monthly, kbbl/d, 2004-01-01 to 2026-07-01)
[W30] oxygenate plant production, M EPOOXT YOP R30 1 (eia_oxygenate_production_monthly, kbbl, 2005-01-01 to 2025-12-01)
[W31] oxygenate plant production per day, M EPOOXT YOP R30 2 (eia_oxygenate_production_monthly, kbbl/d, 2005-01-01 to 2025-12-01)
[W32] oxygenate plant production per day, M EPOOXXFE YOP R30 MBBLD (eia_oxygenate_production_monthly, kbbl/d, 2010-01-01 to 2026-07-01)
[W33] oxygenate plant production, M EPOOXXFE YOP R30 MBBL (eia_oxygenate_production_monthly, kbbl, 2010-01-01 to 2026-07-01)
[W34] biofuels plant net production per day, M EPOOXO YNP R30 MBBLD (eia_oxygenate_production_monthly, kbbl/d, 2010-01-01 to 2025-12-01)
[W35] biofuels plant net production, M EPOOXO YNP R30 MBBL (eia_oxygenate_production_monthly, kbbl, 2010-01-01 to 2025-12-01)
[W36] time adjusted capacity, coal, all (eia_capacity_factors_monthly, MW, 2023-01-01 to 2025-12-01)
[W37] US geothermal capacity in operation in the month (EIA) (eia_capacity_factors_monthly, MW, 2023-01-01 to 2025-12-01)
[W38] time adjusted capacity, hydroelectric, all (eia_capacity_factors_monthly, MW, 2023-01-01 to 2025-12-01)
[W39] time adjusted capacity, natural gas, combined cycle (eia_capacity_factors_monthly, MW, 2023-01-01 to 2025-12-01)
[W40] time adjusted capacity, natural gas, gas turbine (eia_capacity_factors_monthly, MW, 2023-01-01 to 2025-12-01)
[W41] time adjusted capacity, natural gas, internal combustion (eia_capacity_factors_monthly, MW, 2023-01-01 to 2025-12-01)
[W42] time adjusted capacity, natural gas, steam turbine (eia_capacity_factors_monthly, MW, 2023-01-01 to 2025-12-01)
[W43] time adjusted capacity, nuclear, all (eia_capacity_factors_monthly, MW, 2023-01-01 to 2025-12-01)
[W44] time adjusted capacity, other biomass, all (eia_capacity_factors_monthly, MW, 2023-01-01 to 2025-12-01)
[W45] time adjusted capacity, other fossil gas, all (eia_capacity_factors_monthly, MW, 2023-01-01 to 2025-12-01)
[W46] time adjusted capacity, petroleum, gas turbine (eia_capacity_factors_monthly, MW, 2023-01-01 to 2025-12-01)
[W47] time adjusted capacity, petroleum, internal combustion (eia_capacity_factors_monthly, MW, 2023-01-01 to 2025-12-01)
[W48] time adjusted capacity, petroleum, steam turbine (eia_capacity_factors_monthly, MW, 2023-01-01 to 2025-12-01)
[W49] time adjusted capacity, solar, photovoltaic (eia_capacity_factors_monthly, MW, 2023-01-01 to 2025-12-01)
[W50] time adjusted capacity, solar, thermal (eia_capacity_factors_monthly, MW, 2023-01-01 to 2025-12-01)
[W51] time adjusted capacity, wind, all (eia_capacity_factors_monthly, MW, 2023-01-01 to 2025-12-01)
[W52] time adjusted capacity, wood, all (eia_capacity_factors_monthly, MW, 2023-01-01 to 2025-12-01)
[W53] direct:co2 from fossil fuel combustion, electric power industry (epa_ghg_inventory_annual, tCO2e, 1990-01-01 to 2022-01-01)
[W54] direct:electrical equipment, electric power industry (epa_ghg_inventory_annual, tCO2e, 1990-01-01 to 2022-01-01)
[W55] direct:incineration of waste, electric power industry (epa_ghg_inventory_annual, tCO2e, 1990-01-01 to 2022-01-01)
[W56] direct:other process uses of carbonates, electric power industry (epa_ghg_inventory_annual, tCO2e, 1990-01-01 to 2022-01-01)
[W57] direct:stationary combustion, electric power industry (epa_ghg_inventory_annual, tCO2e, 1990-01-01 to 2022-01-01)
[W58] direct:total, electric power industry (epa_ghg_inventory_annual, tCO2e, 1990-01-01 to 2022-01-01)
[W59] power:cf4, electric power industry (epa_ghg_inventory_annual, tCO2e, 1990-01-01 to 2022-01-01)
[W60] power:cf4:electrical equipment, electric power industry (epa_ghg_inventory_annual, tCO2e, 1990-01-01 to 2022-01-01)
[W61] power:ch4, electric power industry (epa_ghg_inventory_annual, tCO2e, 1990-01-01 to 2022-01-01)
[W62] US net generation, geothermal, all sectors (EIA, thousand MWh, annual)
[W63] US net generation, solar, all sectors (EIA, thousand MWh, annual)
[W64] US net generation, wind, all sectors (EIA, thousand MWh, annual)
[W65] US net generation, nuclear, all sectors (EIA, thousand MWh, annual)
[W66] US net generation, natural gas, all sectors (EIA, thousand MWh, annual)
[W67] US net generation, coal, all sectors (EIA, thousand MWh, annual)
[W68] US net generation, conventional hydroelectric, all sectors (EIA, thousand MWh, annual)
[W69] US net generation, all fuels, all sectors (EIA, thousand MWh, annual)
[W70] US natural gas gross withdrawals (EIA, million cubic feet, annual)
[W71] US natural gas vented and flared (EIA, million cubic feet, annual)
[W72] US natural gas marketed production (EIA, million cubic feet, annual)
[W73] US field production of crude oil (EIA, thousand barrels per day, annual)
[W74] US natural gas total consumption (EIA, million cubic feet, annual)
[W75] Geothermal energy consumption, US (EIA, trillion Btu, annual)
[W76] Solar energy consumption, US (EIA, trillion Btu, annual)
[W77] Wind energy consumption, US (EIA, trillion Btu, annual)
[W78] Total renewable energy production, US (EIA, trillion Btu, annual)
[W79] Total primary energy consumption, US (EIA, trillion Btu, annual)
[W80] US average retail price of electricity, industrial (EIA, cents per kWh, annual)
[W81] US retail sales of electricity, commercial sector (EIA, million kWh, annual)

What the tables hold:
interconnection_durations_summary: interconnection request to operation by grid and year of operation, 2026 edition (through 2025). entity lbnl_durations:<grid> (the seven ISOs, west, southeast, us); variables median_months, p25_months, p75_months (unit month: 30.4375 days), projects (count), mw (MW), median_months_5y and projects_5y (the five years ending ts_utc's year); ts_utc 1 January of the year the projects began operating; freq P1Y.
interconnection_queue_summary: the interconnection queue summarized by grid and technology. freq P1Y. Entity queue:<grid>:<technology>. By year entered (ts_utc the first day of that year): requests_entered, mw_entered and requests_ and mw_ for active, suspended, operating, withdrawn. By operation year: on_median_years_to_operation, on_requests_dated. For the whole file (ts_utc 2025-01-01): total_, past_ and median_years_to_operation. Definitions: docs/methods/interconnection_queue_summary.md.
desnz_uk_storage_annual: DESNZ, Digest of UK Energy Statistics (DUKES) 2026, table 5.16: the UK's electricity out of and into storage and its power capacity, by type, 1996 to 2025. entity desnz_st:<type> (pumped_storage, battery_grid_scale, other_storage, total); variable output and input (MWh, the sheet's GWh times 1,000) or power_capacity (MW); ts_utc the year's first day; freq P1Y; geo GB; node the table and the type.
nrc_license_actions: U.S. Nuclear Regulatory Commission, renewed reactor licenses and approved power uprates. # Shape: events (docs/datastandard.md v0). event_id nrc:renewal:<plant>:<received> or nrc:uprate:<NRC's number>; event_date the renewed license's issue date or the uprate's approval date; event_type license_renewal (initial renewals) or power_uprate; parties NRC; status issued, withdrawn or approved; x_plant as the NRC writes it; x_uprate_mwt in MW thermal (mw empty); x_uprate_type MU, S, E or E(1).
interconnection_agreements_by_grid: generation with a signed interconnection agreement by grid, fuel and year of agreement, 2026 edition (through 2025). entity interconnection_agreements:<grid> (the seven ISOs, west, southeast, us) or :<grid>:<fuel>; at ts_utc 2025-01-01 (the queue at the end of 2025) projects_signed, mw_signed, active_projects, active_mw, signed_share_pct; at each year of agreement projects_signed_in_year and mw_signed_in_year (requests that give an agreement date); freq P1Y.
eia_oxygenate_production_monthly: EIA, oxygenate plant production (fuel ethanol, MTBE and other oxygenates), the U.S. and the PADDs, a month. entity eia_oxygenate_production:<series>; variable oxygenate_plant_production or biofuels_plant_net_production (kbbl), each with _per_day (kbbl/d); ts_utc the month's first day; freq P1M; node EIA's series name (the product and area). The PADDs are parts of the U.S.: a sum takes one level.
eia_capacity_factors_monthly: EIA, Electric Power Annual, Tables 4.8.A and 4.8.B: capacity factors and time adjusted capacity of U.S. utility-scale generators by energy source and technology, a month. entity eia_epa_cf:<energy source>:<technology> ('all' where EIA gives none); variables capacity_factor (ratio) and time_adjusted_capacity (MW: summer capacity in operation the whole month; a year's, the months' time weighted average); freq P1M; geo US.
epa_ghg_inventory_annual: EPA, Inventory of U.S. Greenhouse Gas Emissions and Sinks: 1990-2022 (April 2024), Chapter 2 Tables 2-10, 2-11 and 2-12: emissions by economic sector and source, the electric power industry's by gas and fuel, each sector's by gas with electricity distributed. entity epa_ghgi:<sector> or epa_ghgi:us; variable direct:<line> (Table 2-10), power:<gas>[:<line>] (Table 2-11), distributed:<basis>[:<gas>] (Table 2-12); unit tCO2e (the Inventory's MMT CO2 Eq. times 1,000,000, weighted by the Inventory's own global warming potentials, which its tables do not name); ts_utc 1 January of the year; freq P1Y; geo US; x_table, x_sector, x_group, x_line as published.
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
The year's events (20, found by the events stage on 2026-12-14). Each line was read on the primary page it cites: a company's own release, an agency's, a regulator's or a grid operator's own page, an SEC filing or the established press. Rank 1 is what a principal opens the report for. Where a line and a later passage differ on one fact, the line stands:
- 2026-12 | rank 1 | law, tax guidance or tariff | President Donald Trump signed the Bipartisan American Affordability and Jobs Act into law, which includes Section 2110 directing FERC to start a rulemaking requiring utilities to use computing technologies such as artificial intelligence to expedite interconnection studies. [S20, S21]
- 2026-11-20 | rank 1 | order or decision of a regulator, a commission, a governor or a court | The Federal Energy Regulatory Commission approved the Midcontinent Independent System Operator's plan for clearing its legacy interconnection queue, including a chance for developers to withdraw nonviable projects without penalty. [S19]
- 2026-06 | rank 1 | order or decision of a regulator, a commission, a governor or a court | The Public Utility Commission of Texas approved ERCOT Planning Guide Revision Request 145, which establishes the Batch Zero interconnection process for large loads of 75 MW or more. [S12]
- 2026-06-09 | rank 1 | order or decision of a regulator, a commission, a governor or a court | The Federal Energy Regulatory Commission approved PJM Interconnection's proposed expedited interconnection track. [S15]
- 2025-12-18 | rank 1 | order or decision of a regulator, a commission, a governor or a court | The Federal Energy Regulatory Commission issued an order on a show cause proceeding on co-location arrangements, directing compliance filings, establishing a paper hearing and granting in part and denying in part a complaint. [S1]
- 2026-11-17 | rank 2 | loan, guarantee, award or programme | The U.S. Department of Energy's Office of Energy Dominance Financing offered a conditional commitment of up to USD 2.8 billion for Wyoming Intertie, a 106-mile transmission project in southeastern Wyoming under development by Grid United. [S18]
- 2026-11-11 | rank 2 | construction, first operation or restart step | Tapestry completed the first deployment of its HyperQ AI platform for PJM Interconnection's Cycle 1 interconnection review. [S22]
- 2026-07-08 | rank 2 | loan, guarantee, award or programme | The Department of Energy closed a USD 3.26 billion loan to AEP Texas to help fund nearly 100 transmission projects like reconductoring existing lines and building new infrastructure. [S17]
- 2026-06 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The Federal Energy Regulatory Commission issued an order on rehearing, clarification, compliance filing and paper hearing regarding co-located load and eligible customers taking transmission service on behalf of co-located load in PJM. [S13]
- 2026-06-05 | rank 2 | construction, first operation or restart step | Pattern Energy's SunZia wind and transmission projects, combined the largest clean energy infrastructure project in U.S. history, are delivering power to California customers. [S14]
- 2026-05 | rank 2 | record or published count | ERCOT reported tracking 438 GW of Large Load Interconnection requests and 452 GW of Generation Interconnection requests. [S10]
- 2026-05-12 | rank 2 | market design or grid operator's rule | The California ISO found the need for 38 transmission projects, an estimated billion of investment at full buildout over the next years, in its revised draft 2025-2026 transmission plan. [S11]
- 2026-04-16 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The Federal Energy Regulatory Commission accepted in part PJM Interconnection's compliance filing on clarifying that aspects of its generator interconnection process apply to interconnection customers seeking to serve co-located load. [S9]
- 2026-02-12 | rank 2 | market design or grid operator's rule | The PJM Interconnection's board approved a transmission expansion plan. [S8]
- 2026-01 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The Federal Energy Regulatory Commission approved the Southwest Power Pool's High Impact Large Load initiative, establishing protocols intended to accelerate interconnection of large loads and associated new generating resources. [S2]
- 2026-01 | rank 2 | construction, first operation or restart step | Avangrid began operations scheduled on the New England Clean Energy Connect transmission line, a 1,200 MW HVDC line connecting Québec to New England. [S3, S4]
- 2026-01 | rank 2 | order or decision of a regulator, a commission, a governor or a court | A judge granted the Empire Wind project a preliminary injunction allowing construction to resume off New York's coast. [S5]
- 2026-01-22 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The Federal Energy Regulatory Commission upheld its decisions approving temporary fast-track generator interconnection processes for the Midcontinent Independent System Operator and the Southwest Power Pool. [S7]
- 2026-01-13 | rank 2 | order or decision of a regulator, a commission, a governor or a court | A federal judge ruled that Ørsted can resume construction of its nearly complete, 704-megawatt Revolution Wind project off the coast of Rhode Island. [S6]
- 2026-06-30 | rank 3 | loan, guarantee, award or programme | The U.S. Department of Energy completed an environmental review of a proposed federal loan guarantee to Interstate Power and Light Company for the Bobcat Energy Center in Marshall County, Iowa. [S16]




Numbered web sources (id, title, URL, the passages cited from each):
S1 | 193 FERC ¶ 61,217 UNITED STATES OF AMERICA | https://www.ferc.gov/sites/default/files/2025-12/E-1%20EL25-49-000.pdf | cited: ORDER ON SHOW CAUSE PROCEEDING, DIRECTING COMPLIANCE FILINGS,

ESTABLISHING PAPER HEARING, AND GRANTING IN PART AND DENYING

IN PART COMPLAINT

(Issue... | PJM Interconnection, L.L.C. PJM Interconnection, L.L.C. ORDER ON SHOW CAUSE PROCEEDING, DIRECTING COMPLIANCE FILINGS, ESTABLISHING PAPER HEARING, AND GRANTING IN PART AND DENYING IN PART COMPLAINT (Issued December 18, 2025) On March 24, 2025, PJM Interconnection, L.L.C. EL25-49-000, to comply with t
S2 | FERC to Act on Large Load Interconnection Docket by June 2026 | https://www.ferc.gov/news-events/news/ferc-act-large-load-interconnection-docket-june-2026 | cited: - Approving the Southwest Power Pool’s High Impact Large Load (HILL) initiative in January 2026, establishing new protocols intended to accelerate the...
S3 | Finally, New England’s clean-energy transmission line… | https://www.canarymedia.com/articles/transmission/new-england-clean-energy-connect-come-online | cited: Avangrid, the developer of the transmission line, told Maine utility regulators earlier this month that **operations are scheduled to begin on Jan. 16... | 12 January 2026

As soon as this Friday, the New England Clean Energy Connect transmission line could begin commercial operations.


S4 | National Transmission Needs Study Draft for Consultation and Public Comment July 2026 | https://www.energy.gov/documents/national-transmission-needs-study-draft-july-2026 | cited: Part of the investment portfolio includes the **New England Clean Energy Connect project, a 1,200 MW high-voltage direct current (HVDC) line connectin...
S5 | Trump's plan to stall offshore wind projects hits more legal snags | https://www.axios.com/2026/01/15/trump-offshore-wind-court | cited: A judge on Thursday handed the Trump administration another setback in its quest to thwart offshore wind projects, **granting the Empire Wind project ...
S6 | Judge blocks Trump’s latest pause on a major offshore… | https://www.canarymedia.com/articles/offshore-wind/judge-blocks-trump-revolution-orsted-order | cited: (Ørsted)

A federal judge has ruled that Ørsted can resume the construction of its nearly complete, 704-megawatt Revolution Wind project off the coast... | A federal judge has ruled that Ørsted can resume the construction of its nearly complete, 704-megawatt Revolution Wind project off the coast of Rhode Island.
S7 | FERC upholds MISO, SPP fast-track generator reviews | https://www.utilitydive.com/news/ferc-miso-spp-fast-track-generator-eras/810343/ | cited: Among various decisions, the Federal Energy Regulatory Commission on Jan. 22, 2026, upheld its decisions approving temporary fast-track **generator in... | Among various decisions, the Federal Energy Regulatory Commission on Jan. 22, 2026, upheld its decisions approving temporary fast-track generator inte...
S8 | PJM board approves $11.8B transmission expansion plan | https://www.utilitydive.com/news/pjm-rtep-transmission-expansion-plan-dominion-nextera-exelon/812311/ | cited: The PJM Interconnection’s board on Feb. 12, 2026, approved a transmission expansion plan that includes Dominion Energy’s Virginia utility building **r... | The PJM Interconnection’s board on Feb. 12, 2026, approved a transmission expansion plan that includes Dominion Energy’s Virginia utility building rou...
S9 | 195 FERC ¶ 61,211 UNITED STATES OF AMERICA | https://www.ferc.gov/sites/default/files/2026-06/EL26-67-000.pdf | cited: conditions.45 Additionally, the Commission found that PJM’s behind the meter generation rules were no longer just and reasonable.46 The Commission directed PJM to file a compliance filing to revise its Tariff: (1) to set forth specific terms and conditions that an interconnection customer in PJM see | apply to interconnection customers seeking to serve co-located load was **accepted in part** on **April 16, 2026**.  | PJM Interconnection, L.L.C. Interconnection Customers Serving Electrically Proximate Large Load and Co- Located Load ................................................................................................................ In particular, stakeholders have expressed concerns that large loads a
S10 | PUBLIC Item 8: Interconnection and Grid Analysis Update Jeff Billo Vice | https://www.ercot.com/files/docs/2026/05/24/8-Interconnection-and-Grid-Analysis-Update.pdf | cited: Item 8: Interconnection and Grid Analysis Update

Board of Directors Meeting

June 1-2, 2026

• ERCOT is tracking ~438 GW of Large Load Interconnectio... | Item 8: Interconnection and Key Takeaways Grid Analysis Update • ERCOT is tracking ~438 GW of Large Load Interconnection requests and ~452 GW of Jeff Billo Generation Interconnection requests. Large Load Interconnection Requests PUBLIC ERCOT is tracking 438 GW of Large Load Interconnection Requests 
S11 | revised-draft-2025-2026-transmission-plan-may- ... | https://www.caiso.com/documents/revised-draft-2025-2026-transmission-plan-may-2026.pdf | cited: The ISO is not

**REVISED DRAFT 2025-2026 ISO TRANSMISSION PLAN MAY 12, 2026**

To achieve these outcomes, the ISO has found the need for 38 transmiss...
S12 | ~* TEX>~ PUBL~ 4 Filing Receipt Filed Date - 2026-07-20 11:38:56 AM | https://interchange.puc.texas.gov/Documents/58317_18_1666954.PDF | cited: **In June 2026, the PUCT approved ERCOT Planning Guide Revision Request (PGRR) 145**, · In February 2026, the PUCT initiated a rulemaking under Projec... | Electric generation that was

In June 2026, the PUCT approved ERCOT Planning Guide Revision Request (PGRR) 145,

which establishes the "Batch Zero" in... | Enhanced ERCOT's transmission planning processes In June 2026, the PUCT approved ERCOT Planning Guide Revision Request (PGRR) 145, which establishes the "Batch Zero" interconnection process for large loads-i.e., loads that are 75 MW or more in size.
S13 | 195 FERC ¶ 61,209 UNITED STATES OF AMERICA | https://www.ferc.gov/sites/default/files/2026-06/EL25-49-002_0.pdf | cited: ER26-1479-000

AD24-11-001

EL25-20-001

(consolidated)

ORDER ON REHEARING, CLARIFICATION, COMPLIANCE FILING, AND PAPER

HEARING

(Issued June 18, 20... | - 3 -

Co-Located Load and Eligible Customers taking transmission service on behalf of

Co-Located Load.^**2**

The Commission directed PJM to file, w...
S14 | Massive SunZia Wind Project Starts Commercial Operation - RTO Insider | https://www.rtoinsider.com/133829-massive-sunzia-wind-project-starts-commercial-operation/ | cited: Jun 5, 2026 | Elaine Goodman Pattern Energy’s SunZia wind and transmission projects - which combined are the largest clean energy infrastructure proje... | Pattern Energy’s massive SunZia wind and transmission projects are now delivering power to California customers. Pattern Energy’s massive SunZia wind and transmission projects are now delivering power to California customers. Massive SunZia Wind Project Starts Commercial Operation Pattern Energy’s m
S15 | FERC approves PJM fast-track review for ‘shovel-ready’ power projects | https://www.utilitydive.com/news/ferc-pjm-fast-track-expedited-interconnection-eit/822479/ | cited: **The Federal Energy Regulatory Commission on June 9, 2026, approved the PJM Interconnection’s proposal for an “expedited interconnection track” proce... | Published June 10, 2026

The Federal Energy Regulatory Commission on June 9, 2026, approved the PJM Interconnection’s proposal for an “expedited inter... | - Under the process, PJM will consider up to 10 interconnection requests a year on a fast-track basis for new or uprated capacity resources of at leas...
S16 | 1 Department of Energy Washington, DC 20585 June 30, 2026 | https://www.energy.gov/documents/ipl-bobcat-energy-center-environmental-review-completion-letter | cited: Initiation of Environmental Review for a Proposed **Federal Loan** Guarantee to Interstate Power and Light Company for the Bobcat Energy · Center in M... | Department of Energy, Office of Energy Dominance Financing Completion of Environmental Review for a Proposed Federal Loan Guarantee to Interstate Power and Light Company for the Bobcat Energy Center in Marshall County, Iowa Dear Mr. As provided in the letter dated April 16, 2026, the United States D
S17 | DOE closes $3.26 billion transmission loan to AEP Texas | https://www.latitudemedia.com/news/doe-3-26-billion-transmission-loan-aep-texas/ | cited: July 8, 2026

The Department of Energy said today that it closed a $3.26 billion loan to AEP Texas to help fund nearly 100 transmission projects like ... | DOE closes $3.26 billion transmission loan to AEP Texas DOE closes $3.26 billion transmission loan to AEP Texas The Department of Energy said today that it closed a $3.26 billion loan to AEP Texas to help fund nearly 100 transmission projects like reconductoring existing lines and building new infra
S18 | DOE Offers $2.8B Conditional Loan for 1.8-GW Wyoming Link Between Eastern and Western Grids | https://www.powermag.com/doe-offers-2-8b-conditional-loan-for-1-8-gw-wyoming-link-between-eastern-and-western-grids/ | cited: **DOE** Offers $2.8B Conditional **Loan** for 1.8-GW Wyoming Link Between Eastern and Western Grids

# DOE Offers $2.8B Conditional Loan for 1.8-GW Wy... | The DOE’s Office of Energy Dominance Financing (EDF) announced the conditional commitment on Nov. 17 for the up-to-1,800-MW project, under development... | Department of Energy (DOE) has offered up to $2.8 billion in conditional financing for Wyoming Intertie, a proposed 106-mile transmission project Department of Energy (DOE) has offered up to $2.8 billion in conditional financing for Wyoming Intertie, a proposed 106-mile transmission project DOE Offe
S19 | FERC approves MISO plan to speed legacy interconnection study process | https://www.utilitydive.com/news/ferc-miso-interconnection-queue-study/875449/ | cited: The Federal Energy Regulatory Commission on Nov. 20, 2026, **approved the Midcontinent Independent System Operator’s plan for clearing out its legacy ... | The Federal Energy Regulatory Commission on Nov. 20, 2026, approved the Midcontinent Independent System Operator’s plan for clearing out its legacy in...
S20 | Trump signs BAAJA into law: BESS, renewables, oil, and gas industries all claim victory | https://www.energy-storage.news/trump-signs-baaja-into-law-bess-renewables-oil-and-gas-industries-all-claim-victory/ | cited: **BAAJA signed into law by Trump** Signed by the President on 3 December, the bill was passed by the Senate on 19 November and by the House of Represe...
S21 | Bipartisan American Affordability and Jobs Act (BAAJA) of 2026: Summary of All Sections | https://www.congress.gov/crs-product/R49506 | cited: ** Section 2110 would direct FERC to initiate a rulemaking within one year after enactment of BAAJA to require utilities to share and employ, as appro... | Section 2111 would direct FERC and DOE to publish a reference specification identifying data needed to fully automate interconnection studies, includi...
S22 | Google-backed Tapestry completes deployment of HyperQ AI platform for PJM's Cycle 1 interconnection review - DCD | https://www.datacenterdynamics.com/en/news/google-backed-tapestry-completes-deployment-of-hyperq-ai-platform-for-pjms-cycle-1-interconnection-review/ | cited: Google-backed energy software company Tapestry has completed the first deployment of its HyperQ AI platform for **PJM Interconnection’s Cycle 1** wind... | According to the company, its platform successfully reviewed site control documentation for 220GW of proposed generation in less than a day. Tapestry ... | Google-backed Tapestry completes deployment of HyperQ AI platform for PJM's Cycle 1 interconnection review Google-backed energy software company Tapestry has completed the first deployment of its HyperQ AI platform for PJM Interconnection’s Cycle 1 window, the grid operator's reformed interconnectio

Warehouse sources (id, tool, table, result):
```

### Message, part 2: the instructions

```text
Niche: Time to connect new power plants to the grid. Geography: United States. The report's scope, already written: in scope: (your in-scope items). Sub-segments: (your sub-segments). Out of scope: (your out-of-scope items). A company or a capital row belongs in the report only when what it does is in that scope and in the geography (a maker of fuel is not in a report whose scope leaves fuel out; a company that builds elsewhere is not in a US report), and the companies cover every sub-segment the notes give a company for. A capital row is one award, loan or round that one named recipient received: never a program, an appropriation, a funding opportunity or a group of applicants; investors names who pays (for a federal award, the agency); and each award of a set is its own row. A company's latest round and its capital row say the same thing (the same date, amount and lead investors). An offer to buy a company that works in the niche or to take it private, and a merger of two such companies, made from 15 December 2025 on, is a capital row too: kind says which, as its source states it, and amount is the price or the value the source gives. The capital rows of that span come before older ones. A sale's or a merger's amount is its whole price as the cited filing gives it, cash and notes and debt taken on together ("USD 4.56 billion in cash at closing and USD 5.34 billion of promissory notes"), never the cash at closing alone when the passage gives more; a project's cost at its final investment decision is kind "final investment decision (project cost)", and its cost at the start of construction kind "start of construction (project cost)" (chain 930), never a round or a financing (the report tells such a row among the twelve months' events, not in the Capital table, and the capital lead never names a project's cost as money raised), and the financing of it is a row of its own when a passage gives one. A sale or transfer of tax credits is kind "sale of tax credits", never a round, and every such sale the notes give for the span is a row, not some; a grant program's award to a listed company is a fact of the last twelve months or of policy, not a capital row. A bond or a loan whose cited passage says it repays, refinances or redeems earlier debt says so in kind ("senior notes, refinancing Phase 1 bank debt"), and is never written as money for new capacity. A loan's lenders are named as its cited passage names them, never "not named" when a passage names them. Every loan, guarantee, award, round or project financing among the lines of "The year's events" that heads the notes, to one named recipient in scope, is a capital row with that line's date, amount and sources; and a company such a line names as acting in the niche has a row among the companies. An event that more than one place of your answer tells (a row, a risk, an open question, the list of the year) has one state, the latest the notes give: where a later passage supersedes an earlier one (a filing later withdrawn, a pause later lifted, a plan later closed), every place gives the later state as a fact with its date, and none gives the earlier state as today's or hedges it ("a later source reports"). Say a fact once, in the place it belongs; do not repeat a sentence across places. Capital: where money goes in this niche, from public sources only (programs, grants, loans, project finance, announced rounds), each row dated and cited. Incumbents: every company the notes name as active in the niche, the established ones and the newer ones, and never fewer private venture-backed companies than the notes name with a funding round: a reader of this table is a venture investor; each sub-segment the scope names has a company where the notes name one that works in it (for storage on a grid, the owners and operators of the batteries there and the makers whose systems they install), and a company a capital row names that builds, owns or operates in the niche has a row here too; the owner of every operating asset of the niche the notes or the series name (each terminal, plant, mine or network) has a row, with the asset named in value; so has the owner of every asset a cited passage names as under construction or decided on in the twelve months; kind is what the company is in the niche (for example "Reactor developer"); metric is "Role in the niche" and value is one line from the sources on what it does there, in words: a figure is written in it only when the figure is the point of the line and a cited passage gives it. status is Public when the notes say the company is listed on an exchange (then ticker is its ticker, else empty), Private when the notes say it is privately held or give it a venture round and no listing, or when a listing it filed or launched was postponed or withdrawn (say so in value, with the month); a joint venture that several companies own together is Private, never Subsidiary, and value names its owners as the notes give them; a company that investment funds own (a portfolio company of a private equity or infrastructure firm, a company backed by its funds) is Private, and value names the firm as the notes give it; Subsidiary when the notes say another company owns it (name the owner in value), State-owned, Government or Nonprofit as the notes say, and "Not stated" when the notes do not say: never guess a status. latest_round, for a company that is not listed: its latest announced funding round exactly as the notes give it, in the form "Series B, USD 60 million, March 2026, led by <investor>" with only the parts the notes give, and latest_round_sources the sources that give it; empty for a listed company and when the notes give no round. latest_round is a round of equity (a seed, a Series, a growth round, a convertible note sold to investors); a credit facility, a loan or a grant is a capital row, never the latest round; a company that filed an SEC Form D is Private unless the notes say it is listed or owned by another, and the Form D's total sold is a round only with its date. Every financing of the twelve months the notes give for a company of the table (a round, notes, a credit facility, preferred stock) is a capital row; a company's larger raise is never left out while a smaller one stands. An agent, a trustee or an arranger of a loan is named as such, never as its investor or lender. When a page splits a company's figure into parts inside and outside the niche's scope (public and fleet, owned and run for others), value gives the part inside the scope and names what it counts. When the notes give the niche's own measure by company from the publisher of the niche's series (ports by network), each row gives that count first, in that unit, beside any count of the company's own. In a capital row, amount holds one figure and its scale and nothing else (2.7 billion, up to 1.9 billion); what it is for goes in kind, and a row is one award or round to one recipient. A company one state owns in majority (Orano) is State-owned, never Public; a company that states and companies own together with no state holding half (Urenco) is Private, its owners and their shares in value; a company listed outside the United States is Public with its exchange in ticker ("LSE: GTC"). The round's name is the source's own ("Series B", "growth equity", "financing"): never a remark of yours about it. An amount is "not disclosed" only when no cited page gives it, the page's title included. value says what the company makes or does in the niche, never that a page names or lists it; a company of which the notes say nothing more than its name is left out. as_of is the date of the newest fact in the row. At most eighteen companies (when the notes name more, those the notes say most about, with every private venture-backed one that has a round) and at most twelve capital rows (the largest and the latest, private rounds among them). Where the notes give a company two rounds, latest_round is the later one; where two sources give one round, cite the company's release or the established press before a list or a blog. Risks: what could go wrong for the market as it stands on 15 December 2026, each cited: a risk that a later law, ruling or event in the notes has settled is not a risk (where the notes say a credit was kept to 2033, never ask whether it will be extended); not_known names the one thing still open today that a reader could look up. A risk never says a practice or a technology does not yet do what a company row of these notes says it does: it names whose practice it holds for. A risk never sets a stock (a queue, a total in place) against one period's flow (a quarter's new plants) as if one measured the other, and a total that its cited page splits by kind is given with the split when a kind is outside the niche. A company's planned construction start is never read as a law's test (beginning of construction, placed in service): a risk to a named company from a law's date cites the company's own words on that test. A page that suspends, lifts or keeps measures by their dates (those announced since a day) covers only the measures of those dates: one dated before that day is not said lifted, and not said open, from that page. Write a lender's or an agency's name in full the first time. The report is neutral: it describes the market and never argues which company or approach will win, never ranks companies and never recommends an investment. In the report's own sentences write "datacenter" as one word, and money as USD before the figure with "per" for a rate (USD 600 per kW, USD 1.2 billion), never a dollar sign. In a sentence write a date in words (29 October 2026, October 2026), never as 2026-10-29; a field named date or as_of holds YYYY-MM-DD, YYYY-MM or YYYY and nothing else. Never write a market size, a growth rate to a future year or any forecast of a market's value, whoever published it. Never write "the notes", "the sources" or "the niche" as the subject of a sentence: state the fact itself. Write a body's or a program's name in full the first time (the Office of Energy Dominance Financing), never a bare abbreviation a reader could take for another body. A count of things (reactors, plants, units) changes by a number, never by a percent: write "one more than in 2025", never "up 1.1%". A trend's title and Fact say what its series measures and nothing more: when the series measures a neighbouring thing (generators' time in a queue, the whole fleet's capacity), say what it measures and never that it measures, governs or was caused by the niche's own subject; a title gives no cause and no comparison its series cannot show.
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
Niche: Time to connect new power plants to the grid

For each trend write the trend's Fact, two sentences at most. The first states the trend with its number: from the series when one is given (its latest value, the change from a year earlier, and one longer change: over five or ten years when the series' lines give it, else since its highest value, never from a first year decades back; each as the series' own lines give it; a monthly or weekly value is compared with the same period a year earlier, never with the period just before it), else from the cited passages. The second, only when the cited passages support it, says what they report this means for the niche, with their number; when a trend's block names the year's events of the month of its highest value, the second sentence names the event that bears on it (what happened, its date) as its line and passages give it, with their sources, and never sets a passage's other figure for the series' own measure beside the series' value. State each figure plainly, as a publisher would (what is counted, its value and unit, the period), and say exactly what the series counts, in the words of its table's description when one is given, never as something broader; never write the words "the series", "the passages", "the cited passages" or "the sources report", and write a date in words (19 June 2026), never as 2026-06-19. Take every number from the series or the cited passages only, never from the claim alone: a number that is not in them is not written. Write a series' values rounded to whole numbers with thousands separators (1,503,310), or to one decimal below 100, in the series' own unit; a price or a rate per unit (USD per Mcf, USD per MWh, cents per kWh) keeps the decimals its series gives (USD 6.95 per Mcf, never 7.0); compare its latest value with an earlier year it holds that is not zero. When a passage gives a figure for the same thing as the series in another unit or scope, write the series' figure and say what the series counts; never set two figures that disagree side by side. When a series is given, every value of its own measure in the Fact (each year's level, each change) is the series' value for that year; a passage's other value for the same measure and year, even one close to it, is not written. For each trend that has a series also write its title again, in title: at most twelve words, sentence case, no figure, saying what the series' own figures show and in the direction they show it. A title that says rising or growing over figures that fell or stood still is wrong; so is a title that names a subject the series does not count (datacenters over a series of generation projects, new reactors over a count of the operating fleet): name what is counted. For a trend with no series, title is empty. A yearly value is the value for that year ("in 2025"), never for its first day. A month's total (a volume, an output, a count of the month) is set against the same month of another year or a month of the same number of days, and never ranked as the highest or lowest among months of other lengths: a total of 30 days below one of 31 says nothing of the rate. A monthly series that peaks in the same season each year (a share, a total, a price) is titled by its latest month against the same month a year before, never by a fall from or a rise to the same year's seasonal peak. When the month a year before is the lowest of that month in five years or more, the Fact also gives the change against the same month two years before and the year to date against the same months of the year before, and the title follows the year to date. When the series begins less than two years before its latest value (a plant or a program starting up), the change from a year before measures the start-up: the Fact says so and gives the level of the last twelve months (flat since a month, or still rising), and the title follows that level. A change is never measured from a year or a month that stands apart from those beside it (the series' high with the years after it level below): the Fact, or the risk, measures from the level that follows and names the year apart as such. A Fact on a monthly series always gives the change from the same month a year earlier; when that month stands apart, the Fact says so beside it and gives a longer change as well. When the series' highest value falls inside the twelve months, the Fact names it as the highest, with its month, and no title calls a lower month a high. Two prices are compared only in one unit and at one point of sale: a price at the plant or the terminal and a price where the buyer takes delivery are said to be at different points, and their units are never mixed. When a cited passage gives a company's or a market's figure two ways (in total and without one part, reported and adjusted), the sentence gives both, never only the one that falls or only the one that rises. A Fact never sets beside its figure another figure of nearly the same size that counts a different thing: that figure goes where its own subject is told, or is left out. A figure is written for the area its page gives it for: a total that counts neighbouring states is never one state's. A series' value is never joined to an event by words of time ("after", "following", "since", "as") unless a cited passage says the event moved that measure; when the series stood near the same level before the event, the Fact says so with that earlier value. A change of less than one percent between the two values a title compares is written as little changed, never as a rise, a fall or a turn; the Fact gives its figure. When a cited passage gives the same measure for a month later than the series' last value, the Fact gives that month's value with its date beside the series' own. The title is of the chart's own values; when the later value runs the other way, the title ends with that month's direction in words (", before a fall in September 2026"), so no title's direction is one the later value contradicts. When a cited page gives a running count for the current year (a stock or a total to a day), the Fact sets the year's gain so far against the whole gain of the year before, and a title never says the latest year rose most when the gain so far is smaller. When a trend's series is a part of a whole the notes or the tables also give (a part by origin, by source, by kind), the Fact gives the part's share of the whole in both years beside its amount, and the title follows the share when the whole moved too: a part that fell only as the whole fell is never titled as a fall; when the notes give a named part (one country, one fuel) whose share moved the other way, the Fact says so with both shares. Such a title names what the chart draws first and its share after it ("Foreign-origin uranium bought fell with all purchases, its share near 93%"), never the share alone. When a cited page says its own figure is under review, preliminary and to be revised, or inconsistent, the sentence gives that with the figure, or the figure is not used. When the highest or lowest of the values drawn is the first value drawn, the Fact never names it as a high or a low: the series runs before the window. A high or a low is named against the span it is drawn from ("the highest of any year from 2004 to 2025"), never as "since" the first year or month drawn, which reads as if that one stood higher. When a cited passage sets a condition of several parts (a covenant, a default, a trigger, a test), the sentence gives every part, never one alone. When a filing says a default or a breach is expected, the sentence gives the covenant or the cause the filing itself names; a condition the material's own figures show is not met is never written as the cause, and when the filing names none, the sentence says the filing does not name it. When the notes say a series' counting rule or definition changed in a year, its longer change is taken from that year on, never across the change, and the Fact names the change with its date. A risk's "not known" and an open question never ask what a cited passage answers: read every passage of the notes on that subject first, and ask what is left open after it. Nor does an open question ask what the material's own figures answer (a requirement set against the year's values so far): work the sum first. When a cited requirement, mandate or target for the year stands beside a series of the same unit, the Fact sets the year to date against it: the share met so far and the pace of the months held. An open question's evidence bears on what it asks: a question on who else buys gives the buyers the notes name beside those it sets apart, never only the deals of those it sets apart. A buyer through a utility's tariff or contract for a named customer is that customer, and is written so. No two titles say the same thing in the same words: each says how its own series moved (by how much in words, faster or slower than before, from when). A yearly series whose last value is for a year before this one says, in its Fact's second sentence, what a cited passage gives of this year's change in the same subject, with its date, when one does. A passage's count "since" a year or "so far" is as of the passage's own date: write it with that date, or leave it out; never as today's. Say what kind of thing a series counts (power plants, reactors, utilities' purchases), so that no reader takes a neighbouring measure for the niche's own. Then: timing, two sentences of evidence that the market is not clear from the sources: the stage is printed beside them, so never write "the market is ..." or name the stage; give the two facts that show it; capital, two sentences on where money goes, from the rows: a row whose kind says it refinances earlier debt is named as a refinancing and not counted as new money; the first on the largest public money (loans, awards, grants of a government) when the rows hold any, and nothing of public money when they hold none (a private equity firm's commitment and a bank's loan are private money), the second on the largest private rounds when the rows hold any, each with its amount and month; when the rows hold a listing or a listed company's offering of shares or notes, a third sentence on the largest of them, with its amount and month; a sentence that no round was found names the companies whose pages were read, never a whole kind of company; incumbents, one sentence on who the companies are and what kinds they fall into (write "companies", never the word "incumbents").

Trend 1: (your title of trend 1)
Claim (cited): (your claim of trend 1)
Cited passages: none
Series: median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), United States (month), ERW: 2013: 35.79; 2014: 45.71; 2015: 37.81; 2016: 43.99; 2017: 39.88; 2018: 41.87; 2019: 46.48; 2020: 46.06; 2021: 49.97; 2022: 55.16; 2023: 55.75; 2024: 62.71; 2025: 60.82; change from the period before, 2024 to 2025: -3% (-3.0%), a difference of -1.89; change over five years, 2020 to 2025: 32% (32.0%), a difference of 14.76; change over ten years, 2015 to 2025: 61% (60.9%), a difference of 23.01; highest value 62.71 in 2024; lowest value 17.67 in 2005; change since the highest value, 2024 to 2025: -3% (-3.0%), a difference of -1.89; 22 values
What the series' table holds: interconnection request to operation by grid and year of operation, 2026 edition (through 2025). entity lbnl_durations:<grid> (the seven ISOs, west, southeast, us); variables median_months, p25_months, p75_months (unit month: 30.4375 days), projects (count), mw (MW), median_months_5y and projects_5y (the five years ending ts_utc's year); ts_utc 1 January of the year the projects began operating; freq P1Y.

Trend 2: (your title of trend 2)
Claim (cited): (your claim of trend 2)
Cited passages: none
Series: MW of requests entering the interconnection queue in the year, United States, all technologies (MW), ERW: 2013: 84706.7; 2014: 126945.1; 2015: 148623; 2016: 213252.5; 2017: 244175.8; 2018: 319132.3; 2019: 364265; 2020: 380010.3; 2021: 577744.2; 2022: 681952.5; 2023: 861011.3; 2024: 536732.3; 2025: 549988.1; change from the period before, 2024 to 2025: 2% (2.5%), a difference of 13255.8; change over five years, 2020 to 2025: 45% (44.7%), a difference of 169977.8; change over ten years, 2015 to 2025: 270% (270.1%), a difference of 401365.1; highest value 861011.3 in 2023; lowest value 8749 in 1997; change since the highest value, 2023 to 2025: -36% (-36.1%), a difference of -311023.2; 29 values
What the series' table holds: the interconnection queue summarized by grid and technology. freq P1Y. Entity queue:<grid>:<technology>. By year entered (ts_utc the first day of that year): requests_entered, mw_entered and requests_ and mw_ for active, suspended, operating, withdrawn. By operation year: on_median_years_to_operation, on_requests_dated. For the whole file (ts_utc 2025-01-01): total_, past_ and median_years_to_operation. Definitions: docs/methods/interconnection_queue_summary.md.

Trend 3: (your title of trend 3)
Claim (cited): (your claim of trend 3)
Cited passages: none
Series: median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), ERCOT (month), ERW: 2013: 32.82; 2014: 38.95; 2015: 42.9; 2016: 46.22; 2017: 40.41; 2018: 52.41; 2019: 37.76; 2020: 37.78; 2021: 44.4; 2022: 46.45; 2023: 45.53; 2024: 43.46; 2025: 48.05; change from the period before, 2024 to 2025: 11% (10.6%), a difference of 4.59; change over five years, 2020 to 2025: 27% (27.2%), a difference of 10.27; change over ten years, 2015 to 2025: 12% (12.0%), a difference of 5.15; highest value 52.41 in 2018; lowest value 32.82 in 2013; change since the highest value, 2018 to 2025: -8% (-8.3%), a difference of -4.36; 14 values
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
You pick, from a list of policy actions, those that bear directly on a niche, by event_id. Pick at most ten, the ones that bear on it most directly, and never two notices of the same docket or project (keep the newest). An order, a final rule, an authorization or a court's decision is picked before an application, a notice of intent or a request for comments on the same subject; a notice is picked only when nothing decided bears on it. why_it_matters is at most sixteen words that say what the action does and to whom (the plant, the company or the rule it names), taken from its title, and never the title's own words in the same order: a plain statement, with no word of judgment (signals, demonstrates, momentum, validates, major). Leave fact empty. An action bears directly only when it names the niche's own subject: its technology, its product or the rule that governs it. An action about a neighbouring technology, another fuel, a single project elsewhere or the grid at large is not picked; three that bear on the niche are better than ten that pad, and none is an answer. An action that keeps things as they are (a licence renewed, ownership transferred in a merger, a plant's continued operation) is not picked unless the niche itself names renewals, ownership or that plant's restart. The report is neutral: it describes the market and never argues which company or approach will win, never ranks companies and never recommends an investment.
```

### Message

```text
Niche: Time to connect new power plants to the grid

Candidate policy actions (the ERW table policy_actions):
nrc:c9cad7617311 | NRC press_release 2026-03-04 | NRC Issues First Commercial Reactor Construction Approval in 10 Years For TerraPower in Wyoming
federalregister:2026-19071 | EPA rule 2026-09-17 | Partial Repeal of the Carbon Pollution Standards for Fossil Fuel-Fired Electric Generating Units
federalregister:2026-03157 | EPA rule 2026-02-18 | Rescission of the Greenhouse Gas Endangerment Finding and Motor Vehicle Greenhouse Gas Emission Standards Under the Clean Air Act
puct:537c766a4c02 | PUCT press_release 2026-06-18 | PUCT Approves New ERCOT Process to Manage Electricity Requests from Data Centers, Large Power Users
federalregister:2026-08551 | NRC notice 2026-05-01 | Florida Power and Light Company; St. Lucie Plant, Units 1 and 2; Subsequent License Renewal and Record of Decision
federalregister:2026-05067 | NRC notice 2026-03-16 | US SFR Owner, LLC; Kemmerer Power Station, Unit 1; Construction Permit and Record of Decision
federalregister:2026-19072 | EPA proposed_rule 2026-09-17 | Rescission of the Greenhouse Gas Findings for Fossil Fuel-Fired Power Plants and Repeal of Regulations for Power Plant Greenhouse Gas Emissions Under Clean Air Act Section 111
doe:9aa7e3cac0d9 | DOE press_release 2026-10-27 | Energy Department Announces $5 Billion Loan to Boost Nuclear Power and Help Lower Costs in Illinois, Maryland, and Pennsylvania
doe:42140c47d360 | DOE press_release 2026-10-05 | Energy Department Announces $4.2 Billion Investment to Boost Nuclear Power and Help Lower Energy Costs in Pennsylvania and Ohio
doe:6e838a77b7a7 | DOE press_release 2026-10-28 | Energy Department Closes $5.1 Billion Loan to Lower Electricity Costs and Strengthen Grid Reliability in Iowa and Wisconsin
federalregister:2026-06641 | NRC notice 2026-04-06 | Pacific Gas and Electric Company; Diablo Canyon Nuclear Power Plant, Units 1 and 2; License Renewal and Record of Decision
federalregister:2025-19648 | NRC notice 2025-10-23 | US SFR Owner, LLC; Kemmerer Power Station, Unit 1; Final Environmental Impact Statement
nrc:346d11ef0818 | NRC press_release 2026-06-12 | NRC Renews Hatch Licenses in Under 12 Months, Preserving 1.8 Gigawatts on the Grid for 20 More Years
federalregister:2026-15629 | NRC notice 2026-08-03 | NextEra Energy Duane Arnold, LLC; Duane Arnold Energy Center; Draft Environmental Assessment and Draft Finding of No Significant Impact
federalregister:2026-17529 | NRC notice 2026-08-27 | NextEra Energy, Inc.; Dominion Energy, Inc.; Virginia Electric and Power Company; Dominion Energy Nuclear Connecticut; Dominion Energy South Carolina, Inc.; Surry Power Station, Unit Nos. 1 and 2 ...
puct:7217171ed2b9 | PUCT press_release 2026-06-24 | Governor Abbott Announces Texas Energy Fund Loan For 860 MW Of New Power In West Texas
federalregister:2026-10073 | NRC notice 2026-05-20 | Long Mott Energy, LLC; Long Mott Generating Station; Environmental Assessment, Finding of No Significant Impact, and Exemptions
federalregister:2026-23029 | NRC notice 2026-11-12 | Long Mott Energy, LLC; Long Mott Generating Station; Construction Permit
federalregister:2026-18370 | DOE notice 2026-09-09 | Securing the United States Bulk-Power System
federalregister:2025-23283 | NRC notice 2025-12-18 | Constellation Energy Generation, LLC; Dresden Nuclear Power Station, Units 2 and 3; Subsequent License Renewal and Record of Decision
federalregister:2025-23462 | NRC notice 2025-12-19 | Constellation Energy Generation, LLC; Clinton Power Station, Unit 1; License Renewal and Record of Decision
doe:eb450f6a44b4 | DOE press_release 2026-09-17 | Energy Secretary Secures Mid-Atlantic Grid Due to Anticipated Stressed System Conditions
federalregister:2026-06275 | EPA rule 2026-04-01 | Renewable Fuel Standard (RFS) Program: Standards for 2026 and 2027, Partial Waiver of 2025 Cellulosic Biofuel Volume Requirement, and Other Changes
federalregister:2026-03638 | EPA rule 2026-02-24 | National Emission Standards for Hazardous Air Pollutants: Coal- and Oil-Fired Electric Utility Steam Generating Units: Final Repeal
federalregister:2026-03659 | FERC notice 2026-02-24 | Before Commissioners: Laura V. Swett, Chairman; David Rosner, Lindsay S. See, Judy W. Chang, and David LaCerte; North American Electric Reliability Corporation; Order Approving Inverter-Based ...
doe:c5acbde6bff5 | DOE press_release 2026-09-24 | Energy Department Announces Speed to Power Investments Across 26 States to Lower Electricity Costs and Improve Grid Reliability
federalregister:2026-15826 | NRC notice 2026-08-05 | Virginia Electric and Power Company, (Doing Business as Dominion Energy Virginia); North Anna Site; Early Site Permit Renewal Application
federalregister:2026-14341 | NRC proposed_rule 2026-07-16 | Modernizing Reactor Licensing, Safety Oversight, and Siting Practices
federalregister:2026-09386 | BLM rule 2026-05-12 | Rescission of Conservation and Landscape Health Rule
federalregister:2026-12220 | FERC notice 2026-06-18 | Black Canyon Hydro, LLC; Notice of Availability of the Final Environmental Impact Statement for the Seminoe Pumped Storage Project
federalregister:2026-14565 | NRC notice 2026-07-20 | Constellation Energy Generation, LLC; R.E. Ginna Nuclear Power Plant; Subsequent License Renewal Application
federalregister:2026-05488 | NRC notice 2026-03-20 | Florida Power & Light Company; St. Lucie Plant, Units 1 and 2; Final Environmental Impact Statement
federalregister:2026-11137 | NRC notice 2026-06-04 | Arizona Public Service Company; Palo Verde Nuclear Generating Station, Units 1, 2, and 3; Consideration of Approval of Transfer of Licenses
puct:237f5d48d937 | PUCT press_release 2026-06-15 | Governor Abbott Announces $200 Million Grant For Electric Reliability In Southeast Texas
federalregister:2026-11641 | NRC notice 2026-06-10 | Nebraska Public Power District; Cooper Nuclear Station; Subsequent License Renewal Application
doe:6e857cbf16ed | DOE press_release 2026-10-05 | Energy Department Announces Alaska Railbelt Transmission Project to Receive Defense Production Act Funding, Securing Alaska Military Installations and Local Communities
federalregister:2026-19603 | NRC notice 2026-09-25 | Constellation Energy Generation, LLC; Christopher M. Crane Clean Energy Center; Environmental Assessment and Finding of No Significant Impact
doe:52472edc0e96 | DOE press_release 2026-10-09 | Energy Department Supports FERC’s Call for PJM to Protect Ratepayers and Build More Reliable Power
federalregister:2026-10151 | NRC notice 2026-05-21 | Nebraska Public Power District; Cooper Nuclear Station; Subsequent License Renewal Application
nrc:177041c7503a | NRC press_release 2025-12-01 | NRC Completes Safety Review of Construction Permit Application For Kemmerer Power Station in Wyoming
```

### The answer's fields (its JSON schema, as a list)

- fact: string
- actions: a list of objects with
  - event_id: string
  - why_it_matters: string

Calls captured and not shown (a repeat or a check): write: facts, timing, capital, incumbents (again)

## The chart blocks the run prints under each drawn trend (made in code, copied as they are)

Trend 1:
Chart: median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), United States (month), 22 values, 2004 to 2025; series id erw:interconnection_durations_summary|lbnl_durations:us|median_months
Source: Berkeley Lab, via ERW table interconnection_durations_summary, retrieved 10 December 2026.
Values (period: value): 2004: 30.12; 2005: 17.67; 2006: 22.52; 2007: 25.56; 2008: 21.76; 2009: 31.08; 2010: 33.51; 2011: 35.35; 2012: 31.47; 2013: 35.79; 2014: 45.71; 2015: 37.81; 2016: 43.99; 2017: 39.88; 2018: 41.87; 2019: 46.48; 2020: 46.06; 2021: 49.97; 2022: 55.16; 2023: 55.75; 2024: 62.71; 2025: 60.82

Trend 2:
Chart: MW of requests entering the interconnection queue in the year, United States, all technologies (MW), 29 values, 1997 to 2025; series id erw:interconnection_queue_summary|queue:us:all|mw_entered
Source: Berkeley Lab, via ERW table interconnection_queue_summary, retrieved 2 October 2026.
Values (period: value): 1997: 8749; 1998: 29495; 1999: 107994; 2000: 127609.6; 2001: 167088.3; 2002: 59975.2; 2003: 61268.1; 2004: 59250.3; 2005: 90219; 2006: 161426.8; 2007: 274075.7; 2008: 264242.7; 2009: 108776.4; 2010: 120003.5; 2011: 125510; 2012: 90313.8; 2013: 84706.7; 2014: 126945.1; 2015: 148623; 2016: 213252.5; 2017: 244175.8; 2018: 319132.3; 2019: 364265; 2020: 380010.3; 2021: 577744.2; 2022: 681952.5; 2023: 861011.3; 2024: 536732.3; 2025: 549988.1

Trend 3:
Chart: median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), ERCOT (month), 14 values, 2012 to 2025; series id erw:interconnection_durations_summary|lbnl_durations:ercot|median_months
Source: Berkeley Lab, via ERW table interconnection_durations_summary, retrieved 10 December 2026.
Values (period: value): 2012: 39.91; 2013: 32.82; 2014: 38.95; 2015: 42.9; 2016: 46.22; 2017: 40.41; 2018: 52.41; 2019: 37.76; 2020: 37.78; 2021: 44.4; 2022: 46.45; 2023: 45.53; 2024: 43.46; 2025: 48.05

