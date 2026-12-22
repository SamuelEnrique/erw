# A stranger on 4 January: the venture partner (chain 995, part D, 22 December 2026)

Read at second hand: the audit, its strangers' reads and the pages' words in the site's source. I saw no page. Where
a figure comes from a read (a model's reading of four pictures, "not checked: a reader can misread") I say so; where
I give a source file and line I opened it myself.

File names below are short. `reads/x.md` is
`C:/Users/Shared/Documents/erw-c995/runs/c995/c990/docs/state/c990/reads/x.md`; `site/...` is under
`C:/Users/Shared/Documents/erw-c995/`. "The audit" is `launch-audit-2026-12-22.md`.

## 1. Who I am and which pages I would open

A partner at a venture fund for energy and climate companies, with ten minutes and a founder's line: "they want
investors to use it". I came for deals, company lists, a market map, what a datacenter pays for power, and queues.
In order I would open: Home, then from the menu Deals, Datacenter tracker, Companies, Datacenters (the cost of
power) and its grid-by-grid view, Queues, the Project map, Storage's owners, Research, Ask, Thesis Builder and About.
I would glance at Batteries and Generators because a lender friend would ask, and at Demos if the founder's link went there.
I would not open the price pages, the grid pages, severance, the games or the problem sets on my own.

## 2. My ranked list: what would embarrass ERW on its first public day

**1. Home `/` and the menu on every page: the investor's shelf is advertised and shut.**
The words: "What is built, where and by whom: the project map, the datacenter tracker, the battery fleet and the
deals." and "and the Thesis Builder, internal, whose market reports cite the web pages and public series they rest
on." (`site/app/page.tsx` lines 151 to 153). The menu lists every page of `site/lib/pages.ts`, and a shut one is
drawn "greyed, with a small \"in review\" label, as text" (`site/components/SiteLink.tsx` lines 6 to 8). If the
audit's verdicts are followed, nine menu entries are grey on the day, and they are the nine I came for or near them:
Datacenter tracker, Deals, Capital flows, Energy equities, Power contracts, Thesis Builder, Events, Grid conditions,
The shoulder hours. Under Infrastructure three of the six main entries are grey. Thesis Builder's own line ends
"Internal." (`site/lib/pages.ts` line 145).
Why: a site that asks investors in and greys out deals, capital flows, equities, the datacenter list and the one
tool written for a seed investor tells me in ten seconds that my part is not built.
Audit: the pages each have a "Not for 4 January" verdict, and Home's line notes "Thesis Builder advertised as
\"internal\"", but I find no row for what the menu and the home page promise (C990-9 is the prices). Missed as a
whole. **Mend before 4 January.**

**2. Datacenter tracker `/datacenters`: one address, so the "ready" half cannot open without the held half.**
The audit holds `/datacenters` ("The facility list, which is the tracker, is held") and passes
`/datacenters?view=grids`. The release line is read with "no query, no hash" (`site/lib/release.ts` lines 142 to
144), and the page's default view is the held one: `view === "grids" ? "grids" : "facilities"`
(`site/app/datacenters/page.tsx` line 40). So the menu's "Datacenter tracker" opens on "The hold covers every row
of the table." (`site/app/datacenters/Held.tsx` line 18); a read calls it "a datacenter tracker with its tracker
missing" (`reads/datacenters.md`). The same holds for `/cost-of-power?view=allgrids` (94 "license needed"), a tab
of the calculator the audit passes.
Why: the first datacenter page an investor clicks would be a refusal notice, on a page the audit believes is shut.
Audit: both verdicts are there; that one release line opens both is missed, unless C990-21 changes the default view
(I can see the row's number, not its text). **Blocks opening the page** until the address opens on the grid view
and is named for what it shows.

**3. Generators `/cost-of-power/seller`: the headline disagrees with the page's own menu and footnote.**
The words, from `reads/cost_of_power_seller.md`: headline "USD 58.54 per kW" against the menu's "The last twelve
months (default): 59.85"; "2026, 9 months held... 47.04" while the chart shows 52 for "10 months"; an NPV of
"USD -53.41 million" against the footnote's "-76.66 million"; and "The prices of 2026 could not be read."
Why: a lender or investor who finds two values for the same default on one screen stops believing all 173 checked
ones.
Audit: C990-10 and C990-2. I disagree with its summary sentence "none has a wrong figure": the checker proves each
drawn value matches its table, not that a page agrees with itself. **Blocks opening the page.**

**4. Batteries `/cost-of-power/battery`, Home and the battery film: "covered its debt 2.58 times" for a battery the
page's own model would not build.**
The words: "earned USD 80.40 per kW ... covered its debt 2.58 times", then "NPV is USD -58.39 million", debt at 20
percent of cost, and "the model is 5.71 times the awards" for ancillary services (`reads/cost_of_power_battery.md`;
the sentence is built in `site/app/cost-of-power/battery/Scenarios.tsx` line 215). Home repeats "USD 80.40 per kW"
as the one figure for Economics, with perfect foresight said only in the note (`site/app/page.tsx` lines 119 to
121), and the film at `/demos`, open today, shows the same pair (`reads/demos.md`).
Why: this is the sentence I would repeat to a storage founder, and it says bankable where the page's answer is no.
Audit: it notes "no yes or no to \"Is it worth building?\"" but its rows for the page are C990-2 and C990-5, which
are files and the in-review words. Ranked too low. **Mend before 4 January.** The page also prints "(session 67)",
"chain 795" and "the owner's ruling of 12 October 2026" (same read; C990-5 may cover those).

**5. Datacenters, grid by grid `/cost-of-power?view=grids`: Texas three times under one name.**
The words: three heat maps all titled "ERCOT HB_HUBAVG" with different numbers, three bars all "ERCOT", and
"at the ISO's main hub" over three ERCOT rows (`reads/cost_of_power_view_grids.md`). The months also jump between
2026-09, 2026-11 and 2026-12 with no word.
Why: "where is power cheapest for a datacenter" is the slide I would build from this, and a ranking of five grids
that lists one of them three times "looks like a plain error".
Audit: C990-25, among its first four. I agree. **Blocks opening the view.**

**6. Project map `/map`: datacenters are drawn here while the tracker says every one is held.**
The words: the lede says "the datacenters the ERW holds, on one map" and the source line names "the datacenter
tracker" (`site/app/map/page.tsx` lines 67 and 77); a visitor's read counted 278 datacenters, "MW stated at 21 of
them", "75 MW" operating "stated at 1 of 25" (`reads/map.md`). The tracker says "The hold covers every row of the
table." I cannot tell from here which is true: either the map shows rows the tracker says may not be shown, or the
tracker withholds rows the map shows freely.
Also on the map: the queue total of 746,395 MW covers ERCOT, CAISO and SPP only and includes 224,570 MW "Completed"
(`reads/map.md`), and the tip that explains it is workshop text: "this copy of the queue predates the connector's
reading of ERCOT's own milestones (session 7537; docs/methods/energy_projects.md)" (`site/app/map/ProjectMap.tsx`
line 303).
Why: a stranger quotes one page against the other, and if the map is the one in the wrong it is a licensing fault
on a page open to the public.
Audit: its line for the map is "below the fold" and C990-5. The contradiction and the queue total are missed.
**Blocks opening the page** until a person says which page is right; the rest is a mend before 4 January.

**7. Companies `/companies`: the ranking figure does not add, and it is not the company list an investor expects.**
The words: Florida Power & Light at 42,015 "Footprint MW" where "40,818 + 969 + 0 = 41,787"; Constellation
Nuclear "23,798 + 0 + 0 against a footprint of 26,042" (`reads/companies.md`). The source has the reason only in a
hover: "operating, owned, planned and queue MW summed, a sort key" (`site/app/companies/page.tsx` line 166), and
owned MW has no column. "Policy actions" is 0 in all 50 rows, "Queue MW" in all but one, and the "Has" list offers
"Deals (license needed)" and "Datacenter facilities (license needed)". The lead says "not listed while
policy_actions is held for a license" (line 95). That a row is "a company as EIA, ERCOT and the NRC name it", so "a
holding company may list no MW while its operating companies list thousands", is inside a tip (line 137).
Why: I would paste the top of this table into a market map, and the first row fails a sum I can do in my head; and
12,708 "companies" turn out to be utilities and project shells, with no startup, no stage and no round among them.
Audit: C990-13 for the footprint. The empty column, the held filters and the plain statement of what kind of list
this is are in its notes, not in a row I can see. **Mend before 4 January.**

**8. Storage, who owns it `/storage?tab=owners`: "the ten largest 18.1 percent" is a floor printed as a finding.**
The words: "ten largest 18.1 percent", while "Terra-Gen Operating Co-Hybrid", "-BESS 2" and "-BESS" are three
owners that "add to about 1,665 MW, and two AES names to about 1,617 MW" beside Engie's 1,989
(`reads/storage_tab_owners.md`). The page knows: "A developer with ten project companies appears as ten owners, so the
shares of the largest are a floor on how concentrated ownership is" (`site/app/storage/owners/view.tsx` line 150),
well below the headline.
Why: "US battery ownership is fragmented, top ten hold 18 percent" is exactly what I would say in a partner meeting,
and it is wrong in the direction that matters.
Audit: it notes "One owner under three names"; its rows are C990-3 and C990-5. Ranked too low. **Mend before
4 January** (the headline should say "at least").

**9. A research card `/research/card/gas_sets_price`: the headline is not what its chart shows.**
The words: headline "barely moved" for ERCOT (38.8 percent in 2019, 40.9 in 2025) while "2021 and 2022 are about
52% and 2023 about 33%", and it "skips CAISO and SPP, which rose steeply"; under the chart "MISO paused, PJM
licensed: placeholders" (`reads/research_card_gas_sets_price.md`).
Why: Research is where I judge whether these people can think, and a headline its own chart contradicts is the
thing I would screenshot.
Audit: it has the fault in the page's line and "no row". **Mend before 4 January**, with a row.

**10. Research `/research`: "Today's finding" will be eighteen days old, and the lead is a lookup.**
The words: "Today's finding" dated 17 December; "India consumed 1,371 million short tons of coal in 2024"; "Till
queue do us part"; "the control: a rise of USD 1,006.23 per MWh" (`reads/research.md`).
Why: a daily finding that stopped before the launch says the engine is off, and a coal total I can get from EIA
says it never did much.
Audit: its ruling 4 (approve 14 more); no row. **Mend before 4 January**: either the findings, or the word "Today".

**11. Ask `/ask`: the one answer on show reads like a database log, and the box may be shut by mid-morning.**
The words: the stored answer of 19 October carries "(cost_of_power_monthly)" inside its sentence and
"aggregation=mean, entity=ercot:HB_HUBAVG, variable=rt_load_weighted, start=2025-07-01, end=2025-08-01"; "Ask your
own at the left" where the box is above (`reads/ask.md`). The audit: "USD 3 a day is about 70 questions for
everybody".
Why: I would type "largest datacenter power deals of 2026", which it cannot answer because deals are held, and a
colleague who tries after lunch gets a refusal.
Audit: C990-15 and ruling 5. I agree and rank the ceiling higher than it does. **Mend before 4 January**; at 70
questions a day I would leave Ask out of the launch (section 3).

**12. About `/about` and Terms `/terms`: two accounts of who this is, and no way to write to them.**
The words: About says "a new live, harmonized reservoir of energy data built at Stanford's GSE, Doerr, and
Engineering schools" (`site/app/about/page.tsx` lines 59 to 60) and "Samuel Enrique Camacho, with Ben Domingue and
Khalid Osman" (line 136); Terms says "The ERW is a Stanford student research project, and nothing on this site is
investment advice." (`site/app/terms/page.tsx` line 50). "GSE" is not spelled out on the line that leads with it.
I searched `site/app` and `site/components` for an address to write to ("mailto", "contact") and found none.
Why: the first thing an investor does with a site he likes is write to the people, and the second is check who
stands behind it; here I get three schools on one page, "a student project" on the next, and no address.
Audit: About's line is "how the ERW is built, not what a reader can find out", with no row. The two accounts and
the missing address are missed. **Mend before 4 January.**

**13. Data and methods `/data`: the page that should prove there is something behind the tools says the data is
not open.**
The words: "Version 1 awaits release; until then the dataset is not open." and "Not yet released"
(`site/app/data/page.tsx` lines 381 and 292); "this page's tables are not in the site's live set ... (version 1
pending release)" under many tools (`site/components/tool/TableDownloads.tsx` line 35); four download links that
answer 403 (the audit); the row count sourced to "STATUS.md" and "603, 177,250,145" reading as one number
(`reads/data.md`).
Why: I came sceptical of a demo with nothing behind it, and this is the sentence that would confirm it.
Audit: C990-5, C990-23, C990-26 and ruling 2. I agree; I would not open on 4 January without the ruling on
downloads. **Mend before 4 January.**

**14. Home `/`: "The live, citable record" over three "license needed".**
The words: the title "The live, citable record of the US energy system."; then NYISO, MISO and ISO-NE "license
needed"; "HB_HUBAVG", "TH_SP15_GEN-APND"; gas and oil dated a week before the power prices; "Paused: no Digest is
written for now."; "Drawn by code from the scanner's strongest flag of the day"; "19,604.90 MW" as the figure for
Games (`reads/home.md`, `site/app/page.tsx`).
Why: the first screen makes a large claim and withdraws half of it in the row beneath.
Audit: C990-9. I agree. **Mend before 4 January.** Note that every one of the nine figures links to the price
board (`site/app/page.tsx` line 38), so item 15 is one click from the front page.

**15. Price board `/board`: a ranking on an old day, under newer prices.**
The words: "Lowest of 3 grids" is ERCOT 15.81 "although the SPP card shows 5.75"; "CAISO ... 29 Nov 2026 (stale)";
ERCOT "Day stale / Week stale"; and before any price "Tables read, with their licenses: ercot_all_hub_prices_history
public; iso_hub_prices_history held for ISO-NE..." (`reads/board.md`).
Why: it is where Home sends me, and the first thing on it is a license ledger and the second is a wrong "lowest".
Audit: C990-7 and C990-8. I agree. **Mend before 4 January.**

**16. Datacenters, large load by grid `/datacenters?view=grids`: the best thing on the site for me is under a row
that misleads.**
The words: the first table is ERCOT "2 sites, 191.26" MW, where "megawatts are the generation or storage each asks
to connect", not load; below it a wall of "license needed" and "not held"; "three sources", two withheld
(`reads/datacenters_view_grids.md`). Under all that: "Where can a gigawatt go?" and the utilities' own SEC filings,
such as Oncor "asked" 293,000 MW with 10,000 "in service" (`site/data/datacenter/utility_filings.json`), each
linked to its filing, with "Do not add these figures" said plainly (`site/app/datacenters/UtilityFilings.tsx`
line 105).
Why: I would read "Texas: 2 datacenter sites, 191 MW" and leave before reaching the part I would forward.
Audit: C990-21. I agree, and it depends on item 2. **Mend before 4 January.**

**17. Queues `/queues`: three totals that do not meet, and a link into a shut page.**
The words: "1,864,963 MW active"; "about 749 GW" of storage against "552.7 GW", "the two are not reconciled"
(`reads/queues.md`, `site/app/queues/page.tsx` line 280); the map's 746,395 MW for three grids (item 6); and a line
that sends the reader to "the interconnection queue explorer", which the audit holds
(`site/app/queues/page.tsx` line 195). On a phone "all three charts are cut off on the right, at about 2012-2014".
"This page is in review" is printed on it.
Why: the headline (about 19 percent built, 71 percent withdrawn, 3.58 years) is good and I would use it; the
totals around it would make me check every one before I did.
Audit: C990-3, C990-5, C990-6. The totals and the grey link are not in a row I can see. **Mend before 4 January**
for the phone and the in-review words; the reconciling **can wait** if the page says in one line which total to
quote.

**18. Demos `/demos` (open today): films with no door to the tool, and one with no answer.**
The words: "Three tools, ten seconds each, recorded from the real pages"; the only action is "This demo alone";
"The datacenter clip shows radio buttons ... but no price paid"; a second battery frame shows "about USD 57.90 and
3.76" with nothing saying what changed (`reads/demos.md`).
Why: a film of a tool I cannot open is my definition of a demo with nothing behind it.
Audit: "Ready now", and it says the missing link is "wrong on the day they open"; no row. **Mend before
4 January**: the links on the day, and the datacenter film's price.

**19. "Decisions on this page" on nearly every tool: the workshop's ledger in the visitor's footer.**
The words: "Decisions on this page (each with the session that made it, and the ruling where one exists)"
(`reads/cost_of_power.md`); "Every choice, with the session that made it (17)" (`reads/deals.md`); "Decisions on
this page (each with its default and its source on hover)" on Queues, Storage, Demand and others. The worst single
case is on `/states`: "S.B. 6 was found but is withheld... robots file disallows /TLODOCS/... (session 5304)"
(`reads/states.md`).
Why: "session", "ruling" and "the owner" tell me a machine built this under one person's orders, which is fine,
but I should not learn it from a footer.
Audit: C990-20 for the States note. The "Decisions" line it calls "design" and gives no row. I would give it one.
**Mend before 4 January** for any line that names a session or a ruling; the rest **can wait**.

**20. Energy per AI query `/ai-energy`: the title promises one thing and the quotes are table scraps.**
The words: 23 rows and "only one is \"energy per query\" (OpenAI, 0.34 Wh)"; "0.24 Wh" and "0.10 Wh" both
"energy per prompt" for the same Gemini prompt; quotes such as "BERT V100x64 12,041.51 79 1507" and
"(p. the post (one page))"; a power of ten printed flat, so that ten to the minus four reads as "10 minus 4"
(`reads/ai_energy.md`).
Why: AI's power demand is my thesis, I would open this page, and a quote that is a row of a table copied whole
makes the careful sourcing around it look automatic.
Audit: C990-22. I agree. **Mend before 4 January** if it opens; it **can wait** if it does not.

## 3. Pages I would not open on 4 January though the audit calls them ready

- **Tour `/tour`** (ready with mends, C990-28). Three of its sixteen stops open pages the audit holds: stop 7 the
  Digest ("The weekday brief", paused), stop 9 `/events/elliott-2022` (80 "license needed") and stop 16
  `/conditions` (`site/lib/tour.ts` lines 60, 82 and 127). A guided path that walks a first visitor into three shut
  doors is worse than none. The audit's row is about the introduction only, as far as its line says.
- **Ask `/ask` and Ask ERCOT `/ask/ercot`**, unless the ceiling is raised for launch month: about 70 questions a
  day for everybody means most visitors on the day meet a refusal, and nobody has seen it answer since October.
- **Generators `/cost-of-power/seller`**, until its figures agree with each other (item 3).
- **Price board `/board`**, until ERCOT's rows are current: Home's every price links to it.
- **Data standard `/data/standard` and Data faults `/data/faults`**: the audit's own words are "A repository
  document drawn whole. Not yet read", with 52 and 40 file paths. A page nobody has read is not ready.
- **Privacy `/privacy`** has to open, but "Ready now ... Not yet read by a stranger" is not a verdict. It speaks of
  "that reviewer's questions on Ask and reports on Thesis Builder" and of a thesis "sent to a Claude model from
  Anthropic, on GitHub's servers" (`site/app/privacy/page.tsx` lines 76 and 98), for a tool that will be shut. A
  person should read it first.
- **The two explorer copies, `/explore/ercot-peak-premium` and `/explore/demand-growth`**: second copies of pages
  that open anyway. Two addresses for one answer is a thing to explain, not to launch.
- **Policy at its menu address `/policy`**: it opens on "license needed" and nothing else. Open the monitor's
  address or wait for C990-11.

**A page the audit holds back that could open.** None whole. One part: the tracker's ERCOT section, "8,927 MW
approved against 3,900 MW observed running" (`reads/datacenters.md`), is the most quotable datacenter fact I found
and is public. It could open on 4 January inside the large-load view, under a title that does not say "tracker".
I agree with holding Thesis Builder, Deals, Capital flows and Equities: shut is better than empty. But see item 1:
shut and advertised is the worst of the three.

## 4. What I would say about ERW to a colleague after ten minutes

"It is a real data project with honest sourcing, not a mock-up: the datacenter power-cost calculator, the queue
outcomes, the battery tables and a table of what utilities told the SEC about datacenter load are worth ten minutes
at a desk. But everything we would actually use it for, deals, the datacenter list, startups and the thesis tool,
is shut for licensing, and what is open reads like its builder's notebook, with table names, 'license needed' and
'in review' where the answer should be. Look again in a month, and until then do not quote a figure from it
without reading the footnote, because two of the headline ones flatter the asset."

## 5. What I could not judge without pictures

- Whether the menu on the day looks as I describe. I read the greyed "in review" entries from the code, not from a
  screen. The code also says every browser first receives a six-link menu (Grid, Datacenters, Ask, Research, Thesis
  Builder, About) and the full menu is drawn a moment later (`site/components/Nav.tsx` lines 36 to 39); I cannot
  see whether a visitor notices the change, or Thesis Builder in the first of the two.
- Every chart: the red paint on the Grid mix (C990-1), the squashed curtailment chart, the map itself and whether
  its datacenter diamonds are really drawn for a visitor (item 6 rests on one read's count and the page's words).
- How loud "license needed" is on a page: a grey footnote or the first thing the eye meets.
- The three films, which are the only pages open today. I have one read's description of frames.
- Anything on a phone. The reads agree that the newest years, the money columns and the menu fail at 390 px; I
  took that on trust, and an investor forwarded a link opens it on a phone first.
- A single company's page (`/companies/<id>`): no read exists, and it is the page I would land on from a search.
- Whether the figures quoted from reads are right as quoted (the footprint sums, the Terra-Gen and AES totals, the
  224,570 MW, the two seller figures). I checked words against the source where I name a file and line; I could not
  check a number drawn from data.
- What Ask and Thesis Builder do when they run. Nobody has seen either answer since the key shut.
- Speed. The audit's times are one laptop's; Supply at 9.4 s and Storage at 4.5 s would lose me, if they are real
  on the day.
