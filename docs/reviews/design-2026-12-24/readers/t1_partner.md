# Tool pages in the newspaper look: a venture partner's read, twenty seconds a page

Read on 24 December 2026, from the stills only, with no earlier review, note or source code opened. Slice 1 of all fifteen pages was read at 1440 and at 390, and at least one later slice of every page that has one (ask has none), at one width or the other. "First screen" means about the top 900 pixels at the desk and the top 800 on the phone. Heights are read off the stills, so they are approximate. Where I say what the frame alone can do, that is a judgment from the picture, not from the code.

## Score: 6.5 out of ten

The top 250 pixels are an 8: I knew at once that this is one publication, sober and sourced. Below that, the score falls for one reason. The page often makes me read before it shows me the thing I came for. On the phone, three pages hide or blank out their main object.

## What must not be touched

- The masthead, the thick rule, the line of sections and the one red mark under the current section. It is the same on all fifteen pages, and it is what makes them one paper.
- The pairing of the serif title and headings with the plain sans text, on white, with hairlines instead of cards.
- The one red figure among black ones. See `datacenters_1440_1`, `ev_1440_1` and `grid_1440_1`: I knew the answer in two seconds.
- The datacenters result block (`datacenters_1440_1`, right column): question, red figure, two smaller figures, one sentence, chart. This is the best first screen of the fifteen and the pattern the others should follow.
- The fields drawn as a label over a single rule, and the EV sliders (`datacenters_1440_1`, `ev_1440_1`, left column).
- The hatched bar for an unfinished year (`batteries_1440_1`, `generators_1440_1`).
- The picture grid "The days before it" (`research_1440_1`, `research_390_2`). It is the most newspaper-like thing here, and it made me want to click.

## Page by page

| Page | What I took from the first screen | Open the next one? | What stopped me |
|---|---|---|---|
| research | A dated finding a day: India is second in coal. | Yes, for the picture grid | The lead chart is nearly empty bars. On the phone a search form comes before the finding. |
| ask | I can ask a question and get an answer with its source. | Yes at the desk, no on the phone | On the phone there is no question box. |
| prices | Twelve prices, several marked stale. | No | "Stale" is in the first two tiles, then a large empty box. |
| grid | The country is using 512,011 MW now, and gas leads. | Yes | Nothing on the first screen. Further down, a second set of tabs starts a second page. |
| curtailment | California throws away a lot of solar. | Perhaps | Two paragraphs before the first large figure. |
| queue | 1.86 million MW is waiting and about 71 percent of requests withdraw. A strong story. | Yes at the desk, no on the phone | On the phone, two long paragraphs and then a chart that opens empty. |
| map | There is a map somewhere, and many totals. | No | The map is not on the first screen at either width. |
| datacenters | A 100 MW load pays 33.93 USD/MWh. | Yes, the first one I would send to a colleague | Two rows of tabs around the title. |
| batteries | A battery earned USD 80.40 per kW and covered its debt 2.58 times. | Yes | The left column is a wall of small print. |
| generators | Solar earned USD 58.54 per kW and did not cover its debt. | Yes | A seven-line paragraph above the three figures. |
| storage | 58,038 MW of batteries operate in the US. | Perhaps | One figure alone in an empty band, then two lines in the same red. |
| policy | Two things happened in Texas this week. | No | About forty buttons before two rows. |
| companies | 12,708 companies, largest first. | Yes, if I had a name to look up | On the phone, no MW column is visible. |
| home-battery | A 90-second game with real prices. | Yes, I would press Start | Nothing on the first screen. The rules below are long. |
| ev | An EV pays back in 3.6 years. | Yes, the clearest page of all | Nothing. |

## Faults, worst first

1. **The map page does not show its map.** `map_1440_1`: the map begins about 1,450 pixels down, after an introduction, a caveat, a summary and eighteen totals. `map_390_2`: it begins about 500 pixels into the second slice, some 2,200 down. In twenty seconds I never saw it.
   Mend: put the section "The map" directly under the summary sentence, and the three groups of totals after it. The frame alone can do it if the sections sit side by side in the page and can be reordered; otherwise the tool.

2. **Ask on the phone has no place to ask.** `ask_390_1`: an introduction, an old answer, the footer. The question box is behind a bar that says "Change the choices", which does not say "ask" to anyone. The line "Ask your own at the left" points at nothing.
   Mend: on this page leave the question box in the page, above the stored answer, and drop the bar. Frame alone. The words "at the left" need the tool; the EV page has the same words (`ev_390_1`, introduction).

3. **The price board carries a large blank box.** `prices_390_2`: a frame about 735 pixels tall with stray axis lines and "Click any row", placed before the rows it speaks of. `prices_1440_1` and `prices_1440_2`: the same box is empty down the right for the whole page. It looks as if the page failed to load.
   Mend: until a row is chosen, show only the one-line hint at its own height, and let the table have the full width. Tool, because it knows whether a row is chosen. The frame alone can cap the box's height and hide the axis lines, if the empty state can be told apart.

4. **Phone charts open at the wrong end.** `queue_390_2`, top: the chart of active capacity shows the 2000s, which are flat, so I saw an empty chart where the desk shows the best picture on the site. `datacenters_390_1` stops at 2021 and `generators_390_1` at 2022, so the year behind the headline is out of sight.
   Mend: fit the chart to the phone's width, as `batteries_390_1` already does with nine bars. Frame alone if the drawing scales. If the labels become too small, the tool should open the scroll at the right-hand end.

5. **The lead chart on Research is caught unfinished.** `research_1440_1` and `research_390_1`: eight bars, almost all the same empty grey, and on the phone India has no red at all under a headline about India. The still seems to catch an animation (there is a "Replay" button), but a twenty-second visitor can see the same thing. There is also about 100 pixels of blank under it.
   Mend: show the finished chart first and play it only on "Replay". Tool. The frame can only close the blank space.

6. **Reading comes before the figures.** `curtailment_1440_1`: a six-line introduction, an eight-line paragraph, then the first large figure at about 740. `curtailment_390_1`: about 900. `queue_390_1`: about 890, after two paragraphs. `generators_1440_1`: seven lines above three figures that say the same thing.
   Mend: place the row of large figures above the long paragraph, as `datacenters_1440_1` does. Frame alone if it can reorder the two blocks. Shortening the paragraph needs the tool.

7. **On Research, the phone puts a form ahead of the news.** `research_390_1`: "Find a finding", two fields and a "Show" button fill the first screen; the day's finding starts at about 640. Other pages fold their choices under the bar at the foot; this one does not.
   Mend: treat it like the others, with the form under the bar or after the finding. Frame alone.

8. **Dates are printed over one another.** `curtailment_1440_1`, axis of "By day"; `curtailment_1440_2`, "By month" and "By hour of the day", where 24 hours run together as one string; `curtailment_390_2`, both charts. This is the plainest sign of carelessness on the site, and I would mention it to the founder.
   Mend: print every second or third label. Tool (the chart's own setting).

9. **Policy is a wall of buttons.** `policy_1440_1`: four rows of filters, about forty buttons with notes set between them, for two results. `policy_390_1`: about 480 pixels of filters, and the results are below the first screen.
   Mend: on the phone fold the four rows under the same bar as the other pages, frame alone. At the desk show the results first, or keep Agency and Topic closed until opened; that needs the tool.

10. **Scroll bars run through words.** `queue_390_2`: a grey bar across the last line of the note under the first chart. `datacenters_390_1`: the same across the source note, plus a second, vertical bar beside the chart. `storage_390_3`, top: whole paragraphs sit inside the sideways-scrolling area, so the right-hand fade greys out their line ends.
    Mend: only the chart or table scrolls and the note sits outside it; no vertical scrolling on a chart. The frame alone can stop the vertical bar and add space above the horizontal one. Moving the note out needs the tool.

11. **Table rules break on the phone.** `companies_390_1`, `curtailment_390_2`, `queue_390_3`, `datacenters_390_1`: under the first column the row line is there on some rows and missing on others, with no pattern. In a design made of rules, a broken rule is what the eye finds.
    Mend: draw the line on the fixed first column's own cells, above its white background. Frame alone.

12. **Companies on the phone hides the reason to look.** `companies_390_1`: Company, Kind, Segment and part of States. No MW is visible, though the list is ranked by it.
    Mend: at phone width hide Kind, Segment and States, so that Company and Footprint show. Frame alone if the columns can be addressed.

13. **Choices that do not look like choices.** `curtailment_1440_1` and `queue_1440_1`, left column: the grids, the technologies and a block of month numbers are plain text with no underline, box or mark. I took them for a list. On `generators_1440_1` the same choice of grid has round buttons.
    Mend: give these the site's thin underline, and the chosen one the thick mark used on the tabs. Frame alone.

14. **Four kinds of tabs, in four places.** At the right of the title (`research_1440_1`, `grid_1440_1`); above the title (`map_1440_1`, `storage_1440_1`); above and below it at once (`datacenters_1440_1`); as black and white buttons (`policy_1440_1`). On Datacenters, Batteries and Generators, the row above the title also repeats three entries of the line of sections just over it.
    Mend: one place, at the right of the title or directly beneath it, in one style. The frame alone can restyle Policy's buttons and hide the repeated row on the three pages. Moving the rest may need the tool.

15. **"Stale" is the loudest word on the price board.** `prices_1440_1`: grey in the tiles, then boxed in red in the table and in group after group in `prices_1440_2`. Red elsewhere on the site means "the answer".
    Mend: set the mark in grey with no box, and keep red for the answer. Frame alone. The order of the tiles, with a stale one first, needs the tool.

16. **Storage: one figure in an empty band.** `storage_1440_1`: 58,038.30 MW stands alone at the left with about 800 pixels empty beside it, and returns under "The fleet" lower down. In the chart, ERCOT and ISO-NE are the same red.
    Mend: bring the four figures of "The fleet" up into that band, tool. Give ISO-NE its own color, tool.

17. **The batteries' left column is heavy.** `batteries_1440_1`: the heading "Assumptions" twice, one directly under the other; three blocks of small grey print among the fields; and the button "Ask ERCOT about this view" loose above the column (also in `generators_1440_1`).
    Mend: the frame alone can hide the second heading and set the button in the title row. Folding the small print behind the small "i" needs the tool.

18. **Small things.** The legend is given twice on every chart in `curtailment_1440_1` and `curtailment_1440_2` (frame: hide one). "From the library" in `research_1440_2` sets its titles in capitals, which no other list does (tool, if they are typed that way). Uneven insets: in `companies_1440_1` the first column starts 12 pixels in from the rule while the last ends flush with it (frame). "What a generator earns" breaks after two words in `generators_1440_1`, leaving "What a" on a line of its own (frame).

## If only three are mended

Numbers 1, 2 and 4: show the map, show the question box, show the end of the chart. Each is a page whose main object a phone visitor does not see, and each looks to be mostly the frame's work.
