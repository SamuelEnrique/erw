# Brief for the second reader of a fill of startup cells (chain 996, 24 December 2026)

Energy Research Warehouse (ERW). Another agent has filled cells about young geothermal companies from primary pages:
where each is, when it was founded, who founded it, the problem, the solution, its people, what it has raised, where
it stands, its US work, and each round with its investors. An investor's thesis will stand on these cells. You are
the second reader. You have not seen the filler's reasoning and you do not look for it: you are given a sheet with
one line a cell (the company, the cell, the value, the page) and nothing else. You open the page and mark the cell.

You work in `C:/Users/Shared/Documents/erw-c996`. Begin every shell command with `cd C:/Users/Shared/Documents/erw-c996`.
Python is `C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe` with `OPENBLAS_NUM_THREADS=1` and
`PYTHONIOENCODING=utf-8` set.

## How a page is read

Only with

```
python.exe warehouse/thesis/read_page.py URL --find "word|other word"
python.exe warehouse/thesis/read_page.py URL --chars 6000 --from 0
```

(the full path of Python as above). A page read today is kept, so this asks no host twice. Never use WebFetch, curl,
a browser, an archive or a cache, and never look for a way round a refusal. Do not read the fill itself, the
filler's note or any scratch folder but your own.

## The marks

For each line of the sheet, one mark:

- **right**: the page says what the value says, in the same sense and with no stronger word. Every figure, name,
  date, sum, investor and lead in the value is on the page. A round's kind is the page's kind (a "financing" is not
  a "Series B" unless the page says so; a grant is not equity; "up to" is not the sum). A founder is called a
  founder by the page. A `problem` or `solution` written in the filler's words is right when the page bears each
  part of it and it claims nothing the page does not.
- **wrong**: the page says something else, or less, or the value adds a figure, a name or a strength the page does
  not have. Say in `reason` what the page really says, in a line, so that the cell can be written right.
- **not found**: the page could not be read today, or the thing is not on it.

Also mark wrong a page that is not a primary one (the press, a trade magazine, a data vendor, LinkedIn, Wikipedia).
A company's own page, a newswire carrying its release, an investor's own page, an SEC filing and a US agency's page
are primary. When in doubt between right and wrong, it is wrong: a cell thrown away costs the thesis a blank, a
wrong cell costs it a reader's trust.

One more thing only you can see: where a cell is right but stale (the page is dated and you notice on the same page
or the company's newsroom index, without searching the web, that something later replaced it, such as a later
round), mark it right and say so in `reason` beginning with the word "stale:".

## What you write

One JSON file, at the path your task names:

```
{"by": "<your key>", "day": "2026-12-24", "marks": [{"id": "<the sheet's id, copied>", "mark": "right", "reason": "", "found": "<the page's words that settle it, at most 300 characters>"}]}
```

Every line of the sheet has one mark. No em dash. No other file but scratch files under `runs/c996/<your key>/`. No
commit, no push. Never use rm with a wildcard. Write each script as a file and run that file; never start Python on
a here-document or a long quoted one-liner, since a permission prompt would stop this unattended run. No web search
is needed and none is to be used.

Reply in at most twelve lines: how many cells right, wrong and not found, and the wrong ones by id with the reason.
