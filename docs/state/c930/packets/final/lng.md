# The writer's packet: US LNG export terminals (United States), Way 1, chain 930

Built 2026-12-15T19:34:06Z by `runs/c930/packet.py` with no model call: Thesis Builder's own run (`warehouse/thesis/run.py`, execute_market) was called with a stand-in for the model, and each call its writer is given is below, word for word as the run built it. The run's paid research passes were not made (research: the market; research: companies, the last twelve months, open questions), so the notes hold only the events store's block (`runs/c905/events/events_us-lng-export-terminals-united-states.json`) and its pages as numbered sources. The small call for the series' words was not made (the run goes on with the niche's own words, as when it fails). Calls B and C are built on placeholders of the answers before them, written "(your ...)": the writer fills them with its own answers to the calls before.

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
The year's events (28, found by the events stage on 2026-12-14). Each line was read on the primary page it cites: a company's own release, an agency's, a regulator's or a grid operator's own page, an SEC filing or the established press. Rank 1 is what a principal opens the report for. Where a line and a later passage differ on one fact, the line stands:
- 2026-11-30 | rank 1 | construction, first operation or restart step | Cheniere Energy announced a positive final investment decision on the first phase of the SPL Expansion Project, adding 6.5 to 7.0 million tonnes per annum of LNG production capacity. [S15, S16] Who owns, in its page's words: "On November 24, 2026, Sabine Pass Liquefaction, LLC ("SPL"), a wholly-owned subsidiary of Cheniere Energy Partners, L.P. ("Cheniere Partners") (NYSE: CQP), closed on a $3.25 billion Senior Secured Term Loan ("SPL Term Loan")" [S16]
- 2026-10 | rank 1 | order or decision of a regulator, a commission, a governor or a court | The Federal Energy Regulatory Commission voted unanimously to propose an LNG blanket authorization program letting eligible activities at LNG facilities proceed without case-specific authorization orders. [S9]
- 2026-10 | rank 1 | agreement with a buyer or a supplier | Venture Global and ConocoPhillips announced a 20-year sales and purchase agreement under which ConocoPhillips will buy 1.0 million tonnes per annum of LNG starting in 2030. [S20]
- 2026-08-28 | rank 1 | construction, first operation or restart step | Cheniere Energy, Inc. completed its Corpus Christi Liquefaction Stage 3 Project in Texas, taking custody and control of the seventh and last LNG train. [S13]
- 2026-06-03 | rank 1 | private round or project finance | Delfin Midstream reached a final investment decision on the first US floating LNG export vessel off Louisiana, adding about 4.4 million metric tons/year of capacity, with startup scheduled for 2030. [S1, S2] Who pays, in its page's words: "Delfin said a group of investors led by BlackRock's Global Infrastructure Partners, which includes Mitsui, Vitol and Diameter Capital Partners agree..." [S1]
- 2026-05-15 | rank 1 | private round or project finance | Caturus announced a positive final investment decision for the 9.5 million tonnes per annum Commonwealth LNG export facility in Cameron Parish, Louisiana, with successful closing of USD 9.75 billion in project financing. [S17, S18] Who pays, in its page's words: "The lending group includes: Abu Dhabi Commercial Bank PJSC; Banco Bilbao Vizcaya Argentaria, S.A., New York Branch; Banco Santander, S.A., New York Branch; Bank of America, N.A.; Bank of China Limited, New York Branch; Barclays Bank PLC; Canadian Imperial Bank of Commerce, New York Branch; Citibank, N.A.; DNB Capital LLC; First Abu Dhabi Bank PJSC; HSBC Bank USA, N.A.; Intesa Sanpaolo S.p.A., New York Branch; MUFG Bank, Ltd.; National Bank of Canada; Royal Bank of Canada; Standard Chartered Bank; The Bank of Nova Scotia, Houston Branch; Truist Bank; and Wells Fargo Bank, N.A." [S17]
- 2026-05-06 | rank 1 | order or decision of a regulator, a commission, a governor or a court | The Department of Energy Hydrocarbons and Geothermal Energy Office issued Order No. 5418 authorizing Plaquemines Expansion to export LNG, equivalent to 1,624.25 Bcf/yr of natural gas for a 20-year term. [S5, S6] Who owns, in its page's words: "• Plaquemines Expansion and its affiliate, Venture Global Plaquemines LNG, LLC (“Plaquemines LNG”), jointly submitted to the Federal Energy Regulatory Commission (“FERC”) their application for the siting, construction, and operation of the Project on November 17, 2025 (“FERC Application”)" [S5]
- 2026-04-22 | rank 1 | construction, first operation or restart step | Golden Pass LNG, the 9th US LNG export terminal, shipped its first cargo from Train 1. [S12] Who owns, in its page's words: "Golden Pass LNG was developed by a joint venture of QatarEnergy (70% ownership) and ExxonMobil (30% ownership), bearing the same name" [S12]
- 2026-03-13 | rank 1 | private round or project finance | Venture Global Inc. announced a final investment decision and financing close for the second phase of its CP2 terminal in Louisiana, an expansion valued at USD 8.6 billion. [S3]
- 2026-03-04 | rank 1 | other | QatarEnergy declared force majeure, forcing Asian buyers that import over 80% of Qatari gas to compete for spot cargoes, as the strait closure affected over 10 billion cubic feet per day (Bcf/d) of global LNG supplies. [S31]
- 2026-02-27 | rank 1 | agreement with a buyer or a supplier | Venture Global and Hanwha Aerospace announced a 20-year sales and purchase agreement for 1.5 million tonnes per annum of LNG starting in 2030. [S19]
- 2026-10-07 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The ICC International Court of Arbitration informed Venture Global Calcasieu Pass that a partial final award was issued in its arbitration with Galp Trading, finding it breached its obligation to declare COD in a timely manner. [S29]
- 2026-09-29 | rank 2 | agreement with a buyer or a supplier | Cheniere Marketing entered into a long-term LNG sale and purchase agreement with Petrobras for approximately 0.8 million tonnes per annum of LNG on a free-on-board basis for 22 years. [S21]
- 2026-08-25 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The D.C. Circuit Court of Appeals rejected environmental groups' challenge to the Federal Energy Regulatory Commission's authorization of Venture Global's CP2 LNG terminal and CP Express pipeline in Louisiana. [S8]
- 2026-07 | rank 2 | private round or project finance | NextDecade's Phase 1 LLC completed an offering of USD 3.5 billion aggregate principal amount of senior secured notes. [S22]
- 2026-07-23 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The Department of Energy authorized Argent LNG, LLC to export LNG from its proposed Port Fourchon project in Louisiana, equivalent to 1,293.75 Bcf/yr of natural gas for a 20-year term. [S7]
- 2026-06 | rank 2 | agreement with a buyer or a supplier | Delfin Midstream named offtakers for its floating LNG project: Expand Energy, Centrica, SEFE, Vitol and Gunvor. [S1]
- 2026-06 | rank 2 | private round or project finance | Cheniere issued USD 1.0 billion of 5.350% Senior Notes due 2036 and USD 750 million of 6.050% Senior Notes. [S14]
- 2026-04-30 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The Department of Energy granted Cameron LNG an extension of its export commencement deadline from 5 May 2026 to 16 March 2033. [S25, S26]
- 2026-04-02 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The Department of Energy authorized Southern LNG Company to export LNG from the Elba Island Terminal to non-FTA countries, in a volume equivalent to 28.25 billion cubic feet per year of natural gas. [S4] Who owns, in its page's words: "A. Description of Applicant SLNG is a Delaware limited liability company with its principal place of business in Birmingham, Alabama.117 SLNG states that it is a wholly owned indirect subsidiary of Kinder Morgan, Inc.118 B. Project Updates SLNG states that it is making modifications to the existing liquefaction facilities at the Elba Island Terminal, as well as installing and operating a new condensate plant and liquid nitrogen vaporizers.119 According to SLNG, these modifications are intended to modify the Movable Modular Liquefaction System (MMLS) Dehydration and Heavies Removal units to red" [S4]
- 2026-03-30 | rank 2 | construction, first operation or restart step | Golden Pass LNG achieved first LNG production from Train 1 as it began commissioning and startup. [S11]
- 2026-02-06 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The Pipeline and Hazardous Materials Safety Administration issued a Correction Action Order to Delfin after the pipeline rupture, in Docket No. CPF 4-2026-028-CAO. [S24]
- 2026-02-03 | rank 2 | failure, fire or closure | Delfin pipeline ruptured about 650 feet north of the shoreline during testing, causing a fire and release of approximately 56 MMcf of natural gas. [S24]
- 2026-01 | rank 2 | order or decision of a regulator, a commission, a governor or a court | An arbitration tribunal ruled in Venture Global's favor in its dispute with Repsol, with the International Chamber of Commerce denying Repsol's claims and awarding fees to Venture Global. [S30]
- 2026-01-27 | rank 2 | acquisition or merger | XRG, owned by the Abu Dhabi National Oil Company, announced it will acquire an additional 7.6% equity interest in Trains 4 and 5 at NextDecade's Rio Grande LNG project from Global Infrastructure Partners. [S28] Who owns, in its page's words: "The energy investment company, owned by the Abu Dhabi National Oil Company (ADNOC), will acquire an additional 7.6% equity interest in Trains 4 and 5 at the project from Global Infrastructure Partners (GIP), a subsidiary of BlackRock" [S28]
- 2025-12 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The Department of Energy extended Louisiana LNG's deadline to commence exports from 2 May 2026 to 31 December 2029. [S27] Who owns, in its page's words: "I. INTRODUCTION AND BACKGROUND On May 29, 2025, Louisiana LNG Infrastructure LLC (Louisiana LNG) filed with the Department of Energy’s (DOE) Office of Fossil Energy and Carbon Management (FECM)1 a “Request for Extension of Export Commencement Deadline” (Request)2 under section 3 of the Natural Gas Act (NGA).3 As discussed below, Louisiana LNG, a subsidiary of Woodside Energy Group Ltd. (Woodside Energy),4 is requesting an extension of the deadline set forth in its existing long-term authorization to export domestically produced liquefied natural gas (LNG)- specifically, to extend the deadline " [S27]
- 2026-09 | rank 3 | record or published count | The United States exported 17.77 Bcf/d of LNG to 34 countries in September 2026, the highest rate for the month of September since tracking began in 1997. [S23]
- 2026-02-10 | rank 3 | order or decision of a regulator, a commission, a governor or a court | The Department of Energy issued an order on Golden Pass LNG Terminal LLC's application for blanket authorization, effective for two years from 30 March 2026 through 29 March 2028. [S10]




Numbered web sources (id, title, URL, the passages cited from each):
S1 | Delfin reaches final investment decision on US' first floating LNG export project | https://www.spglobal.com/energy/en/news-research/latest-news/electric-power/060326-delfin-reaches-final-investment-decision-on-us-first-floating-lng-export-project | cited: Delfin said a group of investors led by BlackRock's Global Infrastructure Partners, which includes Mitsui, Vitol and Diameter Capital Partners agree... | Offtakers of the project include US upstream producer Expand Energy, the UK's Centrica, Germany's state-owned SEFE and commodities traders Vitol and G... | Delfin said a group of investors led by BlackRock's Global Infrastructure Partners, which includes Mitsui, Vitol and **Diameter Capital Partners agree...
S2 | U.S. To Build Its First Ever Floating LNG Export Terminal | https://finance.yahoo.com/sectors/energy/articles/u-build-first-ever-floating-000000932.html | cited: # U.S. To Build Its First Ever Floating LNG Export Terminal
Following a Final Investment Decision (FID) on June 3, 2026 , first LNG production and exp... | **The U.S. has approved its first offshore floating LNG export terminal, with Houston-based Delfin Midstream receiving a license** for a $5 billion FL... | The U.S. Maritime Administration (MARAD) has issued a license to Houston-based Delfin Midstream to construct a $5-billion floating liquefied natural g...
S3 | Venture Global Greenlights $8.6 Billion US LNG Export Expansion - Bloomberg | https://www.bloomberg.com/news/articles/2026-03-13/venture-global-greenlights-8-6-billion-us-lng-export-expansion | cited: # Venture Global Greenlights $8.6 Billion US LNG Export Expansion
March 13, 2026 at 2:28 PM UTC

Venture Global Inc. will move forward with an $8.6 bi...
S4 | Department of Energy, Order No. 5404 | https://www.energy.gov/sites/default/files/2026-04/ord5404.pdf | cited: A. Description of Applicant SLNG is a Delaware limited liability company with its principal place of business in Birmingham, Alabama.117 SLNG states that it is a wholly owned indirect subsidiary of Kinder Morgan, Inc.118 B. Project Updates SLNG states that it is making modifications to the existing  | 8 associated transportation by marine vessel.33 This Order grants, without further review, the Application, as amended by the Amendment Application and Supplement, on the basis of this Categorical Exclusion. In sum, DOE grants the Application, as amended by the Amendment Application and Supplement,  | 5404

APRIL 2, 2026

(LNG) in a volume equivalent to 28.25 billion cubic feet (Bcf) per year (Bcf/yr) of natural gas

(approximately 0.08 Bcf per day ...
S5 | Plaquemines Expansion October 2026 DOE Progress ... | https://www.energy.gov/sites/default/files/2026-10/Plaquemines%20Expansion%20October%202026%20DOE%20Progress%20Report.pdf | cited: • Plaquemines Expansion and its affiliate, Venture Global Plaquemines LNG, LLC (“Plaquemines LNG”), jointly submitted to the Federal Energy Regulatory Commission (“FERC”) their application for the siting, construction, and operation of the Project on November 17, 2025 (“FERC Application”) | On May 6, 2026, DOE/HGEO issued Order No. **5418, authorizing Plaquemines Expansion**

October 1, 2026

Attention: Plaquemines Expansion, LLC

Docket ... | 5418 – Semi-annual Status Report Dear Staff of the Hydrocarbons and Geothermal Energy Office: 5418 issued in Docket No. 5418, DOE/HGEO granted long-term, multi-contract authorization to export liquefied natural gas (“LNG”) to countries with which the United States currently has, or in the future wil
S6 | Department of Energy, Order No. 5418 | https://www.energy.gov/sites/default/files/2026-05/ord5418.pdf | cited: The FTA portion of Plaquemines Expansion’s Application falls within section 3(c), as amended, and therefore, DOE grants the requested FTA authorization without modification or delay.40 (2) In light of DOE’s statutory obligation to grant the FTA portion of this Application without modification or del | ”^32

Plaquemines Expansion would start “construction of the new facilities for the Expansion

Project soon after the receipt of FERC authorization an... | The volume authorized in this Order is equivalent to 1,624.25 Bcf/yr of natural gas for a 20-year

term to commence on the date of first commercial ex...
S7 | Department of Energy, Order No. 5447 | https://www.energy.gov/sites/default/files/2026-07/ord5447.pdf | cited: The FTA portion of Argent LNG’s Application falls within section 3(c), as amended, and therefore, DOE grants the requested FTA authorization without modification or delay.36 (2) In light of DOE’s statutory obligation to grant the FTA portion of this Application without modification or delay, there i | Order is equivalent to **1,293.75** Bcf/yr of natural gas for a 20-year term to commence on the date

)

ARGENT LNG, LLC ) DOCKET NO.  | The volume authorized in this

Order is equivalent to 1,293.75 Bcf/yr of natural gas for a 20-year term to commence on the date

of first commercial e...
S8 | DC Circuit upholds FERC approval of Louisiana LNG terminal - E&E News by POLITICO | https://www.eenews.net/articles/dc-circuit-upholds-ferc-approval-of-louisiana-lng-terminal/ | cited: A federal appeals court has roundly rejected environmental groups’ challenge to the federal government’s approval of a massive liquefied natural gas e... | Circuit Court of Appeals found that the Federal Energy Regulatory Commission complied with federal law when it authorized construction of Venture Glob... | The court tossed out a lawsuit from green groups and commercial fishermen against the CP2 project. The court tossed out a lawsuit from green groups and commercial fishermen against the CP2 project. DC Circuit upholds FERC approval of Louisiana LNG terminal The court tossed out a lawsuit from green g
S9 | FERC Takes Historic Action Launching First LNG Authorization Program | https://www.ferc.gov/news-events/news/ferc-takes-historic-action-launching-first-lng-authorization-program | cited: In a historic, unanimous vote, the Federal Energy Regulatory Commission (FERC) **proposed accelerating liquefied natural gas (LNG) infrastructure deve... | ** **RM26-2-001** **|** **Presentation**

In a historic, unanimous vote, the Federal Energy Regulatory Commission (FERC) proposed accelerating liquefi... | In a Notice of Proposed Rulemaking (NOPR), FERC proposes to establish an LNG blanket authorization program to allow eligible activities at LNG facilit...
S10 | Department of Energy, Order No. 5390 | https://www.energy.gov/sites/default/files/2026-02/26-4-LNG.pdf | cited: 5390

FEBRUARY 10, 2026

On January 9, 2026, Golden Pass LNG Terminal LLC (Golden Pass LNG Terminal) filed an application

with the Hydrocarbons and G... | This authorization shall

be effective for a two-year term beginning on March 30, 2026, and extending through March 29, 2028.

 | DESCRIPTION OF REQUEST On January 9, 2026, Golden Pass LNG Terminal LLC (Golden Pass LNG Terminal) filed an application with the Hydrocarbons and Geothermal Energy Office (HGEO) of the Department of Energy (DOE) requesting blanket authorization under section 3 of the Natural Gas Act (NGA)1 for the a
S11 | Golden Pass LNG achieved first LNG production from Train 1 as it began commissioning and startup. | https://www.energy.gov/documents/20260401-doegp-semi-annual-reportpdf | cited: GPLNG has commenced commissioning and startup of Train 1, with first LNG production achieved on March 30, **2026**.  | 12-156-LNG Golden Pass LNG Export Project Semi-Annual Report – April 1, 2026 To: Office of Regulation and International Engagement In accordance with Ordering Paragraph J of DOE/FE Order No. 3978 issued April 25, 2017, Golden Pass LNG Terminal LLC (“GPLNG”) submits its semi-annual report describing 
S12 | The 9th U.S. liquefied natural gas export terminal, Golden Pass, ships first cargo - U.S. Energy Information ... | https://www.eia.gov/todayinenergy/detail.php?id=67564 | cited: Golden Pass LNG was developed by a joint venture of QatarEnergy (70% ownership) and ExxonMobil (30% ownership), bearing the same name | On April 22, 2026, Golden Pass LNG-the 9th liquefied natural gas (LNG) terminal in the United States-shipped its first cargo from Train 1, according t... | The 9th U.S. liquefied natural gas export terminal, Golden Pass, ships first cargo The article has been changed to reflect Corpus Christi and Corpus Christi Liquefaction Stage 3 as one terminal, reflecting the co-location of these projects, although having different liquefaction train technologies. 
S13 | Corpus Christi LNG expansion makes facility the second-largest in the United States - U.S. Energy Information ... | https://www.eia.gov/todayinenergy/detail.php?id=68144 | cited: **On August 28, 2026, Cheniere Energy**, Inc., completed its Corpus Christi Liquefaction Stage 3 Project (CCL Stage 3) in Texas, taking custody and co... | On August 28, 2026, Cheniere Energy, Inc., completed its Corpus Christi Liquefaction Stage 3 Project (CCL Stage 3) in Texas, taking custody and control of the seventh and last liquefied natural gas (LNG) train in the project. CCL Stage 3, which started producing LNG in December 2024, is part of the 
S14 | Cheniere Partners Reports Second Quarter 2026 Results ... | https://www.sec.gov/Archives/edgar/data/1383650/000138365026000031/cqp20262ndqtrerex991.htm | cited: **In June 2026, we issued $1.0 billion aggregate principal amount of 5.350% Senior Notes due 2036 and $750 million aggregate principal amount of 6.050...
S15 | Department of Energy, Order No. 5527 | https://www.energy.gov/sites/default/files/2026-12/ord5527.pdf | cited: LLC; CCL Midscale 8-9, LLC; and/or Corpus Christi Liquefaction Stage IV, LLC are authorized to export domestically produced LNG from the CCL Terminal ... | See Cheniere Energy, Inc., “Cheniere Announces Positive Final Investment Decision” (Nov. 30, 2026), https://lngir.cheniere.com/news-events/press-relea... | 7 C. Commencement of Operations Within Seven Years ..................................................... (i) The Corpus Christi Liquefaction Stage 3 Project (Stage 3 Project), consisting of midscale natural gas liquefaction trains (Midscale Trains) 1–7 and supporting infrastructure; and (ii) The Tra
S16 | Cheniere Announces Positive Final Investment Decision on the First Phase of the SPL Expansion Project and Provides ... | https://finance.yahoo.com/energy/articles/cheniere-announces-positive-final-investment-133000823.html?.tsrc=rss | cited: On November 24, 2026, Sabine Pass Liquefaction, LLC ("SPL"), a wholly-owned subsidiary of Cheniere Energy Partners, L.P. ("Cheniere Partners") (NYSE: CQP), closed on a $3.25 billion Senior Secured Term Loan ("SPL Term Loan") | HOUSTON, November 30, 2026--Cheniere Announces Positive Final Investment Decision on the First Phase of the SPL Expansion Project and Provides Updated... | Announcing positive Final Investment Decision on Phase 1 of the SPL Expansion Project, adding 6.5 - 7.0 million tonnes per annum of LNG production capacity The lump sum, turnkey, engineering, procurement and construction (EPC) agreement with Bechtel for Phase 1 includes a single train, Train 7, a bo
S17 | Commonwealth LNG Final Investment Decision Attracts Global Syndicate of Leading Banks | https://www.prnewswire.com/news-releases/commonwealth-lng-final-investment-decision-attracts-global-syndicate-of-leading-banks-302795906.html | cited: The lending group includes: Abu Dhabi Commercial Bank PJSC; Banco Bilbao Vizcaya Argentaria, S.A., New York Branch; Banco Santander, S.A., New York Branch; Bank of America, N.A.; Bank of China Limited, New York Branch; Barclays Bank PLC; Canadian Imperial Bank of Commerce, New York Branch; Citibank,
S18 | CATURUS ANNOUNCES FINAL INVESTMENT DECISION FOR 9.5 MTPA COMMONWEALTH LNG EXPORT FACILITY IN CAMERON, LA | https://www.prnewswire.com/news-releases/caturus-announces-final-investment-decision-for-9-5-mtpa-commonwealth-lng-export-facility-in-cameron-la-302773264.html | cited: HOUSTON, May 15, 2026 /PRNewswire/ -- Caturus LLC ("Caturus" or "The Company") today announced it has made a positive **Final Investment Decision (FID... | …it has made a positive Final Investment Decision (FID) for its Commonwealth LNG project that includes **successful closing of $9.75 billion in projec... | CATURUS ANNOUNCES FINAL INVESTMENT DECISION FOR 9.5 MTPA COMMONWEALTH LNG EXPORT FACILITY IN CAMERON, LA CATURUS ANNOUNCES FINAL INVESTMENT DECISION FOR 9.5 MTPA COMMONWEALTH LNG EXPORT FACILITY IN CAMERON, LA HOUSTON, May 15, 2026 /PRNewswire/ -- Caturus LLC ("Caturus" or "The Company") today annou
S19 | Venture Global Announces New Long-Term LNG Partnership with Hanwha of Korea | https://finance.yahoo.com/news/venture-global-announces-long-term-000000660.html | cited: ARLINGTON, Va., February 27, 2026--(BUSINESS WIRE)--Today, Venture Global, Inc. (NYSE: VG) and Hanwha Aerospace Co., Ltd. **announced the execution of... | ARLINGTON, Va., February 27, 2026--Venture Global Announces New Long-Term LNG Partnership with Hanwha of Korea for 1.5 MTPA ARLINGTON, Va., February 27, 2026--Venture Global Announces New Long-Term LNG Partnership with Hanwha of Korea for 1.5 MTPA ARLINGTON, Va., February 27, 2026--Venture Global An
S20 | Venture Global and ConocoPhillips Announce 20-Year LNG Sales and Purchase Agreement | https://www.businesswire.com/news/home/20261001098196/en/Venture-Global-and-ConocoPhillips-Announce-20-Year-LNG-Sales-and-Purchase-Agreement | cited: Under the SPA, ConocoPhillips will **buy 1.0 million tonnes per annum (MTPA) of LNG from Venture Global for 20 years**, starting in 2030.

 | Under the SPA, ConocoPhillips will buy 1.0 million tonnes per annum (MTPA) of LNG from Venture Global for 20 years, starting in 2030.


S21 | Cheniere and Petrobras Sign Long-Term LNG Sale and Purchase Agreement | https://finance.yahoo.com/energy/articles/cheniere-petrobras-sign-long-term-123000754.html | cited: HOUSTON, September 29, **2026--Cheniere and Petrobras Sign Long-Term LNG Sale and Purchase Agreement**

HOUSTON, September 29, 2026--Cheniere and Petr... | Under the SPA, Petrobras has agreed to purchase approximately 0.8 million tonnes per annum ("mtpa") of LNG from Cheniere Marketing on a free-on-board (FOB) basis for 22 years. | HOUSTON, September 29, 2026--Cheniere and Petrobras Sign Long-Term
S22 | NextDecade Provides Second Quarter 2026 Business Update | https://www.businesswire.com/news/home/20260730544785/en/NextDecade-Provides-Second-Quarter-2026-Business-Update | cited: In July **2026**, Phase 1 LLC completed an offering of $3.5 **billion** aggregate principal amount of senior secured notes.


S23 | Natural Gas Monthly Report | https://www.eia.gov/naturalgas/monthly/ | cited: **Net natural gas exports (exports minus imports) were 618 Bcf, or 20.60 Bcf/d, in September 2026**.  | The United States exported 3.75 times more natural gas than it imported in September 2026, as natural gas imports decreased while exports increased ye... | Data for September 2026 | Release Date: November 30, 2026 | Next Release: December 31, 2026 | full report Liquefied natural gas (LNG) exports: The daily rate of LNG exports in September 2026 was 17.9% higher than the daily rate in September 2025, the highest rate for the month of September since we 
S24 | Delfin pipeline ruptured about 650 feet north of the shoreline during testing, causing a fire and ... | https://www.energy.gov/documents/delfin-april-2026-doe-progress-report-040126pdf | cited: Certain environmental organizations have filed an appeal in the U.S. Court of Appeals for the

**April 1, 2026**

On February 3, 2026, Delfin was cond... | For that purpose, Delfin was running a cleaning pig with an in-line inspection tool through the pipeline, when there was a pipeline rupture approximately 650 feet north of the shoreline, with a resulting fire and a release of approximately 56 MMcf of natural gas. | April 1, 2026 Page 2 recognizing that it will be the first offshore LNG export project.1 On June 15, 2025, Delfin submitted its executed DWPA license to MARAD, and the license is now fully effective. April 1, 2026 Page 3 On February 3, 2026, Delfin was conducting testing of the integrity and status 
S25 | Department of Energy, Order No. 3846-C | https://www.energy.gov/sites/default/files/2026-04/ord3846-C.pdf | cited: 3846, as amended,10 Cameron LNG asks DOE to amend the Order as follows: (1) To extend Cameron LNG’s existing deadline to commence non-FTA exports from May 5, 2026, to March 16, 2033;11 (2) To vacate 165 Bcf/yr of the 515 Bcf/yr authorized export volume, so that Cameron LNG is authorized to export LN | 3846 (as previously amended), in part, as follows:

(i) DOE is granting the requested extension of Cameron LNG’s export

commencement deadline of May ... | Cameron Terminal, and . . . extend[ing] through December 31, 2050.”6 Further, Cameron LNG “must commence commercial export operations . . . no later than May 5, 2026.”7 On October 23, 2025, Cameron LNG filed a consolidated “Application for Commencement Extension, Term Extension, and Partial Vacatur”
S26 | Department of Energy, Order No. 3846-C | https://www.energy.gov/documents/ord3846-cpdf | cited: 3846, as amended,10 Cameron LNG asks DOE to amend the Order as follows: (1) To extend Cameron LNG’s existing deadline to commence non-FTA exports from May 5, 2026, to March 16, 2033;11 (2) To vacate 165 Bcf/yr of the 515 Bcf/yr authorized export volume, so that Cameron LNG is authorized to export LN | 3846-C **APRIL 30, 2026** · (i) DOE is granting the requested extension of Cameron LNG’s export commencement deadline of May 5, 2026, established in O... | 3846 (as previously amended), in part, as follows:

(i) DOE is granting the requested extension of Cameron LNG’s export

commencement deadline of May ...
S27 | Department of Energy, Order No. 4373-C | https://www.energy.gov/sites/default/files/2025-12/ord4373-C.pdf | cited: I. INTRODUCTION AND BACKGROUND On May 29, 2025, Louisiana LNG Infrastructure LLC (Louisiana LNG) filed with the Department of Energy’s (DOE) Office of Fossil Energy and Carbon Management (FECM)1 a “Request for Extension of Export Commencement Deadline” (Request)2 under section 3 of the Natural Gas A | specifically, to **extend the deadline to commence exports from May 2, 2026, to December 31**, · commencement deadline set forth in its non-FTA **auth... | 4373 is

amended to state as follows:

DOE will add as a condition of the authorization that Louisiana

LNG must commence LNG export operations no lat...
S28 | XRG to increase stake in NextDecade’s Rio Grande LNG project | https://finance.yahoo.com/news/xrg-increase-stake-nextdecade-rio-131517247.html | cited: The energy investment company, owned by the Abu Dhabi National Oil Company (ADNOC), will acquire an additional 7.6% equity interest in Trains 4 and 5 at the project from Global Infrastructure Partners (GIP), a subsidiary of BlackRock | The energy investment company, owned by the Abu Dhabi National Oil Company (ADNOC), **will acquire an additional 7.6% equity interest in Trains 4 and ... | The energy investment company, owned by the Abu Dhabi National Oil Company (ADNOC), will acquire an additional 7.6% equity interest in Trains 4 and 5 ...
S29 | vg-20261007 | https://www.sec.gov/Archives/edgar/data/2007855/000200785526000072/vg-20261007.htm | cited: On October 7, 2026, the International Chamber of Commerce (“ICC”) International Court of Arbitration informed Venture Global Calcasieu Pass, LLC (“VGC... | Remedies will be determined in a separate damages hearing, which has not been scheduled but is anticipated to occur in 2027 or 2028. 
S30 | Here is Why Venture Global (VG) Gained This Week | https://ca.finance.yahoo.com/news/why-venture-global-vg-gained-031623597.html | cited: Venture Global, Inc. (NYSE:VG) soared on January 21 after an arbitration tribunal ruled in its favor in a dispute with Spain’s Repsol.  | The International Chamber of Commerce denied Repsol’s claims and awarded fees to VG after it found that the LNG operator had acted as a ‘reasonable an... | The share price of Venture Global, Inc. Venture Global, Inc. The share price of Venture Global, Inc. Venture Global, Inc. Here is Why Venture Global (VG) Gained This Week
S31 | International LNG prices rise amid Strait of Hormuz closure - U.S. Energy Information Administration (EIA) | https://www.eia.gov/todayinenergy/detail.php?id=67604 | cited: The closure of the strait has affected over 10 billion cubic feet per day (Bcf/d) of global LNG supplies, or approximately 20%, mostly from Qatar’s Ra... | QatarEnergy declared force majeure on March 4, which has forced Asian buyers who import over 80% of Qatari gas to compete for spot cargoes on global m... | **The United States exported an estimated 17.9 Bcf/d of LNG in March**, the second-highest monthly export volume since December 2025’s record 18.4 Bcf...

Warehouse sources (id, tool, table, result):
```

### Message, part 2: the instructions

```text
Niche: US LNG export terminals. Write the scope (definition; what is in scope and out; the sub-segments; the terms a newcomer needs with their meanings), the trends, five where the series listed below allow (a short title; the claim in one or two sentences as the sources state it; what statistic measures it), the timing (is the market still being installed or already deploying, and the evidence sentences from the notes), and one sentence on the policy that bears on it. When the niche's parts stand at different stages (one done many times before and not now, one at its first projects), the stage is that its parts stand at different stages, and the timing sentence says where each part stands. A sub-segment is defined by what it is, never by one plant's or one company's history. What is out of scope never takes out a step that a trend's measure counts (a wait from request to operation counts the permits and the building). The timing sentence never says that a thing happened in every year a series runs: it says what stands now and what is new. That policy sentence states what one page of the notes states: it does not join an order, a law or a rule to a programme unless a page itself says the one was made under the other, and it gives an order's or a law's number only as that page gives it. The policy sentence says what the act does for the niche's projects (a credit and its years, a lease, a fee, a deadline); never the agency's own account of why it acted (that it follows an order or meets the nation's needs). In timing's field changed, write what changed in the niche from 15 December 2025 to 15 December 2026, as the notes give it: at most ten events, newest first, each one sentence with its number as the source gives it, its date as YYYY-MM (or YYYY-MM-DD) taken from the cited source, and its sources; an event the notes do not date inside that span is left out, and so is one the notes date by its year alone. Take first the events an investor asks about: a company's listing or its largest round, a federal loan or award, a licence or permit, a construction start, a first operation, a supply or offtake agreement with a named buyer (the buyer, the MW and the plant), spread across the whole span, not the latest months alone (chain 825: the verdicts on run 1a6cba missed agreements of January and September); when the notes hold more than ten, the larger and the later stand. Several acts of one kind by one agency in the span (its lease sales, its auctions) are one event with their count, their dates and their total, so that the year's listings, rounds and agreements keep their places; the total is stated once, never with the sum's working. Changes of executives take one line together, at most, with their names and dates. An event that runs on (a closure, a force majeure, an outage, a suspension) is told to its latest state a dated page gives, with that date, never only its start. When a cited passage sets out several sections or provisions of one law, rule or order that bear on the niche, the event names each of them in a clause, not the first alone. A bill signed into law is named a law, with the day it was signed; its provisions are told from its own text as enacted, never as changes from a draft of the bill. When an agency acts on one day toward several parties in the same matter (an order to each grid operator, a grant to each state), the event says so and names how many, never one party's order alone as if it were the whole act. When a cited passage names the parties that signed, joined or committed to a market, a program or a deal, the event gives how many there are and names them as the passage does, never fewer and never by one region alone. The notes open with "The year's events": take timing's changed from that list first, every line of rank 1, then the lines of rank 2, each as the line's own sentence with its date and its sources as the list gives them, before any other event of the notes; with that list the most is twelve events, not ten, and a line of rank 1 is never left out for a later event of lower rank. An event that more than one place of your answer tells (a row, a risk, an open question, the list of the year) has one state, the latest the notes give: where a later passage supersedes an earlier one (a filing later withdrawn, a pause later lifted, a plan later closed), every place gives the later state as a fact with its date, and none gives the earlier state as today's or hedges it ("a later source reports"). Say a fact once, in the place it belongs; do not repeat a sentence across places. An out-of-scope line names a neighbouring subject and why it is left out, never the geography again. In open_questions, name the three to six questions about this market that the sources leave open (what is not yet known, decided or proven), each as a question, with one sentence on why it is open and the sources that raise it. Each question is about the market as a whole: its supply, demand, prices, capacity, costs, or who buys and who pays, or what the year's largest event leaves open for them; never a regulator's next procedural step (a comment period, a final rule's wording, a hearing's date), the damages of one dispute, or one project's next decision. A question the notes themselves answer with a later count, decision or filing is not open: ask what that later fact leaves open instead. A forecast is never set against a later count of the same thing, and a figure is given with the month and year its source gives it for, never as "now". The report is neutral: it describes the market and never argues which company or approach will win, never ranks companies and never recommends an investment. In the report's own sentences write "datacenter" as one word, and money as USD before the figure with "per" for a rate (USD 600 per kW, USD 1.2 billion), never a dollar sign. In a sentence write a date in words (29 October 2026, October 2026), never as 2026-10-29; a field named date or as_of holds YYYY-MM-DD, YYYY-MM or YYYY and nothing else. Never write a market size, a growth rate to a future year or any forecast of a market's value, whoever published it. Never write "the notes", "the sources" or "the niche" as the subject of a sentence: state the fact itself. Write a body's or a program's name in full the first time (the Office of Energy Dominance Financing), never a bare abbreviation a reader could take for another body. A count of things (reactors, plants, units) changes by a number, never by a percent: write "one more than in 2025", never "up 1.1%". A trend's title and Fact say what its series measures and nothing more: when the series measures a neighbouring thing (generators' time in a queue, the whole fleet's capacity), say what it measures and never that it measures, governs or was caused by the niche's own subject; a title gives no cause and no comparison its series cannot show. Write up to five trends, each about a subject that one of the series listed below measures over the years (the generation, capacity, drilling, queue, demand, price or emissions of the activity the niche serves), where the notes support them; a development no listed series measures belongs in timing's changed events or in the capital rows, not in a trend. Start from the list: first choose the five listed series that bear most directly on this niche (its own activity first, then what it serves or depends on), then write each trend about what its series measures and what the notes say of it. A series that counts the niche's own subject (for a niche about loads, the loads approved, energized or requested; for a niche about uprates, the uprates) is named before any series of a neighbouring subject or of the whole fleet or market, and a trend is written on a neighbouring series only when no listed series of the niche's own subject is left without a trend. A trend that names no series id is deleted from the report, so every trend names one; when fewer than five listed series bear on the niche, write only as many trends as there are such series (three at least where the list allows). A trend's title says in plain words what is happening to its subject, and states no figure. No sentence of yours names a source by its id (S10, E2): the ids go in the sources fields only. In each trend's field series, write the id of the series that measures that trend's own subject, for example W3, or none. Never name a series that measures something other than the trend's subject: a trend about funding, research, patents or companies is never drawn with a generation, consumption or capacity series. Use each id once. Never state a number from this list: it names series, it is not a source. Below the list, each table says what its series count: write a trend, and a term of the scope, about exactly that (a queue of power plants waiting to connect is not a queue of datacenters; utilities' purchases of enrichment are not HALEU production), and where the series is a neighbour of the niche's own subject, say in the claim why it bears on the niche. The series marked "the niche's own series" measure this niche's own question (How much liquefied natural gas do US terminals export, and at what price?): Write trend 1 on [W1], trend 2 on [W2], trend 3 on [W3]: each is a different measure of the niche's own question, and a run can draw it; write each of these trends even where the notes say little of it, about what its series shows over the years it holds (its rise or fall, its highest and lowest), and never on another series in its place. Write the trends on them, one trend a series and each on a different measure (the words after "the niche's own series:"; two series of one measure are one measure, and the second is not drawn), before any other series; a trend is written on an unmarked series only when every marked one has a trend. At most two trends are drawn from one table (the name in brackets after each series): a third trend on the same table is not drawn, so choose the marked series of the other tables before a third of one table. 

The series:
[W1] US LNG exports in the month, all terminals (EIA) (eia_gas_trade_monthly, MMcf, 2015-01-01 to 2026-09-01) (the niche's own series: US LNG exports)
[W2] LNG exports from Plaquemines, LA (Venture Global's terminal) in the month (EIA, point of exit) (eia_lng_exports_monthly, MMcf, 2024-12-01 to 2026-09-01) (the niche's own series: LNG exports by terminal)
[W3] price of LNG exported from Sabine Pass, LA (Cheniere's terminal) in the month (EIA, point of exit) (eia_lng_exports_monthly, USD/Mcf, 2016-02-01 to 2026-09-01) (the niche's own series: LNG export price)
[W4] LNG exports from Corpus Christi, TX (Cheniere's terminal) in the month (EIA, point of exit) (eia_lng_exports_monthly, MMcf, 2018-12-01 to 2026-09-01) (the niche's own series: LNG exports by terminal)
[W5] LNG exports from Freeport, TX in the month (EIA, point of exit) (eia_lng_exports_monthly, MMcf, 2013-11-01 to 2026-09-01) (the niche's own series: LNG exports by terminal)
[W6] LNG exports from Sabine Pass, LA (Cheniere's terminal) in the month (EIA, point of exit) (eia_lng_exports_monthly, MMcf, 2016-02-01 to 2026-09-01) (the niche's own series: LNG exports by terminal)
[W7] LNG exports from Cameron, LA in the month (EIA, point of exit) (eia_lng_exports_monthly, MMcf, 2019-05-01 to 2026-09-01) (the niche's own series: LNG exports by terminal)
[W8] LNG exports from Cove Point, MD in the month (EIA, point of exit) (eia_lng_exports_monthly, MMcf, 2018-03-01 to 2026-09-01) (the niche's own series: LNG exports by terminal)
[W9] LNG exports from Cameron (Calcasieu Pass), LA in the month (EIA, point of exit) (eia_lng_exports_monthly, MMcf, 2022-03-01 to 2026-09-01) (the niche's own series: LNG exports by terminal)
[W10] LNG exports from Elba Island, GA in the month (EIA, point of exit) (eia_lng_exports_monthly, MMcf, 2019-12-01 to 2026-09-01) (the niche's own series: LNG exports by terminal)
[W11] price of LNG exported from Corpus Christi, TX (Cheniere's terminal) in the month (EIA, point of exit) (eia_lng_exports_monthly, USD/Mcf, 2018-12-01 to 2026-09-01)
[W12] price of LNG exported from Plaquemines, LA (Venture Global's terminal) in the month (EIA, point of exit) (eia_lng_exports_monthly, USD/Mcf, 2024-12-01 to 2026-09-01)
[W13] price of LNG exported from Cove Point, MD in the month (EIA, point of exit) (eia_lng_exports_monthly, USD/Mcf, 2018-03-01 to 2026-09-01)
[W14] price of LNG exported from Cameron, LA in the month (EIA, point of exit) (eia_lng_exports_monthly, USD/Mcf, 2022-01-01 to 2026-09-01)
[W15] price of LNG exported from Elba Island, GA in the month (EIA, point of exit) (eia_lng_exports_monthly, USD/Mcf, 2022-01-01 to 2026-09-01)
[W16] price of LNG exported from Freeport, TX in the month (EIA, point of exit) (eia_lng_exports_monthly, USD/Mcf, 2013-11-01 to 2026-09-01)
[W17] price of LNG exported from Cameron (Calcasieu Pass), LA in the month (EIA, point of exit) (eia_lng_exports_monthly, USD/Mcf, 2022-03-01 to 2026-09-01)
[W18] exports, CA, LNG (cer_gas_trade, Mcf, 2013-01-01 to 2025-12-01)
[W19] stations lng, United States (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W20] price of US wood pellet exports in the month (EIA) (eia_wood_pellets_monthly, USD/short_ton, 2016-01-01 to 2026-05-01)
[W21] exports, TEEXBUS (eia_primary_energy_monthly, TBtu, 1973-01-01 to 2026-08-01)
[W22] export volume, N9132CN2 (eia_gas_trade_monthly, MMcf, 2015-01-01 to 2026-09-01)
[W23] export volume, N9132MX2 (eia_gas_trade_monthly, MMcf, 2015-01-01 to 2026-09-01)
[W24] export volume, NGM EPG0 ENG YSPL-Z00 MMCF (eia_gas_trade_monthly, MMcf, 2016-02-01 to 2026-09-01)
[W25] export volume, NGM EPG0 ENG YFLF-Z00 MMCF (eia_gas_trade_monthly, MMcf, 2017-02-01 to 2026-09-01)
[W26] export volume, NGM EPG0 ENG YLRD-Z00 MMCF (eia_gas_trade_monthly, MMcf, 2015-10-01 to 2024-11-01)
[W27] export volume, NGM EPG0 ENG YCPT-Z00 MMCF (eia_gas_trade_monthly, MMcf, 2018-03-01 to 2026-09-01)
[W28] export volume, NGM EPG0 ENG YCRP-Z00 MMCF (eia_gas_trade_monthly, MMcf, 2018-12-01 to 2026-09-01)
[W29] export volume, NGM EPG0 ENG YCAM-Z00 MMCF (eia_gas_trade_monthly, MMcf, 2019-05-01 to 2026-09-01)
[W30] export volume, NGM EPG0 ENG YFPT-Z00 MMCF (eia_gas_trade_monthly, MMcf, 2015-01-01 to 2026-09-01)
[W31] export volume, NGM EPG0 ENG YELBA-Z00 MMCF (eia_gas_trade_monthly, MMcf, 2019-12-01 to 2026-09-01)
[W32] export volume, NGM EPG0 ENG YNOGS-Z00 MMCF (eia_gas_trade_monthly, MMcf, 2015-01-01 to 2022-08-01)
[W33] export volume, NGM EPG0 ENG YOTAY-Z00 MMCF (eia_gas_trade_monthly, MMcf, 2015-01-01 to 2021-05-01)
[W34] export volume, NGM EPG0 ENG YCCPL-Z00 MMCF (eia_gas_trade_monthly, MMcf, 2022-03-01 to 2026-09-01)
[W35] export volume, NGM EPG0 ENG YMIA-Z00 MMCF (eia_gas_trade_monthly, MMcf, 2016-02-01 to 2026-09-01)
[W36] export volume, NGM EPG0 ENG YUSNI-Z00 MMCF (eia_gas_trade_monthly, MMcf, 2020-12-01 to 2026-09-01)
[W37] export volume, NGM EPG0 ENG YALTA-Z00 MMCF (eia_gas_trade_monthly, MMcf, 2024-08-01 to 2026-08-01)
[W38] export volume, NGM EPG0 ENG YPLAQ-Z00 MMCF (eia_gas_trade_monthly, MMcf, 2024-12-01 to 2026-09-01)
[W39] stations lng, AK (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W40] stations lng, AL (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W41] stations lng, AR (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W42] stations lng, AZ (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W43] stations lng, CA (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W44] stations lng, CO (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W45] stations lng, CT (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W46] stations lng, DC (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W47] stations lng, DE (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W48] stations lng, FL (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W49] stations lng, GA (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W50] stations lng, HI (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W51] stations lng, IA (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W52] stations lng, ID (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W53] stations lng, IL (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W54] stations lng, IN (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W55] stations lng, KS (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W56] stations lng, KY (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W57] stations lng, LA (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W58] stations lng, MA (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W59] stations lng, MD (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
[W60] stations lng, ME (afdc_station_counts_annual, count, 2007-01-01 to 2025-01-01)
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
eia_gas_trade_monthly: EIA monthly natural gas trade: pipeline flows with Mexico and Canada, LNG exports in all and by terminal, LNG imports, from 2015. freq P1M; ts_utc is EIA's date at 00:00:00Z (a weekly value's is the date the report week ends, a monthly value's the first day of the month). node is EIA's name of the series. Variables: export_volume, import_volume. Units per row.
eia_lng_exports_monthly: EIA US LNG exports by terminal: volume and price, monthly. freq P1M: ts_utc is the date EIA reports at 00:00:00Z (weekly: week-ending date; monthly: first of the month).
cer_gas_trade: the Canada Energy Regulator, Canada's natural gas trade with the U.S., a month: pipeline exports in total and by U.S. region, LNG exports, the export price, and historical imports. entity cer_gas_trade:CA (pipeline trade with the U.S.), cer_gas_trade:CA:US_WEST, :US_MIDWEST, :US_EAST (pipeline exports by the U.S. region of the border crossing; the three sum to CA's exports), cer_gas_trade:CA:LNG (LNG exports, gaseous equivalent); variables exports and imports (Mcf, the CER's thousand cubic feet) and export_price and import_price (USD/MMBtu, the CER's); ts_utc the month's first day; freq P1M; geo CA.
afdc_station_counts_annual: U.S. Department of Energy, Alternative Fuels Data Center, historical alternative fueling station counts by state and fuel type, near the end of each December, 2007 to 2025. entity afdc_st:<state> or afdc_st:US (the sheet's Total row); variable stations_<fuel>, ev_locations, ev_ports and, from 2014, ev_ports_level1, _level2, _dc_fast and the hydrogen and propane designations; unit count; ts_utc the year's first day (the count is as of late December); freq P1Y; node the column as printed; x_layout the sheet's form.
eia_wood_pellets_monthly: EIA, densified biomass (wood pellets): domestic and export prices, plants and employees, a month. entity eia_wood_pellets:<sales|export|capacity>:<region>; variable domestic_price or export_price (USD/short_ton), facilities or fte_employees (count), feedstock_cost (USD/short_ton, by fuel type); ts_utc the month's first day; freq P1M; node EIA's region or fuel name. EIA's tonnages are not taken.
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
The year's events (28, found by the events stage on 2026-12-14). Each line was read on the primary page it cites: a company's own release, an agency's, a regulator's or a grid operator's own page, an SEC filing or the established press. Rank 1 is what a principal opens the report for. Where a line and a later passage differ on one fact, the line stands:
- 2026-11-30 | rank 1 | construction, first operation or restart step | Cheniere Energy announced a positive final investment decision on the first phase of the SPL Expansion Project, adding 6.5 to 7.0 million tonnes per annum of LNG production capacity. [S15, S16] Who owns, in its page's words: "On November 24, 2026, Sabine Pass Liquefaction, LLC ("SPL"), a wholly-owned subsidiary of Cheniere Energy Partners, L.P. ("Cheniere Partners") (NYSE: CQP), closed on a $3.25 billion Senior Secured Term Loan ("SPL Term Loan")" [S16]
- 2026-10 | rank 1 | order or decision of a regulator, a commission, a governor or a court | The Federal Energy Regulatory Commission voted unanimously to propose an LNG blanket authorization program letting eligible activities at LNG facilities proceed without case-specific authorization orders. [S9]
- 2026-10 | rank 1 | agreement with a buyer or a supplier | Venture Global and ConocoPhillips announced a 20-year sales and purchase agreement under which ConocoPhillips will buy 1.0 million tonnes per annum of LNG starting in 2030. [S20]
- 2026-08-28 | rank 1 | construction, first operation or restart step | Cheniere Energy, Inc. completed its Corpus Christi Liquefaction Stage 3 Project in Texas, taking custody and control of the seventh and last LNG train. [S13]
- 2026-06-03 | rank 1 | private round or project finance | Delfin Midstream reached a final investment decision on the first US floating LNG export vessel off Louisiana, adding about 4.4 million metric tons/year of capacity, with startup scheduled for 2030. [S1, S2] Who pays, in its page's words: "Delfin said a group of investors led by BlackRock's Global Infrastructure Partners, which includes Mitsui, Vitol and Diameter Capital Partners agree..." [S1]
- 2026-05-15 | rank 1 | private round or project finance | Caturus announced a positive final investment decision for the 9.5 million tonnes per annum Commonwealth LNG export facility in Cameron Parish, Louisiana, with successful closing of USD 9.75 billion in project financing. [S17, S18] Who pays, in its page's words: "The lending group includes: Abu Dhabi Commercial Bank PJSC; Banco Bilbao Vizcaya Argentaria, S.A., New York Branch; Banco Santander, S.A., New York Branch; Bank of America, N.A.; Bank of China Limited, New York Branch; Barclays Bank PLC; Canadian Imperial Bank of Commerce, New York Branch; Citibank, N.A.; DNB Capital LLC; First Abu Dhabi Bank PJSC; HSBC Bank USA, N.A.; Intesa Sanpaolo S.p.A., New York Branch; MUFG Bank, Ltd.; National Bank of Canada; Royal Bank of Canada; Standard Chartered Bank; The Bank of Nova Scotia, Houston Branch; Truist Bank; and Wells Fargo Bank, N.A." [S17]
- 2026-05-06 | rank 1 | order or decision of a regulator, a commission, a governor or a court | The Department of Energy Hydrocarbons and Geothermal Energy Office issued Order No. 5418 authorizing Plaquemines Expansion to export LNG, equivalent to 1,624.25 Bcf/yr of natural gas for a 20-year term. [S5, S6] Who owns, in its page's words: "• Plaquemines Expansion and its affiliate, Venture Global Plaquemines LNG, LLC (“Plaquemines LNG”), jointly submitted to the Federal Energy Regulatory Commission (“FERC”) their application for the siting, construction, and operation of the Project on November 17, 2025 (“FERC Application”)" [S5]
- 2026-04-22 | rank 1 | construction, first operation or restart step | Golden Pass LNG, the 9th US LNG export terminal, shipped its first cargo from Train 1. [S12] Who owns, in its page's words: "Golden Pass LNG was developed by a joint venture of QatarEnergy (70% ownership) and ExxonMobil (30% ownership), bearing the same name" [S12]
- 2026-03-13 | rank 1 | private round or project finance | Venture Global Inc. announced a final investment decision and financing close for the second phase of its CP2 terminal in Louisiana, an expansion valued at USD 8.6 billion. [S3]
- 2026-03-04 | rank 1 | other | QatarEnergy declared force majeure, forcing Asian buyers that import over 80% of Qatari gas to compete for spot cargoes, as the strait closure affected over 10 billion cubic feet per day (Bcf/d) of global LNG supplies. [S31]
- 2026-02-27 | rank 1 | agreement with a buyer or a supplier | Venture Global and Hanwha Aerospace announced a 20-year sales and purchase agreement for 1.5 million tonnes per annum of LNG starting in 2030. [S19]
- 2026-10-07 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The ICC International Court of Arbitration informed Venture Global Calcasieu Pass that a partial final award was issued in its arbitration with Galp Trading, finding it breached its obligation to declare COD in a timely manner. [S29]
- 2026-09-29 | rank 2 | agreement with a buyer or a supplier | Cheniere Marketing entered into a long-term LNG sale and purchase agreement with Petrobras for approximately 0.8 million tonnes per annum of LNG on a free-on-board basis for 22 years. [S21]
- 2026-08-25 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The D.C. Circuit Court of Appeals rejected environmental groups' challenge to the Federal Energy Regulatory Commission's authorization of Venture Global's CP2 LNG terminal and CP Express pipeline in Louisiana. [S8]
- 2026-07 | rank 2 | private round or project finance | NextDecade's Phase 1 LLC completed an offering of USD 3.5 billion aggregate principal amount of senior secured notes. [S22]
- 2026-07-23 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The Department of Energy authorized Argent LNG, LLC to export LNG from its proposed Port Fourchon project in Louisiana, equivalent to 1,293.75 Bcf/yr of natural gas for a 20-year term. [S7]
- 2026-06 | rank 2 | agreement with a buyer or a supplier | Delfin Midstream named offtakers for its floating LNG project: Expand Energy, Centrica, SEFE, Vitol and Gunvor. [S1]
- 2026-06 | rank 2 | private round or project finance | Cheniere issued USD 1.0 billion of 5.350% Senior Notes due 2036 and USD 750 million of 6.050% Senior Notes. [S14]
- 2026-04-30 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The Department of Energy granted Cameron LNG an extension of its export commencement deadline from 5 May 2026 to 16 March 2033. [S25, S26]
- 2026-04-02 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The Department of Energy authorized Southern LNG Company to export LNG from the Elba Island Terminal to non-FTA countries, in a volume equivalent to 28.25 billion cubic feet per year of natural gas. [S4] Who owns, in its page's words: "A. Description of Applicant SLNG is a Delaware limited liability company with its principal place of business in Birmingham, Alabama.117 SLNG states that it is a wholly owned indirect subsidiary of Kinder Morgan, Inc.118 B. Project Updates SLNG states that it is making modifications to the existing liquefaction facilities at the Elba Island Terminal, as well as installing and operating a new condensate plant and liquid nitrogen vaporizers.119 According to SLNG, these modifications are intended to modify the Movable Modular Liquefaction System (MMLS) Dehydration and Heavies Removal units to red" [S4]
- 2026-03-30 | rank 2 | construction, first operation or restart step | Golden Pass LNG achieved first LNG production from Train 1 as it began commissioning and startup. [S11]
- 2026-02-06 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The Pipeline and Hazardous Materials Safety Administration issued a Correction Action Order to Delfin after the pipeline rupture, in Docket No. CPF 4-2026-028-CAO. [S24]
- 2026-02-03 | rank 2 | failure, fire or closure | Delfin pipeline ruptured about 650 feet north of the shoreline during testing, causing a fire and release of approximately 56 MMcf of natural gas. [S24]
- 2026-01 | rank 2 | order or decision of a regulator, a commission, a governor or a court | An arbitration tribunal ruled in Venture Global's favor in its dispute with Repsol, with the International Chamber of Commerce denying Repsol's claims and awarding fees to Venture Global. [S30]
- 2026-01-27 | rank 2 | acquisition or merger | XRG, owned by the Abu Dhabi National Oil Company, announced it will acquire an additional 7.6% equity interest in Trains 4 and 5 at NextDecade's Rio Grande LNG project from Global Infrastructure Partners. [S28] Who owns, in its page's words: "The energy investment company, owned by the Abu Dhabi National Oil Company (ADNOC), will acquire an additional 7.6% equity interest in Trains 4 and 5 at the project from Global Infrastructure Partners (GIP), a subsidiary of BlackRock" [S28]
- 2025-12 | rank 2 | order or decision of a regulator, a commission, a governor or a court | The Department of Energy extended Louisiana LNG's deadline to commence exports from 2 May 2026 to 31 December 2029. [S27] Who owns, in its page's words: "I. INTRODUCTION AND BACKGROUND On May 29, 2025, Louisiana LNG Infrastructure LLC (Louisiana LNG) filed with the Department of Energy’s (DOE) Office of Fossil Energy and Carbon Management (FECM)1 a “Request for Extension of Export Commencement Deadline” (Request)2 under section 3 of the Natural Gas Act (NGA).3 As discussed below, Louisiana LNG, a subsidiary of Woodside Energy Group Ltd. (Woodside Energy),4 is requesting an extension of the deadline set forth in its existing long-term authorization to export domestically produced liquefied natural gas (LNG)- specifically, to extend the deadline " [S27]
- 2026-09 | rank 3 | record or published count | The United States exported 17.77 Bcf/d of LNG to 34 countries in September 2026, the highest rate for the month of September since tracking began in 1997. [S23]
- 2026-02-10 | rank 3 | order or decision of a regulator, a commission, a governor or a court | The Department of Energy issued an order on Golden Pass LNG Terminal LLC's application for blanket authorization, effective for two years from 30 March 2026 through 29 March 2028. [S10]




Numbered web sources (id, title, URL, the passages cited from each):
S1 | Delfin reaches final investment decision on US' first floating LNG export project | https://www.spglobal.com/energy/en/news-research/latest-news/electric-power/060326-delfin-reaches-final-investment-decision-on-us-first-floating-lng-export-project | cited: Delfin said a group of investors led by BlackRock's Global Infrastructure Partners, which includes Mitsui, Vitol and Diameter Capital Partners agree... | Offtakers of the project include US upstream producer Expand Energy, the UK's Centrica, Germany's state-owned SEFE and commodities traders Vitol and G... | Delfin said a group of investors led by BlackRock's Global Infrastructure Partners, which includes Mitsui, Vitol and **Diameter Capital Partners agree...
S2 | U.S. To Build Its First Ever Floating LNG Export Terminal | https://finance.yahoo.com/sectors/energy/articles/u-build-first-ever-floating-000000932.html | cited: # U.S. To Build Its First Ever Floating LNG Export Terminal
Following a Final Investment Decision (FID) on June 3, 2026 , first LNG production and exp... | **The U.S. has approved its first offshore floating LNG export terminal, with Houston-based Delfin Midstream receiving a license** for a $5 billion FL... | The U.S. Maritime Administration (MARAD) has issued a license to Houston-based Delfin Midstream to construct a $5-billion floating liquefied natural g...
S3 | Venture Global Greenlights $8.6 Billion US LNG Export Expansion - Bloomberg | https://www.bloomberg.com/news/articles/2026-03-13/venture-global-greenlights-8-6-billion-us-lng-export-expansion | cited: # Venture Global Greenlights $8.6 Billion US LNG Export Expansion
March 13, 2026 at 2:28 PM UTC

Venture Global Inc. will move forward with an $8.6 bi...
S4 | Department of Energy, Order No. 5404 | https://www.energy.gov/sites/default/files/2026-04/ord5404.pdf | cited: A. Description of Applicant SLNG is a Delaware limited liability company with its principal place of business in Birmingham, Alabama.117 SLNG states that it is a wholly owned indirect subsidiary of Kinder Morgan, Inc.118 B. Project Updates SLNG states that it is making modifications to the existing  | 8 associated transportation by marine vessel.33 This Order grants, without further review, the Application, as amended by the Amendment Application and Supplement, on the basis of this Categorical Exclusion. In sum, DOE grants the Application, as amended by the Amendment Application and Supplement,  | 5404

APRIL 2, 2026

(LNG) in a volume equivalent to 28.25 billion cubic feet (Bcf) per year (Bcf/yr) of natural gas

(approximately 0.08 Bcf per day ...
S5 | Plaquemines Expansion October 2026 DOE Progress ... | https://www.energy.gov/sites/default/files/2026-10/Plaquemines%20Expansion%20October%202026%20DOE%20Progress%20Report.pdf | cited: • Plaquemines Expansion and its affiliate, Venture Global Plaquemines LNG, LLC (“Plaquemines LNG”), jointly submitted to the Federal Energy Regulatory Commission (“FERC”) their application for the siting, construction, and operation of the Project on November 17, 2025 (“FERC Application”) | On May 6, 2026, DOE/HGEO issued Order No. **5418, authorizing Plaquemines Expansion**

October 1, 2026

Attention: Plaquemines Expansion, LLC

Docket ... | 5418 – Semi-annual Status Report Dear Staff of the Hydrocarbons and Geothermal Energy Office: 5418 issued in Docket No. 5418, DOE/HGEO granted long-term, multi-contract authorization to export liquefied natural gas (“LNG”) to countries with which the United States currently has, or in the future wil
S6 | Department of Energy, Order No. 5418 | https://www.energy.gov/sites/default/files/2026-05/ord5418.pdf | cited: The FTA portion of Plaquemines Expansion’s Application falls within section 3(c), as amended, and therefore, DOE grants the requested FTA authorization without modification or delay.40 (2) In light of DOE’s statutory obligation to grant the FTA portion of this Application without modification or del | ”^32

Plaquemines Expansion would start “construction of the new facilities for the Expansion

Project soon after the receipt of FERC authorization an... | The volume authorized in this Order is equivalent to 1,624.25 Bcf/yr of natural gas for a 20-year

term to commence on the date of first commercial ex...
S7 | Department of Energy, Order No. 5447 | https://www.energy.gov/sites/default/files/2026-07/ord5447.pdf | cited: The FTA portion of Argent LNG’s Application falls within section 3(c), as amended, and therefore, DOE grants the requested FTA authorization without modification or delay.36 (2) In light of DOE’s statutory obligation to grant the FTA portion of this Application without modification or delay, there i | Order is equivalent to **1,293.75** Bcf/yr of natural gas for a 20-year term to commence on the date

)

ARGENT LNG, LLC ) DOCKET NO.  | The volume authorized in this

Order is equivalent to 1,293.75 Bcf/yr of natural gas for a 20-year term to commence on the date

of first commercial e...
S8 | DC Circuit upholds FERC approval of Louisiana LNG terminal - E&E News by POLITICO | https://www.eenews.net/articles/dc-circuit-upholds-ferc-approval-of-louisiana-lng-terminal/ | cited: A federal appeals court has roundly rejected environmental groups’ challenge to the federal government’s approval of a massive liquefied natural gas e... | Circuit Court of Appeals found that the Federal Energy Regulatory Commission complied with federal law when it authorized construction of Venture Glob... | The court tossed out a lawsuit from green groups and commercial fishermen against the CP2 project. The court tossed out a lawsuit from green groups and commercial fishermen against the CP2 project. DC Circuit upholds FERC approval of Louisiana LNG terminal The court tossed out a lawsuit from green g
S9 | FERC Takes Historic Action Launching First LNG Authorization Program | https://www.ferc.gov/news-events/news/ferc-takes-historic-action-launching-first-lng-authorization-program | cited: In a historic, unanimous vote, the Federal Energy Regulatory Commission (FERC) **proposed accelerating liquefied natural gas (LNG) infrastructure deve... | ** **RM26-2-001** **|** **Presentation**

In a historic, unanimous vote, the Federal Energy Regulatory Commission (FERC) proposed accelerating liquefi... | In a Notice of Proposed Rulemaking (NOPR), FERC proposes to establish an LNG blanket authorization program to allow eligible activities at LNG facilit...
S10 | Department of Energy, Order No. 5390 | https://www.energy.gov/sites/default/files/2026-02/26-4-LNG.pdf | cited: 5390

FEBRUARY 10, 2026

On January 9, 2026, Golden Pass LNG Terminal LLC (Golden Pass LNG Terminal) filed an application

with the Hydrocarbons and G... | This authorization shall

be effective for a two-year term beginning on March 30, 2026, and extending through March 29, 2028.

 | DESCRIPTION OF REQUEST On January 9, 2026, Golden Pass LNG Terminal LLC (Golden Pass LNG Terminal) filed an application with the Hydrocarbons and Geothermal Energy Office (HGEO) of the Department of Energy (DOE) requesting blanket authorization under section 3 of the Natural Gas Act (NGA)1 for the a
S11 | Golden Pass LNG achieved first LNG production from Train 1 as it began commissioning and startup. | https://www.energy.gov/documents/20260401-doegp-semi-annual-reportpdf | cited: GPLNG has commenced commissioning and startup of Train 1, with first LNG production achieved on March 30, **2026**.  | 12-156-LNG Golden Pass LNG Export Project Semi-Annual Report – April 1, 2026 To: Office of Regulation and International Engagement In accordance with Ordering Paragraph J of DOE/FE Order No. 3978 issued April 25, 2017, Golden Pass LNG Terminal LLC (“GPLNG”) submits its semi-annual report describing 
S12 | The 9th U.S. liquefied natural gas export terminal, Golden Pass, ships first cargo - U.S. Energy Information ... | https://www.eia.gov/todayinenergy/detail.php?id=67564 | cited: Golden Pass LNG was developed by a joint venture of QatarEnergy (70% ownership) and ExxonMobil (30% ownership), bearing the same name | On April 22, 2026, Golden Pass LNG-the 9th liquefied natural gas (LNG) terminal in the United States-shipped its first cargo from Train 1, according t... | The 9th U.S. liquefied natural gas export terminal, Golden Pass, ships first cargo The article has been changed to reflect Corpus Christi and Corpus Christi Liquefaction Stage 3 as one terminal, reflecting the co-location of these projects, although having different liquefaction train technologies. 
S13 | Corpus Christi LNG expansion makes facility the second-largest in the United States - U.S. Energy Information ... | https://www.eia.gov/todayinenergy/detail.php?id=68144 | cited: **On August 28, 2026, Cheniere Energy**, Inc., completed its Corpus Christi Liquefaction Stage 3 Project (CCL Stage 3) in Texas, taking custody and co... | On August 28, 2026, Cheniere Energy, Inc., completed its Corpus Christi Liquefaction Stage 3 Project (CCL Stage 3) in Texas, taking custody and control of the seventh and last liquefied natural gas (LNG) train in the project. CCL Stage 3, which started producing LNG in December 2024, is part of the 
S14 | Cheniere Partners Reports Second Quarter 2026 Results ... | https://www.sec.gov/Archives/edgar/data/1383650/000138365026000031/cqp20262ndqtrerex991.htm | cited: **In June 2026, we issued $1.0 billion aggregate principal amount of 5.350% Senior Notes due 2036 and $750 million aggregate principal amount of 6.050...
S15 | Department of Energy, Order No. 5527 | https://www.energy.gov/sites/default/files/2026-12/ord5527.pdf | cited: LLC; CCL Midscale 8-9, LLC; and/or Corpus Christi Liquefaction Stage IV, LLC are authorized to export domestically produced LNG from the CCL Terminal ... | See Cheniere Energy, Inc., “Cheniere Announces Positive Final Investment Decision” (Nov. 30, 2026), https://lngir.cheniere.com/news-events/press-relea... | 7 C. Commencement of Operations Within Seven Years ..................................................... (i) The Corpus Christi Liquefaction Stage 3 Project (Stage 3 Project), consisting of midscale natural gas liquefaction trains (Midscale Trains) 1–7 and supporting infrastructure; and (ii) The Tra
S16 | Cheniere Announces Positive Final Investment Decision on the First Phase of the SPL Expansion Project and Provides ... | https://finance.yahoo.com/energy/articles/cheniere-announces-positive-final-investment-133000823.html?.tsrc=rss | cited: On November 24, 2026, Sabine Pass Liquefaction, LLC ("SPL"), a wholly-owned subsidiary of Cheniere Energy Partners, L.P. ("Cheniere Partners") (NYSE: CQP), closed on a $3.25 billion Senior Secured Term Loan ("SPL Term Loan") | HOUSTON, November 30, 2026--Cheniere Announces Positive Final Investment Decision on the First Phase of the SPL Expansion Project and Provides Updated... | Announcing positive Final Investment Decision on Phase 1 of the SPL Expansion Project, adding 6.5 - 7.0 million tonnes per annum of LNG production capacity The lump sum, turnkey, engineering, procurement and construction (EPC) agreement with Bechtel for Phase 1 includes a single train, Train 7, a bo
S17 | Commonwealth LNG Final Investment Decision Attracts Global Syndicate of Leading Banks | https://www.prnewswire.com/news-releases/commonwealth-lng-final-investment-decision-attracts-global-syndicate-of-leading-banks-302795906.html | cited: The lending group includes: Abu Dhabi Commercial Bank PJSC; Banco Bilbao Vizcaya Argentaria, S.A., New York Branch; Banco Santander, S.A., New York Branch; Bank of America, N.A.; Bank of China Limited, New York Branch; Barclays Bank PLC; Canadian Imperial Bank of Commerce, New York Branch; Citibank,
S18 | CATURUS ANNOUNCES FINAL INVESTMENT DECISION FOR 9.5 MTPA COMMONWEALTH LNG EXPORT FACILITY IN CAMERON, LA | https://www.prnewswire.com/news-releases/caturus-announces-final-investment-decision-for-9-5-mtpa-commonwealth-lng-export-facility-in-cameron-la-302773264.html | cited: HOUSTON, May 15, 2026 /PRNewswire/ -- Caturus LLC ("Caturus" or "The Company") today announced it has made a positive **Final Investment Decision (FID... | …it has made a positive Final Investment Decision (FID) for its Commonwealth LNG project that includes **successful closing of $9.75 billion in projec... | CATURUS ANNOUNCES FINAL INVESTMENT DECISION FOR 9.5 MTPA COMMONWEALTH LNG EXPORT FACILITY IN CAMERON, LA CATURUS ANNOUNCES FINAL INVESTMENT DECISION FOR 9.5 MTPA COMMONWEALTH LNG EXPORT FACILITY IN CAMERON, LA HOUSTON, May 15, 2026 /PRNewswire/ -- Caturus LLC ("Caturus" or "The Company") today annou
S19 | Venture Global Announces New Long-Term LNG Partnership with Hanwha of Korea | https://finance.yahoo.com/news/venture-global-announces-long-term-000000660.html | cited: ARLINGTON, Va., February 27, 2026--(BUSINESS WIRE)--Today, Venture Global, Inc. (NYSE: VG) and Hanwha Aerospace Co., Ltd. **announced the execution of... | ARLINGTON, Va., February 27, 2026--Venture Global Announces New Long-Term LNG Partnership with Hanwha of Korea for 1.5 MTPA ARLINGTON, Va., February 27, 2026--Venture Global Announces New Long-Term LNG Partnership with Hanwha of Korea for 1.5 MTPA ARLINGTON, Va., February 27, 2026--Venture Global An
S20 | Venture Global and ConocoPhillips Announce 20-Year LNG Sales and Purchase Agreement | https://www.businesswire.com/news/home/20261001098196/en/Venture-Global-and-ConocoPhillips-Announce-20-Year-LNG-Sales-and-Purchase-Agreement | cited: Under the SPA, ConocoPhillips will **buy 1.0 million tonnes per annum (MTPA) of LNG from Venture Global for 20 years**, starting in 2030.

 | Under the SPA, ConocoPhillips will buy 1.0 million tonnes per annum (MTPA) of LNG from Venture Global for 20 years, starting in 2030.


S21 | Cheniere and Petrobras Sign Long-Term LNG Sale and Purchase Agreement | https://finance.yahoo.com/energy/articles/cheniere-petrobras-sign-long-term-123000754.html | cited: HOUSTON, September 29, **2026--Cheniere and Petrobras Sign Long-Term LNG Sale and Purchase Agreement**

HOUSTON, September 29, 2026--Cheniere and Petr... | Under the SPA, Petrobras has agreed to purchase approximately 0.8 million tonnes per annum ("mtpa") of LNG from Cheniere Marketing on a free-on-board (FOB) basis for 22 years. | HOUSTON, September 29, 2026--Cheniere and Petrobras Sign Long-Term
S22 | NextDecade Provides Second Quarter 2026 Business Update | https://www.businesswire.com/news/home/20260730544785/en/NextDecade-Provides-Second-Quarter-2026-Business-Update | cited: In July **2026**, Phase 1 LLC completed an offering of $3.5 **billion** aggregate principal amount of senior secured notes.


S23 | Natural Gas Monthly Report | https://www.eia.gov/naturalgas/monthly/ | cited: **Net natural gas exports (exports minus imports) were 618 Bcf, or 20.60 Bcf/d, in September 2026**.  | The United States exported 3.75 times more natural gas than it imported in September 2026, as natural gas imports decreased while exports increased ye... | Data for September 2026 | Release Date: November 30, 2026 | Next Release: December 31, 2026 | full report Liquefied natural gas (LNG) exports: The daily rate of LNG exports in September 2026 was 17.9% higher than the daily rate in September 2025, the highest rate for the month of September since we 
S24 | Delfin pipeline ruptured about 650 feet north of the shoreline during testing, causing a fire and ... | https://www.energy.gov/documents/delfin-april-2026-doe-progress-report-040126pdf | cited: Certain environmental organizations have filed an appeal in the U.S. Court of Appeals for the

**April 1, 2026**

On February 3, 2026, Delfin was cond... | For that purpose, Delfin was running a cleaning pig with an in-line inspection tool through the pipeline, when there was a pipeline rupture approximately 650 feet north of the shoreline, with a resulting fire and a release of approximately 56 MMcf of natural gas. | April 1, 2026 Page 2 recognizing that it will be the first offshore LNG export project.1 On June 15, 2025, Delfin submitted its executed DWPA license to MARAD, and the license is now fully effective. April 1, 2026 Page 3 On February 3, 2026, Delfin was conducting testing of the integrity and status 
S25 | Department of Energy, Order No. 3846-C | https://www.energy.gov/sites/default/files/2026-04/ord3846-C.pdf | cited: 3846, as amended,10 Cameron LNG asks DOE to amend the Order as follows: (1) To extend Cameron LNG’s existing deadline to commence non-FTA exports from May 5, 2026, to March 16, 2033;11 (2) To vacate 165 Bcf/yr of the 515 Bcf/yr authorized export volume, so that Cameron LNG is authorized to export LN | 3846 (as previously amended), in part, as follows:

(i) DOE is granting the requested extension of Cameron LNG’s export

commencement deadline of May ... | Cameron Terminal, and . . . extend[ing] through December 31, 2050.”6 Further, Cameron LNG “must commence commercial export operations . . . no later than May 5, 2026.”7 On October 23, 2025, Cameron LNG filed a consolidated “Application for Commencement Extension, Term Extension, and Partial Vacatur”
S26 | Department of Energy, Order No. 3846-C | https://www.energy.gov/documents/ord3846-cpdf | cited: 3846, as amended,10 Cameron LNG asks DOE to amend the Order as follows: (1) To extend Cameron LNG’s existing deadline to commence non-FTA exports from May 5, 2026, to March 16, 2033;11 (2) To vacate 165 Bcf/yr of the 515 Bcf/yr authorized export volume, so that Cameron LNG is authorized to export LN | 3846-C **APRIL 30, 2026** · (i) DOE is granting the requested extension of Cameron LNG’s export commencement deadline of May 5, 2026, established in O... | 3846 (as previously amended), in part, as follows:

(i) DOE is granting the requested extension of Cameron LNG’s export

commencement deadline of May ...
S27 | Department of Energy, Order No. 4373-C | https://www.energy.gov/sites/default/files/2025-12/ord4373-C.pdf | cited: I. INTRODUCTION AND BACKGROUND On May 29, 2025, Louisiana LNG Infrastructure LLC (Louisiana LNG) filed with the Department of Energy’s (DOE) Office of Fossil Energy and Carbon Management (FECM)1 a “Request for Extension of Export Commencement Deadline” (Request)2 under section 3 of the Natural Gas A | specifically, to **extend the deadline to commence exports from May 2, 2026, to December 31**, · commencement deadline set forth in its non-FTA **auth... | 4373 is

amended to state as follows:

DOE will add as a condition of the authorization that Louisiana

LNG must commence LNG export operations no lat...
S28 | XRG to increase stake in NextDecade’s Rio Grande LNG project | https://finance.yahoo.com/news/xrg-increase-stake-nextdecade-rio-131517247.html | cited: The energy investment company, owned by the Abu Dhabi National Oil Company (ADNOC), will acquire an additional 7.6% equity interest in Trains 4 and 5 at the project from Global Infrastructure Partners (GIP), a subsidiary of BlackRock | The energy investment company, owned by the Abu Dhabi National Oil Company (ADNOC), **will acquire an additional 7.6% equity interest in Trains 4 and ... | The energy investment company, owned by the Abu Dhabi National Oil Company (ADNOC), will acquire an additional 7.6% equity interest in Trains 4 and 5 ...
S29 | vg-20261007 | https://www.sec.gov/Archives/edgar/data/2007855/000200785526000072/vg-20261007.htm | cited: On October 7, 2026, the International Chamber of Commerce (“ICC”) International Court of Arbitration informed Venture Global Calcasieu Pass, LLC (“VGC... | Remedies will be determined in a separate damages hearing, which has not been scheduled but is anticipated to occur in 2027 or 2028. 
S30 | Here is Why Venture Global (VG) Gained This Week | https://ca.finance.yahoo.com/news/why-venture-global-vg-gained-031623597.html | cited: Venture Global, Inc. (NYSE:VG) soared on January 21 after an arbitration tribunal ruled in its favor in a dispute with Spain’s Repsol.  | The International Chamber of Commerce denied Repsol’s claims and awarded fees to VG after it found that the LNG operator had acted as a ‘reasonable an... | The share price of Venture Global, Inc. Venture Global, Inc. The share price of Venture Global, Inc. Venture Global, Inc. Here is Why Venture Global (VG) Gained This Week
S31 | International LNG prices rise amid Strait of Hormuz closure - U.S. Energy Information Administration (EIA) | https://www.eia.gov/todayinenergy/detail.php?id=67604 | cited: The closure of the strait has affected over 10 billion cubic feet per day (Bcf/d) of global LNG supplies, or approximately 20%, mostly from Qatar’s Ra... | QatarEnergy declared force majeure on March 4, which has forced Asian buyers who import over 80% of Qatari gas to compete for spot cargoes on global m... | **The United States exported an estimated 17.9 Bcf/d of LNG in March**, the second-highest monthly export volume since December 2025’s record 18.4 Bcf...

Warehouse sources (id, tool, table, result):
```

### Message, part 2: the instructions

```text
Niche: US LNG export terminals. Geography: United States. The report's scope, already written: in scope: (your in-scope items). Sub-segments: (your sub-segments). Out of scope: (your out-of-scope items). A company or a capital row belongs in the report only when what it does is in that scope and in the geography (a maker of fuel is not in a report whose scope leaves fuel out; a company that builds elsewhere is not in a US report), and the companies cover every sub-segment the notes give a company for. A capital row is one award, loan or round that one named recipient received: never a program, an appropriation, a funding opportunity or a group of applicants; investors names who pays (for a federal award, the agency); and each award of a set is its own row. A company's latest round and its capital row say the same thing (the same date, amount and lead investors). An offer to buy a company that works in the niche or to take it private, and a merger of two such companies, made from 15 December 2025 on, is a capital row too: kind says which, as its source states it, and amount is the price or the value the source gives. The capital rows of that span come before older ones. A sale's or a merger's amount is its whole price as the cited filing gives it, cash and notes and debt taken on together ("USD 4.56 billion in cash at closing and USD 5.34 billion of promissory notes"), never the cash at closing alone when the passage gives more; a project's cost at its final investment decision is kind "final investment decision (project cost)", and its cost at the start of construction kind "start of construction (project cost)" (chain 930), never a round or a financing (the report tells such a row among the twelve months' events, not in the Capital table, and the capital lead never names a project's cost as money raised), and the financing of it is a row of its own when a passage gives one. A sale or transfer of tax credits is kind "sale of tax credits", never a round, and every such sale the notes give for the span is a row, not some; a grant program's award to a listed company is a fact of the last twelve months or of policy, not a capital row. A bond or a loan whose cited passage says it repays, refinances or redeems earlier debt says so in kind ("senior notes, refinancing Phase 1 bank debt"), and is never written as money for new capacity. A loan's lenders are named as its cited passage names them, never "not named" when a passage names them. Every loan, guarantee, award, round or project financing among the lines of "The year's events" that heads the notes, to one named recipient in scope, is a capital row with that line's date, amount and sources; and a company such a line names as acting in the niche has a row among the companies. An event that more than one place of your answer tells (a row, a risk, an open question, the list of the year) has one state, the latest the notes give: where a later passage supersedes an earlier one (a filing later withdrawn, a pause later lifted, a plan later closed), every place gives the later state as a fact with its date, and none gives the earlier state as today's or hedges it ("a later source reports"). Say a fact once, in the place it belongs; do not repeat a sentence across places. Capital: where money goes in this niche, from public sources only (programs, grants, loans, project finance, announced rounds), each row dated and cited. Incumbents: every company the notes name as active in the niche, the established ones and the newer ones, and never fewer private venture-backed companies than the notes name with a funding round: a reader of this table is a venture investor; each sub-segment the scope names has a company where the notes name one that works in it (for storage on a grid, the owners and operators of the batteries there and the makers whose systems they install), and a company a capital row names that builds, owns or operates in the niche has a row here too; the owner of every operating asset of the niche the notes or the series name (each terminal, plant, mine or network) has a row, with the asset named in value; so has the owner of every asset a cited passage names as under construction or decided on in the twelve months; kind is what the company is in the niche (for example "Reactor developer"); metric is "Role in the niche" and value is one line from the sources on what it does there, in words: a figure is written in it only when the figure is the point of the line and a cited passage gives it. status is Public when the notes say the company is listed on an exchange (then ticker is its ticker, else empty), Private when the notes say it is privately held or give it a venture round and no listing, or when a listing it filed or launched was postponed or withdrawn (say so in value, with the month); a joint venture that several companies own together is Private, never Subsidiary, and value names its owners as the notes give them; a company that investment funds own (a portfolio company of a private equity or infrastructure firm, a company backed by its funds) is Private, and value names the firm as the notes give it; Subsidiary when the notes say another company owns it (name the owner in value), State-owned, Government or Nonprofit as the notes say, and "Not stated" when the notes do not say: never guess a status. latest_round, for a company that is not listed: its latest announced funding round exactly as the notes give it, in the form "Series B, USD 60 million, March 2026, led by <investor>" with only the parts the notes give, and latest_round_sources the sources that give it; empty for a listed company and when the notes give no round. latest_round is a round of equity (a seed, a Series, a growth round, a convertible note sold to investors); a credit facility, a loan or a grant is a capital row, never the latest round; a company that filed an SEC Form D is Private unless the notes say it is listed or owned by another, and the Form D's total sold is a round only with its date. Every financing of the twelve months the notes give for a company of the table (a round, notes, a credit facility, preferred stock) is a capital row; a company's larger raise is never left out while a smaller one stands. An agent, a trustee or an arranger of a loan is named as such, never as its investor or lender. When a page splits a company's figure into parts inside and outside the niche's scope (public and fleet, owned and run for others), value gives the part inside the scope and names what it counts. When the notes give the niche's own measure by company from the publisher of the niche's series (ports by network), each row gives that count first, in that unit, beside any count of the company's own. In a capital row, amount holds one figure and its scale and nothing else (2.7 billion, up to 1.9 billion); what it is for goes in kind, and a row is one award or round to one recipient. A company one state owns in majority (Orano) is State-owned, never Public; a company that states and companies own together with no state holding half (Urenco) is Private, its owners and their shares in value; a company listed outside the United States is Public with its exchange in ticker ("LSE: GTC"). The round's name is the source's own ("Series B", "growth equity", "financing"): never a remark of yours about it. An amount is "not disclosed" only when no cited page gives it, the page's title included. value says what the company makes or does in the niche, never that a page names or lists it; a company of which the notes say nothing more than its name is left out. as_of is the date of the newest fact in the row. At most eighteen companies (when the notes name more, those the notes say most about, with every private venture-backed one that has a round) and at most twelve capital rows (the largest and the latest, private rounds among them). Where the notes give a company two rounds, latest_round is the later one; where two sources give one round, cite the company's release or the established press before a list or a blog. Risks: what could go wrong for the market as it stands on 15 December 2026, each cited: a risk that a later law, ruling or event in the notes has settled is not a risk (where the notes say a credit was kept to 2033, never ask whether it will be extended); not_known names the one thing still open today that a reader could look up. A risk never says a practice or a technology does not yet do what a company row of these notes says it does: it names whose practice it holds for. A risk never sets a stock (a queue, a total in place) against one period's flow (a quarter's new plants) as if one measured the other, and a total that its cited page splits by kind is given with the split when a kind is outside the niche. A company's planned construction start is never read as a law's test (beginning of construction, placed in service): a risk to a named company from a law's date cites the company's own words on that test. A page that suspends, lifts or keeps measures by their dates (those announced since a day) covers only the measures of those dates: one dated before that day is not said lifted, and not said open, from that page. Write a lender's or an agency's name in full the first time. The report is neutral: it describes the market and never argues which company or approach will win, never ranks companies and never recommends an investment. In the report's own sentences write "datacenter" as one word, and money as USD before the figure with "per" for a rate (USD 600 per kW, USD 1.2 billion), never a dollar sign. In a sentence write a date in words (29 October 2026, October 2026), never as 2026-10-29; a field named date or as_of holds YYYY-MM-DD, YYYY-MM or YYYY and nothing else. Never write a market size, a growth rate to a future year or any forecast of a market's value, whoever published it. Never write "the notes", "the sources" or "the niche" as the subject of a sentence: state the fact itself. Write a body's or a program's name in full the first time (the Office of Energy Dominance Financing), never a bare abbreviation a reader could take for another body. A count of things (reactors, plants, units) changes by a number, never by a percent: write "one more than in 2025", never "up 1.1%". A trend's title and Fact say what its series measures and nothing more: when the series measures a neighbouring thing (generators' time in a queue, the whole fleet's capacity), say what it measures and never that it measures, governs or was caused by the niche's own subject; a title gives no cause and no comparison its series cannot show.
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
Niche: US LNG export terminals

For each trend write the trend's Fact, two sentences at most. The first states the trend with its number: from the series when one is given (its latest value, the change from a year earlier, and one longer change: over five or ten years when the series' lines give it, else since its highest value, never from a first year decades back; each as the series' own lines give it; a monthly or weekly value is compared with the same period a year earlier, never with the period just before it), else from the cited passages. The second, only when the cited passages support it, says what they report this means for the niche, with their number; when a trend's block names the year's events of the month of its highest value, the second sentence names the event that bears on it (what happened, its date) as its line and passages give it, with their sources, and never sets a passage's other figure for the series' own measure beside the series' value. State each figure plainly, as a publisher would (what is counted, its value and unit, the period), and say exactly what the series counts, in the words of its table's description when one is given, never as something broader; never write the words "the series", "the passages", "the cited passages" or "the sources report", and write a date in words (19 June 2026), never as 2026-06-19. Take every number from the series or the cited passages only, never from the claim alone: a number that is not in them is not written. Write a series' values rounded to whole numbers with thousands separators (1,503,310), or to one decimal below 100, in the series' own unit; a price or a rate per unit (USD per Mcf, USD per MWh, cents per kWh) keeps the decimals its series gives (USD 6.95 per Mcf, never 7.0); compare its latest value with an earlier year it holds that is not zero. When a passage gives a figure for the same thing as the series in another unit or scope, write the series' figure and say what the series counts; never set two figures that disagree side by side. When a series is given, every value of its own measure in the Fact (each year's level, each change) is the series' value for that year; a passage's other value for the same measure and year, even one close to it, is not written. For each trend that has a series also write its title again, in title: at most twelve words, sentence case, no figure, saying what the series' own figures show and in the direction they show it. A title that says rising or growing over figures that fell or stood still is wrong; so is a title that names a subject the series does not count (datacenters over a series of generation projects, new reactors over a count of the operating fleet): name what is counted. For a trend with no series, title is empty. A yearly value is the value for that year ("in 2025"), never for its first day. A month's total (a volume, an output, a count of the month) is set against the same month of another year or a month of the same number of days, and never ranked as the highest or lowest among months of other lengths: a total of 30 days below one of 31 says nothing of the rate. A monthly series that peaks in the same season each year (a share, a total, a price) is titled by its latest month against the same month a year before, never by a fall from or a rise to the same year's seasonal peak. When the month a year before is the lowest of that month in five years or more, the Fact also gives the change against the same month two years before and the year to date against the same months of the year before, and the title follows the year to date. When the series begins less than two years before its latest value (a plant or a program starting up), the change from a year before measures the start-up: the Fact says so and gives the level of the last twelve months (flat since a month, or still rising), and the title follows that level. A change is never measured from a year or a month that stands apart from those beside it (the series' high with the years after it level below): the Fact, or the risk, measures from the level that follows and names the year apart as such. A Fact on a monthly series always gives the change from the same month a year earlier; when that month stands apart, the Fact says so beside it and gives a longer change as well. When the series' highest value falls inside the twelve months, the Fact names it as the highest, with its month, and no title calls a lower month a high. Two prices are compared only in one unit and at one point of sale: a price at the plant or the terminal and a price where the buyer takes delivery are said to be at different points, and their units are never mixed. When a cited passage gives a company's or a market's figure two ways (in total and without one part, reported and adjusted), the sentence gives both, never only the one that falls or only the one that rises. A Fact never sets beside its figure another figure of nearly the same size that counts a different thing: that figure goes where its own subject is told, or is left out. A figure is written for the area its page gives it for: a total that counts neighbouring states is never one state's. A series' value is never joined to an event by words of time ("after", "following", "since", "as") unless a cited passage says the event moved that measure; when the series stood near the same level before the event, the Fact says so with that earlier value. A change of less than one percent between the two values a title compares is written as little changed, never as a rise, a fall or a turn; the Fact gives its figure. When a cited passage gives the same measure for a month later than the series' last value, the Fact gives that month's value with its date beside the series' own. The title is of the chart's own values; when the later value runs the other way, the title ends with that month's direction in words (", before a fall in September 2026"), so no title's direction is one the later value contradicts. When a cited page gives a running count for the current year (a stock or a total to a day), the Fact sets the year's gain so far against the whole gain of the year before, and a title never says the latest year rose most when the gain so far is smaller. When a trend's series is a part of a whole the notes or the tables also give (a part by origin, by source, by kind), the Fact gives the part's share of the whole in both years beside its amount, and the title follows the share when the whole moved too: a part that fell only as the whole fell is never titled as a fall; when the notes give a named part (one country, one fuel) whose share moved the other way, the Fact says so with both shares. Such a title names what the chart draws first and its share after it ("Foreign-origin uranium bought fell with all purchases, its share near 93%"), never the share alone. When a cited page says its own figure is under review, preliminary and to be revised, or inconsistent, the sentence gives that with the figure, or the figure is not used. When the highest or lowest of the values drawn is the first value drawn, the Fact never names it as a high or a low: the series runs before the window. A high or a low is named against the span it is drawn from ("the highest of any year from 2004 to 2025"), never as "since" the first year or month drawn, which reads as if that one stood higher. When a cited passage sets a condition of several parts (a covenant, a default, a trigger, a test), the sentence gives every part, never one alone. When a filing says a default or a breach is expected, the sentence gives the covenant or the cause the filing itself names; a condition the material's own figures show is not met is never written as the cause, and when the filing names none, the sentence says the filing does not name it. When the notes say a series' counting rule or definition changed in a year, its longer change is taken from that year on, never across the change, and the Fact names the change with its date. A risk's "not known" and an open question never ask what a cited passage answers: read every passage of the notes on that subject first, and ask what is left open after it. Nor does an open question ask what the material's own figures answer (a requirement set against the year's values so far): work the sum first. When a cited requirement, mandate or target for the year stands beside a series of the same unit, the Fact sets the year to date against it: the share met so far and the pace of the months held. An open question's evidence bears on what it asks: a question on who else buys gives the buyers the notes name beside those it sets apart, never only the deals of those it sets apart. A buyer through a utility's tariff or contract for a named customer is that customer, and is written so. No two titles say the same thing in the same words: each says how its own series moved (by how much in words, faster or slower than before, from when). A yearly series whose last value is for a year before this one says, in its Fact's second sentence, what a cited passage gives of this year's change in the same subject, with its date, when one does. A passage's count "since" a year or "so far" is as of the passage's own date: write it with that date, or leave it out; never as today's. Say what kind of thing a series counts (power plants, reactors, utilities' purchases), so that no reader takes a neighbouring measure for the niche's own. Then: timing, two sentences of evidence that the market is not clear from the sources: the stage is printed beside them, so never write "the market is ..." or name the stage; give the two facts that show it; capital, two sentences on where money goes, from the rows: a row whose kind says it refinances earlier debt is named as a refinancing and not counted as new money; the first on the largest public money (loans, awards, grants of a government) when the rows hold any, and nothing of public money when they hold none (a private equity firm's commitment and a bank's loan are private money), the second on the largest private rounds when the rows hold any, each with its amount and month; when the rows hold a listing or a listed company's offering of shares or notes, a third sentence on the largest of them, with its amount and month; a sentence that no round was found names the companies whose pages were read, never a whole kind of company; incumbents, one sentence on who the companies are and what kinds they fall into (write "companies", never the word "incumbents").

Trend 1: (your title of trend 1)
Claim (cited): (your claim of trend 1)
Cited passages: none
Series: US LNG exports in the month, all terminals (EIA) (MMcf), ERW: 2025-09-01: 451755; 2025-10-01: 503475; 2025-11-01: 525089; 2025-12-01: 569267; 2026-01-01: 539203; 2026-02-01: 493596; 2026-03-01: 573089; 2026-04-01: 537936; 2026-05-01: 502812; 2026-06-01: 521059; 2026-07-01: 518608; 2026-08-01: 514617; 2026-09-01: 532547; change from a year earlier, 2025-09-01 to 2026-09-01: 18% (17.9%), a difference of 80792; sum of January to September 2026: 4733467; sum of January to September 2025: 3911153; change in the year to date, January to September 2025 to January to September 2026: 21% (21.0%); highest value 573089 in 2026-03-01; lowest value 23 in 2015-03-01; change since the highest value, 2026-03-01 to 2026-09-01: -7% (-7.1%), a difference of -40542; 141 values
What the series' table holds: EIA monthly natural gas trade: pipeline flows with Mexico and Canada, LNG exports in all and by terminal, LNG imports, from 2015. freq P1M; ts_utc is EIA's date at 00:00:00Z (a weekly value's is the date the report week ends, a monthly value's the first day of the month). node is EIA's name of the series. Variables: export_volume, import_volume. Units per row.
The year's events of the month of its highest value or the month before:
- 2026-02-27 | rank 1 | Venture Global and Hanwha Aerospace announced a 20-year sales and purchase agreement for 1.5 million tonnes per annum of LNG starting in 2030. [S19]: ARLINGTON, Va., February 27, 2026--(BUSINESS WIRE)--Today, Venture Global, Inc. (NYSE: VG) and Hanwha Aerospace Co., Ltd. **announced the execution of... | ARLINGTON, Va., February 27, 2026--Venture Global Announces New Long-Term LNG Partnership with Hanwha of Korea for 1.5 MTPA ARLINGTON, Va., February 27, 2026--Venture Global Announces New Long-Term LNG Partnership with Hanwha of Korea for 1.5 MTPA ARLINGTON, Va., February 27, 2026--Venture Global Announces New Long-Term LNG Partnership with Hanwha of Korea for 1.5 MTPA 20-year sales and purchase a | Venture Global Announces New Long-Term LNG Partnership with Hanwha of Korea
- 2026-03-04 | rank 1 | QatarEnergy declared force majeure, forcing Asian buyers that import over 80% of Qatari gas to compete for spot cargoes, as the strait closure affected over 10 billion cubic feet per day (Bcf/d) of global LNG supplies. [S31]: The closure of the strait has affected over 10 billion cubic feet per day (Bcf/d) of global LNG supplies, or approximately 20%, mostly from Qatar’s Ra... | QatarEnergy declared force majeure on March 4, which has forced Asian buyers who import over 80% of Qatari gas to compete for spot cargoes on global m... | **The United States exported an estimated 17.9 Bcf/d of LNG in March**, the second-highest monthly export volume since December 2025’s record 18.4 Bcf...
- 2026-03-13 | rank 1 | Venture Global Inc. announced a final investment decision and financing close for the second phase of its CP2 terminal in Louisiana, an expansion valued at USD 8.6 billion. [S3]: # Venture Global Greenlights $8.6 Billion US LNG Export Expansion March 13, 2026 at 2:28 PM UTC Venture Global Inc. will move forward with an $8.6 bi... | Venture Global Greenlights $8.6 Billion US LNG Export Expansion - Bloomberg

Trend 2: (your title of trend 2)
Claim (cited): (your claim of trend 2)
Cited passages: none
Series: LNG exports from Plaquemines, LA (Venture Global's terminal) in the month (EIA, point of exit) (MMcf), ERW: 2025-09-01: 78594; 2025-10-01: 107241; 2025-11-01: 104782; 2025-12-01: 110558; 2026-01-01: 115867; 2026-02-01: 96379; 2026-03-01: 118514; 2026-04-01: 108576; 2026-05-01: 111570; 2026-06-01: 104869; 2026-07-01: 100810; 2026-08-01: 104765; 2026-09-01: 109485; change from a year earlier, 2025-09-01 to 2026-09-01: 39% (39.3%), a difference of 30891; sum of January to September 2026: 970835; sum of January to September 2025: 510447; change in the year to date, January to September 2025 to January to September 2026: 90% (90.2%); highest value 118514 in 2026-03-01; lowest value 3649 in 2024-12-01; change since the highest value, 2026-03-01 to 2026-09-01: -8% (-7.6%), a difference of -9029; 22 values
What the series' table holds: EIA US LNG exports by terminal: volume and price, monthly. freq P1M: ts_utc is the date EIA reports at 00:00:00Z (weekly: week-ending date; monthly: first of the month).
The year's events of the month of its highest value or the month before:
- 2026-02-27 | rank 1 | Venture Global and Hanwha Aerospace announced a 20-year sales and purchase agreement for 1.5 million tonnes per annum of LNG starting in 2030. [S19]: ARLINGTON, Va., February 27, 2026--(BUSINESS WIRE)--Today, Venture Global, Inc. (NYSE: VG) and Hanwha Aerospace Co., Ltd. **announced the execution of... | ARLINGTON, Va., February 27, 2026--Venture Global Announces New Long-Term LNG Partnership with Hanwha of Korea for 1.5 MTPA ARLINGTON, Va., February 27, 2026--Venture Global Announces New Long-Term LNG Partnership with Hanwha of Korea for 1.5 MTPA ARLINGTON, Va., February 27, 2026--Venture Global Announces New Long-Term LNG Partnership with Hanwha of Korea for 1.5 MTPA 20-year sales and purchase a | Venture Global Announces New Long-Term LNG Partnership with Hanwha of Korea
- 2026-03-04 | rank 1 | QatarEnergy declared force majeure, forcing Asian buyers that import over 80% of Qatari gas to compete for spot cargoes, as the strait closure affected over 10 billion cubic feet per day (Bcf/d) of global LNG supplies. [S31]: The closure of the strait has affected over 10 billion cubic feet per day (Bcf/d) of global LNG supplies, or approximately 20%, mostly from Qatar’s Ra... | QatarEnergy declared force majeure on March 4, which has forced Asian buyers who import over 80% of Qatari gas to compete for spot cargoes on global m... | **The United States exported an estimated 17.9 Bcf/d of LNG in March**, the second-highest monthly export volume since December 2025’s record 18.4 Bcf...
- 2026-03-13 | rank 1 | Venture Global Inc. announced a final investment decision and financing close for the second phase of its CP2 terminal in Louisiana, an expansion valued at USD 8.6 billion. [S3]: # Venture Global Greenlights $8.6 Billion US LNG Export Expansion March 13, 2026 at 2:28 PM UTC Venture Global Inc. will move forward with an $8.6 bi... | Venture Global Greenlights $8.6 Billion US LNG Export Expansion - Bloomberg

Trend 3: (your title of trend 3)
Claim (cited): (your claim of trend 3)
Cited passages: none
Series: price of LNG exported from Sabine Pass, LA (Cheniere's terminal) in the month (EIA, point of exit) (USD/Mcf), ERW: 2025-09-01: 6.33; 2025-10-01: 6.28; 2025-11-01: 6.82; 2025-12-01: 8.07; 2026-01-01: 8.38; 2026-02-01: 11.52; 2026-03-01: 6.88; 2026-04-01: 6.9; 2026-05-01: 6.24; 2026-06-01: 6.78; 2026-07-01: 7.05; 2026-08-01: 6.69; 2026-09-01: 6.95; change from a year earlier, 2025-09-01 to 2026-09-01: 10% (9.8%), a difference of 0.62; highest value 14.24 in 2022-09-01; lowest value 3.52 in 2016-10-01; change since the highest value, 2022-09-01 to 2026-09-01: -51% (-51.2%), a difference of -7.29; 92 values
What the series' table holds: EIA US LNG exports by terminal: volume and price, monthly. freq P1M: ts_utc is the date EIA reports at 00:00:00Z (weekly: week-ending date; monthly: first of the month).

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
Niche: US LNG export terminals

Candidate policy actions (the ERW table policy_actions):
federalregister:2026-15642 | DOE notice 2026-08-03 | Venture Global CP2 LNG, LLC; Application for Long-Term Authorization To Export Liquefied Natural Gas to Non-Free Trade Agreement Nations
federalregister:2025-21760 | FERC notice 2025-12-02 | Plaquemines Expansion, LLC, Venture Global Plaquemines LNG, LLC; Notice of Application and Establishing Intervention Deadline
federalregister:2026-07249 | DOE notice 2026-04-15 | Corpus Christi Liquefaction, LLC; Corpus Christi Liquefaction Stage IV, LLC; and Cheniere Marketing, LLC; Application for Long-Term Authorization To Export Liquefied Natural Gas to Non-Free Trade ...
federalregister:2026-11881 | FERC notice 2026-06-12 | Venture Global CP2 LNG, LLC, Venture Global CP Express, LLC; Notice of Application and Establishing Intervention Deadline
federalregister:2026-05992 | DOE notice 2026-03-27 | Argent LNG, LLC; Application for Long-Term Authorization To Export Liquefied Natural Gas to Non-Free Trade Agreement Nations
federalregister:2026-05625 | DOE notice 2026-03-23 | Corpus Christi Liquefaction, LLC; CCL Midscale 8-9, LLC; and Cheniere Marketing, LLC; Application for Long-Term Authorization To Export Liquefied Natural Gas to Non-Free Trade Agreement Nations
federalregister:2026-15695 | FERC notice 2026-08-03 | Rio Grande LNG Train 6, LLC; Notice of Intent To Prepare an Environmental Impact Statement for the Proposed Rio Grande LNG Expansion Project, Request for Comments on Environmental Issues, Notice of ...
federalregister:2026-08707 | FERC notice 2026-05-05 | Rio Grande LNG, LLC, Rio Grande LNG Train 4, LLC, Rio Grande LNG Train 5, LLC; Notice of Request for Extension of Time
federalregister:2026-01407 | DOE notice 2026-01-26 | Rio Grande LNG, LLC; Rio Grande LNG Train 4, LLC; and Rio Grande LNG Train 5, LLC; Application for Amendment to Long-Term Authorization To Export Liquefied Natural Gas to Non-Free Trade Agreement ...
federalregister:2026-11880 | FERC notice 2026-06-12 | Rio Grande LNG Train 6, LLC; Notice of Application and Establishing Intervention Deadline
federalregister:2026-12908 | DOE notice 2026-06-26 | Rio Grande LNG Train 6, LLC; Application for Long-Term Authorization To Export Liquefied Natural Gas to Non-Free Trade Agreement Nations
federalregister:2026-01147 | FERC notice 2026-01-22 | Venture Global CP2 LNG, LLC; Notice of Application, Establishing Intervention Deadline, and Waiver of Pre-Filing Process
federalregister:2026-20467 | DOE notice 2026-10-06 | Freedom LNG LLC; Application for Long-Term, Multi-Contract Authorization To Export U.S.-Sourced Natural Gas to Mexico and To Re-Export Liquefied Natural Gas From Mexico to Non-Free Trade Agreement ...
federalregister:2026-05991 | DOE notice 2026-03-27 | Venture Global Plaquemines LNG, LLC; Application for Limited Amendment of Authorization To Export Liquefied Natural Gas to Non-Free Trade Agreement Nations
federalregister:2025-22816 | DOE notice 2025-12-15 | Plaquemines Expansion, LLC; Application for Long-Term Authorization To Export Liquefied Natural Gas to Non-Free Trade Agreement Nations
federalregister:2025-24274 | FERC notice 2026-01-05 | Venture Global Plaquemines LNG, LLC; Notice of Application and Establishing Intervention Deadline
federalregister:2026-00476 | FERC notice 2026-01-13 | Argent LNG, LLC; Notice of Scoping Period Requesting Comments on Environmental Issues for the Planned Argent LNG Project
federalregister:2026-15040 | FERC notice 2026-07-24 | Freeport LNG Development, L.P.; FLNG Liquefaction, LLC; FLNG Liquefaction 2, LLC; FLNG Liquefaction 3, LLC; Notice of Application and Establishing Intervention Deadline
federalregister:2026-04828 | DOE notice 2026-03-12 | Venture Global CP2 LNG, LLC; Application for Limited Amendment of Authorization To Export Liquefied Natural Gas to Non-Free Trade Agreement Nations
federalregister:2026-10826 | BLM notice 2026-06-01 | Notice of Realty Action: Calcasieu Pass Non-Competitive Direct Sale, Cameron Parish, LA
federalregister:2025-19160 | FERC notice 2025-10-01 | Venture Global Plaquemines LNG, LLC; Notice of Request for Extension of Time
federalregister:2025-22118 | FERC notice 2025-12-05 | Rio Grande LNG, LLC, Rio Grande LNG Train 4, LLC, Rio Grande LNG Train 5, LLC; Notice of Application and Establishing Intervention Deadline
federalregister:2025-23763 | DOE notice 2025-12-23 | ST LNG, LLC; Application for Long-Term Authorization To Export Liquefied Natural Gas to Non-Free Trade Agreement Nations
federalregister:2026-12086 | FERC notice 2026-06-16 | Louisiana LNG Infrastructure LLC; Driftwood Pipeline LLC; Notice of Amendment Application and Motion To Vacate in Part Certificate Authorization and Establishing Intervention Deadline
federalregister:2026-04865 | FERC notice 2026-03-12 | Rio Grande LNG Train 6, LLC; Notice of Scoping Period Requesting Comments on Environmental Issues for the Planned Rio Grande LNG Expansion Project, and Notice of Public Scoping Sessions
federalregister:2026-21425 | DOE notice 2026-10-20 | Texas LNG Brownsville LLC; Request for Extension of Export Commencement Deadline
federalregister:2026-16739 | FERC notice 2026-08-17 | Venture Global CP2 LNG, LLC, Venture Global CP Express, LLC; Notice of Scoping Period Requesting Comments on Environmental Issues for the Proposed CP2 LNG Expansion Project, and Notice of Public ...
federalregister:2026-10093 | FERC notice 2026-05-20 | Trans-Foreland Pipeline Company LLC; Notice of Schedule for the Preparation of an Environmental Assessment for the Kenai LNG Cool Down Expansion Project
federalregister:2026-07521 | DOE notice 2026-04-17 | Sabine Pass Liquefaction, LLC; Application for Blanket Authorization To Export Previously Imported Liquefied Natural Gas to Non-Free Trade Agreement Countries on a Short-Term Basis
federalregister:2026-05624 | DOE notice 2026-03-23 | Rio Grande LNG, LLC, Rio Grande LNG Train 4, LLC, & Rio Grande LNG Train 5, LLC; Request for Extension of Non-FTA Authorization Export Commencement Deadline
federalregister:2026-06836 | DOE notice 2026-04-09 | Cove Point LNG, LP; Application for Blanket Authorization To Export Previously Imported Liquefied Natural Gas to Non-Free Trade Agreement Countries on a Short-Term Basis
federalregister:2026-22161 | FERC notice 2026-10-30 | Longboard TerminalCo, LLC; Notice of Scoping Period Requesting Comments on Environmental Issues for the Planned Longboard LNG Project, and Notice of Public Scoping Sessions
federalregister:2026-03548 | FERC notice 2026-02-23 | Magnolia LNG, LLC; Notice of Request for Extension of Time
federalregister:2026-16922 | FERC notice 2026-08-19 | Rio Grande LNG, LLC, Rio Grande LNG Train 4, LLC, Rio Grande LNG Train 5, LLC; Notice of Schedule for the Preparation of an Environmental Assessment for the Rio Grande LNG Capacity Amendment
federalregister:2026-07980 | DOE notice 2026-04-23 | Gulf LNG Liquefaction Company, LLC; Request for Extension of Export Commencement Deadline
federalregister:2025-20788 | DOE rule 2025-11-24 | Assistance to Foreign Atomic Energy Activities
federalregister:2025-20209 | DOE notice 2025-11-18 | Change In Control: Port Arthur LNG Phase II, LLC
federalregister:2026-18453 | FERC notice 2026-09-10 | Freeport LNG Development, L.P.; Notice of Schedule for the Preparation of an Environmental Assessment for the Regasification Terminal Disconnect Project
federalregister:2026-13772 | FERC notice 2026-07-08 | Freeport LNG Development, L.P.; Notice of Scoping Period Requesting Comments on Environmental Issues for the Proposed Regasification Terminal Disconnect Project
federalregister:2026-22609 | FERC notice 2026-11-05 | Freeport LNG Development, L.P., FLNG Liquefaction, LLC, FLNG Liquefaction 2, LLC, FLNG Liquefaction 3, LLC; Notice of Schedule for the Preparation of an Environmental Assessment for the Hourly ...
```

### The answer's fields (its JSON schema, as a list)

- fact: string
- actions: a list of objects with
  - event_id: string
  - why_it_matters: string

Calls captured and not shown (a repeat or a check): write: facts, timing, capital, incumbents (again)

## The chart blocks the run prints under each drawn trend (made in code, copied as they are)

Trend 1:
Chart: US LNG exports in the month, all terminals (EIA) (MMcf), 141 values, 2015-01-01 to 2026-09-01; series id erw:eia_gas_trade_monthly|eia:N9133US2|export_volume
Source: EIA, via ERW table eia_gas_trade_monthly, retrieved 5 December 2026.
Values (period: value): 2015-01-01: 2832; 2015-02-01: 2748; 2015-03-01: 23; 2015-04-01: 24; 2015-05-01: 2769; 2015-06-01: 2774; ...: ...; 2015-09-01: 2767; ...: ...; 2016-09-01: 16764; ...: ...; 2017-09-01: 54733; ...: ...; 2018-09-01: 81381; ...: ...; 2019-09-01: 160274; ...: ...; 2020-09-01: 151128; ...: ...; 2021-09-01: 284813; ...: ...; 2022-09-01: 295379; ...: ...; 2023-09-01: 346604; ...: ...; 2024-09-01: 363030; ...: ...; 2025-09-01: 451755; 2025-10-01: 503475; 2025-11-01: 525089; 2025-12-01: 569267; 2026-01-01: 539203; 2026-02-01: 493596; 2026-03-01: 573089; 2026-04-01: 537936; 2026-05-01: 502812; 2026-06-01: 521059; 2026-07-01: 518608; 2026-08-01: 514617; 2026-09-01: 532547

Trend 2:
Chart: LNG exports from Plaquemines, LA (Venture Global's terminal) in the month (EIA, point of exit) (MMcf), 22 values, 2024-12-01 to 2026-09-01; series id erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YPLAQ-Z00_MMCF|export_volume
Source: EIA, via ERW table eia_lng_exports_monthly, retrieved 10 December 2026.
Values (period: value): 2024-12-01: 3649; 2025-01-01: 21491; 2025-02-01: 31610; 2025-03-01: 49380; 2025-04-01: 53479; 2025-05-01: 60148; 2025-06-01: 67329; 2025-07-01: 69965; 2025-08-01: 78451; 2025-09-01: 78594; 2025-10-01: 107241; 2025-11-01: 104782; 2025-12-01: 110558; 2026-01-01: 115867; 2026-02-01: 96379; 2026-03-01: 118514; 2026-04-01: 108576; 2026-05-01: 111570; 2026-06-01: 104869; 2026-07-01: 100810; 2026-08-01: 104765; 2026-09-01: 109485

Trend 3:
Chart: price of LNG exported from Sabine Pass, LA (Cheniere's terminal) in the month (EIA, point of exit) (USD/Mcf), 92 values, 2016-02-01 to 2026-09-01; series id erw:eia_lng_exports_monthly|eia:NGM_EPG0_PNG_YSPL-Z00_DMCF|export_price
Source: EIA, via ERW table eia_lng_exports_monthly, retrieved 10 December 2026.
Values (period: value): 2016-02-01: 3.54; 2016-03-01: 4; 2016-04-01: 3.95; 2016-05-01: 4.19; 2016-06-01: 4.71; 2016-07-01: 5.62; ...: ...; 2016-09-01: 5.09; ...: ...; 2017-09-01: 3.87; ...: ...; 2018-09-01: 4.32; ...: ...; 2022-09-01: 14.24; ...: ...; 2023-09-01: 5.85; ...: ...; 2024-09-01: 5.27; ...: ...; 2025-09-01: 6.33; 2025-10-01: 6.28; 2025-11-01: 6.82; 2025-12-01: 8.07; 2026-01-01: 8.38; 2026-02-01: 11.52; 2026-03-01: 6.88; 2026-04-01: 6.9; 2026-05-01: 6.24; 2026-06-01: 6.78; 2026-07-01: 7.05; 2026-08-01: 6.69; 2026-09-01: 6.95

