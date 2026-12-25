# The words of the site: the brief (chain 1007, 25 December 2026)

The site opens on 4 January 2027. A stranger gives a page ten seconds. You write the words that make them stay.

You write words only, in files under `docs/state/c1007/pages/`. Another chain puts them on the site after Samuel has marked yes or no. You change nothing under `site/`.

## What you hand in

One file for each of your pages: `docs/state/c1007/pages/<file>.json`. The list of pages, with each file's name, is `docs/state/c1007/pages.csv` (your letter is in the column `helper`). **Copy the shape of the finished example, `docs/state/c1007/pages/industry.json`, field for field.** For each page:

| Part | What it is |
|---|---|
| `question` | The question the page answers, as a visitor would ask it aloud. 18 words at most, ends with a question mark. It is not printed on the page |
| `menu` | The page's name in the menu, today's and the new one. Samuel chose the menu names on 12 October 2026; keep one unless a stranger would misread it, and then say so in `doubts` |
| `title` | Says plainly what the visitor is looking at. 10 words at most, 6 is better. No colon, no wit, no brand word |
| `line` | One sentence under the title with **one real figure and its date**, copied from the page's own data file. 36 words at most, 25 is better. `template` is the same sentence with `{fields}` where the figure and its date go, so that the page can fill them in every day |
| `first` | The one thing to try first: one instruction, one control, what it will show. 24 words at most. Name the control by the label you gave it. Where a page has nothing to press, say what to look at first |
| `controls` | Every button, menu, box, tab, fold, link that acts, and hover the page itself writes: today's label, the place in the code, the new label, and why. Keep a good label and say "Kept". Where the options of a menu are codes or unclear, give an entry for the options too |
| `terms` | Each word a non-specialist would not know, in your new words or left standing on the page, with a definition of **under fifteen words** and no number in digits |
| `messages` | Every empty, waiting, held-back and error message the page can show, today's words and new ones. A good one says what happened, why if known, and what to do next |
| `uses` | Words this page uses today in a sense that another page may not share: `{"word", "means_here", "at", "quote"}`. This is the evidence for settling clashes, so be generous |
| `gain` | `{"score": 1 to 5, "why": "..."}`: 5 when today's words would lose a stranger in ten seconds and yours would not |
| `doubts` | What Samuel or the next chain must know: a word you were unsure of, a figure you could not use, a fault you met. Short |

## The order of work, page by page

1. Read the page's code: `site/app/.../page.tsx`, the components it draws, the lists of words in `site/lib/`. Every quoted word of today carries its place as `site/path/file.tsx:line`, from this worktree.
2. Read what a stranger said of the page on 22 December: `git show origin/wip/c990-launch-audit:docs/state/c990/reads/<page>.md` (the names: `git ls-tree -r --name-only origin/wip/c990-launch-audit docs/state/c990/reads`). It names what lost them.
3. Look for your pages in `git show origin/wip/c1003-numbers:docs/reviews/review-2026-12-25-numbers.md`: the figures and statements a check found wrong this week. **Never use a figure it calls wrong, and never repeat a statement it calls untrue**; write the true one.
4. Write the file. Run `docs/state/c1007/check.py <file>` until it shows no line that begins with E. Read each line that begins with W and mend it unless you have a reason.

Finish a page's file before you start the next, so that nothing is lost if you are cut off.

## The voice

ERW speaks as an institution of record: **authoritative, plain, warm, a little dry**. Short common words. The figure before the adjective, and usually instead of it. A person wrote it who knows the subject and respects the reader's time.

- No hype, no filler, no clever titles, no exclamation mark, no rhetorical question on the page, no "explore", "discover", "insights", "at a glance", "not just X but Y", no lists of three for rhythm, no sentence that would fit any website.
- **No em dash anywhere, in any file.** Do not type one, and do not type its escape either. Use a comma, a colon or a period.
- Never begin by talking about the page ("This page shows", "Here you can"). Begin with the subject.
- Say what a figure is. "A Texas battery could have earned ..., had every price been known in advance" is honest; "batteries earned" is not, and nor is "at most" or "the most": a finer model earns about 9 percent more (docs/methods/battery_earns_algorithm.md, 4.11).
- ERW never says what will happen, what to buy, or why something happened unless its source does.
- US spelling (color, gray, neighbor, canceled). "Datacenter" is one word. Power is in MW, energy in MWh, prices in USD.
- In a sentence: "22 December 2026", "September 2026", "USD 43.54 per megawatt-hour", "25.3 percent". Never a code (`HB_HUBAVG`, `eia860m`, `TH_SP15_GEN-APND`): say "the Texas average", "Southern California".
- Never "today", "yesterday", "now" or "latest" for a figure: its date does that work.
- Words for the people who build the site never reach a visitor: session, chain, ruling, live set, table names, "held", "entity", "series".
- Warmth is a clause, not a joke: a comparison a person can picture, a word of help when something is missing.

## The figure

- One figure in the line. It answers the page's question; a count of our own tables never does.
- It is copied from the page's own data file: `site/data/...`, or `site/public/...`, which is not checked out here: read it with `git show origin/main:site/public/<path>`. `file` names it, `expr` is a short Python expression over `d` (the file, loaded) that gives the figure, `date_expr` the same for its date. The checker computes both again. Prefer a figure that stands in the file as it is; work one out only where the page itself prints the same one, and say so in `how`.
- `text` is exactly what the sentence prints (rounded is fine), `date` exactly how the sentence prints the date. If the sentence says the date another way ("in the summer of 2025"), explain in `date_how`.
- Many pages read a database, not a file, so there is nothing here to copy from. Then look for a committed file under `site/` or `docs/` that holds the same figure for the same place and day (another page's data file, the digest in `docs/digest/`), use it and name it. If none does, write the line with **no figure at all**, give the `template` with its fields, and put the reason in `line.no_file`. Never a figure from memory, never one worked out by guess.
- **Never** a figure of PJM, NYISO, ISO-NE or MISO prices, of a deal, of a single datacenter, of a share price, or anything the site marks "license needed".

## The words are the same on every page

`docs/state/c1007/terms.csv` holds the settled words. **Where a term is in it, copy the definition exactly**; the checker compares. Its third column names the words it replaces: do not use those in a new sentence. A term that is not in the list gets its definition from you. If you think a settled definition is wrong, keep it and say why in `doubts`.

Three cells that look alike and are not: **license needed** (we have it and may not show it), **not in ERW** (we do not have it), **not published** (the source left it blank).

Decided by Samuel already, not to be changed: the menu's group names; "Research", not "Automated Analysis"; "license needed"; MISO's "paused while terms are reviewed"; the reuse line "You may quote this and reprint the chart. Credit: Energy Research Warehouse, from ..."; the headlines and captions on Research cards, which are in Samuel's own voice.

## What every page shares

The header, the menu, the footer and the shared pieces (`site/components/tool/*`, `site/components/look/*`, `NoData`, `TimeChart`, `Term`, the downloads line, the source line, the folds "Decisions on this page" and "Method", the chart and table switch, "Reset", the Ask panel, the in-review label) are written once, in `shared.json`, by helper A. The others leave them out and write only what their own page writes.

## Rules of the machine

- This laptop is shared with two other windows and has little memory. No build, no browser, no dev server, no `npm`, no `node`, no warehouse table, nothing from the network, no `git fetch`. No git command that writes: another hand commits.
- Work in the worktree: begin each shell command with `cd /c/Users/lossa/Documents/erw-c1007 &&`. Python is `/c/Users/lossa/Documents/erw/.venv/Scripts/python.exe`.
- **Data files are often one line of a megabyte. Never `cat` or `grep` one.** See its shape with `docs/state/c1007/shape.py <path> [depth] [key.key.key]` (it reads `site/public/...` from git by itself).
- Write files with the Write tool, never through a heredoc: this machine's shell loses backslashes. A script of your own goes in your scratch folder, not in the repository.
- Keep commands quick: read the part of a file you need.
- Never edit another helper's file, `terms.csv`, the checker or this brief.
- Nobody can answer a question. Choose the safe answer and write it in `doubts`.

## Your last message

At most 40 lines: the files written and the checker's last line; the pages that gain most and why, one line each; the words that clash; what you could not do. The detail stays in the files.
