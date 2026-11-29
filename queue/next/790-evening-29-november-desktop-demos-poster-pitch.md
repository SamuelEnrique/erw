# Chain of 29 November 2026, evening: sessions 11800 to 11999, data machine (lab-desktop), one window, unattended: what the poster and the pitch need by tonight: three ten-second demos of the real tools, fresh screenshots, one page that plays all three, the held prices out of the public files, and the newsletters switched off before the key returns

machine: data

Written by Claude in chat with Samuel on 29 November 2026 at about 15:50 PST and uploaded by him to `queue/next`. It is not a machine's successor file, and no machine writes a successor to it. Folder: `C:\Users\Shared\Documents\erw`. Model: Opus 5.5, high effort. ONE Claude Code window on the desktop. Run it unattended. Do not stop to ask questions. Model spend USD 0: call no model API. No heredocs or long inline scripts: use the Edit and Write tools, and put scripts in `runs/`.

## Why this chain

Samuel's poster for CS193T is due Monday 30 November at 23:59 PST, and the same poster goes to Rice. His pitch to Stanford Climate Ventures follows. Both show three tools: the network of power flows among the balancing authorities, what a battery earns, and what a datacenter pays for power. The poster's three screenshots are from October. He wants, for each tool, a ten-second demo that plays by itself and shows what the tool does and how it works: on the poster as a QR code, in the pitch as one page with all three playing. He ruled on 28 November that a demo is a scripted recording of the real page on real data, not an animation, and that one tool is made first for his ruling. He lost a day, so tonight the sample is made first and the rest follows without waiting on him. Two rulings of his are also carried out here because they have a clock: the held grids' prices leave the public files, and the newsletters stop before the API key returns on 1 December at 00:00 UTC.

## The two machines tonight (who owns what)

| Machine | Chain | Owns |
|---|---|---|
| Desktop (this one) | 790 | every landing; every warehouse table; the demos (`motion/demos/`, `docs/reviews/demos-2026-11-29/`, `site/app/demos/`); the workflows under `.github/workflows/`; the three demo pages' code tonight |
| Old laptop | 795 | `docs/reviews/rulings-decided-2026-11-29.md` and `docs/reviews/for-samuel-2026-11-30.md`; the menu (`wip/ready-nav-menu`); the ruling branches it requests |

**The three demo pages are frozen tonight:** `/cost-of-power/battery`, `/cost-of-power` and the network view. No landing moves a figure on them until this chain's part F is done, so that the poster, the recordings and the site agree. The old laptop requests no such row tonight, and the desk lands none.

## Rules

- **The rules of chain 760 hold word for word** (`queue/done/760-weekend-28-november-desktop-desk-regions-forecast.md`, and through it chain 701 and the owner's rules of 16 November), with these changes:
- **Session numbers** 11800 to 11999, each checked free on origin/main and every branch first.
- **Tonight the demos come before the desk.** The old laptop's requested rows are landed only after part C is pushed, and then between parts, never in the middle of one.
- **A demo is the real page.** Each recording is of the production site as Samuel sees it signed in, driven by a script: a pointer that moves, real hovers, real choices. Nothing is staged, sped up beyond what is said, redrawn or typed over. Every figure seen in a recording or a screenshot is the page's own on the day, and is written down beside it with its table and source.
- **No held figure in any recording, screenshot or file.** Only grids whose data is public-licensed are chosen or shown (ERCOT and CAISO for prices; EIA's public figures for the network). If a held grid's cell is on screen it must read "license needed". A frame that shows a held figure is a fault: the take is discarded.
- **No new brand decision.** Type, colors and the mark are `docs/brand.md` and `motion/src/brand.ts` as they stand. No music, no voice, no character.
- **Memory.** One render or one browser at a time, in the foreground. No background render (one stopped session 9901).
- **The site stays private.** `site/lib/release.ts` gains no live line. The new page of part E is in review like every other; opening it to visitors is Samuel's word alone.
- **No waiting and no watching.** While a gate or GitHub's checks run, the next part is worked in another worktree. No commit that only says the window waits.
- **Never end idle.** After part G, part H, until Samuel stops the window or the weekly limit.

## The start (session 11800, long end 0:20)

1. Precheck. `git fetch origin`; `main` at `origin/main`, anything local not on origin pushed first as `wip/c790-local-2026-11-29`, nothing discarded. Free disk and memory written down; under 20 GB free, this machine's own landed worktrees are removed first.
2. This chain's file taken, if the command that started the session has not already done it. Chain 760 is closed: `queue/next/761-resume-chain-760.md` removed in one commit, its open items copied one line each into this chain's progress file under "Taken over, for part H".
3. The resume file `queue/next/791-resume-chain-790.md`, committed alone and pushed, its text the lines between BEGIN and END below without those two words. A session that takes a resume file first writes the same text under the next number up (to 794).
4. `docs/state/progress_c790.md`: one line a step, its state and session, pushed after each.

BEGIN
# Resume of chain 790

machine: data

Chain 790 was interrupted. First put this same text back in queue/next/ as the next number up to 794, named NNN-resume-chain-790.md, committed alone and pushed. Then read queue/done/790-evening-29-november-desktop-demos-poster-pitch.md whole and docs/state/progress_c790.md, and continue chain 790 from the first step not marked done, under that file's rules, with the next free session number in its range. Write no other queue file.
END

## Part A: one gate first, so the pages say the right words before they are recorded (pushed within the first 45 minutes; part C starts while it runs)

1. **The held prices out** (Samuel's yes of 29 November to decision 1 of `docs/reviews/weekend-2026-11-28.md`): `wip/ready-held-out`, with the steps that decision lists for its landing (the two deals files copied aside on this machine first; the four findings cards redrawn). The repository's history is not rewritten: one line for Samuel says it still holds the old copies.
2. **The 18 word-only branches** of part 4 of that page (his yes of 28 November): the battery and generator audits' word fixes and the three others. No figure moves.
3. Landed through `scripts/land_check.py` as chain 701 did, snapshots before and after, every difference marked.

## Part B: the newsletters off before the key returns (landed tonight; the key returns 1 December 00:00 UTC)

1. **The Digest and the Roundup stop** (Samuel's ruling of 28 and 29 November): neither is written nor sent. Their schedules are switched off in the workflow files by one named switch that one line turns back on; nothing is deleted.
2. **No model step spends by itself when the key returns.** Every step of every scheduled job that calls a model (the news and policy scoring, the brief, the fun fact, any extraction) stays skipped, by a switch the workflows read, until Samuel approves an amount in chat (his rule of 16 November). The steps that call no model go on as they do today: the daily chart and insight, drawn by code, stays on the site.
3. **What it has cost:** `docs/reviews/api-spend-2026-11-29.md`: the model spend by month since September and by step, from the spend records the repository and the health table hold, each figure with where it was read; and for each step now off, what a month of it cost when it ran. A figure the records do not hold is written "not recorded", never estimated.

## Part C: the battery demo, the sample (pushed to main within two hours of the start)

1. **The script of ten seconds, three beats, written first in three lines:** what a battery earned (the headline and the revenue chart, a hover that reads a month), is it worth building (scenario A beside B), what matters most (the sensitivity chart). ERCOT, the page's defaults.
2. **Recorded** from production at 1080 by 1080, 30 frames a second, with a pointer drawn so that the eye can follow it. For the browser's video use the tool this machine already drives its page reads with; if it cannot record, Microsoft's `playwright` package from npm, installed in a scratch folder under `runs/`, never added to the site's dependencies.
3. **Two options of the same take, for Samuel's ruling:**
   - **A, the page alone:** the recording full frame, the tool's name on the first half second, the ERW mark and the address on the last second.
   - **B, in the approved look:** the same recording set inside the video frame he approved for his posts (`motion/src/Post.tsx`'s header, a plain descriptive title, the source line), nothing of that file changed.
4. **Each option as an MP4 and as a looping GIF,** under `docs/reviews/demos-2026-11-29/`, with `docs/reviews/demos-2026-11-29.md`: the two GIFs shown one above the other so that the page itself plays them, the three beats in words, every figure seen with its table and source, and one line: "Reply A or B to Claude in chat."
5. Pushed. Part D starts at once; nothing waits for the ruling.

## Part D: fresh screenshots of the three tools (after part A's landing is deployed)

For each of the three pages, as it opens and after its most telling choice: a PNG at twice the screen's resolution, 1280 px wide, saved beside the demos, named for the tool and the date. Beside each, in the review file: the headline figure on it, its period, its table and source, so the poster's caption can be written from it. Any figure on the poster draft that these supersede (the battery's USD 80.40 per kW, the datacenter's USD 33.73 per MWh of 10 October) is set beside today's.

## Part E: one page that plays all three, `/demos` (new, in review)

`/demos`: the three demos side by side, each playing by itself, muted and looping, each with the tool's name and one line of what it shows, each opening its tool. `/demos/battery`, `/demos/network`, `/demos/datacenter`: one demo each, full width, for a phone. Until the other two demos exist, their places say so plainly. A QR code for each of the three addresses and for `/demos`, as PNG and SVG beside the demos, each checked by reading it back. The page is in review and in no menu. One line for Samuel: the QR codes open nothing for a stranger until he says to open these four addresses to visitors, and the other way is to upload the three files to a video site and send the links.

## Part F: the network and the datacenter demos

In the form Samuel rules for the sample. If no ruling is in `docs/state/progress_c790.md` (he pastes it to this window) three hours after part C was pushed, they are made as option A and both options are rendered for the battery only. The network: the flows among the authorities, a day played, one authority opened. The datacenter: a load described, what it pays grid by grid, the All grids tab with its large-load rules. Three beats each, written first. Then parts D and E brought up to date, and the freeze on the three pages ends: one line in the progress file says so.

## Part G: the three pages ready to be shown live

Each page taken through its demo's beats by hand at 1280 px and on a phone's width as a stranger in a pitch would: it opens in under two seconds, nothing overlaps, every hover answers, the back button holds. A fault that changes no figure is fixed with a test and landed. A fault that would change a figure is one line for Samuel.

## Part H: after part G

- The desk: the old laptop's requested rows, in order.
- The three utilities on `/equities` that print their parent's figures as their own (Consumers Energy, Southern California Edison, Pacific Gas and Electric; the equities audit of 28 November): fixed at the cause, with a test.
- The Redivis storage: a table of every table's size in the draft, largest first, with what fills the quota, in `docs/reviews/redivis-storage-2026-11-29.md`, for Samuel to send to Ben.
- Chain 760's open items, as the start copied them.

## The last session

- `docs/state/note_2026-11-29_data_c790.md` in short bullets, kept current: where each demo, screenshot and QR code is, by full address; the figures on each; what landed; what was switched off and how to switch it on; what waits for Samuel, in plain words.
- The resume file removed; `.venv\Scripts\python.exe scripts\chain_queue.py next`, and the file it prints run the same way. No file: part H goes on.
