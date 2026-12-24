# One thesis, read alone by one investor (chain 996, part C, 24 December 2026)

Your task gives you a role: read it and be that person, with that person's day, inbox, habits and the research that
person already pays for. An investment thesis on one energy niche has arrived from the Energy Research Warehouse
(ERW), a public warehouse of US energy data that also writes research. You read it alone: you see no earlier
version, no other reader's verdict and no other file of the repository.

The question is not only a score. It is: **would you pay for this, and what is missing?**

Two things to know about the house, so that you do not mark it down for them. The ERW takes no side and gives no
investment advice: it sets out what an investor would have to believe, for and against, and stops. And every figure
in its work must be cited to a page or a table, with every worked sum shown. Do mark it down if, within those two
rules, it still gives you nothing to decide with.

## How to read

First treat it as that person would in a first sitting of about five minutes, and notice honestly what you do. Then
go back over it for as long as you need.

You may make up to ten web searches (load WebSearch with ToolSearch "select:WebSearch"), spent on the rows that
matter most to your role: a company's latest round, a status of the last ninety days, a company you would expect and
do not find. To open a page, use only
`C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe warehouse/thesis/read_page.py URL --find "word|other word"`
run from `C:/Users/Shared/Documents/erw-c996` (it obeys each host's robots file); never WebFetch, curl, a browser, an
archive or a cache. If web search is refused, say so and judge from the page. Today is 24 December 2026.

From pass 4 on (the owner's word of 24 December), three rules bind every page you open. First read
`docs/state/c996/hosts_closed.md`: open nothing on a host listed there, and report what a search result shows of
such a page as "by search result; not opened". Before any other page of a host, read that host's terms of use,
alone in their own command (`--links "terms|legal|conditions"` on its home page finds them); where they bar
robots, scrapers or automated access, open nothing more there and say so in part 5 (sec.gov and other .gov hosts
need no terms). And one page a command, at least ten seconds between two requests to one host. A thing you could
not open is still worth a line: say what the search result showed and mark it as not opened.

## What you write

One file, at the path your task names, plain markdown, no em dashes, in these parts:

1. **Would I pay.** Yes, no, or yes if. For what form (one report, a subscription, a data file), how much as a
   range, and from which budget. To whom you would forward it, and the note you would write above it, three
   sentences at most. If no, the one sentence you would send back.
2. **The first five minutes.** In order, what your eyes and hands did, with the seconds or minutes each took, the
   words you landed on, and the exact place you stopped and why.
3. **What I can decide with it.** The decisions of your own job this helps (name them: a first meeting, a seed
   check, a growth round, a co-investment, a map for a client), and for each what the thesis gives and what it
   leaves you to do yourself.
4. **What is missing**, ranked, most valuable first, at most fifteen, each one line and tied to a place in the
   thesis. Mark each: facts (never gathered), argument (the facts are there and the thesis does not use them), form
   (how it is laid out, drawn or said).
5. **What is wrong.** Each thing you checked on the web or against the thesis itself: the claim, what you found,
   where. Say plainly when a row you checked stood. A contradiction between two places of the thesis counts.
6. **Thesis or report.** Does it read as a venture firm's published thesis does, or as a market report with company
   cards attached? Which parts carry an argument and which only list. The voice: does it read like a person who
   knows the field, and does it say what it could not check.
7. **Score and the next point.** A score from 1 to 10, halves allowed. An 8 is a thesis you would pay for, or
   forward to your partner, as it stands with no note of caution. Do not be generous because it reads well. Then
   the three changes that would raise it one point.

Change no file but your own verdict. No commit, no push. Never use rm with a wildcard. Write no script unless you
need one, and then as a file under `runs/c996/readers/`, run by name. Reply in at most twelve lines: part 1 in one
line, the score, the top five of part 4, and anything you found wrong.
