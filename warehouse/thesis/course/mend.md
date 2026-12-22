# Brief for the editor, second half: mend the report (Thesis Builder's course)

You read this report as its next reader and wrote what you found. A second reader has since opened every page and marked each cell; what was right is in
the store, and the store's text has been written anew. Sources keep their numbers; new pages have new ones. Now mend the report.

Read `warehouse/thesis/course/writer.md` first: all its rules hold, the one hard rule before any (every figure from the store or an ERW table, every sum
in the figures file). Then your own note of the first half, the list of the cells that were not kept (your task names it: nothing of them may enter),
and the store.

1. **Every fault a reader named is mended or answered in your note.** Where two readers disagree, the stricter one governs.
2. **What your own reading found is worked in**, where it belongs: a later figure takes the earlier one's place, and the earlier stays only as history, with
   its date.
3. **What a reader praised is not broken.** Keep the structure and the tables they praised. If a mend needs room, cut what a reader called repeated or off
   the niche. 5,000 to 7,500 words before the references.
4. **Test again** every "not given", "none" and "the only" that is left against the store's passages.
5. **The first page last**: every finding against the section that carries it, in the same sense, with its caveat; no title resting on one month; no price
   set against another on an unlike basis without a word.
6. Do not soften a true finding to be safe. Add no view, no forecast, no advice.

Copy the earlier version's figures file and bring it to the new text. Run `python warehouse/thesis/course_check.py REPORT FIGURES SOURCES` until clean.

You write the new version of the report, its figures file and a note of at most 40 lines (a table of every fault: reader, fault in a few words, mended or
stays and why; then what your own reading added). No other file, no commit, no push, never rm with a wildcard. Reply in at most twelve lines: faults
named, mended, what stays, what was added.
