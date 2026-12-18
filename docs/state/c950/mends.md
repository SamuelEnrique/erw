# Chain 950: the Thesis Builder mends for the run of 1 January 2027, as changes on `wip/c950-thesis`

Internal. From `docs/reviews/thesis-diagnosis-2026-12-17.md` (chain 945), in the order Samuel set on 18 December: mend 2,
mend 5, mend 1, mend 3. Each item: what the readers of chain 930 wrote, the change under `warehouse/thesis/`, its test
and what it measures on chain 930's stored reports (`docs/state/c930/reports/`, 38 reports, 32 read by two readers each).
No model call; every test runs with no key. None of it has run with the tool's own writer, whose key is shut until
1 January. Chain 930's changes C1 to C110 are on main and none is done twice here; where a mend here stands on one of
them, the line says which.

## Part A, mend 2: the check that takes out empty lines (session 28000)

**Seen.** A line that says nothing was named in 62 of the 64 verdicts and held the score down in 46. The three kinds the
diagnosis names: a line that only counts its table (LNG try 3, both readers: the Companies lead "only counts the table's
rows"), a policy line with no link to the niche (geothermal try 5, reader a: the Utah S.B. 132 line "never says how the
bill bears on geothermal"), a second telling of one event (time to connect try 4, reader b: "Five of seven Policy lines
reappear in the timeline").

**Change.** `warehouse/thesis/empty_lines.py`, called by `run.market_report` after the report is assembled and before
its references are read off it (so a source only a line taken out cited is not listed). Nothing is rewritten: a line
stays as written, or goes, and every line taken out is in the run's log with its rule and its reason.

| Rule | Goes | Stays |
|---|---|---|
| Counts its table | A sentence of the Companies lead or the Policy lead whose subject is the rows themselves, sorted or described in the present tense ("The companies are six listed owners ..."), whose subject is the table, or that points at the list under it. A long sentence that points only in its last clause loses that clause | A sentence with a sum of money, a share or a physical quantity; a sentence that says what companies did ("Two buyers ... signed the year's long contracts") |
| No link to the niche | A Policy line whose title and why name no word of the niche's name, of a sub-segment's name or of a term the report defines, and no company of the Companies table | A line that names any of them; a longer word may hold the niche's word (connect in interconnection). Words every niche shares (energy, power, plant, rule, federal) link nothing |
| Why is its title | A why line whose content words its own title already holds: the why is taken off | The line itself, with its title |
| Second telling | A Policy line for an act the last twelve months already tell, when it is a title alone or its why says what the twelve months' sentence already says; the second Policy line for one document; the shorter of two lines of the twelve months for one act of one day and page | Every event of the twelve months against Policy (a reader looks there for the year: LNG try 5, reader a, fault 5); a Policy line whose why says, in words of its own, what the act does |

One act is the same month and one of: the same page, the same document's number (a bill's, an order's, a docket's), or
the same day with most of the title's words.

**Not done by this check**, and why: the stage's word (C90 changed it; the page's badge is the site's), an out-of-scope
item, a term, a risk, an open question (no rule here can tell a needed one from a needless one), and the Capital lead
(Part B writes its rule). A procedural notice is not taken out as such: three of the four Policy lines of uranium try 3,
the one report that cleared, are notices and a proposed rule, and neither reader called them filler.

**Test.** `tests/test_session28000_empty_lines.py`, 29 tests. With the 28 test files that load `warehouse/thesis/`
(`docs/state/c950/thesis_test_files.txt`): 810 pass, 9 skipped, at 340dd6a18 on the portable laptop,
`OPENBLAS_NUM_THREADS=1`, `RESEARCH_GENERAL=off`.

**On the stored reports** (`python warehouse/thesis/eval/empty_on_stored.py --lines`; the table and every line:
`docs/state/c950/empty_lines_on_stored.md`). `warehouse/thesis/eval/stored.py` reads a stored report back into the shape
the tool builds; no line of the 38 is left unplaced.

| | Count |
|---|---:|
| Lines of the kinds the check reads (the two leads' sentences, Policy lines, lines of the twelve months), 38 reports | 517 |
| Taken out (57 in the 32 reports a reader judged, 2 in first tries no reader saw) | 59 |
| of them: counts its table (30 Companies leads, 1 clause of a Policy lead) | 31 |
| of them: no link to the niche | 10 |
| of them: why is its title | 2 |
| of them: second telling (all 16 under Policy; none from the twelve months) | 16 |
| Reports a reader judged that lose no line | 0 of 32 |
| Lines taken out that a reader called useful | 0 |
| Acts still told under Policy and in the twelve months, each in words of its own | 24 |

- **How "called useful" was read.** Each verdict's section "What is strong", whole, and every sentence elsewhere with a
  word of praise, is searched for the line's own marks (a document's number, a name with the line's words beside it, the
  name of its section). Two lines taken out are named there, and each was read in its verdict:
  - Curtailment try 3, the CPUC's Decision 26-02-057. Reader a lists "the D.26-02-057 orders" under "Every figure I could
    check traces exactly"; the same reader's fault 7 says the decision "is new resource procurement, which the report's
    Scope puts out of bounds" and "mentions curtailment once in its 4,854 lines". Accurate, and outside the niche.
  - Time to connect try 5, the list's line for H.R. 2347. Reader a praises "The Policy paragraph on H.R. 2347", the
    section's lead, which stays whole; the line under it says what the twelve months' line of 3 December says, and
    reader b writes that Policy "repeats the timeline".
  The script exits 1 if a line taken out is named in a reader's praise and has not been read (`READ` in the script).
- **The Companies leads.** 30 of the 32 reports that have one open "The companies are ..." or "The companies make ...",
  and all 30 go. 22 of those reports have a reader who named that sentence as filler; in the other 8 no reader named it
  as filler or as useful (uranium try 3, the report that cleared, among them). The two leads that stay (curtailment
  try 4, EV try 5) say what companies did, and no reader called them filler.

**For Samuel's ruling.**
- **One act in two sections, each in words of its own: 24 pairs are left.** Chain 930 asked this on 15 December (keep
  the design, one section only, or the second line pointing to the first) and the diagnosis says a second telling goes.
  This check takes out the telling that adds nothing and keeps a Policy line that says what the act does. Taking the
  other 24 out as well is one line of code (`take_out` returns them as `left`), but in the verdicts a missing event held
  the score down in 32 of 64 and a missing law in 16, against 4 for a repeat: I left them, and count them in every run's
  log.
- **A Policy section can come out empty of lines.** Curtailment try 5 keeps its Policy paragraph and none of its four
  lines (two name no word of the niche, two say again what the twelve months say). The rule is the same for every niche;
  whether a paragraph alone may stand as Policy is yours.
- **The call that writes the Companies lead still asks for it** ("who the companies are and what kinds they fall into",
  `docs/state/c930/report_format.md`). The check takes the sentence out when it is only that. Changing the instruction
  so the writer says what the companies did in the year is a writer's-instruction change, to be tried with the key.
