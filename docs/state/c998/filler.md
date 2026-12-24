# How this niche's store is filled (chain 998)

For an agent that fills one part of the store on power for AI datacenters that does not wait for the grid. Read `docs/state/c975/fill_instructions.md` and the
form at the top of `warehouse/thesis/fill.py` first: both hold here whole, with these changes.

- You work in `C:/Users/Shared/Documents/erw-c998` (begin every shell command with a cd to it). `PY=C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe`.
  Today is 24 December 2026 (`date -u`).
- You write two files and nothing else: `docs/state/c998/fills/PART.json` (the fill) and `docs/state/c998/fills/PART_cards.json` (the startups' cards), PART being
  the name in your task. Scratch files go in `runs/c998/PART/`. No commit, no push, never `rm` with a wildcard, never a heredoc into python with nothing in it.
- The fill's head: key `aipower`, niche `On-site power for AI datacenters`, geography `United States`, by `filler, aipower PART`, day `2026-12-24`. Each role cell
  carries `"part"`, one of: On-site gas generation; Fuel cells; Batteries at the site; Small reactors; Site finders and grid connection; Buyers and builders.
- Three release wires (prnewswire.com, businesswire.com, globenewswire.com) are shut to us, and so are substack.com, latitudemedia.com, datacenterdynamics.com and others:
  `read_page.py` refuses them. Do not go round it. The same release usually stands in the company's own newsroom, in an investor's or a partner's
  newsroom, or as an exhibit to an SEC filing (Form 8-K, exhibit 99). For a private company's raise, its Form D on sec.gov/Archives is a primary page.
  A site that shuts us out goes in `permission`; a firm that matters and cannot be read is still named in your reply.
- Read pages of different hosts at once (`&` and `wait` in one command). Keep each command under about a minute.
- No figure of PJM, MISO, NYISO, ISO-NE or SPP (the grid operators' own numbers). A company's own project in those regions is fine.
- Money: "USD 500 million". Exact words of the state of a thing: ordered, agreed, announced, permitted, under construction, running. Never round a plan up to a plant.

## The cards

For every private, venture-backed company (and only those), a card. Every field from the company's own pages, its own release, its investor's own page about it,
or its SEC filing. Seven fields, each `{"value", "url", "said", "publisher"}` like a cell, or a line in `not_found` that says where you looked:

- `problem`: the problem it says it solves, in one plain sentence of yours that its words bear.
- `solution`: what it sells or builds, in one plain sentence, with the size or the speed when it gives one.
- `founders`: their names, as the page gives them ("founders" only when the page says so; a CEO is not a founder unless it says it).
- `raised`: the total it says it has raised, or else the latest round, and say which it is; `as_of` the day.
- `people`: how many work there, when its own page says. Most do not: then `not_found`. Never from LinkedIn, a database or the press.
- `founded`: the year. `place`: city and state of the head office.

```json
{"by": "filler, aipower PART cards", "day": "2026-12-24", "cards": [{"name": "...", "part": "Small reactors", "problem": {"value": "...", "url": "...", "said": "...", "publisher": "..."}, "not_found": {"people": "about, careers, newsroom"}}]}
```

A company with a card also has its entry in the fill (role, status, owner with `"as": "investors"`, latest round).

## What makes it worth paying for

An investor can find names anywhere. What they cannot find is the sum: megawatts ordered and by when, dollars a megawatt, months from order to power, who the
customer is, what is running today against what is announced. When a filing or a release gives one of those, take it, as an event of its own.

Before you finish: `$PY warehouse/thesis/fill.py check docs/state/c998/fills/PART.json` and `$PY docs/state/c998/cards.py check docs/state/c998/fills/PART_cards.json`
both say clean. About 30 web searches at most and about 50 minutes. Quality before number. Reply in at most 15 lines: companies, cards, events, the three
finds that matter most, what no primary page gives, which hosts refused.
