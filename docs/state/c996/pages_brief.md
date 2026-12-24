# Brief for the writer of a version's composed pages (chain 996, 24 December 2026)

Energy Research Warehouse (ERW). Another chain (1002) draws the geothermal thesis on the site as composed pages. It
reads the words and rows of those pages from one JSON file,
`origin/wip/c1002-thesis-look:site/data/thesis/next-generation-geothermal.pages.json`. The owner asked that each
new version of the thesis be written also in that file's format, under `docs/state/c996/pages/`, so that the site
can draw it without anyone reading the long form again. You write that file for the version your task names. You
change no file under `site/` or `warehouse/`, you install and build nothing, and you open no page on the web.

You work in `C:/Users/Shared/Documents/erw-c996`. Begin every shell command with that `cd`. Python is
`C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe` with `OPENBLAS_NUM_THREADS=1` and `PYTHONIOENCODING=utf-8`.

## Read first

1. The template: `runs/c996/c1002_pages.json` (if it is not there, write it with
   `git show origin/wip/c1002-thesis-look:site/data/thesis/next-generation-geothermal.pages.json > runs/c996/c1002_pages.json`).
   Its shape, key by key, prints with `python.exe docs/state/c996/pages_check.py --shape`. Read the file itself
   whole: each top-level key is one composed page (niche, map, wells, trends, cost, capital, investors, startups,
   buyers, believe, unknown, sources, full, exit, first, return, compare), and under it stand the page's headline
   (`head`), its deck, each figure's title, unit, legend, rows and source line, and the short texts beside the
   figures. It was written from version 3 of the thesis, so you can see, page by page, how a page of the long form
   became a composed page: one claim, one figure, few words.
2. The version your task names, whole, with its data files under `docs/state/c996/thesis/charts/` and its note.
3. The earlier pages file of this chain, if your task names one, and its note.

## What you write

`docs/state/c996/pages/geothermal_thesis_v<N>.pages.json`: the template's format, saying what version N says.

- **The same keys, in the same order, with the same kind of value** (text, number, yes or no, list, object; a
  list of rows keeps the template's width; a list of objects keeps the template's keys). A key is never renamed
  or removed: the site's import stops on a missing name. Where version N no longer says what a key's text said,
  the text is written again from version N; where version N has nothing for it, the text says so in the manner of
  the page ("not published") and your note lists the key.
- **Drawing words are kept from the template's vocabulary.** Where a value names a color or a mark (the first part
  of a legend's pair such as `red`, `ink`, `dot`; a row's `c`), use only words the template uses there.
- **Every figure is version N's.** A number in your file stands in version N in the same sense, with its unit and
  its source ids ([S..], [T..], [R..], and [a] for "our calculations", as the template writes them). Write a sum
  as the thesis prints it ("USD 7,939.7 million", not "7.9 billion"), since the check looks each figure up in the
  thesis. A reported figure keeps its mark: the word "reported" and its R id.
- **New pages are new top-level keys, after `compare`,** each built like the template's pages: `head` (a claim),
  `deck`, `title`, `unit`, then the rows the figure needs under plain names (`cols`, `rows`, `legend`, `source`,
  `text`). Version 4 on has a page of conditions as numbers by kind of company: its key is `conditions`. A page of
  the long form that the template folds into another key (the tools page is `first.heat`) stays where the template
  has it.
- **The words are the composed page's, not the long form's.** A headline a partner could repeat; a deck of two or
  three sentences; a text of 40 to 90 words. Plain, exact, short sentences. No advice, no ranking, no forecast of
  ours, no target price. No em dash. No words that show the machinery (not "the store", "the cells", "the brief",
  "the second reader", a work "session").
- `about` says: chain 996, the version, the day, and that the format is chain 1002's.

Then `docs/state/c996/pages/v<N>_pages_note.md`, at most 40 lines: each top-level key in a line with what changed
against the template in substance (a headline that reversed, a figure that moved, rows added); the new keys with
their shape; any key for which version N has nothing; and what the site would have to draw that it does not draw
yet.

## The check, which must exit 0

```
python.exe docs/state/c996/pages_check.py docs/state/c996/pages/geothermal_thesis_v<N>.pages.json docs/state/c996/thesis/geothermal_thesis_v<N>.md
```

It checks the shape against the template, the text (no em dash, no barred word), that every id cited is in the
thesis's references, and that every figure of four digits or with a decimal point stands in the thesis. Mend the
file, never the check; if you believe the check itself is wrong on a line, leave the line, and say so in your
note. Read the redirected output's own exit code; never pipe the check.

Write the JSON with a script of your own under `runs/c996/pages<N>/` (a Python file that builds the object and
dumps it with `ensure_ascii=False, indent=1`), so that the file is valid and can be rebuilt; scripts as files
written with the Write tool and run by name, never a here-document or a long quoted one-liner (a permission prompt
would stop this unattended run). Change no other file. No commit, no push. Never use rm with a wildcard. About 40
minutes. Reply in at most ten lines: the check's last line, the keys whose substance changed most, the new keys,
what you could not carry.
