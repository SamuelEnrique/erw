# Verdict B: Public EV fast charging in the US (reports/ev_t2b.md)

NOT YET. Score: 4 out of 10 for "I would forward this to a partner".

How it was read: web search was refused in this session (its shared allowance was spent), so no search ran. I read more than 50 pages directly with read_page.py: SEC filings, company newsrooms, DOE's AFDC, Nasdaq's symbol list, agencies, and Paren (a charging data company). I could therefore check what the report says, but could not sweep the press for rounds it missed. Rows below say which.

## 1. The seven bar lines

| Line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | pass | Scope, exclusions and terms are clear. Slight drift: several rows (L-Charge, EV Realty, Mitra EV, SparkCharge) serve fleets, not the public. |
| 2. Trends: real number, real series, source | pass, narrowly | Both Facts equal the listed values and the series measure what they say. But there are only two trends, both stop at December 2025, and the first gives the wrong idea of 2026 (fault 2). |
| 3. Companies right, status, round | FAIL | Gravity is given the ticker and public status of a South Korean video game company. Electric Era's round is "not disclosed" although the report's own source gives the amounts. |
| 4. Last twelve months | FAIL | The events checked are real and dated right, but EVgo's outlook is given in a version EVgo has since cut, and the largest change, building slowing in 2026, is absent. |
| 5. Open questions | pass | Specific to this market. The first two already have partial public answers that the report does not know of. |
| 6. Neutral | pass | No winner picked, no recommendation found. |
| 7. Nothing forbidden | FAIL, minor | Filler only (fault 8). No projection drawn as data, no market-report mill, no pitchbook.com, no battery trend, no held-grid figure. |

## 2. Faults, most serious first

1. **"Gravity | GRVY | Public | Charger maker and charging network"**, latest round "not applicable".
   - Wrong: this is another company. GRVY on Nasdaq is GRAVITY Co., Ltd., American depositary shares (nasdaqtrader.com nasdaqlisted.txt). Its annual report for 2025 describes online and mobile games, Ragnarok Online first (sec.gov, CIK 1313310, grvy-20251231.htm).
   - True: the charger maker is Gravity of gravitytechnologies.com, New York. Its site and press room mention no listing. I found no page stating its ownership or its last round.
   - A partner who types the ticker sees a game publisher, and stops trusting the other 26 rows.
   - Part at fault: search (ticker matched on the name alone) and checks (nothing asked whether the filer's business is the niche's; the row's only source, S80, says nothing of a listing). **Blocks showing.**

2. **"Public fast charging ports rose again, by more than the year before"** and **"Building went on in 2026: EVgo added 160 DC fast charging stalls in the third quarter"**.
   - The 2025 figures are right. As a picture of December 2026 it misleads: one network's quarter stands in for the market, and the market's direction changed.
   - True: through the third quarter of 2026 operators opened 12,354 ports, about 9% below the 13,600 of the same months of 2025, and 2,158 stations, about 20% fewer (paren.app/reports/us-ev-fast-charging-q3-2026).
   - DOE's own page, updated 21 December 2026, counts 82,392 public DC fast ports (afdc.energy.gov/stations/states). The report's newest national count is a year old and it does not give a later one.
   - Part at fault: search (no market-wide 2026 source), writer (one company used as proof of a market). **Blocks showing.**

3. **"2026-08-05: EVgo set its 2026 outlook at 1,350 to 1,625 new stalls and revenue of USD 400 million to USD 430 million."**
   - Superseded, and the entry does not say so. On 9 November 2026 EVgo cut it to 1,075 to 1,275 stalls and USD 375 to 400 million, in the very release the report cites as S5.
   - The Risks table says EVgo "lowered its count of new stalls" but gives neither figure. Other entries carry an "As of" update; this one does not. The 9 November entry omits the cut too.
   - Part at fault: writer, and checks (a dated outlook should be compared with the same company's later release). **Blocks showing.**

4. **"Electric Era Technologies, Inc. ... Latest round: not disclosed"**.
   - The report's own source S49 is a Form D signed 19 August 2025: USD 8,879,990 sold of USD 15,000,000 offered, first sale 8 August 2025, debt with options or warrants, 15 investors.
   - EnviroSpark's Form D is reported in full, so the same kind of filing is treated in two ways.
   - "Backed by Blackhorn Ventures": Blackhorn's portfolio page prints "Exited" beside Electric Era in its full list. It prints it beside its neighbours there too, so it may be a page fault, but it needs a check.
   - Part at fault: writer or filler, and checks. **Should be mended.**

5. **The capital section is thin and its lead sentence misleads.** "The largest public award or loan below is EVgo's: federal loan guarantee, up to USD 750 million in April 2026".
   - That event was a cut, from about USD 1.248 billion, of a guarantee made in December 2024. The table says "amended and reduced"; the lead sentence reads as new money.
   - Of five rows, one is a venture-style round (USD 10 million). The others are a take-private offer, a merger, a small Form D and the cut loan. No sentence says that private money is scarce, or that the search was limited.
   - Part at fault: writer (the lead sentence's template), search. **Should be mended.**

6. **No market measures.** Nothing on national utilization, price per kWh, sessions or shares by network. All are public for the third quarter of 2026 (same Paren page): utilization 15.9%, against 16.4% a year earlier; USD 0.540 per kWh; 50.4 million sessions, up 26%; Tesla 49.3% of all ports, down from 54.3%.
   - The second open question ("one network's quarter does not show whether demand across the market is keeping up") therefore has an answer. Paren also reports sessions at stations open a year ago up only 2.5% in the week of 16 to 22 November 2026.
   - The first ("no full year of building without it has been counted") is true, but one quarter after the credit's end has been counted.
   - Part at fault: search. **Should be mended.**

7. **Rounds told in part.**
   - SparkCharge: USD 15.5 million Series A-1 is right; the same release gives a USD 15 million venture loan from Horizon Technology Finance, omitted.
   - EV Realty: "Backed by NGP" omits the USD 75 million of September 2025, the title of the report's own source S72.
   - EnviroSpark: names Basalt's investment of May 2024 without its USD 50 million, the title of S77.
   - Part at fault: writer. **Should be mended.**

8. **Filler and repetition.**
   - "Fast charging is in commercial operation across the country: Electrify America alone lists more than 6,200 chargers at more than 1,200 stations in North America." The figure stands three times (Timing twice, Companies once).
   - "Building goes on beside operation: IONNA passed 180 live sites in September 2026, more than double its size at the start of the year, and had over 220 locations in November 2026." It repeats the Stage sentence above it, and the same facts return in two dated entries.
   - "Level 2 charger: The class of charger below Level 3, which is the fast one." Circular: Level 3 is defined only as "the fast one".
   - "The publicly funded sites come later: North Carolina expects ..." One state as evidence for a national stage.
   - Two entries of 14 April 2026 tell one IONNA and Circle K deal twice, with the same follow-up.
   - Both trend titles are one template: "rose again, by more than the year before".
   - Part at fault: writer, checks (repeats). **Should be mended.**

9. **"2026-12-21: Electrify America's 10-year, USD 2 billion investment plan ... reaches the end of its fourth and last cycle."** The date is the day the page was read, not an event; the page says December 2026. As the first line of the year's events it looks machine-made. Writer. **Should be mended.**

10. **"Some listed charging companies are short of room to absorb a slow market."** One-sided for Blink: its third quarter release, the report's own S62, gives its first positive adjusted EBITDA (USD 0.2 million), about USD 30.5 million of cash and no debt. The row gives only the share price trouble. Writer. **Should be mended.**

11. **Minor.**
    - Blink is listed as "Blink Charging"; its filing of December 2026 is by Blink Energy Co. The name belongs in the first column.
    - bp pulse rests on a July 2024 release, though Paren names it among networks opening large sites in the third quarter of 2026.
    - H.R. 8870's status stops at 1 September 2026, with the end of the Congress days away. I found no later status.
    - The 68,599 ports for December 2025 differ a little from what DOE's page returns for 31 December 2025 (66,985, or 67,958 with stations temporarily out of service). The report does not say which count it uses.
    - BTC Power's ownership is sourced to a whistleblowing page. It is true, but reads oddly to a partner.
    - Reference numbers skip S12.

**Policy section:** it helps. The end of the 30C credit, the USD 503.756 million taken back and the Buy America proposal are what an investor needs, and the ones I opened match their sources. The REAP rule and the Texas round are lesser and could go.

**References:** mostly filings, agencies and company releases, which a careful investor would trust. No market-report seller. The weakness is the reverse: no independent source on the market itself.

## 3. Company rows

| Row | Mark |
|---|---|
| Tesla | right (84,465 connectors, 8,904 stations, over 600 stalls in S7) |
| EVgo | right (4,020 owned public stalls; 5,530 with partners' and fleet stalls, which the report does not explain) |
| ChargePoint | right (NYSE: CHPT) |
| Electrify America | right (Siemens minority holder since 2022) |
| IONNA | right (eight automakers, over 220 locations) |
| Walmart | right |
| Revel | right (part of Voltera since 30 June 2026) |
| Electric Era | wrong on the round (fault 4); private status consistent with its Form D |
| Voltera | right (26 sites, 822 stalls; EQT majority, Global Infrastructure Partners minority) |
| LS Power | right |
| Kempower | right (Nasdaq Helsinki, KEMPOWR) |
| BTC Power | right on E.ON and the 320 kW charger |
| Alpitronic Americas | right (Fort Mill plant, first operations expected February 2027) |
| Rivian | right |
| bp pulse | right as of 2024; stale, status today could not be verified |
| Blink Charging | right on ticker; name out of date |
| Mercedes-Benz High-Power Charging | right |
| Pilot | right (Berkshire Hathaway, about 245 sites) |
| General Motors | right on the Pilot agreement |
| Costco | role supported by Electric Era's releases; its annual report does not mention charging |
| SparkCharge | right, incomplete (venture loan omitted) |
| L-Charge | right (19 January 2026; the report gives only the month) |
| EV Realty | right, incomplete (USD 75 million from NGP omitted) |
| EcoG | right (Series B, EUR 16 million, three investors) |
| EnviroSpark | right on the Form D; Basalt's USD 50 million omitted |
| Mitra EV | right that Ultra Capital backs it; latest round could not be verified |
| Gravity | WRONG (fault 1) |

## 4. Capital rows

| Row | Mark |
|---|---|
| EVgo, LS Power offer, USD 2.00 a share | right as of 9 November 2026; no later status could be searched for |
| EnviroSpark, Form D, USD 3,013,128 | right (first sale 26 March 2026, of USD 11,500,000 offered) |
| L-Charge, USD 10 million | right |
| Revel into Voltera | right |
| EVgo loan guarantee | right in the table; misleading in the lead sentence |

Missing companies: none without which the niche cannot be understood. Worth a row: Francis Energy (the largest host of Tesla's business program, 26 of 82 sites), Red E (202 new ports in the third quarter, among the top five), Terawatt Infrastructure (fleet depots). Rounds the report may have missed could not be searched for.

## 5. What a principal would still want

- The market's 2026 numbers: openings, utilization, price per kWh, sessions, and share by network.
- Unit economics of a site: capital cost per stall, energy sold per stall needed to break even, the effect of losing 30C.
- Which venture rounds happened in the year, or a plain statement that few did.

## 6. What is strong, and should survive a mend

- The dated events carry an "As of" follow-up; most are specific, sourced to filings and correct where checked.
- The policy section and the Risks table's "Not known" column name real, checkable unknowns.
- Ownership of subsidiaries and joint ventures is stated plainly and is mostly right.
