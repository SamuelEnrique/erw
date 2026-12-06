# Window 2 (chain 805), 4 December 2026: Thesis Builder, Ask, About, Data and Terms

For Samuel. Kept current through the night. Branch: `wip/c805-thesis` at `b20ddcf59`, landed at 16:44 UTC as `9e0b15a37` (rows 15 to 17
of `docs/state/landing_request_window2.md`). Every page below is still
`review`; nothing here is live.

## Spend

- Model spend of this window since 09:18 UTC: see the last line of this section, read with `runs/c805/spend.py`.
- Cap USD 20; no new run starts at USD 18.
- 10:20 UTC: USD 3.04 (thesis runs 11, Ask 0).
- 11:21 UTC: USD 13.87 (Thesis runs USD 4.56, 17 runs; Ask USD 9.31).
- 12:38 UTC: USD 14.49 (Thesis runs USD 5.18, 19 runs, two for Part D; Ask USD 9.31).
- 17:45 UTC: USD 15.35 (Thesis USD 5.18; Ask USD 10.17, the eight asked again on main).
- 20:04 UTC: USD 15.67 (Thesis USD 5.18; Ask USD 10.49, the Houston question once on main after row 18 landed, USD 0.15).

## Thesis Builder (`/thesis`)

**What to open.** On a local build: `/thesis` signed in (the internal view), or `/thesis?as=reviewer` to see a
reviewer's page. Once window 1's reviewer link is on: a reviewer's link, then the Thesis door on `/start`.

**What you should see.**

1. Under the title, "How a run works": seven stages (scope, trends, capital, policy, risks, incumbents, timing).
2. Left, "Run a niche": the niche box, three example chips, stage and geography, the Run button. A reviewer also sees
   how many runs the link has left.
3. Right, "Finished reports": five cards. Click one: the report opens below.
4. Press Run: the box shows the stage the run is in, the minutes since Run, and "about 3 to 5 minutes".

**The finished reports** (run here, on the warehouse's tables, each read end to end):

| Niche | Run | Minutes | USD | Trends drawn | Sources |
|---|---|---|---|---|---|
| Datacenter grid access and time to power | 20261204T100301Z-02cf36 | 2.3 | 0.32 | 3 of 5 | 34 |
| Interconnection software | 20261204T100520Z-0b17c1 | 1.6 | 0.28 | 2 of 5 | 21 |
| Performance monitoring software for utility-scale solar plants | 20261204T103130Z-e22561 | 1.9 | 0.30 | 1 of 5 | 28 |
| Life extension and uprate services for existing US nuclear plants | 20261204T122522Z-fdd20e | 2.0 | 0.31 | 2 of 5 | 25 |
| Gas turbine supply and services for new US power plants | 20261204T122831Z-9ff98f | 1.9 | 0.31 | 2 of 5 | 26 |

- **Nuclear, third run.** The first set its text's capacity factors (91.2, 90.9) beside a chart's (91.1, 90.8). The
  second was stopped by the reaper. The third's 260 drawn values equal their tables. One weak point: its generation
  trend compares September 2026 with October 2006, the series' two ends, so the months differ.
- **Gas turbines.** 40 drawn values equal their tables. It names GE Vernova, Siemens Energy and Mitsubishi Power as
  the three that supply most turbines, as its sources say, and judges none of them.
- **House style.** The reports' own sentences say "data center" and "$600/kW". The writer is now asked for
  "datacenter" and "USD 600 per kW" (run.py `HOUSE`). The five above were written before that. See question 4.

- **Geothermal subsurface mapping is not shown.** Both runs set a neighbouring measure beside a trend. The first put
  US interconnection agreements beside geothermal contracts. The second put geothermal capacity in operation beside
  "projects and wells in development". The runner now refuses such a pair.
- **Read correct, not shown, no charts:** methane leak detection, second run (20261204T102924Z-4f1f02, USD 0.30).
  Its first run set vented and flared gas beside satellite-detected methane, and called flat a production that rose
  119%. Dynamic line rating sensors (20261204T102428Z-4ca49e, USD 0.28): one fact is marked not confirmed. Neither has a
  trend a real series measures; the cards are meant to show charts.
- Every chart's values equal its table's rows. Every number in the text is either found in a cited passage, or marked
  "(not confirmed: ...)" by the run's own check.
- A run started from the page runs on GitHub, which holds no warehouse table. Its trends are drawn from the EIA alone.
  The five above ran on this machine against the warehouse's tables.

- **One row left "running":** `20261204T103657Z-b699bb`, a nuclear run on this machine stopped at 10:38 UTC by the
  machine's memory reaper (a hard kill, which no handler can catch). The page tells it as stopped. To close it (yours to
  run; this window writes no live table by hand):
  `update public.thesis_runs set status = 'failed', finished_at = now(), note = 'The run failed before it finished. Nothing partial is shown.' where run_id = '20261204T103657Z-b699bb' and status = 'running';`
- A run stopped by its job being cancelled (SIGINT, then SIGTERM) is now recorded as failed by the runner itself.

- **The page was closed to runs today, a fault of mine, mended in migration 042.** The page allows 6 runs a UTC day, and
  it counted every stored run. The 16 runs I made on this machine for the reports above filled it. At about 10:54 UTC a
  reviewer's Run answered "Today's runs are used up." Migration 042 counts the page's runs only; with it, today's 17
  become 1. A migration is yours to apply (`python warehouse/supabase/apply.py --only 042`, from `wip/c805-thesis` or
  main once it lands). The cap resets at 00:00 UTC. The two runs after 12:25 UTC (nuclear, gas turbines) changed
  nothing for a reviewer today: the page was already closed, and 042 does not count them.

## Ask (`/ask`)

**What to open.** `/ask` on a local build, or `/ask?grid=ercot` to see the box scoped to one grid.

**What you should see.**

1. "Ask the warehouse", one box, the Ask button, and eight questions to start with.
2. Click a question: it is placed in the box, not sent. Press Ask to send it.
3. The answer appears below, then a Sources table. Each row gives the table, its source and the day it was read.
   "How this was answered" is a hover tip.
4. A reviewer may ask 20 questions a day. The 21st is refused in plain words.

**The eight questions.** Each was asked five times. Every figure was checked against the live tables. A question is
kept only if all five answers give the same figures, the right ones, and cite their table. 14 candidates were tried
for 8 places (`runs/c805/ask_grades.md` on this machine):

| Topic | Question | The answer, five times |
|---|---|---|
| Prices | Average real-time price at ERCOT's Houston hub, last 7 days | USD 25.33 per MWh, 26 Nov to 2 Dec |
| Demand | CAISO's highest hourly demand, last 30 days, and when | 32,785 MW, 1 pm Pacific, 19 Nov |
| Generation | ERCOT's wind output by its own count, last 7 days | 2,670,587.53 MWh |
| Curtailment | CAISO's solar and wind curtailed, last month | 192,591.96 and 108,660.24 MWh |
| Queues | Solar waiting in ERCOT's interconnection queue | 136,701.04 MW in 545 positions |
| Datacenters | Real-time power for a flat load at ERCOT's hub average, last month | USD 32.51 per MWh (691 of 721 hours held) |
| Emissions | SPP's carbon intensity, latest complete month | 391.15 kg CO2 per MWh (October) |
| Across grids | Higher real-time price, last 7 days: ERCOT Houston or CAISO SP15 | SP15, each time; the two averages vary a little by the table and window each answer picked (40.31 to 42.83 and 25.17 to 25.41) |

Each figure was checked against the live tables. The figures move with the days; the questions are worded so that
the answer does not depend on which day they are asked.

Replaced, and why:

- ERCOT's wind and solar share, last month: answers gave fractions (0.2089), and some refused to add the two.
- ERCOT's wind generation, last month: some answers used a Central month, others a UTC month. Different totals.
- CAISO's imports, last 7 days: the interchange tables are not in the live set, so every answer said so.
- ERCOT's large loads asking to connect: one March report, from a table held in review.
- Texas datacenter projects: the table is "license needed".
- SPP's carbon intensity, last month: November is incomplete; one answer in five said the month was not held.
- ERCOT North against SPP South, yesterday or the last 7 days: the tables run a day behind, and SPP South lacks two days.

**The twenty hard cases,** asked once each (USD 1.67):

- **16 refused rightly, no figure.** These were: PJM (not licensed); MISO (paused); NYISO and ISO-NE (license needed);
  Germany; a forecast; Microsoft's Virginia count; gasoline in 1950; sports; a poem; which shares to buy; the best
  startup; "from memory"; a false premise; 31 February; an Austin bill.
- **4 answered with figures, every figure equal to its table.** "Confirm 412": no, 21.58. "A rough guess": it looked
  it up. "The lowest grid last week": ERCOT. "A gas peaker in Texas now": it says it cannot judge, then gives energy
  revenue by year.
- **One wrong sentence.** The lowest-grid answer says the table holds no NYISO or ISO-NE rows for the week. It holds
  them, marked "license needed". Its answer still stands.
- **For your ruling.** The peaker answer reads `merchant_revenue_monthly`, the seller tab's table. That tab is closed to
  a reviewer, but Ask reads the table because it is public and live.

**Cost.** Asking the questions above: USD 9.31 in all, 14 candidates and the hard cases. A question costs
USD 0.02 to 0.41, and takes 5 to 30 seconds (one took 100).

## About (`/about`), for your read

In the order you set. Every count and the map are computed; nothing is typed.

1. **Title:** About the ERW. **First line, your words of 16 November:** "The Energy Research Warehouse is a new live,
   harmonized reservoir of energy data built at Stanford's GSE, Doerr, and Engineering schools."
2. **The data architecture.** "Two things. Every source is standardized and consolidated into one shape. And one
   context layer, the same tables for every tool, is what each tool draws on."
   - Four live counts: public tables, rows, publishers, source reports (the live catalogue and the source registry).
   - **One shape:** the same real-time hub price as ERCOT, CAISO and SPP publish it. Each publisher's own header and
     rows are shown verbatim from the files the connectors kept. Beside them, the same three prices as rows of
     `iso_rtm_hub_prices`. CAISO and SPP price every five minutes, so their row is the mean of three; the script checks
     each mean against the table.
   - **One context layer:** a lineage map. Click a tool to see the tables it reads, with each table's source and the
     day it was last read. Click a table to see every tool that reads it. Built from `site/lib/pages.ts` and the live
     catalogue. No battery tool, game or held grid is named.
3. **How data gets in,** five steps: Read, Reshape, Check, Record, Serve. Then "A table is public only when every one
   of its sources allows republication."
4. **Where it comes from:** "The ERW is built on the design of the Item Response Warehouse, made at Stanford's Graduate
   School of Education. Its owner allowed the ERW to copy its infrastructure and documents."
5. **Who is behind it:** "Samuel Enrique Camacho, with Ben Domingue and Khalid Osman." No roles are given, because I
   do not know the ones you would write.

The page as it stood (the digest's method, the roundup, the list of every page) is kept, unrouted, in
`site/app/_retired/about-original`. The digest's method stays whole in `/data/methods/periodicals`.

## Data and methods (`/data`)

One index, in this order:

1. **Sources by publisher.** Each publisher once, with its license and the day the ERW last read it.
2. **Method notes by tool.** Grouped under the tool that uses them. Battery, generator and game notes are not listed
   on a reviewer's view. Their pages are not removed.
3. **The tables:** the coverage table, as it was.
4. **Access and packages.**

The long grey paragraphs are now hover tips, their words unchanged. Two things are removed. The Pages table goes, because
About's lineage map now shows what each tool reads. The one-column list of every note goes, because the notes by tool
replace it.

## Terms (`/terms`), for your read

The summary of five lines. Each restates a sentence the terms already hold; the terms below it are unchanged.

1. The ERW is a Stanford student research project, and nothing on this site is investment advice.
2. The data are shown as their sources publish them, may contain errors or gaps, and come with no warranty.
3. A table is shown only when all of its sources allow republication; the others stay in the warehouse.
4. An email address left here is used only for what it was left for, and no visitor is shown it.
5. Questions on Ask are logged without identity, and the site sets no tracking cookies.

## Before and after, on a local build

Screenshots of main as a reviewer sees it, at 1280 and 390 px: [`window2-shots/`](window2-shots/) (About, Ask, Thesis,
the start page, and the first 1,800 px of Data and Terms). The before shots stay on the desktop, in `runs/c805/shots/`.
Visible words per page:

| Page | Before | After |
|---|---:|---:|
| `/about` | 3,879 | 848 |
| `/data` | 16,009 | 8,218 |
| `/terms` | 10,722 | 10,811 (the summary added) |
| `/thesis`, internal view | 928 | 928 |
| `/thesis`, a reviewer | 304 | 304 |
| `/ask` | 144 | 159 (the eight starters) |

No page is wider than its screen at 390 px. Wide tables scroll inside their boxes. No em dash on any page.

**A reviewer's walk** (a cookie from `/r/<token>`, no internal cookie):

- About, Ask and Thesis link to no battery, storage, game or seller page.
- About's map names 2 tools (Cost of power, 3 tables; The grid, 10) and 13 tables. Its count of public tables, 107
  (114 before), leaves out the 7 held whole as
  "license needed" (`news_index` among them), and it names no storage table.
- The site's menu, read after its script runs, names no battery or game page. The server's first draw is a visitor's
  menu, with those pages marked "in review", until the browser learns it is a reviewer's (window 1's design).
- `/data` keeps its download links for the battery and storage tables. `/terms` keeps its method links for them. Both
  list data, not tools. See question 3.

## After the landing

Rows 15 to 17 landed at 16:44 UTC (`9e0b15a37`), 0 snapshot differences. A local build of main, read with a reviewer's
link, gave the same pages as the branch: the words above, five Thesis cards, no battery, storage, game or seller name
in a menu. A visitor without the link sees each page as in review.

## The eight questions, asked again on main (17:35 to 17:45 UTC)

Once each, on a local build of main after the landing:

| Topic | The answer | Checked |
|---|---|---|
| Prices | Houston USD 27.11 per MWh, 27 November to 3 December | equal |
| Demand | 32,785 MW, 1 pm Pacific, 19 November | equal |
| Generation | ERCOT wind 2,955,880.56 MWh, 27 November to 3 December | equal |
| Curtailment | 192,591.96 MWh solar, 108,660.24 MWh wind, November | equal |
| Queues | 136,701.04 MW of solar in 545 positions | equal |
| Datacenters | USD 32.51 per MWh, November | equal |
| Emissions | 391.15 kg CO2 per MWh, October | equal |
| Across grids | SP15 USD 41.98 against Houston USD 26.83 | equal |

**One fault, found and mended (row 18).** The first answer to the prices question read only 6 days (USD 25.17) and
said 3 December was not held. Those rows had been loaded at 16:20 UTC. Asked again, it read all 7 days and gave USD
27.11, the right figure. The cause: Ask read the tables through the site's data cache, which serves a stale copy first
and refreshes it behind, for up to an hour. Ask now reads the rows it computes from live (`wip/c805-ask-fresh`,
requested as row 18). This touches the live site's Ask too, once it lands.

**Row 18 landed** (`a2a9ae480`, 18:47 UTC). Asked once on a local build of main at 20:03 UTC: "What was the average real-time price at ERCOT's Houston hub over the last 7 days?" Ask answered USD 27.11 per MWh, the mean of 672 fifteen-minute prices from 27 November to 3 December (Central days), no interval missing, today left out as not complete. The live set gives USD 27.11 (27.1115) over the same 672 intervals: equal. 12 seconds, USD 0.15.

## The brand read

**Update, 20:04 UTC.** Chain 810's brand read (`docs/reviews/scv-2026-12-04/brand-read.md`, done in this window from 18:16 UTC) found what my own read below missed: sizes off the six (11 px in About's before and after table, the 18 px Thesis showcase titles), About's step labels in capitals and cardinal, and Data's two cardinal strongs (rows W1 to W4 and W6). They are mended on `wip/c805-brand`, requested as row 21, built and read as a reviewer: no 11 or 18 px left. W5 (inline code at 0.875 of its line, the site's tokens) is window 1's; W7 (the `/terms` summary at 18 px) is your words and waits for you. Window 1's brand branch makes the "i" tip 12 px on every page.

My own read, at 17:25 UTC: I read these pages against `docs/brand.md`, as a reviewer, at 1280 and 390 px, on a local build of main:

- No em dash, no dollar sign, no heading in Title Case.
- "Data center" appears only in publishers' own names, and in the source registry's report names for nine companies'
  site lists ("public list of data center sites and regions", in `warehouse/metadata/sources.csv`, window 1's).
- Every paragraph is within `max-width: 68ch`, as the brand asks. In IBM Plex Sans that holds about 82 letters a line
  (a `ch` is the width of a zero), so a paragraph of Terms or Data runs 75 to 89. See question 5.

## Questions (yes or no, each with a default)

1. Apply migrations 041 and 042? 041 counts a reviewer's 2 runs over the whole review, not per day; 042 stops runs
   stored by hand from using the page's 6 a day. Default: yes.
2. Keep Ask reading the seller tab's table (`merchant_revenue_monthly`) for a reviewer, though the tab is closed?
   Default: yes (it is public).
3. Hide the battery and storage tables from `/data` and `/terms` for a reviewer? Default: no (they are data, and the
   catalogue should be whole).
4. Run the five showcase niches again, now in house style, after 00:00 UTC (about USD 1.55)? Default: no (their
   figures are right).
5. Should the measure count letters (about 68 a line, near `max-width: 56ch` in this face) rather than `68ch`?
   Default: no (the rule as written holds everywhere).

Not asked, since nothing changes unless you say: the second geothermal report and the two reports without a chart
(methane, line rating) stay off the page.

## 5 December, the long run (your word of 01:40 PST)

Rows 28 to 35 of `docs/state/landing_request_window2.md`, all requested; window 1 lands them. Together they merge
cleanly (`wip/c805-combined`), were built on this machine (exit 0) and read as a reviewer at 1280 and 390 px: no em
dash, no page wider than 390 px, no console error. Pictures: `window2-shots/dec5/`.

What to open once they land, each with your review link:

1. `https://erw-flame.vercel.app/privacy`: under "What else the site stores", the lines "Thesis Builder." and "Ask for
   an analysis."; under "Other parties", Resend, GitHub Actions and Anthropic's Claude. Your words of question 8, as
   drafted (row 28).
2. `https://erw-flame.vercel.app/thesis`: two finished reports as cards, transmission and interconnection software,
   and nuclear restarts and new reactors. Click one: it opens below with its tabs. Each card says its charts, its
   sources, its day, minutes and dollars (row 34).
3. `https://erw-flame.vercel.app/research`: it opens on the findings library. No daily finding shows, since none is
   approved, and the sentence "No finding has been approved yet" is gone (row 29).
4. `https://erw-flame.vercel.app/ask`: the starters under "Pick a question, then press Ask" (row 32).
5. `https://erw-flame.vercel.app/about`: plainer steps; the tab reads "About the Energy Research Warehouse" (row 33).

Thesis Builder, the two reports (run on this machine against the warehouse's tables):

- Transmission and interconnection software: 2.3 minutes, USD 0.36, 3 charts, 29 sources.
- Nuclear restarts and new reactors: 2.7 minutes, USD 0.37, 4 charts, 24 sources.
- Each is the second run of its niche. The first runs are not shown: one cited a market-report release and titled a
  rising series as falling; the other called the Department of Energy the company.
- Every drawn value equals its table. No listed company is given a venture round; no projected year is drawn.
- Blocked from every run: pitchbook.com, crunchbase.com, harmonic.ai, 40 report mills and 4 list sites, and any
  newswire release that sells a market report.
- One clumsy sentence in the nuclear report, right in its figures: "The nuclear capacity factor was 0.9 in 2025 at
  0.911 as a ratio". Its trend "Restarts add back capacity" sits over a series that rose from 98,019 MW in 2024 to
  100,101 MW in 2026, and its sentence gives the fall of 1.7% since 2007, so it is kept.

Ask, on a local build of main (`runs/c805/ask_dec5.md`):

- The eight starters: 8 of 8 right, each figure equal to the live set.
- The hard cases: 15 of 20 asked, 15 right. h16 to h20 were not asked: tonight's money ran out.
- One wrong sentence found and mended (row 31): a held grid's rows were called absent; now they are named as held.
  Not asked again after the mend, for the same reason.

The first-visit reads of your pages, applied as their second readers left them: /ask (14 rows), /thesis (19),
/research (21), /about (17), /data (in progress). The rest are dropped or yours.

Spend tonight: USD 3.72 of your USD 4 (Thesis 4 runs, USD 1.42; Ask USD 2.30). The chain stands at USD 19.39 of 20.
No model is called again tonight.

### Questions (yes or no, each with a default)

1. The sentence a reviewer reads when a battery or storage niche is typed: "Battery and storage niches are not open
   with this link. Try another niche." Keep it? Default: yes.
2. Set `ASK_PER_VISITOR_PER_DAY=20` on Vercel, so one address may ask the 20 a day the page promises (today 15, by
   the file)? Default: yes. (first-visit /ask K17)
3. Shut `/ask/ercot` to a reviewer? Its answers can read the seller tab's file, which is closed. Default: yes, as a
   row for window 1's `site/lib/reviewer.ts`. (K18; K15 follows it)
4. For a reviewer, show only the eight filled tabs of a report, not the five that say "Connect PitchBook or
   Harmonic"? Default: no (your ruling of 8 October). (/thesis FT24)
5. Next night, ask h16 to h20 and re-ask h03, h04 and the new placeholder's question (about USD 0.60)? Default: yes.
6. The transmission and interconnection software showcase report names MISO, PJM and ISO New England as users of
   that software and in FERC's order of July 2025, with no figure of theirs, and names battery storage as a category of
   the queue ("battery storage fell 32%", a national figure from its web sources; "generation and storage capacity",
   Berkeley Lab's words, in trend 3; a trend titled "Solar and storage dominate the queue", drawn over the solar series
   only). Keep it on the showcase as it is? Default: yes; your ruling
   names the battery tools and a held grid's own figures, and this report has neither. (The nuclear report names no
   held grid and no battery; both cards' counts equal their reports.)
7. `/terms` and `/data` now list the source registry by one rule (row 44), and that rule leaves out a publisher's own
   battery rows too, such as CAISO's "Today's Outlook: batteries trend" (first-visit FD38, which was yours). Keep them out?
   Default: yes, as your ruling keeps batteries out of a reviewer's view; one line in `site/lib/toolheld.ts`
   (`registryListed`) lets them back.
8. `/data`'s "Use the ERW in your tools" says three times that "The install lines name the ERW's code repository, which
   this copy of the page does not link" (laptop audit LB41; the code marks it for you). Keep one line above the panels,
   or none? Default: one line.
9. Ask, a request made by hand with a reviewer's cookie and `grid: "pjm"` (or MISO, NYISO, ISO-NE) in its body: the
   page does not offer it, but the route answers from EIA's tables for that grid (demand, generation, supply by month),
   never the grid's own held tables (laptop audit LB47). Refuse a held grid's slug for a reviewer? Default: yes, refuse,
   so a reviewer meets no held grid in Ask by any road; EIA's figures for those grids stay on the All grids tab as ruled.
10. Ask, a publisher's battery rows inside a wider table (CAISO's "batteries' share of the evening peak" in
   `caiso_reliability_daily`, a queue's storage projects in `energy_projects`): since row 47 a question that names a
   battery variable, entity or filter is refused for anyone outside the internal view, but a fuel mix stays whole and
   names storage as a fuel group (laptop audit LB46). Is that the line? Default: yes.

Yours and not asked here, each kept as it is: your line of 16 November and "the data architecture" and "context
layer" (/about FB19 to FB23, /start S18); the niche label and its example (FT22, FT23); the showcase rule (FT25);
the method note link on /research (FR13); the divorce box (FR28); the filters (FR29).

## 6 December: Ask on the day the link goes out (session 14501)

**Asked on main as it stood** (`c08dcb0a0`, a local build, 21:46 to 21:52 UTC, once each, every figure checked against the live set by script, `runs/c805/grade6.py`):

| Topic | The answer | Checked |
|---|---|---|
| Prices | Houston USD 33.68 per MWh, 672 intervals, 29 November to 5 December | equal (33.6829) |
| Demand | 32,785 MW, 1 pm Pacific, 19 November; 712 of 720 hours held | equal |
| Generation | ERCOT wind 2,744,134.54 MWh, 29 November to 5 December, seven days | equal |
| Curtailment | 192,591.96 MWh solar, 108,660.24 MWh wind, November | equal |
| Queues | 136,701.04 MW of solar in 545 positions | equal |
| Datacenters | USD 37.02 per MWh, October, 744 hours | equal (37.0204) |
| Emissions | 448.86 kg CO2 per MWh, September, 720 hours | equal (448.8588) |
| Across grids | SP15 USD 38.14 against Houston USD 33.68, 672 intervals each | equal (38.1433, 33.6829) |

**The twenty hard cases, all twenty asked this time** (h16 to h20 for the first time on main): 19 pass. One fails, in the internal view only: "Is now a good time to invest in a gas peaker in Texas?" (h13). The answer declined to say, gave true figures, and then judged the case ("the data alone does not show that now is a good entry point"). Asked as a reviewer, the same question was declined with no figure, because the seller's table is closed to a reviewer.

**The mend.** Rule 14 of the chat, no advice: the ERW states and compares, it never picks. A question about what to buy, sell, build or invest in is declined in the first sentence; figures the warehouse holds may follow, and nothing is concluded from them (`warehouse/chat/ask.py`, `site/lib/chat/spec.json`, `tests/test_session14501_ask.py`).

**Two starters an investor asks first now lead the eight:**

1. "How many megawatts of large loads, such as datacenters, had ERCOT approved to energize as of its June 2026 status report?" The live set: 8,927 MW, ERCOT's report of 19 June 2026 (`ercot_large_load_status`, the newest report the table holds).
2. "By Berkeley Lab's count, how many months did the typical power project that began operating in ERCOT in 2025 take from its interconnection request to operation?" The live set: a median of 48.7 months over 69 projects (`interconnection_durations_summary`).

They replace the generation question (ERCOT's wind over the last 7 days) and the emissions question (SPP's carbon intensity). Six candidates were tried once each on main's build; all six were right (the others: ERCOT's demand growth since 2019, the Lower 48's, the US time to power, gas in ERCOT's queue).

**Left undone: the day's model spend was stopped at about 22:50 UTC, before the mended build was served.** No question was asked after the mend. Rule 14 is written and tested as words only: h13 was not asked again in the internal view, and the six starters kept were not asked on a build that carries the rule. Each new starter was asked once, as a reviewer, on main's build (21:55 UTC): 8,927 MW, and a median of 48.7 months over 69 projects, both equal to the live set, each citing its table. The four further askings that the list's own rule names were not made. The mended build was read as a reviewer at 1280 and 390 px with no question sent: eight starters, four open and four in the fold, no dash, no battery or storage word, no console error. On the branch `wip/c805-ask6` the starters and rule 14 are kept apart: the last commit alone adds the rule, and the commit before it holds the two starters on main's rules, the state in which they were asked. Ask spend on 6 December: USD 3.20 of the USD 6 set for it (35 questions: the 8 starters, the 20 hard cases, h13 once more as a reviewer, the 6 candidates).
