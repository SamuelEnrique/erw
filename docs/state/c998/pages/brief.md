# The composed pages of this thesis (chain 998, session 42120)

Samuel's word, 24 December 2026: write the best version in the format of `next-generation-geothermal.pages.json` (branch `origin/wip/c1002-thesis-look`, copied to `runs/c998/geo.pages.json`; read it whole first: its shapes, its length of line, its tone).
You write `docs/state/c998/pages/on-site-power-for-ai-datacenters.pages.json`: the words and the rows of a paper of pages, one claim a page, one drawing a page, that a site draws. No file under `site/` is touched and nothing is built.

## What it is written from

`docs/state/c998/agent/aipower/aipower_v4_after.md` (the checked report), `store5.md` in the same folder (the fifth pass, marked by second readers), the three short editions in `docs/state/c998/editions/` with their sums files (the newest, tightest wording), and
the strangers' verdicts (`aipower_v4_after_a.md`, `_b.md`, `_c.md`; `docs/state/c998/editions/*_1.md`, `*_2.md`): what they praised leads, what they called dense or machine-made goes. `docs/state/c998/charts/*.csv` hold rows for the drawings. No web page is opened, no new fact is made.

**What was found wrong after the report (these win over `aipower_v4_after.md`):** the mended editions `docs/state/c998/editions/*_after.md` with their `*_after_changes.md`, their sources in `store5.md` (parts p6). The proofs `*_proof.md` list older slips. Where the report and a mended edition differ, the edition holds. STL Partners' source S615 is closed: nothing from it.

## The pages, in the reader's order

Keep geothermal's keys where this niche has the same thing, with the same shape inside, so that the same components can draw them; where it has none, a new key built from the same blocks (`head`, `deck`, `title`, `unit`, `legend`, `rows`, `cols`, `text`, `source`).

| Key | Page | The claim it carries |
|---|---|---|
| `niche` | first page | `head`, `deck`, `one` (the one drawing), `sides` (what a backer believes, the opposite, what the record shows), `why` (the year in dated events, done and due), `draft`, `insideHead`, `inside`, `words`, `marks` |
| `wait` | The wait | how far away the grid is, and the months of waiting that pay for a plant |
| `late` | Who pays | the clause on a late utility, landlord by landlord (in the place of geothermal's `wells`: the evidence nobody else has) |
| `map` | What runs | the sites by state of the plant, never added across, and the count for the country with whose count it is |
| `trends` | Promises | twelve dated promises against what the same firm says now |
| `cost` | Cost | a megawatt by what the price buys, and the megawatt-hour |
| `return` | Return | the owner's return as told and by our sum, with what it assumes; `terms` only if the sum can be run on a page from the numbers given |
| `compare` | Contracts | terms, and what is owed when the buyer leaves or the grid arrives |
| `exit` | Afterwards | what a machine has fetched, and what the plant is worth when the grid arrives |
| `rules` | Rules | Texas' halt and dates, federal air rules, the states |
| `capital` | Capital | the year's money, kinds kept apart |
| `investors` | Investors | who stands in three or more |
| `first` | Open problems | the seven problems, and what would leave no company in each |
| `startups` | Companies | all 34 by rung |
| `buyers` | Buyers | who buys, what runs, what is ordered |
| `believe` | Beliefs | for and against, with the reading that would show each wrong |
| `unknown` | Not known | dated answers, and what could not be found |
| `sources` | Sources | `head`, `deck`, and `of`: every id used, `{id, title, publisher, url}`, from `sources5.json` |

`full` says that the thesis in full is `aipower_v4_after.md`.

## Rules

- A headline is one sentence with a verb and the finding, at most 25 words. A deck is one or two sentences. A block of text is at most 70 words. If a page needs more, it is two pages.
- Every figure carries its mark beside it: [S65], [T5], [a] for our own sum. Numbers in `rows` are numbers, not strings, when they are drawn; each drawing names its `unit` and its `source` line.
- A drawing earns its place: it shows a comparison the words cannot. `about` says in one line for each page which drawing, from which rows.
- States of a megawatt are never added. A seller's word is told as a seller's. What only the press tells has no figure and no mark. No figure of PJM, MISO, NYISO, ISO-NE or SPP. No closed host. No advice, no ranking, no "we" but for "our sum". No em dash. A reading of a law says so.
- Plain and warm, a little dry; no clipped phrase without a verb outside a table; nothing that sounds translated.
- `python docs/state/c998/pages/check.py` passes: valid JSON, every mark known and in `sources`, every marked figure held by its source, lengths, dashes, closed hosts.

Write only that file, `docs/state/c998/pages/sums.md` for new sums, and scratch under `runs/c998/pages/`. No commit, no push, never rm with a wildcard. Nobody answers questions. Reply in at most 12 lines.
