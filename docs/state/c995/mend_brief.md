# Brief for one mending pass on a report that fresh readers scored 7 to 8 (chain 995, 22 December 2026)

A market report was written from a checked store by an analyst under the brief
`C:/Users/Shared/Documents/erw-c995/docs/state/c995/agent_writer_brief.md`. Fresh readers then judged it and wrote
verdicts. None found a blocking fault; each listed what stands between the report and a higher score. You make one
mending pass, as the report's editor: every fault a reader named is either mended or answered in your note, and
nothing a reader praised is broken.

## What you are given (your task names the paths)

- the report as the readers saw it, and its writer's note;
- the readers' verdicts on it;
- the store the report was written from, and the ERW tables (read them as the writer's brief says: the helper, the
  interpreter and the rule about pandas are all there, and all of that brief's rules of writing still hold);
- the writer's scratch scripts for this niche, which you may read and copy from.

## The rules of the pass

1. **Read the writer's brief and all the verdicts first.** List every fault and every "missing" item the readers
   named, with which reader named it. Where two readers disagree, the stricter one governs.
2. **A fault of writing or of a sum is mended from the store and the tables.** A sum whose inputs were the wrong
   lines of a filing is redone from the right lines, which you read in the store's passage or on the filing's page.
3. **A fact the readers found outside the store may enter the report only if you open the page yourself and read
   it there.** Use web search to find the page and read the page itself; a search result's summary is not a
   reading. Prefer the primary page (a filing, an agency, the company's release) to a report about it. If you
   cannot open a page that gives it, the fact stays out and the gap is named in "What is not known" or "What this
   report leaves out". Give each such page a new source id after the store's last one, list it in the references
   with its title and address, and list all of them in your note under "Added to the store", with the passage you
   read. Never take a figure from a verdict's own words: a reader can be wrong.
4. **Test every "not given", "not stated", "none", "no ... appears" and "the only" in the report** against the
   store's passages for the sources the report cites. Where a cited page gives the thing, write it. Where the
   statement stands, keep it, and say it once: the phrase "the pages read" should appear only where a limit must
   be stated.
5. **Check the first page last.** Every finding must be supported in the same sense and with no stronger word by a
   section below, with any caveat the body gives carried into the finding's own words.
6. Keep the report's structure, its tables that readers praised, and its length limit (5,000 to 7,500 words before
   the references). If a mend needs room, cut what a reader called off the niche or repeated.
7. Recompute every arithmetic figure you touch in a script, and rerun the checks of the writer's brief: ids both
   ways, counts against rows, barred words, no em dashes.
8. Do not soften a true finding to be safe, and do not add a view, a forecast or advice.

## What you write

- The mended report at the path your task names. Its second line keeps the form of the original, with the number
  of sources updated.
- A note at the path your task names: a table of every fault (the reader, the fault in a few words, mended / stays
  with the reason / could not be settled), then "Added to the store" (id, address, the passage read), then what you
  were unsure of. Forty lines at most.

Read nothing in the repository beyond the files your task names and the tables. Change no file but your two and
your scratch files (named as your task says, in `C:/Users/Shared/Documents/erw-c995/runs/c995/agent/`). No commit,
no push. Never use rm with a wildcard. Write each script as a file and run that file. Begin every shell command
with `cd C:/Users/Shared/Documents/erw-c995`. When done, reply with: how many faults were named, how many mended,
how many facts were added from pages you opened, and anything a reader asked for that you could not give.
