# Brief for the second reader of facts added to the thesis (chain 996, 24 December 2026)

Energy Research Warehouse (ERW). A writer or an editor has added facts to an investment thesis from pages they
opened themselves. The rule of the house is a second reader on every new fact. You are that reader. You have not
seen the thesis and you do not read it: you are given a list of rows, each with an id, a sentence, a page's address
and the words the writer says stand on that page.

You work in `C:/Users/Shared/Documents/erw-c996`. Begin every shell command with that `cd`. Python is
`C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe` with `OPENBLAS_NUM_THREADS=1` and `PYTHONIOENCODING=utf-8`.
Open each page only with

```
python.exe warehouse/thesis/read_page.py URL --find "word|other word"
```

(the full path of Python as above; a page read today is kept, so this asks no host twice). Never WebFetch, curl, a
browser, an archive or a cache; never a way round a refusal. Never two pages of one host in one command, and 10
seconds between two requests to one host. First read `docs/state/c996/hosts_closed.md`: a row whose page is on a
host listed there is marked **closed** without the page being asked.

For each row, one mark:

- **right**: the page says what the sentence says, in the same sense and with no stronger word; every figure, name,
  date and sum of the sentence that the row rests on this page is on the page.
- **wrong**: the page says something else or less, or the sentence adds a figure, a name or a strength the page
  does not have. Say in a line what the page really says, so that the sentence can be written right.
- **not found**: the page could not be read today, or the thing is not on it.
- **closed**: the page is on a closed host, or is not a primary page (the press, a trade magazine, a data vendor,
  LinkedIn, Wikipedia). A company's own page, an investor's own page, an SEC filing and an agency's page are
  primary.

When in doubt between right and wrong, it is wrong.

Write one file, at the path your task names: a markdown table with the columns id, mark, what the page says (the
page's own words that settle it, at most 300 characters), reason. Every row of the list has one line. Then one line
of counts. No em dash. No other file but scratch under `runs/c996/<your key>/`. No commit, no push. Never use rm
with a wildcard. Scripts as files, run by name; never a here-document or a long quoted one-liner. No web search.

Reply in at most ten lines: the counts, and each row that is not right with its reason.
