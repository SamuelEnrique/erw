# New words for every page a visitor will see

For Samuel. Chain 1007, 25 December 2026. Internal. Only words are offered here: no file of the site was changed and nothing was landed.

**In short.** {{PAGES}} pages have a new title, one sentence with one real figure (all but {{NOFIGURE}}, which have none to give), one thing to try first, plain labels and plain error messages. Today's words stand beside the new ones: put yes or no in the last column.

**Who read them.** {{READERS}} readings by an AI model, each told to be one person: a venture partner, a graduate student of history or a grid engineer. Each worked alone and saw only the new words. They were asked what the page is for and whether they would click.
On the last reading of each page, {{LASTCLICKS}} of {{LASTREADERS}} would. None of them is a person: show the first five pages to three strangers before 4 January.

**How to mark it.** "Yes to all but Q8, 3.2, 7 and W4" is enough. Q is a question, 3.2 is row 2 of page 3, 7 is the whole of page 7, W is a word and D a definition. Each page has at most five rows here; its labels, buttons and messages ({{LABELS}} in all) are behind the link
in its last row, numbered the same way. Unmarked means no: nothing goes up without your word.

**If you have ten minutes,** read the eleven questions and the five pages under them. **The films' words need not wait for 4 January:** those four pages are public today. Only the line under each of three films waits, for the film to be recorded again.

## What needs your word

Each is a word you chose yourself, or a rule of yours the new words bend.

| No. | The question | Why it is asked | My advice | Yes or no |
|---|---|---|---|---|
| Q1 | "license needed" becomes "not shown without its publisher's permission"? | Your standard's words, on almost every page. Readers asked whose license, theirs or ours, and two took it for a paywall. "We need a license" was tried next, and the investor read it as a legal fault of ours. | Yes | |
| Q2 | MISO's "paused while terms are reviewed" becomes "not shown while we review MISO's terms"? | Your words in `docs/voice.md`. Readers asked what is paused, and whose terms. | Yes | |
| Q3 | Home's title becomes "US energy in numbers you can check"? | You chose "The live, citable record of the US energy system" on 18 October. It would stay as the site's one-line description. | Yes | |
| Q4 | That one-line description loses "live" and "the record"? | All nine readers of the menu and the site's description stopped there: "live" was heard as seconds old, "the record" taken for EIA's. The offer: "US energy in numbers, updated every day, each with its source". | Yes | |
| Q5 | Dates as "22 December 2026" in a sentence, not 2026-12-22? | `docs/voice.md` asks for the short form. In a sentence a reader stops at it; in tables it stays. | Yes | |
| Q6 | Three names change: "Power prices" for Prices, "Power plants" for Generators, "Ask about Texas" for Ask ERCOT? | "Prices" stands beside "Price board" and reads as the same page. To most people a generator is a machine for a power cut. ERCOT is a company that is not ours, and the button promises that it will answer. | Yes to all three | |
| Q7 | The box keeps the name "Assumptions", and only the part that opens inside it is renamed ("Your battery", "Your datacenter")? | Your ruling of 15 October named the box. The part inside took the same name, so two things are called one. | Yes | |
| Q8 | The menu group "Games" becomes "Learn"? | Your name of 12 October. Nine of the first twelve readers of the home page and the menu stopped at it: "I would never open Games at work, so I would miss the ten-minute tour, which is the part I need." | Yes | |
| Q9 | The Terms page says that a visitor may quote a figure or reprint a chart, naming us and the publisher? | You said so on 22 December for the findings only. On Terms it is the first thing readers look for, and the page does not say. | Yes, for the 557 tables whose license is settled | |
| Q10 | 15 February 2021 leaves the battery game? | It is the first day of the Texas blackouts, in which people died. The storm has its own page. | Yes | |
| Q11 | About keeps your sentence with "live, harmonized reservoir" and "GSE"? | All six readers stopped at the warehouse that is also a reservoir, and four at GSE, which is what Fannie Mae is. A plainer one stands under that page, for the day you want it. | Your sentence, your call | |

## Before 4 January: words do not mend a number

Another window reads every number of these pages: `docs/reviews/review-2026-12-25-numbers.md` on `wip/c1003-numbers`. As of 23:42 UTC on 25 December it says that **nine of the pages below should not open as they stand**, nor any `/grid` page until its row C1003-65 is mended. The nine: what a power plant could earn (`/cost-of-power/seller`),
the network page, California's grid page, `/supply`, `/forecast`, `/curtailment/where-when`, `/conditions`, `/policy` and California's heat of 2020. No figure that review calls wrong stands in a new sentence here.

## What words cannot mend

Most new labels are true today. Where code must change first, the page says "Code first". The faults that stand on more than one page:

- **A plus sign that means two things.** The price board takes real-time from day-ahead in one table and the reverse in the next; every hub's page does the reverse. One order, everywhere.
- **Peak days in California** are six a week in one table of the price board and five in another.
- **One price, two changes in a year:** 52 weeks back on Supply, 365 days or more on the price board.
- **Times in UTC** on pages that a Texan reads. The place's own time would do more than any word here.
- **The button "Show"** stands beside lists that act by themselves. Readers waited for it. Hide it when scripts run.
- **Names of our own tables** still come out of the code in some answers of Ask, under the studies and in the list of data faults, where nine entries also name your approvals.
- **"Public" counts too much.** `/data` and `/about` print 616 public tables with 178,828,531 rows. By the site's own license record, 59 of them (5,267,461 rows) are not settled, 50 of those marked "license needed". Settled: 557 tables, 173,561,070 rows.
- **The footer** says every number on the site is read from the ERW's tables. Some are typed into the pages (row C1003-118). The new footer says what is true.
- **The tour's seventh stop** sends a visitor to the Digest, which stays shut on 4 January. It must leave the tour that day.

## Landing them is its own job

- **Tests hold 718 of today's words, on 77 pages.** `docs/state/c1007/held_words.py` lists each with its test. Change the test in the same commit.
- **Three phrases are a switch:** "sent or stored", "never sent" and "nothing is uploaded" (`site/lib/usage.ts:45`). On a page that carries one, only the visit is counted. The new words keep the phrase wherever it stands today.
- **Terms and Privacy** print the day they last changed. New words there move that day.
- **The definitions belong in one file** the pages read, or the next page will write its own again.

## What the readers taught

- **Half of what they asked for was one sentence.** Of {{READERS}} changes, {{FIRSTLINE}} were to the line under the title. So each page has one figure there, with its day.
- **The investor is the hardest to win:** {{NOPARTNER}} of the {{NOS}} times a reader would not click. Two reasons come back: a figure that does not say what it is worth to anyone, and a first step that is a chore (look up a word, download a file, do a problem set).
- **"Why?" follows nearly every figure.** Where our data cannot say, the new words say so in one line.

## What was not done

- **The last readings were stopped part way, on your word, to save the allowance.** Rounds 12 to 14 were to give 126 answers and gave 51; 50 of them would click. What they call wrong is kept (`docs/state/c1007/readers/round12.json` to `round14.json`) and not worked in, but for one sentence of the battery film. It touches 18 pages: `demo_battery`, `explore_peak_premium`, `forecast`, `grid_clean`, `grid_mix`, `map_resources`, `prices_compare`, `prices_ercot`, `prices_hub`, `storage_places`, `ask`, `event_caiso_2020`, `event_caiso_2022`, `event_elliott`, `event_uri`, `policy`, `ai_energy`, `play_ev`. For these the table at the end may count fewer than three readers.
- **The numbers review was last read at 23:42 UTC on 25 December.** Rows after C1003-181 are not looked at here.
- **No page was seen.** The labels were read from the code; nothing was built and no browser was opened. Where a label sits on the page is as the code says.
- **{{CHANGEDTOP}} pages changed at the top after their last readers.** The last table of this page names them. One page has had no reader at all: "What a datacenter pays: every grid on one page" (`cost_of_power_allgrids`).
- **Eleven sorts of page have no words here,** because they stay shut on 4 January: Thesis Builder, Deals, Equities, Contracts, Shoulder, Digest, Roundup, Email, the method notes, Licenses and the Data standard. Research, Datacenters, Ask and About wait for your word and are written.
