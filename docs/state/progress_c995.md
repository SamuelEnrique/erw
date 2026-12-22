# Chain 995 progress (lab-desktop window 4, sessions 36000 to 36999)

The goal: Samuel's word of 21 December 2026. The Thesis Builder must be perfect and ready to sell by 4 January 2027, and
the ERW goes public that day with every tool that is ready. This window is the judgment the other windows lack: it
reads and tests, and builds nothing that lands. Branch `wip/c995-judgment` only, worktree `erw-c995`, from
`origin/main` with `origin/wip/c975-thesis-store` merged in. No file under `site/` or `warehouse/` is changed. No npm
install, no build, never the whole test suite. Model spend: USD 0 (no model API; the readers are agents of this
session).

**If this window stops here:** (21:28, 22 December) Parts A to D are written and pushed (A and B: `docs/reviews/review-2026-12-22-thesis-judgment.md`, evidence `docs/state/c995/part_a_account.md`; C: `docs/reviews/research-editor-proposal-2026-12-22.md`; D: `docs/reviews/review-2026-12-22-strangers.md`; the session report `docs/state/c995/report.md`). The chain's second prompt (21:22) added E and F, and E is running: the table "Part E" below says, niche by niche, which version is the newest, who has read it and what is running. An editor or reader that was running when the window stopped has left nothing committed: its report or verdict, if it finished, is on disk under `docs/state/c995/agent/` or `verdicts/` and may be committed as it stands; if the file is not there, start that step again from the table (the editor's brief is `docs/state/c995/course_brief.md`, the reader's `docs/state/c995/solo_brief.md`, and the prompts are in the decisions below). F (`docs/reviews/review-2026-12-22-thesis-offer.md`) is not yet written. To push: `bash docs/state/c995/push.sh` from the worktree's root.

## The four parts

| Part | What | Where it ends | State |
|---|---|---|---|
| A | Why the Thesis Builder stays at 6: the verdicts read, two reports written by hand from the store, three fresh readers each, the line by line account | `docs/reviews/review-2026-12-22-thesis-judgment.md` | written. Ten blind readers of four pairs all forward the report written outside the assembly. Agent-written reports read alone thirty times on six niches: seventeen 7s, two 7.5s, eleven 8s, all show. LNG has 8 from six readers of six after two editors' passes; pellets and renewable diesel stayed at 7 after two, home solar after one |
| B | The investor's five minutes: three investors open the best report | the same page | written, on the same page |
| C | The research editor: what Samuel's yes and no have in common, a proposed standard, tested on thirty findings | `docs/reviews/` (a proposal beside the present standard) | written: proposal with the test's results (six markers, two versions of the gates) |
| D | The stranger on 4 January: the launch audit's ready pages read by three strangers | one ranked list | written: `docs/reviews/review-2026-12-22-strangers.md` (first version of the audit, read at second hand) |

<!-- part E table begins -->
## Part E: the LNG course on five niches (second prompt, 21:22 UTC 22 December)

The course: an editor reads the report as its next reader will, then mends (`docs/state/c995/course_brief.md` over
`mend_brief2.md`); two fresh readers read the mended report, each alone (`solo_brief.md`); repeat until both give 8,
or four editor's passes have been made on the report. Versions are `docs/state/c995/agent/<niche>_agent<N>.md`
(`<niche>_agent.md` is the first), the readers' copy of each is under `docs/state/c995/blind/`, verdicts are
`docs/state/c995/verdicts/<niche>_solo<N>.md`.

| Niche | Before part E | Pass 1 | Pass 2 | Pass 3 | Pass 4 | Now |
|---|---|---|---|---|---|---|
| EV fast charging | written: 7, 7 | edited 22:06 (`ev_agent2.md`): 8, 7 (30 searches each) | editor running since 22:15 (`ev_agent3.md`) | | | `ev_agent2.md`, readers' copy `blind/ev_p1.md` |
| Geothermal | written: 7, 7 | edited 22:01 (`geo_agent2.md`): 8, 8, then two confirming readers 7, 7 (29 or 30 searches each): not confirmed | a mend of what the four named, running since 22:10 (`geo_agent3.md`) | | | `geo_agent2.md`, readers' copy `blind/geo_p1.md` |
| Home solar | written: 8, 7; pass 1: 7, 7 | (made before) | edited 22:07 (`homesolar_agent3.md`): 7, 7 (33 and 36 searches) | editor running since 22:15 (`homesolar_agent4.md`) | | `homesolar_agent3.md`, readers' copy `blind/homesolar_p2.md` |
| Wood pellets | written: 8, 7; pass 1: 7, 7; pass 2: 7, 7 | (made before) | (made before) | edited 22:17 (`pellets_agent4.md`): **8, 8, then two confirming readers 8, 7** (26 to 32 searches each): three readers of four at 8 | editor running since 22:26 on what the four named (`pellets_agent5.md`) | `pellets_agent4.md`, readers' copy `blind/pellets_p3.md` |
| Renewable diesel | written: 8, 7.5; pass 1: 8, 7; pass 2: 7.5, 7 | (made before) | (made before) | edited 22:18 (`biodiesel_agent4.md`): 8, 7 (30 searches each) | editor running since 22:28 (`biodiesel_agent5.md`) | `biodiesel_agent4.md`, readers' copy `blind/biodiesel_p3.md` |

Part F: `docs/reviews/review-2026-12-22-thesis-offer.md`, not yet written. Its trial: a writer with no store, on small modular reactors in the US (`docs/state/c995/agent_writer_brief3.md`), written 22:31 (337,865 tokens, 42 minutes, 60 searches), two fresh readers on it since 22:32; it wrote `docs/state/c995/agent/smr_agent.md`, a note beside it and a store at `runs/c995/store/smr_store.md` (outside git). A second trial on a niche of mostly private companies (direct air capture in the US): its writer running since 22:32, writing `docs/state/c995/agent/dac_agent.md`.
<!-- part E table ends -->

## Decisions made without a person

| UTC | Decision | Why |
|---|---|---|
| 10:57 | The merge's conflicts: `warehouse/thesis/run.py` from chain 975; the seven connectors, the derived script, four tests and `landing_request_window1.md` from main | The reports under study were written by chain 975's tool; the other files landed on main after the gate mended them. This branch lands nothing |
| 10:58 | The precheck was run as a dry run from the main checkout (6 of 6 passed), so the machine's duty mark was not touched | The prompt keeps this window's work in its own worktree; three other windows already hold the machine on duty |
| 11:16 | The blind copies differ from the originals only in the header line: the run's name and clock are taken out | A reader told "hand" or "tool" by a header would not be blind |
| 11:27 | Part B has six reads, not three: each of the three investors read the tool's best report, and three more of the same kinds read the hand-written one | The prompt asks for the best report; after the blind reading there were two candidates for "best", and the difference between them is the finding |
| 11:30 | The editor's proposal is in `docs/reviews/`, not beside the present note in `docs/methods/` | Every file of `docs/methods/` is built into the site; a proposal Samuel has not ruled on is not a method |
| 11:30 | Two of the seven findings of 10 December (the eastern grid's states and zone) are not among the controls | They turn on a held grid's figures |
| 11:30 | The NVIDIA post and the Black Friday post are described in the batch, not quoted | Their posted words are not in the repository; the NVIDIA line holds no figure because none could be traced to a file |
| 11:34 | Part D is read at second hand: the audit, its 72 reads and the pages' words in the site's source. No picture was seen | The audit's pictures are on the laptop and not in its branch; this window may not build the site. The list says so at its head |
| 11:36 | A third experiment was added to part A: two agents that had seen no verdict write an LNG and an EV charging report from the store under a written brief | The hand-written reports were written by a reader of 112 verdicts. Whether a fresh agent with a brief does as well is what decides the recommendation, and what gives a token cost |
| 11:43 | The gates were revised once after the first three appliers (`gates_v2.md`), and three fresh appliers read the same forty | The first version refused one of Samuel's two liked posts and cut the divorce line from the other. The second version was fitted after seeing that, which the proposal says |
| 12:36 | With the four parts pushed, two checks of the page's own doubts were begun: the two agent-written reports read alone by two fresh readers each, and two more niches (geothermal, the tool's lowest at 5 and 5; wood pellets, the smallest store) written by an agent | A score moves with what is read beside it, and Samuel's bar is of a report read alone. Four niches are few, and none was a weak one |
| 12:36 | The writer's brief now says that "session" is barred only as a word for this project's work | The EV writer had replaced "charging session" throughout |
| 13:25 | A fourth test was begun: one mending pass on the two reports nearest the bar (LNG, wood pellets), each then read alone by two new readers. A fact a reader found outside the store may enter only if the mender opens the page and reads it there | The page says an 8 is in reach and says it is not tested whether one pass gets there. That is the question Samuel's date turns on, and it can be answered today |
| 14:29 | A second pass was begun on the same two reports, of another kind: the editor first reads as the next reader will (each first-page claim against anything later, each dated source against its latest issue, the five main companies' last 90 days), then mends | The first pass mended what was named and the next readers found new things of one kind, a report behind its day. Whether that kind can be exhausted is what decides if reading and mending in turn ever reaches 8 |
| 15:13 | A yardstick was begun: one published report on the same market by a respected research house (found and saved outside git by an agent; the report itself is never copied into the repository), to be read by two fresh readers under the same brief | Wood pellets has now been read alone six times over three versions: 8, 7, 7, 7, 7, 7. Each version had fewer and lighter faults, and the score did not move. Before telling Samuel what the bar should be, I need to know what this reader gives to work a professional would pay for. If that is also 7, the bar of 8 is beyond the instrument, not the report |
| 15:26 | The yardstick is dropped, unread | Two reasons. Its question (can this reader give an 8 at all) was answered at 15:21 by the LNG report's 8 and 8. And nothing fitting could be reached: the agent found no open 2026 report of a research house on US LNG exports (one house's robots file bars this reader by name, another answered 403) and saved the nearest, the IEA's Global Gas Security Review 2026, 102 pages on the world's gas, which is another kind of document. Reading it under a brief written for a market report would measure the mismatch. The file stays outside git in `runs/c995/calib/` |
| 15:49 | The second editor's reading was folded into the writer's brief (`agent_writer_brief2.md`: draft, be the next reader, rewrite; a page the writer opens may add to the store) and tried on two niches no agent had written: renewable diesel (the tool alone: 6 and 6 at its last tries) and home solar (6 and 6) | The course that reached 8 costs about two million tokens and three hours. If the same reading done once by the writer gets there in one pass, the cost falls to a writer and two readers. This is step 7 of the page, and it can be tested today |
| 15:49 | A last narrow mend of the LNG report from its four verdicts, then two confirming readers; version 3 stays the report of record unless version 4 reads as well | What would be sold should not carry faults four readers named (a train's start that has slipped, two sales missing from a list). But a mend can break what was read, so it is read again before it replaces anything |
| 21:23 | Part E's "four passes" are counted on the report, with the passes made before the second prompt: wood pellets and renewable diesel have had two, home solar one, EV fast charging and geothermal none | The prompt says "repeat to 8 and 8 or four passes" of the LNG course, and the LNG report's course is counted from its first editor |
| 21:23 | A version that two readers both score 8 is read by two more fresh readers before it is called at the bar | About one fresh reader in five gives an agent-written report an 8 whatever is done to it (5 of 24); over fifteen pairs of readings a chance 8 and 8 is more likely than not. The LNG report was confirmed the same way |
| 21:24 | Editors of part E are given the two pages the next reader is given, and are told to check every company and capital row and the last twelve months first, reading pages directly where they can | That is where every reader spends thirty searches; the search allowance is shared and the readers need it more. Editors are started in two groups for the same reason |
| 21:49 | Part F is given one trial: a report on a niche chain 975 never gathered (small modular reactors in the US), written by an agent with no store, then read alone by two fresh readers | The offer is a niche the buyer names; every report so far was written from a store the pipeline had gathered, so neither the cost nor the score of the offer is known without it. A niche with listed and private companies and an agency's dockets, one an energy investor would name |
| 22:18 | Geothermal's 8 and 8 was not confirmed (the two confirming readers gave 7 and 7), so its course goes on: the mend already running was sent the two new verdicts and is counted as its second pass | All four readers named the same first-page faults, which that mend was already briefed on; a second editor started beside it would have worked on the same file |
| 22:32 | Part F is given a second trial, on direct air capture in the US | The first trial's niche has listed companies and an agency's dockets; a buyer who is a venture investor is as likely to name a market of private companies, where the judgment page guessed the course is weakest. Search has not been refused to any reader tonight, so the allowance bears it |

## Steps

| UTC | Session | Step |
|---|---|---|
| 10:53 | 36000 | Start. Sessions 36000 to 36999 free (no commit on any branch names one, no report in `archive/sessions/`). `git fetch`; worktree `erw-c995` and branch `wip/c995-judgment` from `origin/main` (578d7259fe); `origin/wip/c975-thesis-store` (1879715ae5) merged, 14 conflicts settled as above. Precheck dry run 6 of 6; no freeze. `origin/wip/c990-launch-audit` does not exist yet |
| 11:10 | 36001 | Part A. Twelve agents of this session tallied chain 975's 112 verdicts into one file a niche under `docs/state/c995/tally/` (brief: `docs/state/c995/tally_brief.md`); `docs/state/c995/tally_count.py` counts them. Scores 4 to 7, mean 5.79, none at 8; by try 4.67, 5.17, 5.83, 5.98, 6.11, 6.30; faults a reading 14.7 at try 1 and 12.2 at try 6; in each niche's last try 62% of faults are of composition and 35% of the store; rows marked right 975, wrong 38, not verified 76 |
| 11:10 | 36001 | Part A. The renewable gas report written by hand from the same store and tables: `docs/state/c995/hand/rng_hand.md`, 113 sources, about 6,400 words against the tool's 9,900 |
| 11:15 | 36002 | Part A. Blind copies of the pair (the header's run name and clock removed, nothing else changed), order drawn by `random.SystemRandom`; three fresh readers started under chain 975's reader brief with `docs/state/c995/blind_brief.md` |
| 11:24 | 36003 | Part A. The uranium report written by hand: `docs/state/c995/hand/uranium_hand.md`, 117 sources (113 of the store, four ERW tables), every sum redone by a script; blind copies and three readers as for renewable gas |
| 11:26 | 36004 | Part A. Renewable gas, three blind readers: hand 7.5, 7 and 7.5 (show), tool 6, 5 and 6 (not yet). All three forward the hand-written one. None gives an 8 |
| 11:32 | 36005 | Part B. Six investors' reads (`docs/state/c995/investors/`, brief `docs/state/c995/investor_brief.md`). Part C. The proposal (`docs/reviews/research-editor-proposal-2026-12-22.md`), the batch of forty (thirty filmed year-end findings and ten controls, shuffled) and my own marks, committed before any applier read |
| 11:35 | 36006 | Part A. Uranium, three blind readers: hand 7.5, 8 and 7 (show), tool 6, 6 and 5.5 (not yet). All three forward the hand-written one. Which letter was which is now in `docs/state/c995/part_a_account.md` |
| 11:37 | 36007 | Part A. `docs/state/c995/agent_writer_brief.md`; each niche's store cut from the tool's first prompt without its rules (`runs/c995/store/`, outside git); two agents begun |
| 11:41 | 36008 | Part A. `docs/state/c995/part_a_account.md`: the tally, the blind table, thirteen lines of what the hand-written report does with the tool's rule that forbids each, what the tool does better, the hand-written reports' own faults |
| 11:42 | 36009 | Part C. Three appliers on the first gates: of the thirty filmed findings they refuse 22, 23 and 21 (my marks: 19); all four markers refuse the same 19. All eight weak controls refused by all. But the NVIDIA post is refused by all three and the divorce line is cut by all three |
| 11:46 | 36011 | Part D. Three strangers' reads (`docs/state/c995/strangers/`, brief `docs/state/c995/stranger_brief.md`) and the ranked list of twenty. Checked in the source by me: the release line reads the path alone, `/datacenters` opens on the held list, no address to write to in About, Terms or Privacy, the reviewer cookie's date, the license record of the datacenter table |
| 11:51 | 36013 | The page for Samuel, first draft (parts A and B). Part B's ranked list counted from the six files |
| 11:53 | 36014 | Part D read again against the audit's second version (1d5db783d7, rows C990-31 to C990-42): items 8 and 13 now have rows; items 1, 2, 3, 4, 7, 10 and 12 have none |
| 11:56 | 36015 | Part C. Three more markers on the gates' second version; the results in the proposal. Of the thirty filmed findings refused: 17, 20, 19; all six markers refuse the same 17; the divorce post kept; NVIDIA one clause short |
| 12:07 | 36017 | Part A. The EV charging report an agent wrote under the brief (353,133 tokens), read blind by two: agent 8 and 7.5, tool 6 and 5.5 |
| 12:34 | 36020 | Part A. The LNG report an agent wrote under the brief (157,896 tokens), read blind by two: agent 8 and 8, tool 6.5 and 6. The page for Samuel, the evidence file and the session report (`docs/state/c995/report.md`) finished |
| 12:49 | 36023 | Part A. The two agent-written reports read alone by four fresh readers: EV 7 and 7, LNG 7 and 8. The page corrected: the paired 8s were lifted by what was read beside them |
| 13:10 | 36025 | Part A. Wood pellets written by an agent (345,684 tokens) and read alone by two: 8 and 7 (the tool's own: 6 and 6) |
| 13:25 | 36028 | Part A. Geothermal written by an agent (208,420 tokens) and read alone by two: 7 and 7 (the tool's own: 5 and 5). The page, the evidence file (sections 6 and 7) and the report brought to these results |
| 13:57 | 36030 | Part A. The wood pellets report mended once by an agent (203,822 tokens): 23 faults named, 21 mended in full or part |
| 14:07 | 36031 | Part A. The mended pellets report read alone by two new readers: 7 and 7 (before: 8 and 7) |
| 14:15 | 36032 | Part A. The LNG report mended once by an agent (196,450 tokens): 37 faults named, 31 mended in full or part |
| 14:28 | 36033 | Part A. The mended LNG report read alone by two new readers: 7 and 7 (before: 7 and 8) |
| 14:31 | 36034 | Part A. The mending test written into the page, the evidence file (section 8) and the report; a second pass begun |
| 14:56 | 36036 | Part D. The launch audit's check of the twenty items added to the strangers' review. Part A: the two second-pass editors still at work |
| 15:00 | 36037 | Part A. The wood pellets report after a second pass (232,249 tokens), the editor reading as the next reader first |
| 15:10 | 36039 | Part A. The LNG report after a second pass (368,187 tokens); two new readers of it begun |
| 15:11 | 36040 | Part A. The twice-mended pellets report read alone by two new readers: 7 and 7. No fact found wrong; the faults are now in the reasoning of three first-page findings |
| 15:21 | 36042 | Part A. The twice-mended LNG report read alone by two new readers: 8 and 8 (13 searches and 1 before the allowance ran out) |
| 15:25 | 36043 | Part A. The page, the evidence file (section 9) and the report brought to the second pass; the doubt about the readers' searches written down |
| 15:38 | 36045 | Part A. Two check readers of the LNG report's third version begun, asked to use their full searches |
| 15:48 | 36047 | Part A. Two check readers of the LNG report's third version with 26 and 21 searches: 8 and 8. Four fresh readers of four at 8, read alone |
| 15:49 | 36048 | Part A. The writer's brief, second version; writers begun on renewable diesel and home solar; a last narrow mend of the LNG report begun |
| 16:13 | 36049 | Part A. The two writers and the LNG mender still at work; times of 15:49 corrected to the clock's |
| 16:36 | 36055 | Part A. One pass under the second brief read alone: home solar 8 and 7, renewable diesel 8 and 7.5. Written into the page and the evidence file (section 10). An editor's pass on each begun |
| 16:50 | 36058 | Part A. The LNG report's fourth version read alone by two confirming readers: 8 and 8. Six readers of six at 8 over two versions; the fourth is the one to show |
| 17:29 | 36066 | Part A. An editor's pass on the two reports of the second brief, read alone: home solar 7 and 7, renewable diesel 8 and 7. The page's first part rewritten as the whole answer with one table; a second editor begun on renewable diesel |
| 17:52 | 36067 | Part A. The session report brought current; the second editor of the renewable diesel report still at work |
| 18:10 | 36068 | Part A. The renewable diesel report after a second editor's pass (147,034 tokens) |
| 18:21 | 36070 | Part A. That version read alone by two new readers: 7.5 and 7. The page, the evidence file (section 13) and the report closed on it. Nothing running |
| 21:25 | 36071 | Part E begun (the chain's second prompt: the LNG course on five niches, and part F, the offer page). `docs/state/c995/course_brief.md` written: what thirty readings add to the editor's brief. Editors started on EV fast charging and geothermal (first pass) and home solar (second pass) |
| 21:31 | 36072 | Part E. Editors started on wood pellets and renewable diesel (third pass each). Part F: `docs/state/c995/agent_writer_brief3.md` written, the writer's brief for a niche with no store, for a trial of the offer |
| 21:49 | 36073 | Part F. The trial of the offer begun: a writer given only a niche's name (small modular reactors in the US), web search and the ERW tables, no store. Part E: five editors at work |
| 22:02 | 36074 | Part E. Geothermal's first editor's pass done (163,364 tokens, 37 minutes, 17 searches); two fresh readers started on it |
| 22:07 | 36075 | Part E. EV fast charging's first editor's pass done (344,524 tokens, 42 minutes, 35 searches); two fresh readers started on it. Three local commits were made again as one at 22:04: two had taken in editors' half-written files (nothing of it was pushed); files are added by name from here |
| 22:07 | 36076 | Part E. Home solar's second editor's pass done (138,244 tokens, 42 minutes, 29 searches); two fresh readers started on it. Six readers now reading: geothermal, EV fast charging and home solar |
| 22:10 | 36077 | Part E. Geothermal after its first editor's pass, two readers alone with 30 searches each: 8 and 8, no blocking fault, no wrong row in 45. Two confirming readers started on the same version, and a narrow mend of what the two named (as with LNG's fourth version) |
| 22:15 | 36078 | Part E. Home solar after its second editor's pass, two readers alone: 7 and 7 (33 and 36 searches; no blocking fault; both found on other hosts what the report says could not be opened). Its third editor started. EV fast charging after its first pass: the first reader 8 |
| 22:15 | 36079 | Part E. EV fast charging after its first editor's pass, two readers alone: 8 and 7 (30 searches each; no blocking fault; every status right). Its second editor started |
| 22:17 | 36080 | Part E. Wood pellets' third editor's pass done (349,381 tokens, 46 minutes, 21 searches); two fresh readers started on it |
| 22:18 | 36081 | Part E. Geothermal's first-pass version read by two confirming readers: 7 and 7 (four readers: 8, 8, 7, 7; none with a blocking fault or a wrong row). The 8 and 8 is not confirmed; the mend that was running was given all four verdicts |
| 22:18 | 36082 | Part E. Renewable diesel's third editor's pass done (108,797 tokens, 47 minutes, 13 searches); two fresh readers started on it |
| 22:26 | 36083 | Part E. Wood pellets after its third editor's pass, two readers alone with 26 searches each: 8 and 8, no blocking fault, no wrong row. Two confirming readers started on the same version, and its fourth and last editor on what the two named. Renewable diesel after its third pass: the first reader 7 |
| 22:28 | 36084 | Part E. Renewable diesel after its third editor's pass, two readers alone with 30 searches each: 8 and 7, no blocking fault, no wrong row. Its fourth and last editor started |
| 22:32 | 36085 | Part F. The trial report written from nothing in 42 minutes (small modular reactors: 337,865 tokens, 60 searches, about 100 pages read, 86 sources); two fresh readers started on it |
| 22:32 | 36086 | Part F. A second trial begun: a writer with no store on direct air capture in the US, a niche of mostly private companies |
| 22:36 | 36087 | Part E. Wood pellets' third-pass version read by two confirming readers: 8 and 7 (four readers: 8, 8, 8, 7; none with a blocking fault or a wrong row). Its fourth editor, already at work, was sent both verdicts |
