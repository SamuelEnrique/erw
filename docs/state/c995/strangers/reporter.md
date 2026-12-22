# The reporter's read (chain 995, part D, 22 December 2026)

Read at second hand: the audit (`runs/c995/c990/docs/reviews/launch-audit-2026-12-22.md`), 35 of its strangers' reads
(`runs/c995/c990/docs/state/c990/reads/`), and the pages' words in `site/app/` and `site/lib/`. To check three quotes I
also opened `site/components/` (the menu, the link and the footer in `app/layout.tsx`) and two files of `site/data/`
(`ai_energy.json`, `datacenter/utility_filings.json`), which the brief does not name: said here so it can be discounted.
Nothing was run, no live page was opened, and no file but this one was changed.

## 1. Who I am and which pages I would open

I cover energy and AI for a national publication. I was told a university group opens a public energy data site on 4 January.
I open About, Terms and Privacy first (who is behind it, who pays, what they admit), then the home page.
Then what my readers click: the datacenter pages (`/cost-of-power`, `/datacenters?view=grids`), `/ai-energy`, Ask, Research, the price board and Grid.
Then Data and methods, because my desk will not print a figure I cannot cite with a source and a date.
I do not open the battery, severance, queue or problem-set pages on day one; I skim a menu and I count what is greyed out.

## 2. My ranked list: what would embarrass ERW on its first public day

Worst first. "Audit" says whether the launch audit has a row for it.

1. **About, `/about`, and Terms, `/terms`: the site does not say who pays, what it is to the university, or how to reach anyone.**
   - The words: About opens "The Energy Research Warehouse is a new live, harmonized reservoir of energy data built at Stanford's GSE, Doerr, and Engineering schools." Terms says, twice, "The ERW is a Stanford student research project". "Who builds it" is one line: "Samuel Enrique Camacho, with Ben Domingue and Khalid Osman." No title, no role, no funder, no address (`site/app/about/page.tsx` lines 59 and 136; `site/app/terms/page.tsx` lines 50 and 64). Terms names the same person another way: "Samuel Enrique, who runs the ERW" (line 133). I searched `site/app`, `site/components` and `site/lib` for `mailto:` and for a contact or corrections address and found none; the footer holds only Data and methods, Terms and Privacy.
   - Why: three schools on one page and "a student research project" on the next is the first thing I would put to the university's press office, and if one school says "that is not ours" that is my story, not the data.
   - Audit: missed. About has "no row", and its complaint is a different one (how it is built, not what a reader can find).
   - **Blocks opening the page.** It needs the owner's own paragraph: what the project is, each named person's role, whether the schools sponsor it or only house it, who pays for the servers and the model (or "no outside funding"), and one address for questions and corrections.

2. **Whole site: the pages show that software agents build it, and nowhere is that said plainly.**
   - The words: "Decisions on this page (each with the session that made it, and the ruling where one exists)" (`site/app/cost-of-power/page.tsx` line 475, and the battery page line 338); "(session 67)", "chain 795", "the owner's ruling of 12 October 2026" (`reads/cost_of_power_battery.md`); "(session 5304)" (`reads/states.md`); "(session 165: followed across copies for large_load_waits)" and "held internal until a person rules" (`reads/terms.md`); "read by a session from the publication's saved copy" (`site/app/ai-energy/page.tsx` line 47); "No person chooses it." (`site/app/research/page.tsx` line 43). Terms admits only that "some text is written by a model".
   - Why: I cover AI, so I will ask what a "session" is, and "a Stanford energy site built by AI sessions with one person ruling" becomes the headline because I found it and was not told.
   - Audit: partly. C990-5, C990-20 and C990-29 take out pieces; "Decisions on this page" is set aside as "design, so ... not in a row". I disagree: for me it is a row, and the missing plain statement is not in the audit at all.
   - **Mend before 4 January.** Take session, chain and ruling words off every open page, and say once on About how the site is made and what a person checks.

3. **Home, `/`: the headline is quotable against the page under it.**
   - The words: "The live, citable record of the US energy system." (`site/app/page.tsx` line 220). Under it: "license needed" on three of six power prices, gas and oil "dated 2026-12-15, a week before the power prices", and "Paused: no Digest is written for now." (`reads/home.md`; `site/app/page.tsx` line 193). The five groups promise "the datacenter tracker ... and the deals", "the events and policy" and "the Thesis Builder, internal" (lines 151 to 153), all held back by the audit.
   - Why: "live" and "citable" are the two claims I test first, and the first screen fails both.
   - Audit: partly. C990-9 covers the three "license needed" cells and the place names, not the headline or the promises of shut tools.
   - **Mend before 4 January.**

4. **Data and methods, `/data`: I cannot cite a figure the way the page tells me to.**
   - The words: "To cite a table today, copy the line that begins # Cite: at the top of its CSV." (`site/app/data/page.tsx` line 180), while the audit says the download answers 403 "until the owner rules" (its "What needs your word", 2). Further down: "Version 1 awaits release; until then the dataset is not open." (line 381) and "Neither is released, so a citation names the dataset the table was read from." with two dataset names, `energy_research_warehouse` and `datapages.erw` (lines 341 to 346).
   - Why: my second question, can I quote a figure with a source and a date, is answered "not yet" on the page that calls the site citable.
   - Audit: has the pieces (the ruling, C990-26 to hide the dead links, C990-23 for the page) but ranks them as dead links. Hiding the links makes the citation rule impossible to follow, not fixed.
   - **Blocks opening the page** until either the download opens or each figure carries its cite line on the page.

5. **Price board, `/board`, Terms, `/terms`, and others: the site says in fragments that it took MISO's prices against MISO's terms, and still holds them.**
   - The words: "since 4 October 2026: MISO's terms forbid automated access to its site, so the ERW has stopped asking for its prices until a person has reviewed the terms. The prices already held stay in the warehouse and are not shown here." (`site/lib/board3.ts` line 39). In the Terms table "[PAUSED 2026-10-04: ...]" is "repeated six times" (`reads/terms.md`). On `/states`: "S.B. 6 was found but is withheld... robots file disallows /TLODOCS/" (`reads/states.md`).
   - Why: it is honest, but said in bracketed machine notes on five pages it reads as an admission I dug up, and "kept data it was not allowed to collect" is a paragraph I could write from the site alone.
   - Audit: missed as a matter of reputation. C990-20 removes the robots note; C990-7, C990-8 and C990-29 are about other faults of those pages.
   - **Mend before 4 January.** Say it once, in Terms, in a person's voice: what was read, when it stopped, what is done with what was kept.

6. **Energy per AI query, `/ai-energy`: two different figures carry the same label for the same prompt.**
   - The words: two rows read "energy per prompt" of "the median Gemini Apps text prompt", 0.24 Wh and 0.10 Wh. The reason (the second is "a narrower boundary") is only in the figure's hover text (`site/app/ai-energy/page.tsx` line 75; `site/data/ai_energy.json`). Also "“Electricity 10,770,714 13,621,517 … 37,026,353”" printed as a quotation, "(p. the post (one page))", and "1.0×10−4 kWh" printed flat (`reads/ai_energy.md`). The title promises a query; one row of 23 is per query. Newest publication 9 July 2026, file built 19 November 2026.
   - Why: this is my beat's page, and on deadline I would print 0.10 Wh as Google's figure with ERW as my source, which is a wrong figure.
   - Audit: partly. C990-22 is about the phone's columns; the same-label pair and the scrap quotations are in the read and not in the audit's line.
   - **Mend before 4 January** (for me it blocks this page): the basis in a column, not a hover.

7. **Privacy, `/privacy`: the audit calls it "Ready now" and no stranger read it.**
   - The words: "the one exception is a visit made with a reviewer link"; "counted under that link's label, reviewer-1 to reviewer-8"; "the site's owner, who gave each link to one person, knows whose link each label is"; the third cookie "lasts until 17 December 2026" (the date comes from `site/lib/reviewer.ts`, `EXPIRES = "2026-12-17T23:59:59Z"`, so on 4 January it is past); "erw_internal and erw_view, are set only in the browser of a person reviewing the site, after that person opens the internal view with a token" (`site/app/privacy/page.tsx`). It also describes Thesis Builder runs and the email sign-up, neither open on the day.
   - Why: a public privacy page whose one exception is eight private reviewers and a lapsed date shows the workshop, and I would ask who the eight were.
   - Audit: missed. I disagree with "Ready now".
   - **Mend before 4 January.**

8. **Every page: "license needed" reads as "we do not have the license".**
   - The words: 3 on the home page, 18 on `/prices`, 48 on `/prices/compare`, 10 on `/board`, 45 on `/datacenters?view=grids`, 24 on `/terms` (the audit's own counts). Terms says the phrase means "its publisher's own terms ask for written permission that is not yet recorded" (`site/app/terms/page.tsx` lines 74 to 77). The held licenses page adds "None had been sent when this page was written" and "no lawyer has read it" (`reads/data_licenses.md`).
   - Why: I would ask whose license, whether it was asked for, and what the answer was, and the site's own words suggest nobody has asked.
   - Audit: partly, page by page (C990-9, C990-5, C990-21). Not as one matter with one plain sentence.
   - **Mend before 4 January.**

9. **Datacenters: large load by grid, `/datacenters?view=grids`: my best material and my likeliest misquote.**
   - The words: the table's caption is "megawatts of data centers in the utilities' own filings", with Oncor "Asked for" 293,000 and "On now" 10,000. The 10,000 is "large load already energized", with "not what they draw today: some are still growing to their full size", and both sit in a closed fold (`site/app/datacenters/UtilityFilings.tsx` lines 49 and 60; `site/data/datacenter/utility_filings.json`). "(not sure)" stands beside figures without saying who is not sure. The page promises "three sources" and withholds two (`reads/datacenters_view_grids.md`).
   - Why: I would write "10 gigawatts of data centers are running on one Texas utility", which the filing does not say.
   - Audit: C990-21 moves "Where can a gigawatt go?" up. The column heads and "(not sure)" are missed.
   - **Mend before 4 January.**

10. **Tabs that share an address with a held page.**
    - The thing: the audit opens `/datacenters?view=grids` and `/cost-of-power` and holds `/datacenters` ("a datacenter tracker with its tracker missing") and `/cost-of-power?view=allgrids` (94 "license needed"). The release line is by path: "A path takes the status of the longest entry that is the path itself or a parent of it" (`site/lib/release.ts` line 7). So opening the one opens the other, one tab away.
    - Why: I click every tab, and the second click lands on the page the audit itself says should not be seen.
    - Audit: missed, as far as its tables show.
    - **Mend before 4 January** (hide the held tab, or the page cannot open).

11. **The menu and the in-review page, `/in-review`.**
    - The words: a held page is "listed greyed with an "in review" label and is not a link" (`site/components/Nav.tsx` lines 4 to 6); a typed address shows "In review. This tool is in review and will open when it is approved." (`site/app/in-review/page.tsx` line 30). The audit holds 34 addresses.
    - Why: I count greyed items and write "a third of the site was marked in review on opening day"; "approved" by whom is my next question.
    - Audit: partly. It says the in-review page "should list only what is open on the day"; the greyed menu has no row.
    - **Mend before 4 January.**

12. **Research, `/research`, and its card, `/research/card/gas_sets_price`.**
    - The words: "Today's finding" dated 17 December; on 4 January it is 18 days old (the audit's own count). The card's headline says "barely moved" over a chart that runs from about 33 to 52 percent (`reads/research_card_gas_sets_price.md`). "Till queue do us part" (`reads/research.md`). "MISO paused, PJM licensed: placeholders".
    - Why: a finding called today's that is eighteen days old, and a headline its own chart contradicts, are the two things I would screenshot.
    - Audit: has both, as a ruling (4) and a line with "no row". The card's headline should be a row.
    - **Mend before 4 January.**

13. **Price board, `/board`: a ranking that is wrong on its face.**
    - The words: "Lowest of 3 grids" is ERCOT 15.81 "although the SPP card shows 5.75"; CAISO 29.15 of 21 December above, 29.07 of "29 Nov 2026 (stale)" in the strip; "Day stale / Week stale" for ERCOT (`reads/board.md`).
    - Why: the home page sends every price click here, and I would be misled into a wrong lowest price.
    - Audit: C990-7 and C990-8. Agreed.
    - **Mend before 4 January.**

14. **Grid, `/grid` and `/grid?grid=ercot`.**
    - The words: "tall red blocks drop to zero about once a day, the axis goes to -200k" (`reads/grid.md`); "Today so far: demand" shows 20 December under a top line of 22 December; "Highest hour so far" 52,423 MW against "Peak demand" 52,752 MW; "license needed facilities; license needed MW" (`reads/grid_grid_ercot.md`).
    - Why: a broken chart is the picture that travels, and two peak figures for one day make me distrust both.
    - Audit: C990-1 for the chart. The three days and the two peaks are in its line with no row of their own.
    - **Mend before 4 January.**

15. **Power prices, `/prices`: empty every morning.**
    - The words: "no data: this hour is not in iso_dam_hub_prices; its newest hour held is 2026-12-22 05:00 UTC" in every day-ahead cell; "Supabase table latest_prices (warehouse/connectors/latest_prices.py, every 15 minutes)"; six grid operators promised, three shown (`reads/prices.md`).
    - Why: I work Eastern time and would look before 11 am Central, when the audit says every day-ahead price reads "no data".
    - Audit: C990-12. Agreed.
    - **Mend before 4 January.**

16. **ERW forecast, `/forecast`: the page does not say it loses.**
    - The words: over two years the ERW's error is 4.93 percent against the operator's 2.06, found only in the tables; "KDFW: 33 of the 30 days needed, %" (`reads/forecast.md`).
    - Why: I would find the comparison and write "twice the operator's error", and the site looks as if it hid it.
    - Audit: C990-19. Agreed.
    - **Mend before 4 January.**

17. **Datacenters: what one pays, `/cost-of-power`, and grid by grid.**
    - The words: "33.93 USD/MWh" beside the chart's "2026, to date 33.83"; "305.98 against 305.98"; "Years counted by 5 years USD 0.0000" (`reads/cost_of_power.md`). Grid by grid: three heat maps all titled "ERCOT HB_HUBAVG" with different numbers (`reads/cost_of_power_view_grids.md`).
    - Why: "what a datacenter pays" will be quoted as an all-in price when it is wholesale energy only, and three ERCOTs look like a plain error.
    - Audit: C990-3 (the phone) and C990-25. The headline's scope, energy only, is not in a row.
    - **Mend before 4 January** for the labels; the scope sentence can ride with it.

18. **About, `/about`: the one demonstration and the counts.**
    - The words: the page calls its examples one price as three grids publish it, and they are "three different hubs on three different days (2 Dec, 15 Nov, 19 Nov)"; "603, 177,250,145" reads as one number; "201,606,044" rows sourced to "STATUS.md" beside three other counts (`reads/about.md`).
    - Why: "201 million rows" is the figure I would repeat, and I cannot tell which of four counts is the public one.
    - Audit: in its line, no row.
    - **Mend before 4 January** (small).

19. **Ask, `/ask`: no answer on the day I test it.**
    - The words: the only answer shown is "a stored answer from 19 October 2026" with "(cost_of_power_monthly)" inside its sentence and "aggregation=mean, entity=ercot:HB_HUBAVG, ..." under it (`reads/ask.md`). The audit: about 70 questions a day for everybody.
    - Why: I would ask one question about datacenters at ten in the morning, meet the ceiling, and write that the AI feature was out of money by mid-morning.
    - Audit: C990-15 and ruling 5. Agreed.
    - **Mend before 4 January** (the ceiling is the owner's word).

20. **Terms, `/terms`: small faults in the one page a lawyer reads.**
    - The words: a file path inside the terms, "warehouse/metadata/license_verdicts.csv" (`site/app/terms/page.tsx` line 76); "IEA (standalone datasets)" beside "World Development Indicators", a World Bank series (`reads/terms.md`); "An email address left here" with no sign-up open; the Digest and Thesis Builder described as services.
    - Why: a wrong publisher in a table of licenses is the kind of small error that makes me doubt the other 587 rows.
    - Audit: C990-29 (the table buries the terms). The wrong publisher and the shut services are not in it.
    - **Can wait**, except the publisher row.

## 3. Pages I would not open on 4 January though the audit calls them ready

- **Privacy** ("Ready now"): it describes reviewer cookies, eight labels and a date already past (item 7).
- **About** ("Ready with mends", no row): without who pays, each person's role and a contact address it invites the one call I would make first (item 1).
- **Data and methods**: its citation rule rests on a download that is refused (item 4).
- **Energy per AI query**: two figures under one label (item 6). It is also marked not to be indexed and is in no menu (`site/app/ai-energy/page.tsx` lines 17 and 18), so a reader reaches it only by a link someone sends.
- **Price board**: a "lowest" that is not the lowest, and ERCOT stale by three weeks (item 13).
- **Power prices**: empty until late morning (item 15).
- **Policy** at its menu address: it opens on "The list of every action is not drawn here: license needed" (`reads/policy.md`). Open the monitor's address only.
- **Supply and trade**: "built 17 Nov 2026" with stocks of 6 November on a site that says live (`reads/supply.md`).
- **Data standard and Data faults**: the audit says "Not yet read" of both and still calls them ready with mends; a page nobody has read is not ready. A register of the site's own faults is exactly what I would read line by line.
- **Demos** ("Ready now"): fine as films, but one frame shows "USD 80.40 ... 2.58 times" and another "about USD 57.90 and 3.76" with nothing saying what changed (`reads/demos.md`). Low; it can open.

Held back by the audit, and I think it could open: the **Policy monitor** already can. **Licenses** (`/data/licenses`) should not open as it stands, and I agree with the audit, but a short page in its place would help more than its absence: one table of publisher, what was asked, and the answer. That page is where item 8 gets answered. Nothing else the audit holds should open.

## 4. What I would say about ERW to a colleague after ten minutes

"It is one Stanford student's energy data project with two faculty names on it, it does not say who pays, and it looks built largely by AI agents: the pages still carry their session numbers. The numbers I checked are sourced and dated and I found none wrong, and the utility filings on data-center load are worth an hour of your time. But I would not cite it yet: half the prices say 'license needed', the dataset is 'not open', and a third of the menu is greyed out as in review."

## 5. What I could not judge without pictures

- How the greyed "in review" items look in the menu on the day, and how many there are once the release lines are set. I read the rule, not the result.
- Whether the hover text that separates 0.24 Wh from 0.10 Wh shows any cue at all on a desk screen.
- The home page's "Today's chart": its date under a paused Digest. The source says "the newest is shown with its date"; I could not see which day that is.
- Whether the red fault on the Grid chart looks like a small glitch or a broken page. The reads say broken.
- What Ask shows a visitor once the day's money is spent. I found the ceiling's rule, not the visitor's message.
- Privacy, Data standard, Data faults and the three single demo pages: no stranger's read exists, so everything I say of Privacy is from its source text alone.
- What the university's name and marks look like on the page (a logo, a seal, a colour): that changes how strong the claim of item 1 reads.
- Any figure's truth. I compared words with words. The audit says 14,933 checked values match; I took that as given.
