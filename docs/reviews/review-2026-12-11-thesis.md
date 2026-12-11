Not cleared (so far): nuclear restarts and uprates stopped after three failures, best 6 and 6 (try 9); datacenter time to power best 5 and 5 (try 7), try 8, the last, being written; model spend USD 11.58 of 15.

# Thesis Builder, 11 December 2026: the year's events gathered before the writer (chain 875, window 2)

Draft, written while the chain runs; the first line is made true at each step and at the stop (20:00 PST, 04:00 UTC).

## What was asked

Read the eighteen failed verdicts and table what the year was missing and why (no spend); build the stage that gathers a
niche's last twelve months from primary pages before the writer starts, and the check that a fresh reader's list of
expected events is searched for, not trusted; nuclear restarts and uprates first, until two fresh readers each give 7 or
more under the unchanged rules of 6 December, or three more failures; then datacenter time to power. The bar was not
edited.

## The table of what was missing, and why

`docs/state/c875/missing_year.md` (no model call): five causes, each with the verdicts that name it and where it is
mended.

## The scores

| Niche | Try | Run | Reader A | Reader B | What blocked |
|---|---|---|---|---|---|
| Nuclear restarts and uprates | 7 | `c240bf`, assembled `76823f` | NOT YET 5 | NOT YET 5 | an NRC letter on rod position rules read as an uprate (Comanche Peak); Google and Constellation's 890 MW agreement of 6 October 2026 absent |
| Nuclear restarts and uprates | 8 | `a8ed36`, assembled `d76432` | NOT YET 5 | NOT YET 5 | Alva Energy's Series A (USD 33 million, February 2026) absent; the stage "deploying at scale" beside a count flat since 2021; the NRC's expected list from an undated copy |
| Nuclear restarts and uprates | 9 | `4ab6d9`, assembled `5c3762` | NOT YET 6 | NOT YET 6 | trend 2 is US nuclear generation, the whole fleet's; Timing repeats its own bullet; Holtec's cost-share for small reactors among the Capital rows while the Crane and Palisades restart loans are absent. Both readers found every company row, Capital row and dated event they checked right |
| Datacenter time to power | 6 | `996829`, assembled `17e716` | NOT YET 4 | NOT YET 4 | Texas out of date (the governor's election of 3 November 2026; ERCOT's pause on energizing loads of 75 MW or more still in force); neither trend measures how long a datacenter waits for power; Giga Energy's USD 465 million is equity and debt, not an equity round. Every venture round's amount, month and lead held |
| Datacenter time to power | 7 | `fb187d` | NOT YET 5 | NOT YET 5 | The three charts measure power plants' waits, not loads' (ERCOT's large-load series stood unused); events told twice; seven Policy lines repeated the year's list; the PUCT's rule of 18 September and Alphabet's purchase of Intersect missing. Every company row and every capital row right for both readers; the Texas events of November and December current |

Nuclear stops here: three failures from today, as the chain's line set. The one cause still standing, in both readers'
words of try 9: the report is an accurate digest of the year, not an analysis. Its trends are what the warehouse holds
(a count of approvals flat since 2021, the whole fleet's output), not the megawatts of uprates and restarts the year
contracted, which no table of the warehouse yet holds.

## How the year was gathered, and what a reader should know about it

- The stage reads the primary pages it holds for their dated events (`events.py --from-pages`), hands a fresh reader the
  niche and the twelve months and no list (`--blind-check`), looks up each private company's latest round
  (`--rounds-check`), and looks up leads written down beforehand (`--leads-file`). A lead is never a fact: an event
  joins the store only from a page read in that pass, with its address, its date and the passage.
- The datacenter leads files were written from what earlier readers named missing: `runs/c875/leads_dc.txt` from the
  readers of datacenter tries 4 and 5 (10 December), `leads_dc2.txt` from those of try 6 and `leads_dc4.txt` from those
  of try 7 (today), `leads_dc3.txt` from the Capital lead's own sources. Each try had two new readers, who saw no earlier
  verdict and no leads file; the leads only steer a search, and each event stands on its own page. A named event that
  no page read in the pass answered added nothing.
- Two lines the rounds check drew for companies of a like name (Prometheus, Base Power) were taken out of the datacenter
  store by hand, each with its reason in the store's log (`runs/c875/drop_event.py`); the rule that asked for them was
  mended. No report was edited by hand: each was assembled again by the tool (`--assemble-from`).

## Rows for window 1

In `docs/state/landing_request_window2.md`.
