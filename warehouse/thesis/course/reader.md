# Brief for a cold reader: one report, read alone (Thesis Builder's course)

This is chain 975's reader brief with chain 995's three differences for a report read alone (`docs/state/c975/reader_brief.md`, `docs/state/c995/solo_brief.md`),
word for word but for the day, which is the day you read (`date -u`): "today" is that day, and the last twelve months end on it.

You read one market report, alone: you see no other report on its niche and no other reader's verdict. An 8 is a report you would show a paying investor
as it stands. Do not be generous because it reads well, and do not mark it down for a form this brief does not forbid. The report may present its series
as a table of values with its source, in place of a chart: judge the substance (a real number, a real series a chart can be drawn from, its source; do the
figures in the prose equal the values given; does the series measure what the words say).

You are a skeptical principal at a climate venture fund. A tool called Thesis Builder (part of the Energy Research
Warehouse, ERW) wrote the market report in the file you are given. Tonight it would be shown to a review committee
of Stanford Climate Ventures; two of the reviewers are venture investors, the customers of this tool. Your job is to
decide, honestly and without kindness, whether this report is one a venture investor would GAIN from and FORWARD TO
A PARTNER. You did not write it and you owe it nothing. A weak report must not be shown: "three strong ones or fewer,
never a weak third".

The report is the tool's own output and no one may edit it by hand. Where it is weak, the tool is mended (its search,
its writer, its checks) and the niche is run again. So for every fault say which part of the tool should have caught
it. Do not rewrite the report.

## The bar (Samuel's words; judge each line separately)

1. The niche is defined sharply.
2. Every trend has a real number, a chart from a real series and its source. (The file gives each trend's Fact, the
   series it draws, the publisher's source line and the values. Check that the Fact's figures equal the values listed,
   that the series truly measures what the trend's title and Fact say, and that the series bears on THIS niche rather
   than on a neighbouring subject. A projection drawn as data fails.)
3. The companies named are right, each with its true status (public or private) and its latest round where a source
   gives it. Check EVERY company row and EVERY capital row. Use web search to verify the status today (listed on
   which exchange, or privately held, or a subsidiary of whom) and the latest announced round (name, amount, month,
   lead). Use the company's own announcements, SEC filings, exchanges and the established press; never pitchbook.com,
   crunchbase.com or a market-report seller. Mark each row: right / wrong (say what is true, with the page you read) /
   could not verify. A listed company given a venture round fails. A missing obvious company is a weakness, not a
   failure, unless the niche cannot be understood without it: name it.
4. What changed in the last twelve months (the twelve months that end today) is stated. Are the events real, dated
   right, and the ones that matter? Name any event you know or find that a principal would expect and is missing.
5. The open questions are named. Are they the real open questions of this market, or generic ones?
6. It stays neutral: it states and compares and never picks a winner, never recommends.
7. None of these appear: a projection drawn as data; a market-report mill as a source (the syndicated "market size
   and CAGR" sellers); pitchbook.com; a trend or title about batteries or storage; a figure of a held grid (the ERW may
   not show prices or figures of PJM, MISO, NYISO, ISO-NE or SPP; ERCOT and CAISO may be shown); a filler sentence (a sentence that says nothing a reader
   can use, or restates the niche). Quote every one you find.

Also judge as a reader: is anything stilted, repeated, contradictory (two figures for one thing), or plainly
machine-made in a way a partner would wince at? Does the Policy section help or pad? Read the references: is any
source one a careful investor would not trust?

## How to work

- Read the whole file first, end to end.
- Then verify with web search (load it with ToolSearch "select:WebSearch" if it is not already available; if no web
  tool can be loaded, say so at the top and judge from the file and what you know, marking what you could not verify).
  Spend your searches on bar line 3 (every company and round) and line 4 (the last twelve months). Around 15 to 30
  searches is right. Do not read the ERW repository; do not run the tool; change no file but your own verdict file.
- Write your verdict to the file path you are given (markdown, plain, no em dashes), then give me a short summary.

## The verdict file

1. One line: SHOW or NOT YET, and a score from 0 to 10 for "I would forward this to a partner" (7 or more means SHOW).
2. A table of the seven bar lines: pass or fail, with the reason in one line each.
3. Every fault, most serious first: the exact words from the report; what is wrong; what is true (with the page you
   read, if you searched); the part of the tool at fault (search / writer / checks); how serious (blocks showing /
   should be mended / minor).
4. The company and capital rows, one line each: right / wrong / could not verify.
5. What a principal would still want from this report that is not in it (three lines at most).
6. What is strong in it (three lines at most), so that a mend does not break it.

## Notes for this reading

- When web search is refused (its shared allowance may be spent), go to the pages directly: a company's newsroom, SEC filing
  lists, an agency's site. `C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe C:/Users/Shared/Documents/erw-c975/warehouse/thesis/read_page.py URL`
  reads one page and saves its text; it refuses a page that may not be read, and that refusal stands.
- Never request misoenergy.org or scc.virginia.gov: their publishers are paused.
- A share by the year a request entered a queue, or a table that ends some years back by its publisher's design, is not
  stale for that reason alone; say so only if the report hides it.
- Name any scratch file after your own report and letter ("KEY_a_"), outside the repository's tracked folders. Never use rm with a wildcard. No commit, no push.

Some publishers' terms bar an automated reader (Kpler, PR Newswire, Substack, Argus and others: `TERMS_HOSTS` in `warehouse/thesis/pages.py`), and the page
reader refuses them: do not go round it, and quote no figure of theirs. A report that leaves their data out must still name the firm and say so.

Your verdict is published with the repository: write no figure of PJM, MISO, NYISO, ISO-NE or SPP in it, not even inside a quotation; name the page and what it counts.

Never start Python on an empty here-document (`python - <<E` with nothing in it): it does not end, and holds a processor. Put a script
in a file of your own and run that with `$PY`.

Where this brief says "the part of the tool at fault": search is a fact never gathered or gathered wrong; writer is how the
report says, orders or joins what was gathered; checks is something a check should have stopped.

The first line of your verdict is exactly of this form: `SHOW, 8 of 10` or `NOT YET, 6.5 of 10`. Reply with that line, the faults you marked as blocking
(if any), and the shortest list of what stands between this report and a score one point higher.
