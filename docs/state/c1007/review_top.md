# New words for every page a visitor will see

For Samuel. Chain 1007, 25 December 2026. Internal. Only words are offered here: no file of the site was changed and nothing was landed.

**In short.** {{PAGES}} pages have a new title, one sentence with one real figure, one thing to try first, plain labels and plain error messages. {{READERS}} fresh readers, each alone and shown only the new words, were asked
what a page is for and whether they would click. On the last reading of each page, {{LASTCLICKS}} of {{LASTREADERS}} would. Today's words stand beside the new ones: put yes or no in the last column.

**How to mark it.** "Yes to all but 3.2, 7 and W4" is enough. A bare number is the whole page. Each page has at most five rows here; its labels, buttons and messages ({{LABELS}} in all) are behind the link in its last row, numbered the
same way. Unmarked means no: nothing goes up without your word.

**If you have ten minutes,** read the ten questions and the five pages under them. **The films' words need not wait for 4 January:** those four pages are public today.

## What needs your word

Each is a word you chose yourself, or a rule of yours the new words bend. My default stands beside it.

| No. | The question | Why it is asked | Default |
|---|---|---|---|
| Q1 | "license needed" becomes "not shown without its publisher's permission"? | Your standard's words, on almost every page. Readers asked whose license, theirs or ours; two took it for a paywall. "We need a license" was tried next, and an investor read it as a legal fault of ours. The new words match the next row's. | Yes |
| Q2 | MISO's "paused while terms are reviewed" becomes "not shown while we review MISO's terms"? | Your words in `docs/voice.md`. Three readers asked what is paused, and whose terms. | Yes |
| Q3 | Home's title: "US energy in numbers you can check"? | You chose "The live, citable record of the US energy system" on 18 October. It stays, whole, as the site's one-line description. | Yes |
| Q4 | Two names in the menu: "Power prices" for Prices, "Power plants" for Generators? | "Prices" stands beside "Price board" and reads as the same page. To most people a generator is a machine for a power cut. | Yes to both |
| Q5 | Dates as "22 December 2026" in a sentence, not 2026-12-22? | `docs/voice.md` asks for the short form. In a sentence a reader stops at it; in tables it stays. | Yes |
| Q6 | "Ask ERCOT" becomes "Ask about Texas"? | ERCOT is a company that is not ours, and the button promises that it will answer. | Yes |
| Q7 | The box "Assumptions" becomes "Your battery", "Your datacenter"? | Your ruling of 15 October named the box. The fold inside it took the same name, so two things are called one. | Yes, for the fold only |
| Q8 | The menu group "Games" becomes "Learn"? | Your name of 12 October. Nine of the first twelve readers of the home page and the menu stopped at it: "I would never open Games at work, so I would miss the ten-minute tour, which is the part I need." | It stays until you say |
| Q9 | May a visitor quote any figure and reprint any chart, naming us and the publisher? | You said so on 22 December for the findings only. On Terms it is the first thing readers look for, and the page does not say. | The page stays silent until you say |
| Q10 | Does the battery game keep 15 February 2021 as a day to play? | It is the first day of the Texas blackouts, in which people died. The storm has its own page. | Take it out of the game |

## Before 4 January: words do not mend a number

Another window reads every number of these pages: `docs/reviews/review-2026-12-25-numbers.md` on `wip/c1003-numbers`. By that review, as of 23:42 UTC, **nine of the pages below should not open as they stand:** Power plants' earnings (`/cost-of-power/seller`),
the network page, California's grid page, `/supply`, `/forecast`, `/curtailment/where-when`, `/conditions`, `/policy` and California's heat of 2020. No `/grid` page opens before its row C1003-65 is mended. No figure that review calls wrong stands in a new sentence here. The words are ready for the day the numbers are.

## What words cannot mend

The new labels say what is so today. These want code, and each is written under its page as well.

- **A plus sign that means two things.** The price board takes real-time from day-ahead in one table and the reverse in the next; every hub's page does the reverse. One order, everywhere.
- **Peak days in California** are six a week in one table of the price board and five in another.
- **One price, two changes in a year:** 52 weeks back on Supply, 365 days or more on the price board.
- **Times in UTC** on pages that a Texan reads. The place's own time would do more than any word here.
- **The button "Show"** stands beside lists that act by themselves. Readers waited for it. Hide it when scripts run.
- **Names of our own tables** still come out of the code in some answers of Ask, under the studies and in the list of data faults, where nine entries also name your approvals.
- **"Public" counts too much.** `/data` and `/about` print 616 public tables with 178,828,531 rows. By the site's own license record, 59 of them (5,267,461 rows) are not settled, 50 of those marked "license needed". Free without question: 557 tables, 173,561,070 rows.
- **The footer** says every number on the site is read from the ERW's tables. Some are typed into the pages (row C1003-118). The new footer says what is true.
- **The tour's seventh stop** sends a visitor to the Digest, which stays shut on 4 January. It must leave the tour that day.

## Landing them is its own job

- **Tests hold 718 of today's words, on 77 pages.** `docs/state/c1007/held_words.py` lists each with its test. Change the test in the same commit.
- **One phrase is a switch.** A page that says "sent or stored" is not counted (`site/lib/usage.ts:45`). The new words keep it wherever it stands today.
- **Terms and Privacy** print the day they last changed. New words there move that day.
- **The definitions belong in one file** the pages read, or the next page will write its own again.

## What the readers taught

- **The sentence under the title decides it.** Of the {{READERS}} changes they asked for, {{FIRSTLINE}} were to that sentence. So each page has one figure there, with its day.
- **The investor is the hardest to win:** {{NOPARTNER}} of the {{NOS}} who would not click. Two reasons come back: a figure that does not say what it is worth to anyone, and a first step that is a chore (look up a word, download a file, do a problem set).
- **"Why?" follows nearly every figure.** Where our data cannot say, the page now says so in one line.
