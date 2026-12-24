# How the missing facts are gathered (chain 998, session 42101)

You fill one gap in a store of facts on power for AI datacenters that does not wait for the grid. Work in `C:/Users/Shared/Documents/erw-c998` (begin every shell command with a cd to it).
`PY=C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe`. The report that lacks the facts is `docs/state/c998/agent/aipower/aipower_v4_after.md`: read only the parts your task names.

## A host's terms come first, in a step of their own

1. For each host that is not a government's: `$PY docs/state/c998/closed.py host HOST`, alone, and READ what it prints before you ask that host for any other page. It reads the front page and the terms.
   For a subdomain (investors.x.com) check x.com too: the parent's terms bind.
2. **Closed** (on `docs/state/c998/closed_hosts.txt`, or its terms bar robots, scraping or automated means, or forbid copying or reuse of the facts): open nothing more there, by any tool. Write the host and its words down.
   **Open**: terms read, no such word. **None shown**: no terms page found: use it only when no open host says the same, and mark it so.
3. Government hosts (federal, state, county, a court, ERCOT) need no terms check; their robots files still bind.
4. Pages are read only with `$PY warehouse/thesis/read_page.py URL` (`--links` for the links, `--chars N` for more). It obeys robots files; its refusals stand, do not go round them. Never a web fetch tool, never a browser,
   never curl. One exception: a government's data file that is no page (xlsx, csv, zip) may be fetched once by a small script of yours in `runs/c998/PART/`, after its robots file was read, with the same identity string as `read_page.py`.
   Never an e-mail address in any header.
5. Never: pitchbook.com, crunchbase.com, sellers of market reports, misoenergy.org, scc.virginia.gov. **No figure of the grid operators PJM, MISO, NYISO, ISO-NE or SPP**, not even in a quotation.

At most 15 web searches (load with ToolSearch "select:WebSearch"; standard mode). A search result is a lead, never a source. ERW tables may be read (`C:/Users/Shared/Documents/erw/warehouse/output/*.csv`), never written.

## What you write

One file, `docs/state/c998/fills/PART.json` (UTF-8, no em dash anywhere, a quoted dash becomes a plain hyphen):

```json
{"part": "PART", "by": "gatherer, PART", "day": "2026-12-24",
 "cells": [{"id": "x1", "claim": "one plain sentence that stands alone: who, what, how much, as of when, in which state (ordered, permitted, running)", "url": "...", "title": "...", "publisher": "...", "date": "2026-11-18 or open", "said": "the page's own words that bear the claim, at most 60 words"}],
 "hosts": [{"host": "...", "verdict": "open | closed | none shown | government", "terms": "address of the terms page", "words": "its words on automated readers, or 'no word'"}],
 "not_found": ["what you looked for, where, and that it was not there"],
 "press_only": ["what only the press tells: paper, month, one sentence, no figure"]}
```

- One fact a cell. The exact word of state. A figure you work out says "(computed)" and how. Money as "USD 500 million".
- A claim never says more than its page. A secondary page that reports another's count says whose count it is.
- What you cannot find is worth as much as what you find: `not_found` is read.
- Write nothing else outside `runs/c998/PART/`. No commit, no push, never rm with a wildcard, no heredoc into python with nothing in it. If something would wait for a person, take the safe answer and write it down.

About 40 minutes. Reply in at most 12 lines: how many cells, the three that change the report most, what does not exist on an open host, which hosts are closed.
