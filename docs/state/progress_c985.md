# Chain 985 progress: the launch audit and the design directions

Energy Research Warehouse (ERW). samueloldlaptop (a code machine), one window, sessions 33000 to 33999 (free on every
file of origin/main at 21:50 UTC, 21 December 2026). Branch `wip/c985-launch` only, worktree `erw-c985`, cut from
origin/main at `528176c9d`. Started 21:42 UTC (13:42 PST), unattended, 24 hours and on. Model spend USD 0: no model API
is called. Nothing lands from this chain, and nothing about design lands without Samuel's pick. Builds are local only.
Real figures only on every page and mockup. `held_public` runs before every push.

The parts: A, the launch audit (`docs/reviews/launch-audit-2026-12-21.md`, first version by 19:00 PST); B, the skills;
C, three directions for the home page; D, three for Thesis Builder; E, the next pages in the audit's order, two each.
Pictures and recordings: `docs/reviews/design-2026-12-21/`.

**If this window stops here:** fetch, take the worktree `erw-c985` (or `git worktree add ../erw-c985 wip/c985-launch`),
copy `site/.env.local` from the main checkout, `npm ci` in `site/`. Part A belongs to chain 990 (the personal laptop) and Part B is done. No
production build on the old laptop (8 GB, out of memory): run `next dev -p 3985` in `site/` with `NODE_OPTIONS=--max-old-space-size=3072` and open only
the page being designed. The directions are in `site/app/design/`; films by `docs/state/c985/tools/record10.mjs`, read back by `sheet.mjs`; the
finished files and the README in `docs/reviews/design-2026-12-21/`. `site/lib/release.ts` holds a local open-pages switch: never commit it.
Go on from the last line below.

## Steps

- 21:42 UTC (s33000): start. The first `git fetch` failed without saying so in its exit code: ten files named
  `<ref> (1)` in `.git/refs` (copies of 15 December, each an ancestor of the real ref) stopped it. They were moved, not
  deleted, to `.git/stray-refs-2026-12-21/`; main then moved 772 commits, `e38008c16` to `528176c9d`, and the
  worktree was brought to it before anything was written.
- 21:49 UTC (s33000): precheck exit 0 from the main checkout (two runs from the new worktree failed on `daily_cap`: a
  worktree has no root `.env`). No freeze (`scripts/freeze.py status` exit 0).
- 21:50 UTC (s33000): Part B. NVIDIA SkillSpector does not install here: its YARA part has no build for Python 3.14, there
  is no compiler, and Windows Application Control refuses the Python 3.13 it could use. So every file is read instead, by
  three readers. genjutsu is left out: its condition was a clean scan, and it cannot be scanned here.
- 21:56 UTC (s33000): Part B installed on the branch: `hallmark` (the ERW wrapper: audit and polish only), `unslop-anything`, four of
  emilkowalski/skills, four of gsap-skills (words only, the library is not installed). `docs/tooling.md` has the table and what
  was left out; the three records are in `docs/state/c985/skills/`.
- 21:52 UTC (s33000): Part A. A local production build with every page open (an uncommitted switch in `site/lib/release.ts`, kept
  from git by `skip-worktree`), read with no cookie, so the audit sees what a stranger would; the model key and the service key
  are blank in this worktree, and the usage counter is blocked in the audit browser.
- 11:36 UTC, 22 December 2026 (s33001): the second window. Part C done as first versions: three home directions as working pages, with pictures at 1280 and 390
  px and a ten-second film each. Route 1 (the development server) works with 1.3 GB free at the start. The films need nothing installed:
  the page's clock is held, 300 frames are taken, and the browser codes them. Two faults found by reading the films back and mended: a colour range
  that washed out the fog panel, and a map label moved onto its neighbour. Next: Part D, three directions for Thesis Builder.
- 11:53 UTC, 22 December 2026 (s33002): Part D done as first versions: three directions for Thesis Builder, pictures, films, README. No report is shown, since none is
  approved. `still.mjs` passes on all six pages; AccessLint's faults mended. The launch audit is out (`docs/reviews/launch-audit-2026-12-22.md` on
  `origin/wip/c990-launch-audit`). Next: Part E, two directions each in its table's order: Research, Ask, the Lower 48 grid, one grid, Datacenters.
- 12:02 UTC, 22 December 2026 (s33003): Part E, Research and Ask, two directions each, from the approved findings and the stored answers. The five stored answers were
  added up again from their rows and agree. Next in the audit's order: the Lower 48 grid, one grid (ERCOT), Datacenters, Batteries, Generators, Board.
- 12:15 UTC, 22 December 2026 (s33004): Part E, the Lower 48 grid and one grid (ERCOT), two directions each, from the live set (`design_grid_data.mjs`). "The evening
  peak rolls west" was tried and dropped: the week's figures do not show it. Next in the audit's order: Datacenters, Batteries, Generators, Board.
- 12:28 UTC (s33005): Datacenters, two directions (dc-a, dc-b) with pictures, films and README section; next Batteries, Generators, Board, then the audit's order.
- 12:40 UTC (s33006, s33007): Batteries (bat-a, bat-b) and Generators (gen-a, gen-b), pictures, films and README sections; next the price board, then Storage, Curtailment, Queues, Policy, Map, Companies, Games.
- 12:50 UTC (s33008): the price board, two directions (board-a, board-b), pictures, films and README section; next Storage, Curtailment, Queues, Policy, Map, Companies, Games.
- 13:09 UTC (s33009 to s33011): Storage (storage-a, storage-b), Curtailment (waste-a, waste-b) and Queues (queue-a, queue-b), pictures, films and README sections; next Policy, Map, Companies, Games.
- 13:33 UTC (s33012 to s33014): Policy (policy-a, policy-b), Map (map-a, map-b) and Companies (firm-a, firm-b), pictures, films and README sections; next the two games, then Home and About as the audit lists them.
- 14:07 UTC (s33015): the battery game (play-a, play-b) and the EV game (ev-a, ev-b), pictures, films and README sections; Generators B refilmed (the recorder missed the last step; every film's end is now checked against its page); next About, then the audit's other pages.
- 14:19 UTC (s33016): About, two directions (about-a, about-b), pictures, films and README section; next Power prices, then the audit's other pages in its order.
- 14:46 UTC (s33017 to s33019): Power prices (prices-a, prices-b), ERCOT peak premium (peak-a, peak-b) and Where power is cheap (cheap-a, cheap-b), pictures, films and README sections; Demand growth, Supply, Severance, Battery awards and Local impact are written and next to be pictured.
- 15:29 UTC (s33020 to s33024): Demand growth, Supply, Severance tax, Battery awards and Local impact, two directions each, pictures, films and checks done.
- 16:58 UTC (s33025 to s33048): twenty-four subjects' pages are written, looked at and pass AccessLint; one job is filming them, and their README sections wait for it. The figures of the last seven subjects (s33049 to s33055: resource map, Ask ERCOT, problem sets, tour, data, terms, privacy) are built by `design_final_data.mjs`, `design_ground_data.py` and `design_tour_facts.mjs`, in that order; their pages come next.
- 17:23 UTC: the recorder no longer waits for its browser to die (170 s a film, now 66); the filming job was stopped for low memory after ten pages, so films go on in short runs.
- 18:23 UTC (s33025 to s33048): all forty-eight pages filmed and pictured; every film ends on its page's last picture; the stillness check now waits for the site's header, which swaps its menu late on a slow machine.
- 18:28 UTC (s33025 to s33030): README sections for Every state, Retail sales, Spare power, Congestion, Clean hours and Trade added, read against the films.
- 18:28 UTC (s33031 to s33036): README sections for the forecast, the network, datacenters by grid, the customer's battery, severance for a lease (no direction) and the queues map added.
- 18:28 UTC (s33037 to s33042): README sections for storage, its owners, the other queues, large loads, industry and AI's appetite added.
- 18:28 UTC (s33043 to s33048): README sections for one hub, a research card, the bill, one company, policy for one state and data faults added. Next: the last seven subjects (s33049 to s33055), whose pages are placed and not yet looked at.
- 18:49 UTC (s33049 to s33055): the fourteen pages of the last seven subjects looked at at both widths, mended (the resource map had counted the Great Lakes as land) and passed by AccessLint, tsc and eslint; films next.
- 19:22 UTC (s33049 to s33055): the last seven subjects filmed, pictured, checked and written up; the checks section brought up to date. (Corrected below: a few subjects were still missing.)
- 19:23 UTC: a pick list (58 subjects, 116 films) stands at the top of docs/reviews/design-2026-12-21/README.md. What is left is small: gen-a audited again, queue-b filmed again, and a look at the launch audit for a page passed over.
- 19:27 UTC: gen-a audited (no fault), queue-b filmed again (its first frame now has the full menu). Read against the audit's own list, these pages it calls ready still have no direction: Flex Alert scorecard, Grid conditions, Batteries in every place, Events, one event, a problem set, one stop of the tour, Demos, the in-review page. They are sessions 33056 on. The three explorers are second copies of pages that have theirs.
- 19:42 UTC (s33056 to s33060): Flex Alerts, Grid conditions, Batteries in every place, Events and one event: ten pages drawn, looked at at both widths, AccessLint, tsc and eslint clean; films next. Then the last four: a problem set, one stop of the tour, Demos, the in-review page.
- 20:19 UTC (s33061 to s33064): the last four subjects drawn, eight pages: a problem set, one stop of the tour, Demos, the in-review page. AccessLint, tsc and eslint clean. README sections for 33056 to 33064 and their pick-list rows are in. Still to do: films and pictures of the eight, and again of evnt-a, evnt-b, alrt-b and evts-a (words mended, and the dev server had been missing some of their styles). If a new page looks unstyled, run `next dev` on a fresh `site/.next/dev/cache`: it kept an old stylesheet.
- 20:35 UTC (s33056 to s33064): films and pictures of the last eight pages made, and of evnt-a, evnt-b, alrt-b, evts-a made again; every one plays, ends as its page does and stands still. Every page the launch audit calls ready now has its directions, 67 subjects. Next: every older film's last frame against its page once more, since the dev server had kept an old stylesheet.
- 20:55 UTC: all 134 films agree with their pages on a fresh stylesheet, Home A apart (it never stands still). The launch audit read again at `df07c7ff2`: no verdict moved, and every page it calls ready has its directions, except the three explorers (second copies of pages that have theirs) and the eight other events (Elliott's form serves them). Parts C, D and E are done; the chain waits for Samuel's picks, which start at "The pick list" in docs/reviews/design-2026-12-21/README.md. Nothing is landed. On a pick, the page is built from its direction in `site/app/design/` on a branch of its own.
- 03:36 UTC, 23 December 2026 (s33065): the 145 `erw-rec-profile-*` folders in Temp deleted, each by its own path (19.24 GiB free before, 23.55 after), and the recorder mended so
  that it takes its folder away. **The report view** is built: `/thesis/us-lng-export-terminals`, US LNG export terminals in eight tabs, view only, internal; pictures at both widths and a
  twenty-second film in `docs/reviews/design-2026-12-21/report/`, its section in the README. The landing row is C985-1 for window 1, on `wip/c985-report` (cut from main, the report view alone):
  `git show origin/wip/c985-report:docs/state/landing_request_window1.md`. **The chain stops here and waits for Samuel's picks: no further page directions.** To see the page on this laptop: `next dev -p 3985`
  in `site/`, then `node docs/state/c985/tools/report_see.mjs`.
