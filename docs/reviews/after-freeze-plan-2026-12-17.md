# After the freeze: the plan for 21 December

Chain 945, 17 December 2026. Internal. Reading time: about five minutes.

**What this is.** Until the end of 20 December (UTC), the pages a reviewer opens do not change. Chains wrote down 15 changes that had to wait (AF1 to AF15, in `docs/state/after_freeze.md` on chain 900's branch). This page puts them in order. I checked each against main today.

**Where things stand**
- **14 changes are still to make.** AF9 (the page number in the curtailment note) is already on main.
- **Two need your yes first:** AF7 (the reuse line) and AF8 (the cheaper planner). Both can wait for January.
- **Two rest on a decision already made for you:** AF14, and the group AF10, AF11, AF13 and AF15. If you say nothing, they go in as below.
- The rest can go in on 21 December without you.

## What needs a word from you

The numbers are those of the rulings page (`rulings-2026-12-17.md`).

| Change | The question | If you say nothing |
|---|---|---|
| **AF7**: a line under each finding saying it may be reused and how to credit it | This is a public promise, so the words should be yours (Part 1, number 4) | It waits |
| **AF8**: make Ask's planner cheaper | Measuring it costs model calls, and the key is shut until 1 January (Part 1, number 3) | It waits |
| **AF14**: the note on how Research was tested | The text names the battery model, which a reviewer may not see (Part 2, number 16) | It goes in without those lines |
| **AF10, 11, 13, 15**: the note on how long large power users wait | Which Alberta figure leads (Part 2, numbers 2 to 5) | It goes in, led by the requests that do not cut load |

## The order for 21 December

### Step 0. Before anything
- Update from main, and check that nobody has started a new freeze (`python scripts/freeze.py status`). That script knows only about the freeze file, so also read the running chains' own rules.
- Take the "before" snapshot of the live pages. Take the "after" one when the deploy is done, and list every difference.
- Do not deploy between 14:00 and 16:15 UTC, the hours chain 840 keeps clear.

### Step 1. Chart labels that overlap (AF4)
- **Changes:** long lists of labels under a chart are thinned so they can be read. No figure changes.
- **Page:** three of the ten charts on `/internal/research`. The same code draws the finding cards on `/research`.
- **Check:** pictures of both pages at 1280 and 390 pixels wide. The tests that cover it are 174, 181, 182, 238 and 318.
- **Depends on:** nothing. It goes first because other pages use the same chart code.

### Step 2. The Thesis Builder page, four changes in one landing (AF1, AF2, AF3, AF6)
- **AF1, the list of finished reports.** Three old reports leave the internal list. None reached 7 of 10. A reviewer already sees none of them.
- **AF2, the table of runs.** The company count is read from the report itself, and the empty PitchBook column goes. On 10 December 55 of 70 rows said "Companies 0" and "PitchBook pending".
- **AF3, the line under a chart.** It names the license of the data as well. Reports made before the tool recorded licenses will not show one.
- **AF6, "not disclosed" beside a company.** A subsidiary or a listed company gets an empty cell. Today the words suggest a secret funding round.
- **Page:** `/thesis`, and the reports it opens. The report list is also read by `/start`.
- **Check:** open one old and one new report. Run the tests that name these files: 12405, 13501, 14100, 14500, 14502 and 16002.
- **Depends on:** each other, since they share files. Do them on one branch.
- **Not needed any more:** hiding the "Stage" badge. Chain 930's change C90 takes out the empty line it showed.

### Step 3. The Thesis Builder's two method notes (AF12)
- **Changes:** 30 lines that explain the list of the year's events and the check that a topic fits.
- **Page:** `/data/methods/thesis` and `/data/methods/thesis_builder`.
- **Check:** tests 142, 147, 150, 158, 160 and 175, and the page itself.
- **Take care:** the command in the row now prints nothing, because that commit has since joined main without these lines. Use `git diff origin/main f62fded6d -- docs/methods/thesis.md docs/methods/thesis_builder.md`. It gave 4 and 26 added lines today.
- **Depends on:** nothing, but read it beside step 2, so that the note and the page say the same thing.

### Step 4. Ask stops grading claims (AF5)
- **Changes:** one rule for Ask's answers. It gives the figures and says whether they bear a claim out, with no word like "conservative" or "modest".
- **Page:** `/ask`, every answer that checks a claim.
- **Check:** the Ask tests now. Whether answers follow the rule can only be seen after 1 January, because it takes model calls.
- **Depends on:** nothing. If AF8 is agreed, make that change after this one: both edit the same folder, and the saving must be measured on the final rules.

### Step 5. The note on testing Research (AF14)
- **Changes:** 82 lines on how typed questions were tested, in one prepared file. It still fits main's copy today.
- **Page:** `/data/methods/research_typed_questions`.
- **Check:** test 15210, then search the page for the battery model by name.
- **Depends on:** taking the battery model's lines out first. Later paragraphs wait in a second file (`docs/state/c910/af14_held_c910_22_on.md`); add them in the same landing.

### Step 6. The note on large power users' waits (AF10, AF11, AF13, AF15)
- **Changes:** adds ERCOT's approved totals over time and the size of its first batch, a section on Ontario, and the new Alberta count.
- **Page:** `/data/methods/large_load_waits`.
- **How:** copy one prepared file over the note (`runs/c900/large_load_waits_c900_proposed.md`). Today it adds 75 lines and takes none away.
- **Check:** tests 155, 160, 165 and 17070. Before copying, confirm that main's note has not changed since 11 December, or the copy would undo the change.
- **Depends on:** one edit first. The prepared file was written before the Alberta decision, so its Alberta lines must be changed to lead with the requests that do not cut load. The four rows go in together, never one at a time.

### Later, in January
- **AF7**, the reuse line, when you have given the words. Page: the finding cards on `/research`.
- **AF8**, the cheaper planner. Measure it first, then change it. On 10 December a question cost 10 cents on average.

## If there is time for only one thing
Do step 2. It fixes what a reviewer opening the Thesis Builder sees first: empty counts and a "pending" column.
