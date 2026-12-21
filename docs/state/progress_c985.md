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
copy `site/.env.local` from the main checkout, `npm ci` in `site/`, and go on from the last line below.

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
