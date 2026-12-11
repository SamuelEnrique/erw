# The research editor: what a finding must have before it is worth saying

Energy Research Warehouse (ERW), chain 850, session 16200, 10 December 2026.

A figure can be right and still not be worth saying. This note writes down the judgment that decides which. It was derived from evidence, not from taste: four posts the owner wrote or approved and posted (17 to 27 November 2026), and the films he rejected (24 November, 30 November, and all seven findings of 10 December). The cases set out in this note are eleven (the four posts and the seven findings; the films rejected in November are background), so the standard is a working rule, to be corrected by the next posts. No view counts were read for this note: "worked" means the owner posted it and named it as the model; "failed" means he rejected it and said why.

The seven findings of 10 December were each correct to the row (`docs/reviews/posts-2026-12-10.md`). His words on them: the film runs fast at the beginning and then sits idle for many seconds; people do not know what they are looking at; it is just not that interesting. The first fault is the film's and is handled in "The film" below and by `scripts/check_post_film.py`. The other two are the finding's, and are this note.

## The standard: six things, all six

A finding is said only when all six hold. Each is written into the candidate's record before a chart is drawn.

1. **A question.** Someone outside the trade would ask it this week, in their own words. Write the question and who asks it. "What did the table's newest row do" is not a question anyone asks.
2. **A comparison from the reader's world.** The number is set beside something the reader already holds in their head: a divorce rate, one company everyone watches, an ordinary Thursday, what they paid last year. Another row of the same table (2019 against 2026, these states against those states, one plant against itself) is not a comparison from the reader's world. The comparison has its own source.
3. **A belief moved, and written down.** Either the finding overturns something the reader assumes, or it states the norm and breaks it in the same sentence, or it puts the first number on something the reader already feels. Write the belief as a sentence the reader would say. If the reader holds no belief about the subject, or the finding confirms what the trade says every day, there is nothing to move.
4. **A person in it.** The reader's own wallet, dinner or trip, or a kind of person who gains or loses by it, named. A grid, a zone or a fleet is not a person.
5. **One breath.** One number, two at most, in a unit the reader uses: dollars, percent, a time on the clock, a count of things. The period is whole and natural: a year, a month, a day, "in a row". Megawatts and terawatt-hours are turned into things (a city, a state, a tank) or left out. A window that exists because of where a table starts or ends ("1 January to 26 November", "the highest hour of 6 to 30 November") fails.
6. **A reason today.** The day itself (a holiday the reader is living), the news of the day that the reader has already seen, or an argument everyone is having (what AI does to power). A thread from this week's news to the table that only the writer can follow is not a reason.

Then the test nobody can argue with: three strangers who saw none of the work are given only the one sentence and the chart idea. Each must say they would stop, say what it means in a sentence of their own, and say why it matters. One "no", or one who cannot say what it means, kills it ("The kill step" below).

## How the starting list was corrected against the evidence

The list this note began from had six items. Four held as written. Two were wrong as written and are corrected above.

| Starting item | The four posts that worked | Verdict |
|---|---|---|
| It answers a question a person would really ask | All four can be said as a stranger's question: will the plants we need get built; how big is one AI company against energy; what does my holiday do to the grid; what am I paying at the pump | Holds |
| It carries a comparison to something the reader already understands | All four, and in every one the known side came from outside the table: a divorce rate, NVIDIA, a normal Thursday, last year's price of something the reader buys | Holds, and sharpened: the known side comes from the reader's world. All seven of 10 December compared a table with itself |
| It goes against something the reader assumes | The queue post (people assume proposed plants get built) and the NVIDIA post (people assume energy is the bigger business) did. Thanksgiving had to teach the norm first ("on a normal Thursday the peak is around 6 to 7 pm") and then break it. Black Friday overturned nothing: it put a number on what the reader already felt at the pump | Wrong as written. Corrected to "a belief moved": overturned, or the norm stated and broken, or a feeling given its number |
| Someone gains or loses by it | Queue (developers, anyone waiting for power), NVIDIA (investors), Black Friday (the reader's wallet). Thanksgiving: nobody gains or loses. What it had was the reader's own oven | Wrong as written. Corrected to "a person in it": the reader's own life counts, with no money at stake |
| Its measure can be said in one breath | All four: three quarters withdrew; one day's gain against whole sectors; the peak moves from evening to late morning; USD 3.64, 58 cents over last year | Holds, with two additions from the evidence: one or two numbers only, and a unit the reader uses. The four used percent, dollars, clock time and dollars a gallon. Five of the seven of 10 December used MW, GW, GWh or TWh |
| It belongs to this week or this season | Thanksgiving and Black Friday were posted on the day. NVIDIA was the day's news. The queue post had no date: it stood on the argument about AI's demand for power | Holds, widened: a standing argument is a reason. Narrowed: the reader must already know the news. "PJM opened an auction on 9 December" was the thread to two of the seven (nos. 1 and 4), and no reader outside the trade saw that news |

One more thing the evidence shows, about the order of work. Each of the four began in the reader's world (a marriage, a company, a holiday, a sale) and went to the table for the number. The seven of 10 December began at tables with a fresh row and went looking for a headline. The hunt is now run in the first order: questions and comparisons written before a table is opened (`docs/reviews/research-standard-2026-12-10.md` holds the first such list).

## The seven findings of 10 December, one line each

| # | Finding | What it failed |
|---|---|---|
| 1 | Household power prices up 10.9% in PJM's states, 5.2% elsewhere | 2 (the other side is "the other 41 states", a group nobody belongs to; "PJM" is not in the reader's world), 5 (January to September, two percentages and four prices), 6 (the auction's opening is trade news). It had a question and a wallet: the nearest of the seven |
| 2 | No US coal capacity retired in 2026 so far | 1 (nobody asks), 4 (no person), 5 ("so far", January to October, gigawatts), 2 (set against the table's own 2022). It did hold a belief worth breaking (coal is closing) and never wrote it down |
| 3 | Christmas is the quietest day on the grid, 19% below December weekdays | 3 (the reader assumes a holiday is quiet: confirmed, and no number they wanted), 2 and 5 (10.0 TWh against "the average weekday of 1 to 20 December") |
| 4 | Dominion's grid zone: average demand up 42% since 2019 | 3 (its readers already believe it: nothing moved), 1 (nobody outside the trade asks about a grid zone), 2 (megawatts against megawatts), 5 (1 January to 26 November, the table's end), 6 (the auction again) |
| 5 | Gasoline: eleven weekly declines in a row | 3 (the reader's feeling is that gasoline is dear, and it is still above last year: a run of declines is the table's property, not the reader's experience), 2 (set against the price of 21 September, a date no reader remembers), and it repeated the subject of the Black Friday post two weeks before |
| 6 | Texas grid batteries charge at midday and discharge at sunset | 1 (nobody asks), 3 (it states the norm and does not break it: that is what a battery is for), 4, 2, 5 (megawatts on "an average November day", "the highest hour of 6 to 30 November") |
| 7 | J.H. Campbell made 48% of its 2025 power after the day it was due to retire | 1 and 3 (one plant most readers never heard of: no belief to move), 2 (the plant against itself), 5 (48% is seven months of twelve at a little less than usual: the number carries no news), 4 (who pays for the order is the stake, and it is not in the table) |

None of the seven passed all six. No. 1 passed three, no. 5 four.

## The candidate's record

Before a chart is drawn, a candidate has these lines, and a blank line stops it:

```
question:        <the stranger's question, and who asks it>
finding:         <one sentence, 25 words or fewer, no acronym, with its number>
number:          <the one number (or two), unit, whole period, the table's newest date>
comparison:      <the thing from the reader's world, its figure, its own source>
belief:          <what the reader assumes, as they would say it; overturned | norm broken | feeling numbered>
person:          <the reader's wallet, dinner or trip; or who gains or loses>
reason today:    <the day | the day's news the reader saw | the standing argument>
second route:    <the independent check of the number, and that it agreed>
careful:         <what would make it misleading>
```

## The kill step

1. Three fresh readers, none of whom saw the work: a busy investor, an energy engineer, someone outside the field. A subagent that has seen the tables, the scripts or the other candidates' reasoning is not fresh.
2. Each is given only the finding's sentence and the chart idea in one line. No source, no caveat, no argument for it.
3. Each answers three things: would you stop scrolling (yes or no); what does it mean, in one sentence of your own; so what.
4. One "no" kills it. One reader who cannot say what it means, or says something the finding does not say, kills it. The readers are not softened and are not asked twice (a second draw is three new readers).
5. At most five survive a hunt. None surviving is a result, and is reported as one.

The engineer's part is to refuse what is misleading or already known in the trade; the outsider's is to refuse what cannot be understood; the investor's is to refuse what does not matter. A finding that only the engineer likes is a trade note, not a post.

### What the kill step is, and is not (measured on 10 December)

The first run put 39 candidates and four unmarked controls before the three readers (`docs/reviews/research-standard-2026-12-10.md` has every answer). Two candidates passed all three, one of them with a doubt the outsider named. The controls say how to read that:

- Two findings the owner had rejected were among the controls. Both were killed.
- Two posts that had worked were among the controls, in their own words: the grid queue against the divorce rate, and the Thanksgiving peak. **Both were killed.** The investor and the engineer called each known already or not worth keeping; only the outsider stopped.

So the step, as written, does not let a weak finding through, and it also stops findings that a real audience took up. A finding that passes is new to the trade and plain to a stranger at once, which is rarer than what a post needs. It is a strict filter for the few findings offered as "survived", not a forecast of what will be read, and a killed finding is not shown to be a bad post. Two things follow, both for the owner's ruling and neither applied here: whether a calendar finding the outsider would repeat at a table may go forward when both professionals call it trivia (the Thanksgiving post is the case for it), and whether a trade finding both professionals would repeat may go forward for a trade audience when the outsider cannot follow its unit.

The readers are subagents of the session, not people. Their "no" is cheap and their "yes" proves little; the six things above are still the standard.

A rewording that wins one reader can lose another. In the second round the El Paso plant without its megawatts won the outsider and lost both professionals, who wanted the megawatts and the names.

**A pass is one draw, and a title is another sentence.** Four late rounds on 10 December. In a fourth round the titles of the three films went to three new readers and each stopped one reader of three: the diesel title without its comparison lost the investor, who asked whether the figure was a record or normal. Then the two survivors went again, in their own words, to three more readers, among four posts nobody had stopped for. Seventeen answers of eighteen matched the first round (28 of 30 over every repeat of that evening, both changes among the outsiders): the step is steady on the same words. Diesel stopped all three again; West Texas lost the outsider, who could not say what it meant, on the words the first outsider had tripped on. So: a survivor goes to a second set of three before a post is built on it; a doubt a reader names in the first draw is a fault, not a footnote; and a title, or any shortened wording, is tested as its own sentence. West Texas was then tried in a wording with a price beside Houston and without "wholesale"; both professionals stopped and the outsider did not. Five tests of one finding gave the investor five times of five, the engineer three, the outsider once: some findings belong to the trade, and no wording moves them. And the comparison belongs in the first line: the diesel title with "A year ago: 73 cents." after it stopped all three of a further set, where the bare title had stopped one.

## The kill step, variant R4 (run beside the step as written)

Added by chain 880 on 11 December 2026, from the proposal in `docs/reviews/kill-step-2026-12-11/ruling.md`. **The step as written above is not replaced and is still the standard** until the owner rules (ruling 1 there). From this date every candidate is read once and scored twice, under the step as written (called R0) and under R4, and both verdicts are written in its record. A hunt says which of the two chose its survivors.

Why a variant at all: the step as written killed the owner's two best posts (the grid queue against the divorce rate, and the Thanksgiving peak) when they went in unmarked. Three causes, set out in the ruling: the professionals answered "is this new to me" where they were asked "would you stop"; one "no" from any of three audiences killed; and Thanksgiving was read two weeks after its day.

R4, in full:

1. **The day is the post's own.** Each post is read on the day it would go out, and says that day to the reader. A post with no day of its own (it stands on a standing argument) carries the day it is read.
2. **Nine readers.** The same three personas as the step as written, each asked the same three things and two more: would you pass it on within a week, and to whom; and what in it is wrong, misleading or unfair. Three draws of three, each reader a fresh subagent that read only the batch file.
3. **A draw passes** when the outsider stops, and all three readers say correctly what it means. "Correctly" is judged by the editor: a reader who writes "cannot say", or gives a meaning the post does not carry, fails it, and each judgment is written down.
4. **A post goes forward** when it passes at least two of its three draws, and no true fault stands against it.
5. **The professionals guard the meaning and the facts, not the novelty.** "Known already" never kills. When both professionals stop in at least two draws, the post is labelled "trade too".
6. **Every fault is checked.** Each fault a reader names is checked by the editor against the source. A true fault is mended and the mended words go through all nine readers again; a fault that is not true is written down with the reason and does not kill. Until the owner rules on a fault in a joke hook (ruling 2 there), it is mended, not killed.
7. **At most five go forward from a hunt**, as before. None is a result, and is reported as one.

What R4 is for: it is a gate for plain posts that stop a stranger and that the trade does not fault. It is not a forecast of reach. A post that only the professionals stop for is a trade note under both steps.

How it is proved before it is trusted: a batch with the two controls on their own days (Thanksgiving on 26 November; the queue, which had no day, on the day it is read) and the seven findings of 10 December on that day. R4 holds on a round when both controls pass at least two draws and each of the seven passes at most one. Chain 865 ran five rounds (`docs/reviews/kill-step-2026-12-11/`); chain 880's rounds are in `docs/reviews/review-2026-12-11-posts.md`.

What chain 880 measured (rounds K1 and K2, 18 readers, registered before they were read):

- **The two controls pass on their own days.** Thanksgiving and the queue each passed three draws of three in both rounds.
- **By its draws alone, R4 does not kill all seven.** Six of the seven passed no draw. The Christmas post passed two draws in one round and three in the other.
- **What stops it is rule 6, the fault rule.** Five readers of 18 said Christmas was set against weekdays. Checked against the table, that is true: Christmas 2025 was 19.2% below that December's weekdays, but only 15.0% below its Sundays. A true fault stands, so the post does not go forward. Told honestly, chain 865's Christmas post passed no draw.
- **The fault rule bites the controls too.** All 18 readers faulted the queue's divorce line, and half named the Thanksgiving post's "ovens" given as a cause. The controls are kept as posted, unmended.

So R4 holds on the seven only with its fault rule, and the fault rule rests on the editor's check, written down fault by fault.

Across chain 880's eight rounds the queue control passed 9 draws of 24 and Thanksgiving 24 of 24. Each time the queue failed, the outsider could not say what "capacity that asked to connect to the grid" means. The two negative controls of 10 December, read in the last three rounds, passed 1 draw of 18. A round's validity that hangs on the queue fails for one phrase, not for the step.

## The film

The owner's rule (the house formula of 27 November): ten seconds; title and axes on screen from frame 0; the chart already moving; steady pacing across the film, never front-loaded with an idle tail; the payoff early enough for a fast scroller; then gentle motion or a short hold; then the source.

The films of 10 December finished their motion within 2 to 4 seconds and then stood still for 3.5 to 5.5 seconds of the first 8 (measured by the check on all 42 renderings). `scripts/check_post_film.py` now reads a rendered film and fails it for that. It samples the film every half second and fails it when:

- between 0 and 8 seconds, a stretch longer than 1.5 seconds passes with almost no change between samples;
- the last hold, with the source on screen, is longer than 2 seconds;
- more than a quarter of the final frame is empty.

What the template does to pass, and why each is right for the reader and not only for the check:

- **Motion is the data.** Time passes across the chart at the pace of the film: a line is drawn from its first date to its last over about seven seconds, and the number on the chart counts with it. Nothing is animated that is not a value.
- **The payoff is on screen early and stays.** The finding's sentence is the title, from frame 0. A fast scroller has the point in the first second; the motion is the evidence arriving.
- **Words a stranger understands, on the chart.** The title is the finding, not a label. Units are the reader's. The two or three points that tell the story are named where they are.
- **The frame is full.** The chart takes the height the square gives it; no band of the frame is left blank.
- **A short hold, then the source.** The source appears for the last second and a half.

The template is `motion/src/PostFilm.tsx`, rendered by `motion/render_film.mjs` from a spec that a script writes from the table (`docs/research/motion/posts/2026-12-11/scripts/build_diesel_gap.py` is the first). As built: the line runs from frame 0 to 7.0 seconds at one speed, the closing words arrive by 7.7, the source fades in from 8.0 to 8.5, and the film holds for 1.5 seconds.

Three things the check cannot see, which the twelve frames are for: whether the payoff is early (in the first film the title says the finding at frame 0, and the picture reaches it only near 7 seconds, because the newest weeks are the story); whether two labels collide; whether a stranger knows what the axes are.

**When the finding is about now, the point goes first.** A line that ends today keeps its point for its last half second. The template's second form (`kind: "two"`, `build_diesel_gap_b.py`) draws the newest stretch alone in the first 3.5 seconds, so the number settles early, and then draws the whole record under it at one speed. The second chart is the gentle motion the owner's rule asks for after the payoff: the eye already has the point and watches how unusual it is. Both charts and their axes are on screen from frame 0.

For Reels (9:16) the app draws its caption and buttons over the bottom of the frame. `--safe-bottom` and `--safe-top` leave those bands out of the empty rule and print both figures. The first film did not need them: a second panel that shows the gap alone fills the height, and the whole frame passes.

Two more forms were built on 10 December, each on one finding. **One bar a year** (`kind: "bars"`, `docs/research/motion/posts/2026-12-15/scripts/build_west_texas.py`): the two newest bars rise first and the large number names this year's figure from 1 second (`lead` in the spec), then the earlier years fill in from the left, a bar every 0.45 seconds with its figure above it; the square passes the check. Its first cut raised the bars in order of years and reached the point at 7 seconds, against the paragraph above; the frames at 0, 0.5, 1, 2 and 3 seconds showed it. In the 9:16 frame twelve bars leave 27% of the frame empty and the film fails; making the bars taller passed the measure and pushed a bar under the large number, which the frames showed and the check did not. That shape is not offered. **A map of tiles** (`kind: "tiles"`, `docs/research/motion/posts/2026-12-28/scripts/build_state_prices.py`): one equal tile a state, roughly where it lies, filled from the lowest value to the highest at one pace while the large figure names the state being filled; both shapes pass. Every tile is on screen with its letters from frame 0. A map of outlines was not built: small states cannot hold a figure, and no outline file is in the repository.

**Every figure in words is a row's own value.** A number beside a date is the value of that date, and a number beside a year is that year's; it is never a value on the way from one row to the next, however smooth that looks. The line or the bar is what moves. The first renders of 10 December broke this (a figure between two weeks beside one week's date) and a reader caught it against the data file.

A film is not offered for review until the check passes and twelve of its frames, evenly spaced (one every 0.9 seconds), have been looked at and described as a stranger would see them.

## What this note does not claim

- That a finding which passes will be read. It claims only that the eleven cases set out above are sorted correctly by it: the four that worked pass all six, and each rejected finding fails at least two.
- That the six are complete. A rejected post that passes all six is the evidence that corrects this note, and is added to the tables above with what it failed.
