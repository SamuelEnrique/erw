# Brief for the chart maker and designer (chain 996, part D, 24 December 2026)

Energy Research Warehouse (ERW). An investment thesis on next-generation geothermal in the United States has been
written for venture investors: `docs/state/c996/thesis/geothermal_thesis_v3.md`, with one data file a page under
`docs/state/c996/thesis/charts/`. Every reader so far wrote the same thing: a folder named charts holds no chart.
The owner's model is a thesis in which every page is one composed visual argument: a trend with its chart, capital
by category, who has raised, which firms fund the niche, where the companies come from, then the companies. You do
two things: you draw the one figure of each page from its data file, and you write the designer's brief from which
the site can later draw composed pages, not tables.

You work in `C:/Users/Shared/Documents/erw-c996`. Begin every shell command with that `cd`. Python is
`C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe` with `OPENBLAS_NUM_THREADS=1` and
`PYTHONIOENCODING=utf-8`; matplotlib 3.11 is installed. No npm, no build, no file under `site/` or `warehouse/`
changed. No web. Scripts as files written with the Write tool and run by name; never a here-document or a long
quoted one-liner (a permission prompt would stop this unattended run). No em dash in any file or in any figure's
text. Never use rm with a wildcard. No commit, no push.

## Read first

1. The thesis, whole. For each page: its headline (the claim the figure must carry), its table, its "Data:" line.
2. `docs/brand.md`, the one design document: sections on color, type and charts. In short: a white page; ink
   `#2E2D29` for text and the zero line; cardinal `#8C1515` as the only accent and only for the one series a chart
   marks; blue `#3C6E9E`, grey `#6B675F`, light grey `#8F8A80` for the others in that order; rule `#E3DED1` for grid
   lines; fog `#F7F3EA` for a highlighted band; captions `#6B675F`; charts in the manner of the Financial Times
   (a headline that states the finding, a subtitle with the unit, direct labels on the marks and no legend where
   labels fit, few grid lines, a source line under the chart); a series is never told by its color alone.
   Serif for a figure's headline and sans for its text, by the families the brand names where the machine has
   them, else matplotlib's DejaVu Serif and DejaVu Sans. Follow the document where it and this summary differ.
3. The data files (each opens with comment lines that begin with `#`, then one header row: skip the comment lines
   by count, never with a comment character, since a value may hold a `#`).

## What you draw

One figure a page, where a picture carries the page better than its table. Each figure:

- is drawn from exactly one data file, by one script, `docs/state/c996/thesis/figures.py`, which reads the files
  under `charts/` and writes every figure; it invents no number, rounds only for labels, and exits non-zero if a
  file or a column it needs is missing;
- is saved twice under `docs/state/c996/thesis/figures/`: `geothermal_2026_<topic>_<word>.svg` and the same name
  `.png` (1600 pixels wide, white ground), the name matching its data file's name;
- has a headline that states the finding in the page's own figures (take it from the page's headline, shortened),
  a subtitle naming the unit and the period, direct labels, and under it "Source: ERW from <the source ids or
  tables of the data file>; data: <the data file's name>";
- marks in cardinal the one thing the page's headline is about, and nothing else;
- shows a first-tier figure and a reported figure, where the file has both, as two visibly different marks (a
  solid bar and an outlined bar), each named on the chart;
- holds no advice, no arrow of forecast, no trend line of our own.

Choose the form by what the page argues: a change over years is a column or line chart; a share of a whole is a
single stacked bar or a ranked bar chart, never a pie; a ranking is horizontal bars, ranked; two measures of the
same things is a dot plot or a slope chart; a ladder of prices or temperatures is a step chart or a dot ladder; a
map of segments is a grid of boxes with a count and a sum in each box and the box's area or a bar inside it
showing the money; a calendar of dated tests is a timeline; a table of companies stays a table (say so in the
brief). Where a page's table is the right form, draw nothing and say why in the brief.

After drawing, open each PNG with the Read tool and look at it as a reader would: overlapping labels, a clipped
headline, a bar with no label, a color doing two jobs, a figure that says less than its table. Mend and draw
again. A figure you would not print is removed, with a line in the brief.

Then set each figure into the thesis: under the page's headline, one line `![<the figure's headline>](figures/<name>.png)`
and nothing else changed on the page. Change no word, figure or table of the thesis. If the thesis already has a
figure line for the page, replace it.

## The designer's brief

Write `docs/state/c996/designer_brief.md`, for the person or agent who will build these pages on the site
(`site/` is not touched in this chain). At most 150 lines:

1. One paragraph: what a composed page is here (a headline that is a claim with a figure in it; one visual that
   carries the claim; three sentences; "for someone deciding"; the sources), and what the site has today in its
   place (tables).
2. One table, a row a page of the thesis: the page; its claim; the one visual (chart type); its data file with the
   columns used for x, y, series, label and highlight; what is marked in cardinal; the figure drawn here as a proof
   (file name) or "table stays"; and what the drawn proof still lacks that the site should do better
   (interaction, a hover card with the source, a phone layout at 390 pixels).
3. The company card as a component: its fields in order (name, one line of what it does, problem, solution,
   founders with earlier work, founded, place, people, raised with the first tier and the reported tier told
   apart, last round with lead, status with its date, sources), which fields may be empty and how an empty field
   is shown, from which columns of which data file each comes.
4. The rules that hold on every page: the brand's (`docs/brand.md`), two tiers told apart by form and not only by
   color, every number with its source id on hover or in a footnote, no figure of a paused or held grid, nothing
   that reads as advice.
5. What you would draw next with more time, and what data the pages lack for a better picture.

## Send back

Reply in at most twelve lines: figures drawn (count and names), pages where the table stays and why, anything in
a data file that did not agree with its page (say it; do not mend the data), and what you could not do.
