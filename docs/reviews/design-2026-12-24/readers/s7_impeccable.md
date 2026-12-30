# Pass 7, reader: impeccable (critique on the stills, audit on the code)

24 December 2026. **DEGRADED: single-context** (the skill asks for two isolated readers and a browser; this pass is one reader, with no browser by order). All desk stills were judged before the skill's detector ran. Its snapshot was not saved, since no `.impeccable` may be written. No question is asked. Questions skipped: the brief forbids them.

Read: landing desk 1 to 4 and phone 1 to 5; every LNG desk still and the phone's first of each page (and companies 2); the first desk and phone still of every geothermal page in the folders, and desk niche 2 and startups 3.

Not in the folders, so not judged: LNG Sources and Full text (seven of nine pages are there); geothermal Return, Alternatives, Sources and Full text (thirteen of seventeen).

## Scores

| | Out of ten | In a line |
|---|---|---|
| Landing page | 8.0 | A real figure traced to its two rows is the best thing in the set. Its key stands far from the drawing |
| LNG thesis | 8.4 | The most finished. Drawings carry the argument. One headline drops its caveat |
| Geothermal thesis | 7.4 | As well drawn, but it nowhere says it is a draft, and two openings disagree with their own drawings |

### The ten heuristics (0 to 4)

| | Landing | LNG | Geothermal | Why |
|---|---|---|---|---|
| 1 Status | 3 | 4 | 2 | Page marked in red; the draft state is lost after the landing page |
| 2 Real world | 3 | 3 | 3 | Plain words; a few headlines need two readings |
| 3 Control | 3 | 3 | 3 | Tabs, Next, and Back is handled in the code |
| 4 Consistency | 3 | 3 | 2 | The two theses name and order the same pages differently |
| 5 Error prevention | 3 | 3 | 2 | Caveats are present, but not always where the claim is |
| 6 Recognition | 3 | 3 | 2 | Seventeen flat tabs; each drawing explains its own colors |
| 7 Efficiency | n/a | 3 | 3 | Arrow keys walk the pages |
| 8 Minimalism | 3 | 4 | 3 | No ornament; geothermal is dense |
| 9 Recovery | n/a | n/a | n/a | No error can be made on these stills |
| 10 Help | n/a | 4 | 4 | "Words used here", and a line on how marks work |
| Total | 21 of 28 | 30 of 36 | 24 of 36 | |

Cognitive load: low on the landing page and LNG, moderate on geothermal (seventeen choices at one level, no grouping).

## Does it look made for this, or generated?

Made for this. The red line from 18.78 to the two table cells, the staircase of plants, and flow tests drawn as days by flow could not be moved to another product.

By hand against the usual marks of generated pages (**the skill named Hallmark is not on this machine**, so this is my own list):

| Mark | Found |
|---|---|
| Gradients, rounded boxes, shadows, decorative icons, centered hero, vague superlatives | None on any still read |
| Equal cards | No boxes. Equal ruled columns do recur (next row) |
| Three-up rows | Landing 2 twice; LNG niche 1 (a two by three grid); geothermal Wells 1, Cost 1, Investors 1. Only Wells reads as a template: fault 9 |
| Badges | Company names as filled tags, geothermal Investors 1 and Companies 1. They carry data (who, and how firm), so they stay |
| Small red capitals over a heading | LNG niche 2, geothermal niche 1: fault 13 |
| One skeleton for every page | Headline left, serif paragraph right, rule, drawing: nearly every page. Right for a publication; not a fault |

## What must not be touched

1. The landing page's traced figure: `front_1440_1`, right side, and its phone form in `front_390_1`.
2. The LNG staircase, `niche_1440_1`, and its redrawing for the phone, `niche_390_1`.
3. The law of color: ink runs or is closed, red is the headline's subject, an outline is not firm. It holds across all three.
4. The belief tables with for, against and a date: `believe_1440_1` in both theses.
5. The pages of what is not known, and the plain limits: "It does not tell you to invest", "What we did not find".
6. White paper, hairlines, three typefaces, no boxes.

## Faults, worst first

**1. P1. The geothermal pages never say "draft".** Every geothermal still, masthead at the top right (`niche_1440_1`, `niche_390_1`): title, country, date, "153 sources", exactly as the finished thesis has them. The landing page says "in draft" and "read its figures as provisional" (`front_1440_2`). A reader sent a link to a page sees a finished thesis. Mend: add "Draft, facts still being checked" to that line, on every page, at both widths.

**2. P1. Geothermal Exit: the opening says the reverse of its drawing.** `exit_1440_1` and `exit_390_1`, paragraph beside the headline: "On 5 November, at the lowest close, the last round was below it." The bars show the last round at 11.36 and the lowest close at 7.79, so the round's price was above. It may mean that the round's buyers were under water, but it does not read so. Mend: "On 5 November the shares closed at 7.79, below the 11.36 the last private round paid."

**3. P1. Geothermal Map: one share, two values.** `map_1440_1`: the paragraph says 69.2% of USD 2,210.9 million; the label under the red bar says 69.1%, and the two labels make 99.9%. The column of sums below adds to 2,210.8. Same on `map_390_1`. Small, but this product sells traced figures. Mend: take the sentence and the label from one unrounded sum.

**4. P1. LNG "What a plant earns": the headline drops its caveat.** `unit_1440_1`, headline: "At Rio Grande the fees equal the building cost in the eleventh". The landing page's headline for the same page says "Before interest and running costs" (`front_1440_2`). On the page the caveat is only in small grey type under the drawing's title. Mend: use the landing page's headline on the page.

**5. P2. LNG Companies on a phone hides the companies it is about.** `companies_390_1`: under "Five newcomers are building", the five show a name, a bar and a size, with no notes, while Cheniere below has its notes. The button that opens them, "Show the notes on the other 14 companies", comes only after all sixteen (`companies_390_2`). Code: `Rows.tsx`, `CompanyLedger`, `data-deep`; `news.css:394`. Mend: a "Notes" control in each row, or leave the five builders open.

**6. P2. The two theses are not ordered or named as one publication.** Menu line, `niche_1440_1` in each. LNG: "What you would have to believe" is second, "The capital", "The companies". Geothermal: "Beliefs" is fourteenth of seventeen, "Capital", "Companies". The landing page has a third form, "The cost", "The return" (`front_1440_2`, `front_1440_3`). Mend: one set of names, beliefs second in both, and a thin gap or rule to group geothermal's seventeen (the resource, the money, the companies, the record).

**7. P2. The key to the landing page's drawing is far from it.** `front_1440_1`, left column: "Follow the red line" starts near y 1095, about 450 pixels below the gap's figure, under an empty space from about y 915 to 1065. On the phone it comes after the sources (`front_390_2`). Mend: put its first sentence under the drawing's title, and let the column end where its words end.

**8. P2. The same pictures come round again.** The price drawing with 18.78 is the landing page's hero (`front_1440_1`) and opens the trends page almost unchanged (`trends_1440_1`); 18.78 is also the second drawing of the niche page (`niche_1440_1`). A reader who goes through all three in a row meets one finding three times. Mend: on the niche page, lead that section with what a plant got (1.69, 2.43, 21.00 to 22.00) and make the 25.49 bar the smaller part.

**9. P2. Geothermal Wells: three giant numbers in a row.** `wells_1440_1`, about y 1140 to 1270: "6,200 hours", "90%", "8 to 10 MW". It is the one place that looks like a template. It also sets the company's own claim of no fall in heat in the largest type, directly above the section where a short seller disputes it. Mend: three ruled lines at text size, each with who says it.

**10. P2. LNG niche, "For an investor": figures without their units.** `niche_1440_1`, lower row: "Under contract 2.43" and "Not yet sold 21.00 to 22.00", beside "USD 2.61 billion" and "4.7 Mt/y". The second never gives a unit. Mend: "USD 2.43 per MMBtu", "USD 21.00 to 22.00 per MMBtu".

**11. P2. A headline that needs two readings.** `unknown_1440_1`, also on `front_1440_2` and `niche_1440_2`: "What unsold LNG will earn has none before 2029". "None" is a date from the sentence before. Mend: "Ten dates to watch in 2027, but none before 2029 for what unsold LNG will earn".

**12. P2. Geothermal Investors: "Two more names stand behind four".** `investors_1440_1`, third column at the foot. The two are Underground Ventures and the Grantham Foundation, and Grantham is already in the page's headline and in red at the top. Mend: "One more name stands behind four", about Underground Ventures.

**13. P3. Small red capitals on some headings only.** `niche_1440_2` (LNG): "The shock", "The price", "The contracts" stand over headings that already say it. No other LNG page read does this. Mend: drop those three; keep "Inside this report" and "Words used here", which are the headings.

**14. P3. A dark line lost on red.** `exit_1440_1`: the dashed "last private price" crosses the red Listing and Close bars at about 1.5 to 1 (my sum from `--ink` and `--cardinal`). The Wells drawing already turns its line white over red. Mend: do the same.

**15. P3. Four parts with no names.** `trends_1440_2`, right end of the red bar: four grey pieces, "The rest rose 132.2". Mend: name them in that line.

## Audit of the code

Scope: `site/components/thesis/paper/` and `site/components/news/`. By reading only; nothing was run in a browser.

| | Score of 4 | Why |
|---|---|---|
| Accessibility | 3 | Every drawing has a text label or a keyboard reading; visible focus, on the sliders too; roving tabs; one role is wrong (A1) |
| Performance | 3 | No images, no animation; every page of a thesis is in the document at once |
| Theming | 3 | Colors are tokens; `#FFFFFF` is typed by hand in many rules; one light look only |
| Responsive | 3 | Drawings are redrawn for the phone, not shrunk; source marks are small (A2) |
| Integrity | 3 | No template marks; the stylesheet has grown by patches (A3) |
| Total | 15 of 20 | Good |

**The skill's static detector:** one finding, `side-tab`, `news.css:472`. **False positive:** it is the dark tick for the last private price on the phone's Exit drawing (`exit_390_1`), not a card's edge.

- **A1. P2. Links inside a tooltip.** `PaperShell.tsx:101`: the source card has `role="tooltip"` when it opens on hover or focus, and holds links. A tooltip may not hold controls. Mend: use the `dialog` role it already takes when pinned.
- **A2. P2. Source marks are hard to hit.** `news.css:73`, `76`, `401`: 12 pixel figures, 4 pixels apart on a desk and 8 on a phone; a single digit is about 7 wide. WCAG excepts links in a sentence, so it is not a failure. Mend: 4 pixels of side padding on a phone.
- **A3. P3. Rules written twice.** `.tag` at `news.css:336`, `468` and `475`; `.trail` at `405` and `489`, a class that neither folder uses. Mend: merge the first, and remove the second after a search of the whole site.
- **A4. P3. The dagger answers a mouse only.** `Rows.tsx`, `Marks`: it is a `span`, so its card cannot be opened by keyboard or touch. The foot of the first page explains it, so little is lost. Mend: make it a button.

## One note on my own reading

To place faults 1 to 3 I also ran one text search over `site/data/thesis/next-generation-geothermal.pages.json` and `site/app/thesis`, outside the two folders I was given. No fault rests on it: each is visible on the stills named. No earlier review was opened; I saw their file names only.
