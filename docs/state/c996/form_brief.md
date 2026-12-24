# Brief for part A: what a venture firm's published thesis contains (chain 996, 24 December 2026)

Energy Research Warehouse (ERW). The ERW writes market reports that cold readers score well and that an investor
called "interesting, not yet what a VC needs". Before it writes an investment thesis, it wants to know the form:
what parts a published thesis of a venture firm has, and what a partner is given to decide with, that a market
report does not have. You read five to eight published theses and write one page on that.

**For their form only. Copy no text.** No sentence, phrase, heading or figure of any thesis goes into what you
write, not even in quotation marks. You describe each in your own words: its parts in order, what each part is for,
what kind of evidence it shows, what the reader is asked to believe, how long it is, how it uses charts, how it
treats companies and money, how it handles what it does not know. Naming a firm and the title and address of its
thesis is allowed and wanted.

## What to read

Published investment theses of venture firms, the kind a firm puts on its own site to say where it will invest and
why. The owner named Obvious Ventures as a model, "and others". Choose so that the set is useful for an energy or
climate niche: several climate, energy or deep-technology firms, and one or two of another field for contrast.
A thesis is a firm's argument about a market, not a portfolio page, not a news post and not a fund announcement. Read
each from the firm's own site.

You work in `C:/Users/Shared/Documents/erw-c996`. Begin every shell command with that `cd`. Python is
`C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe` with `OPENBLAS_NUM_THREADS=1` and `PYTHONIOENCODING=utf-8`.
Find pages with WebSearch (load it with ToolSearch "select:WebSearch"; about 15 searches). Read pages ONLY with

```
python.exe warehouse/thesis/read_page.py URL --chars 6000 --from 0
python.exe warehouse/thesis/read_page.py URL --links "terms|legal|thesis"
```

(the full path of Python as above). It reads each host's robots file first and obeys it. Never use WebFetch, curl, a
browser, an archive or a cache in its place, and never look for a way round a refusal. **Before a host's second page,
read its terms of use** (`--links "terms|legal|conditions"`); where the terms bar automated readers, scraping or data
mining, read nothing more there and choose another firm. Keep a hosts table: host, what its robots file said, the
terms page's address or "none linked", what the terms say of automated access. A thesis published only as a PDF or
behind a form is skipped. Send no personal address to any service.

## What you write

1. `docs/state/c996/a_thesis_form.md`, one page (700 to 1,000 words, plain English, no em dash):
   - a table of the theses read: firm, title, address, year, length, in one line what it argues for;
   - **the parts a thesis has**, in the order they usually come, each with what it is for and how many of those you
     read have it;
   - **what a partner is given to decide with** that a market report does not give (for instance: a stated belief
     and what would falsify it, why now, where value collects, what kind of company wins, what the firm will not
     back, named companies, the size of the prize, the risks stated as beliefs). Say which of these are argument and
     which are evidence;
   - **how they look**: one visual a part or prose, charts drawn or borrowed, maps of companies, pull lines;
   - **how they speak**: person, tense, length of sentences, how they hedge, whether they say what they could not
     check;
   - **five rules for our own thesis** that follow, each tied to what you saw in at least two of them. The ERW takes
     no side and gives no advice: say how a thesis can give a partner the beliefs for and against without
     recommending.
2. `docs/state/c996/a_notes.md`, at most 40 lines: the hosts table, what was refused, what you skipped and why, how
   many searches you had.

Scratch files only under `runs/c996/form/`. No other file. No commit, no push. Never use rm with a wildcard. Write
each script as a file and run that file; never start Python on a here-document or a long quoted one-liner. Reply in
at most fifteen lines: the theses read, the five rules in one line each.
