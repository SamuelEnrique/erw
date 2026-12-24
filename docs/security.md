# Security: every item, closed or open

Energy Research Warehouse (ERW). The one list of the security review's items and where each stands. Written by session 371 (20 October 2026, the roadmap's item 7) from the review itself, [`docs/reviews/2026-10-10-security.md`](reviews/2026-10-10-security.md) (session 177, with the four "Session 301" lines of 19 October), and checked again against the code, the database's catalog and the site on 20 October 2026. The review keeps the full account of each item (what is exposed, the fix, the risk of the fix); this file keeps its state. A session that closes an item changes its row here and names its commit.

States: **closed** (fixed and verified, with its commit or session), **open: Samuel** (needs the owner's ruling or a step only he can take; the choice is spelled out below), **open: a session** (needs no ruling; why it was not done yet is said), **noted** (nothing to do until something else happens).

## How session 371 checked

Every read below is a read: nothing was written to the database, to Supabase Auth or to Vercel. The outputs are in `runs/chain_oct20d/s371/` on the code machine (not in git).

| What | How | Result |
|---|---|---|
| Row-level security, every table of schema `public` | `python warehouse/supabase/verify_rls.py --catalog` | exit 0, 0 mismatches: row-level security on for all 25 tables; the anon key reads the eight public ones and is refused (401, 42501) on every other |
| Migration 034's effects (H3, M1, L6) | the catalog, in a read-only transaction | no insert policy on any table of `public`; the anon role holds no `INSERT` on `site_api_calls`, `game_scores`, `game_plays`, `subscribers`; no `UPDATE` or `USAGE` on any sequence of `public`; no `EXECUTE` on `site_ask_admit` |
| The default privileges (M6) | `pg_default_acl` | unchanged: what `postgres` or `supabase_admin` creates in `public` is granted to `anon` and `authenticated` (tables `arwdDxtm`, sequences `rwU`, functions `X`) |
| The `search_path` of the lock and scheduler functions (L7) | `pg_proc.proconfig` | unchanged: `erw_lock_*` and `erw_db_size` pin `search_path=public`, `erw_dispatch` `public, extensions` |
| Sign-ups in Supabase Auth (L8) | `GET /auth/v1/settings` with the anon key | `disable_signup: false`, the email provider on, `mailer_autoconfirm: false` |
| The chart library's integrity (M5) | the file fetched once from cdnjs, hashed, and cdnjs's own published hash read from `api.cdnjs.com` | 1,034,102 bytes; its SHA-384 is `ECHARTS_SRI` in `site/components/echarts.ts`; its SHA-512 equals the SRI cdnjs publishes for `echarts/5.6.0/echarts.min.js` |
| The site's dependencies (H2, L9, L10) | `npm audit --json` in `site/` after `npm ci` | 5 advisories, all high, all one chain: `eslint-config-next` 16.3.8 through `@next/eslint-plugin-next`, `fast-glob`, `micromatch` and `braces` (GHSA-vfj7-8cjw-p6xm), that is L9; the only fix offered is `eslint-config-next` 14.2.35, a major step back. Nothing on `next`, `react` or any package the site ships |
| The headers, the form, the internal pages, the routes' refusals | `node scripts/check-security.mjs` and `node scripts/check-csp.mjs` on the local build | see the session report, `archive/sessions/SESSION_371_REPORT.md` |

## The list

| # | Item | State | Commit or proof |
|---|---|---|---|
| H1 | The internal token travels in addresses | **open: Samuel** (the old link's retirement and the token's rotation); the scripts' part closed | session 301 (`52174f26`): every check script opens the internal view by the form; S2 below closes the five pages that still needed the token |
| H2 | Next.js advisories | closed | session 177: `next` and `eslint-config-next` 16.3.8; `npm audit` of 20 October: no advisory on `next` (above) |
| H3 | The anon key could write the cost ledger | closed | site side session 301 (`52174f26`); migration 034 applied (catalog read of 20 October above). One look remains for Samuel: item 3 below |
| M1 | The same for the game's tables, the subscribers and the question counter | closed | with H3 |
| M2 | Limits per address held in one instance's memory | closed | session 177, `site/lib/guard.ts`; migration 028 applied (`site_rate_counts` in the catalog) |
| M3 | The sign-up form as a mail cannon | closed | session 177; the day's ceiling with 028 |
| M4 | Security headers | closed | session 177; the full policy enforced in session 301 (`52174f26`). One step left, **open: a session**: drop `Content-Security-Policy-Report-Only` from `site/next.config.ts` (`CSP_REPORT_ONLY`) on or after 26 October 2026, a week after it was set beside the enforced header, then run `check-security.mjs` (it asks for the report-only header today, so its line changes with it) and `check-csp.mjs`. Not done on 20 October: the week is not over. Session 421 (21 October, chain 021): check-csp also opens the four pages and views chain 019 added in review (`VIEWS` in `check-csp.mjs`); the proof of the enforced policy on a build was not run (the database gate stayed closed from 13:31 to 14:22 UTC; the commands are in session 421's report); the drop itself was not made: it is not due before 26 October 2026, and this machine's permission check refused an unattended session's edit that removes the header; it is a person's, on or after that day **Session 1501 (6 November 2026, chain 158): done.** The report-only header is dropped from `site/next.config.ts`, the enforced policy the one header; `check-security.mjs` now wants no report-only header, and `check-csp.mjs` is the gate's step on every landing (97 pages, 0 violations on 6 November). |
| M5 | The chart library from a public host | closed | session 177 (`ECHARTS_SRI`); the "one look by a person" the review asked for is done: cdnjs's published hash matches (above) |
| M6 | A new table is open to the anon key until someone closes it | **open: Samuel** | item 4 below |
| M7 | Python dependencies with advisories | **open: Samuel** | item 5 below; not read again on 20 October |
| M8 | A script through a news feed or a model's words | closed | session 177, `site/lib/markdown.ts` |
| L1 | Input sizes | closed | session 177 |
| L2 | Same-origin on the internal routes | closed | session 177 |
| L3 | `/terms` on the address | closed | session 177 |
| L4 | The internal cookie is a fixed digest for 90 days | **open: Samuel** | item 6 below |
| L5 | The old link compares the token with `!==` | **open: Samuel**, with H1 | goes with the link's retirement (H1): the link's code is pinned word for word by `tests/test_session177.py` until then. The pages' `?token=` checks (`token !== want`) go with it |
| L6 | The anon key's `UPDATE` on four sequences | closed | migration 034, applied (catalog read above) |
| L7 | `search_path = public` on the lock and scheduler functions | **open: Samuel** | item 7 below |
| L8 | Sign-ups enabled in Supabase Auth | **open: Samuel** | item 8 below |
| L9 | The linter's packages (`braces`, `micromatch`, `fast-glob`) | **open: Samuel** (listed, not applied) | only `npm audit fix --force` changes them, and it installs `eslint-config-next` 14: a major step back for the linter; the packages run on a developer's machine, never in the site. Item 9 below |
| L10 | `sharp`, `source-map-js` | closed | session 177 (`npm audit fix`) |
| L11 | No `robots.txt` | mended, session 30075 (22 December 2026) | `/robots.txt` and `/sitemap.xml` name the open pages of `site/lib/release.ts` and no other |
| L12 | `check-values.mjs` could not run | closed | session 177 |
| L13 | A long read by the anon key | noted | the anon role's 3-second statement timeout is the control |
| S1 | The proxy and the battery page compared the internal cookie with `===` (found by session 371) | closed | `a04d463e`: `cookieOpens` in `site/lib/release.ts`, the same constant-time comparison `internalOk` and the form's door already made |
| S2 | Five internal addresses still needed `?token=`; the refund finder wrote the token into its own links and form, and `check-values.mjs` opened the two drafts with it, so each landing's check against production put the production token in a production address (found by session 371) | closed | `e5eeac60`: `/severance/finder`, `/severance/finder/download`, `/severance/lease/real`, `/reports/draft/shape-premium` and `/reports/draft/ai-gigawatts` open with the internal cookie (an address with `?token=` still opens them); the finder writes the token into a link only when its own address brought it; `check-values.mjs` reads the drafts with the cookie |
| S4 | `check-csp.mjs` proved the chart library's integrity hash on `/storage`, which has drawn its charts in SVG since the shared chart set moved and no longer loads the library, so the proof failed on a page that no longer used it (found by session 371) | closed | `51d83cdd`: the probe opens `/map` (`app/map/ProjectMap.tsx`, `useEChart`), which loads the library from cdnjs with its hash; `check-csp.mjs` exit 0 on the local build, "/map: the chart library loaded and drew" |
| S3 | Three checks prove "a token in the address opens nothing" with the real token (`check-internal-findings.mjs`, `check-internal-health.mjs`, `check-internal-waits.mjs`); run against production, that request writes the token into the host's request log (found by session 371) | noted | the proof needs the real token, and the checks are run against a local build; run against production only after the rotation of H1, or not at all |

## What needs Samuel, with the choice

1. **H1, the old link.** Use `/internal/open` once on production. If it opens the internal view: (a) retire the GET of `site/app/internal/unlock/route.ts` and the `token !== want` branches of `/internal/costs`, `/internal/ask`, `/internal/usage`, the two drafts and the severance pages (a session's work once you say so; L5 goes with it), or (b) keep the link until the review phase ends. Nothing in the site or its checks needs the link any more (S2).
2. **H1, the rotation.** After (a): a new `INTERNAL_COSTS_TOKEN` in Vercel, `.env`, `site/.env.local`, and `erw_private.settings` (the one statement of `apply.py`, by hand; the full run stops at migration 014). Every reviewer unlocks again. Choice: rotate now, or after the link is retired (the review's order).
3. **H3, one look.** Migration 034 is in the database, so the site's writes (the cost ledger, the game, the sign-up, the question counter) succeed only with `SUPABASE_SERVICE_KEY` in the Vercel project's environment. Look that the key is there (Vercel, the project, Settings, Environment Variables; server side, no `NEXT_PUBLIC_`). A read cannot prove it: the newest rows are a game play on 14 October and a subscriber on 14 October, and the ledger's newest row (20 October 04:30 UTC) may be a scheduled job's.
4. **M6, the default privileges.** Choice: (a) a migration with the review's three `alter default privileges ... revoke` statements (for role `postgres`; the catalog shows the same defaults for `supabase_admin`, which the review's statements do not cover), after which every new table, sequence and function needs its own grant (a missing grant fails closed and is seen at once); or (b) keep relying on the `ensure_rls` event trigger, migration 028's sweep and `verify_rls.py --catalog`, as today.
5. **M7, Python packages.** `lxml` 5.4.0 is held by `gridstatus==0.36.0` (`lxml~=5.3`); `cryptography`, `setuptools` and `virtualenv` need new major versions under the daily run. Choice: (a) a session tries the bumps on a branch with the daily run's tests and a dry run of the connectors, or (b) wait for `gridstatus` to allow `lxml` 6.
6. **L4, the cookie's lifetime.** Choice: (a) a random session per unlock kept in a new table (every reviewer unlocks again), or (b) keep the fixed digest, which a rotation (item 2) resets for everyone at once.
7. **L7, `search_path`.** Choice: (a) a migration setting `search_path = ''` with schema-qualified names in `erw_lock_*`, `erw_dispatch` and `erw_db_size` (a typo stops the data lock or the schedule, so it wants its own landing and a test of each function), or (b) leave them: none is executable by the anon key.
8. **L8, sign-ups.** Read on 20 October: sign-ups are on, with email confirmation. The ERW has no accounts. Choice: (a) Supabase dashboard, Authentication, Sign In / Providers, turn off "Allow new users to sign up" (a dashboard setting; no session holds a key that changes it), or (b) leave it: a token minted that way reads nothing the anon key cannot.
9. **L9, the linter's packages.** Choice: (a) leave them until `eslint-config-next` ships a fix, or (b) `npm audit fix --force`, which installs `eslint-config-next` 14 and breaks the linter. The review's advice and this session's: (a).

## The usage counts (the roadmap's item 7, its second half)

The counts are recording: `site_usage_daily` holds days from 10 October 2026 to 19 October, and `site_usage_events` the day in progress (read on 20 October). What is sent and kept is in [`docs/methods/usage_counts.md`](methods/usage_counts.md): no cookie, no storage in the browser, no address, a hash that stands for a visitor for one UTC day. Nothing is sent when the browser asks not to be tracked. Which pages may count, and what, is the owner's ruling of 12 October 2026 ("no usage count on tool pages", `docs/roadmap.md`, "Rulings"); session 371 turned nothing on and changed nothing in `site/components/Usage.tsx` or `site/lib/usage.ts`. Whether the counts as they run today match that ruling everywhere (every page view is counted under its path, and a page in review under "In review (not opened)") is for Samuel to read against the ruling.

## Dependency audit, 6 November 2026 (session 1503, chain 158)

`npm audit` on the site's lockfile and `pip-audit --local` on the code machine's `.venv` (Python 3.14, `requirements-py314.txt`; pip-audit installed into a folder of its own under `runs/`, not into the venv).

| Package | Where | Advisory | State |
|---|---|---|---|
| `next` 16.3.8 | the site | GHSA-2464-fhr4-w9xw (remote code execution in the image optimizer with SVG files), GHSA-673q-mjm6-r5xr (remote code execution in `use cache` functions returning typed arrays), GHSA-p3m5-59mp-jv5r (denial of service through server actions): 16.0.0 to 16.4.0, critical | **closed, session 1503**: `next` and `eslint-config-next` 16.4.5 (`site/package.json`, the lockfile); the landing's gate builds and checks the site on it |
| `zod` 4.6.5 (through `@anthropic-ai/sdk`) | the site's server | GHSA-mrhx-c7xc-m3w5 (memory exhaustion validating oversized constrained collections), high | **closed, session 1503**: 4.6.7 in the lockfile |
| `@typescript-eslint/*`, `typescript-eslint`, `minimatch`, `eslint-config-next` (8) | the linter, a developer's machine only | moderate | **open: Samuel**, as L9: the fix `npm audit` offers is `eslint-config-next` 15, a major step back for the linter; none runs in the site |
| `cryptography` 46.0.7 | the code machine's `.venv` | GHSA-537c-gmf6-5ccf and PYSEC-2026-3552 to 3554 (fixed in 48.0.1 to 50.0.0) | **the file is right, the venv is behind it**: `requirements-py314.txt` pins 50.0.2 since session 312, and this machine's venv still holds 46.0.7; making the venv again from the file (`scripts/setup.ps1`) closes it here. `requirements.txt` (the runner's resolving install) stays held by gridstatus 0.36.0's `cryptography<47` (M7) |
| `pillow` 12.3.0 | the machines' Python (the charts' pictures) | 39 advisories, every one fixed in 13.0.0 | **open: Samuel** (M7): a major version under matplotlib and the card renderer; a change needs the charts drawn again and compared |
| `setuptools` 84.0.0 | the machines' Python (packaging) | GHSA-xmj3-9gf7-h52w, fixed in 84.1.0 | **closed in the file, session 1503**: `requirements-py314.txt` pins 84.1.0 (a minor step); a venv made from the file takes it |
| `virtualenv` 20.39.1 | the machines' Python (tooling) | 19 advisories, fixed in 21.7.11 to 21.14.9 | **open: Samuel** (M7): a major version, used by no run |

The other 114 Python packages of the venv carry no advisory known to pip-audit on 6 November.


## The list of 13 November 2026 (chains 234 and 237, window P2 of the personal laptop)

Every item still open on 13 November 2026, and what a fresh read of the code found that day, is numbered in [`docs/reviews/security-faults-2026-11-13.md`](reviews/security-faults-2026-11-13.md) (34 rows after the fresh pass of sessions 5159 to 5162 and chain 247's reads; none open, and its section "Where the list stands" counts them by state). That file keeps each row's state from here on; this section keeps what changed in the site.

| Rows | What changed | Where | State |
|---|---|---|---|
| 1 | A page in review answered a visitor at its transport addresses (`<page>.segments/...segment.rsc`); the curtain now runs on them and answers 404 without the internal cookie | `site/proxy.ts`, session 5101 | **closed**: landed at `b1ea7427a` on 13 November 2026; `node site/scripts/check-curtain.mjs https://erw-flame.vercel.app` exit 0 after the deploy (8 pages, 32 addresses) |
| 2 | `site/scripts/test-usage.mjs`, the proof of the guards, failed unseen: no test ran it. It passes again and the suite runs it | `site/lib/usagepath.ts`, `tests/test_session5102.py` | fixed on `wip/5150-security` |
| 15 | `/internal/lock` clears nothing at a request the browser marks cross-site | `site/app/internal/lock/route.ts` | fixed on `wip/5150-security` |
| 16, 17, 18 | Four more limits per address, each counted by the guard (the database across instances, this instance's memory as the floor): `unsubscribe` 120 an hour, `confirm` 60 an hour, `entity` 600 an hour, `play_top` 240 an hour | the four route handlers | fixed on `wip/5150-security` |
| 19 | A standing test reads every route handler (41): a body is never read without a cap, every POST asks the guard and names its origin, a GET that asks the database with the visitor's words is limited. The sign-up form refuses a request that says it is over 8 kB | `tests/test_session5102.py` (`EveryRoute`) | fixed on `wip/5150-security` |
| 20 | A standing scan of the source, nothing built: no `NEXT_PUBLIC_` variable, no client file names `process.env`, no module a client file imports (at any depth) names a secret or is marked `server-only`, no literal shaped like a key. `site/lib/finder.ts` now carries the marker | `tests/test_session5102.py` (`NoSecretReachesABrowser`) | fixed on `wip/5150-security`; row 26 (the battery page's read, window P1's file) waits |
| 21 | The headers and the enforced policy are read from `site/next.config.ts` itself, without a build | `tests/test_session5102.py` (`TheHeaders`) | fixed on `wip/5150-security` |

**Landed.** The rows of this table marked "fixed on `wip/5150-security`" are live since 13 November 2026, 20:47 UTC: the landing desk landed the stack's first part (sessions 5150 to 5158) at `ad7f16ca6`, every check of its gate passing, the gate's own requests meeting none of the new limits, and the live pages' snapshots differing in nothing. Read on production ten minutes later, as a visitor: `/internal/lock` at a request marked cross-site answers 303 and sets no cookie; marked same-origin it clears the two (session 5185). The list marks them closed.

**Item 3 above (H3, the one look), read on 13 November 2026 by session 5151.** Migration 034 is in force: the anon key holds no insert on `site_api_calls`, `game_plays`, `game_scores` or `subscribers` and cannot execute `site_ask_admit`. Since 21 October those tables hold 24 `site_ask` ledger rows and one counted visitor (3 questions), all on 6 November, and 2 game plays on 28 October: some server holding the service key wrote them. Which server, a read cannot say. The look is now one question asked on production in the internal view: the question counter refuses every question when the database refuses its call, so an answer says `SUPABASE_SERVICE_KEY` is on the host (`tests/test_session5151.py` pins the three lines this rests on). Vercel's settings page says the same.

The limits per address as they stand on `wip/5150-security` (bucket, limit, window): `subscribe` 5 an hour, `unsubscribe` 120 an hour, `confirm` 60 an hour, `entity` 600 an hour, `play_top` 240 an hour, beside the ones session 177 set on the routes that spend or write.

## Dependency audit, 13 November 2026 (session 5152, chain 237)

`npm audit --package-lock-only` on the site's lockfile, and `pip-audit` 2.10.1 (installed into a folder of its own under `runs/`, not into the venv) on the code machine's `.venv` (`--path`, 123 packages) and on `requirements-py314.txt` itself (`-r`, `--no-deps`, 121 pins). The venv and the file agree: the venv was made again from the file since 6 November, so `cryptography` 50.0.2 and `setuptools` 84.1.0 are in it and carry no advisory.

| Package | Where | Advisory | State |
|---|---|---|---|
| `minimatch` 10.2.6, under `@typescript-eslint/typescript-estree` (seven findings, one advisory) | the linter, a developer's machine only | GHSA-g3hv-75wg-m249 (denial of service by a crafted pattern), moderate; fixed in 11.0.1 | **open: Samuel**, as L9: `typescript-estree` asks for `minimatch ^10.2.2` up to its newest release (8.72.2), so no minor step closes it. `npm audit fix` was tried on the lockfile alone: it moved the linter's packages from 8.70.1 to 8.72.2 and closed nothing, so the lockfile is left as it was. Nothing on `next`, `react` or any package the site ships |
| `certifi` 2026.7.22 | the machines' Python: every HTTPS request a connector makes | PYSEC-2026-4320 (GHSA-6q48-6c7w-9gw2): the bundle trusts a root whose intermediates' keys are compromised; fixed in 2026.10.18 | **closed in the file, session 5152**: `requirements-py314.txt` pins 2026.10.18 (the bundle of roots alone changes); a venv made from the file takes it. This machine's venv is shared by three windows and was not changed by the session. The runner's resolving install is held at `certifi~=2025.1` by gridstatus 0.36.0 (below) |
| `filelock` 3.32.7 | the machines' Python (under `virtualenv` and gridstatus; no code of the ERW imports it) | 13 advisories in its reader and writer lock; fixed in 4.0.9 and 4.2.1 | **open: Samuel** (M7): a major version, and `virtualenv` 20 and gridstatus 0.36.0 both ask for `filelock<4` |
| `soupsieve` 2.10 | the machines' Python (under `beautifulsoup4`; two connectors select with it) | 3 advisories (a selector with descendant combinators takes polynomial time on a deeply nested page); fixed in 3.0.2 and 4.0.0 | **open: Samuel** (M7): a major version; `beautifulsoup4` allows it (`soupsieve>=1.6.1`) |
| `pillow` 12.3.0 | the machines' Python (the charts' pictures) | 42 advisories (39 on 6 November), every one fixed in 13.0.0 | **open: Samuel** (M7), unchanged |
| `virtualenv` 20.39.1 | the machines' Python (tooling, used by no run) | 19 advisories, fixed in 21.7.11 to 21.14.9 | **open: Samuel** (M7), unchanged |

**What changed for M7 since 6 November: gridstatus 0.37.0 is on PyPI.** Its pins are `lxml<7,>=6.1.0`, `cryptography<51,>=50.0.0` and `certifi>=2025.1` (read from its metadata on 13 November; 0.36.0 pinned `lxml~=5.3`, `cryptography<47`, `certifi~=2025.1`, `setuptools<79`, `filelock<4`, `virtualenv<21`). With it the runner's resolving install (`requirements.txt`, where the daily run runs) could leave the old `lxml`, `cryptography` and `certifi` behind. It is a new minor version of the package under every grid connector: a session tries it on a branch with the daily run's tests and a dry run of the connectors, on Samuel's word (item 5's choice (a), now possible for the runner too).

## The policy's inline scripts, read on 13 November 2026 (session 5153, row 22 of the list)

The enforced policy says `script-src 'self' 'unsafe-inline' https://cdnjs.cloudflare.com`. The word `'unsafe-inline'` is there for the framework: every page carries inline scripts Next writes itself (the data of the page it rendered). What a stricter rule would cost, from Next 16.4.5's own guide (`node_modules/next/dist/docs/01-app/02-guides/content-security-policy.md`):

| Choice | What it takes | What it costs |
|---|---|---|
| (a) a nonce on each request | the proxy draws a nonce and writes the policy with it | every page is rendered on each request: no prerendered page, no page regenerated on a clock, no page cached at the host. Of the site's 104 pages, 28 are rendered on each request today; 39 are regenerated on a clock (the home page and `/storage` among them), and the rule that the home page is never cached with a failed read in it rests on that |
| (b) keep the word | nothing | an injected inline script would run. The guards against one are the ones below |
| (c) hashes written at build time (`experimental.sri`) | one line of configuration, a build, `check-csp.mjs` on every page | experimental in this version; it covers script files, and whether the framework's inline data passes without the word is only known on a build |

**The guards that stand today, each with a test** (`tests/test_session5153.py`): the site's own source writes no script element, no `eval`, no `document.write`; the one script it adds is the chart library, with its integrity hash; markup reaches a page at 14 places and every one goes through the renderer of `site/lib/markdown.ts`, which escapes raw HTML and refuses a link that is not a plain address; the policy names no `'unsafe-eval'`, no other host for scripts than cdnjs, `object-src 'none'` and `base-uri 'self'`.

The default is (b). (c) needs a window that builds.

## The usage counts and "no identifier", 13 November 2026 (session 5154, row 23 of the list)

The roadmap's item 7 is done when the counts run "with no cookie and no identifier". The first half holds and is pinned (`tests/test_session5154.py`): the route sets no cookie, the browser side keeps nothing and sends a path without its query, and of an earlier day the database keeps numbers only. The second half is Samuel's to read: for the UTC day in progress the database holds a code that stands for one browser (a keyed hash hashed again under a random salt of the day, both deleted when the day is over). Choice: (a) as today, the roadmap's words read as "no identifier kept in the browser and none that outlives the day"; or (b) `USAGE_VISITORS=off` in the host's environment, built by session 5154: no value stands for a visitor at all, events are counted as before, and the `visitors` numbers count pages. The method note says both ([`docs/methods/usage_counts.md`](methods/usage_counts.md), "Counting with no code at all"). The default is (a); nothing changes until the variable is set.

## The usage counts and the pages the ruling allows, 13 November 2026 (session 5155, row 24 of the list)

The ruling is one line, "no usage count on tool pages" (12 October 2026, `docs/roadmap.md`). It was made when the question was open for three pages: the cost of power, the battery and the generator. What the code does today, read page by page from the menu's own list (`runs/s5155/pages.out` of the session's worktree):

| Pages | What is counted |
|---|---|
| 7 that carry the mark `<Brand noUsage>`: `/cost-of-power`, `/cost-of-power/battery`, `/cost-of-power/seller`, `/battery/customer`, `/severance`, `/impact`, `/play/ev` | the page view, and nothing a reader does after it |
| The other 29 pages of the menu (`/storage`, `/grid`, `/datacenters`, `/deals`, `/policy`, `/companies`, `/board`, `/map`, `/ask` and the rest; the news and About pages among them) | the page view, a changed control (the fact, never its name or value), a download |
| A page in review asked for by a visitor | the page view, under the name "In review (not opened)" |

No tool sends a count of its own: "scenario compared" is an event nothing sends.

Choice: (a) as today, the ruling read as "nothing a reader does on those tool pages is counted". (b) `USAGE_TOOL_PAGES=off` in the host's environment, built by session 5155: the server records nothing for the seven marked pages, the page view included. (c) the mark on every page of the menu's groups Economics, Grid, Infrastructure, Analysis and Games, 23 more pages: a session's work in the tools' own files. The default is (a); nothing changes until the variable is set. What is counted and how is in [`docs/methods/usage_counts.md`](methods/usage_counts.md).

## The guards on new tables and functions, and sign-ups, read on 13 November 2026 (session 5156, rows 7 and 12 of the list)

Reads only: the catalog in a read-only transaction, `verify_rls.py --catalog`, and one GET of the public auth settings with the anon key. The outputs are in `runs/s5156/` of the session's worktree (not in git).

| What | Result |
|---|---|
| The default privileges (M6) | unchanged: what `postgres` or `supabase_admin` creates in `public` is granted to `anon` and `authenticated` (tables `arwdDxtm`, sequences `rwU`, functions `X`) |
| The `ensure_rls` event trigger | enabled, on `CREATE TABLE`, `CREATE TABLE AS` and `SELECT INTO` |
| The tables of `public` | 25, row-level security on for all 25; the anon key holds `INSERT`, `UPDATE` or `DELETE` on none; no write policy names `anon`, `authenticated` or `public` |
| `verify_rls.py --catalog` | exit 0, 0 mismatches |
| Sign-ups in Supabase Auth (L8) | `disable_signup` false, the email provider on, `mailer_autoconfirm` false: unchanged since 20 October |

**What the guards did not cover, and now do.** The trigger turns row-level security on for a new table; nothing did the like for a new function, which the default privileges hand to the anon key. On 13 November the anon key may execute 23 functions of `public`. Every one asks for a credential in its own arguments: a token as its first argument, checked before anything else (19), the address's own signed token (the two subscription functions), a run's one-time key (one), and the trigger's own function, which Postgres refuses to call directly. `verify_rls.py --catalog` now has a step 6: the functions the anon key may execute are compared with a list in the script (`ANON_FUNCTIONS`), and one that is not listed fails the run until it is revoked or listed with what it asks for. A session that adds a function adds it to the list, as it adds a table to `EXPECTED`. The verifier is run by sessions; no scheduled job runs it.

Item 4 above (M6) and item 8 (L8) stand as they are, with the same choices.

## The fresh pass, 13 November 2026 (sessions 5159 to 5162, chain 237)

The review run again against the code as it stands, part by part. Each part's findings are rows of [`docs/reviews/security-faults-2026-11-13.md`](reviews/security-faults-2026-11-13.md) from row 27 on; that file's section "The fresh pass" says what was read and found sound.

**Session 5159, the headers and the internal view.** One change: the enforced policy's `connect-src` names this site's own Supabase project, the one `SUPABASE_URL` names when the site is built, where it named every project (`https://*.supabase.co`, row 27). A build without the variable keeps the wider name. One header noted and not added: `Cross-Origin-Opener-Policy` (row 28). The internal view was read file by file (34 pages and route handlers) and stands; `tests/test_session5159.py` now holds it: an address under `/internal` that asks for no cookie, a page there that is indexed or answers something other than 404 without it, fails the suite.

**Session 5160, input limits and rate limits.** All 41 route handlers were tabled: what each reads from the address and from a body, what bounds it, what limit it has. Nothing to fix. Every word taken from the address is bounded before it is used (a pattern, a length, or a look-up in a list the site holds), and `tests/test_session5160.py` now holds each bound: a handler that starts to read the address, or loses its bound, fails the suite until it is read and listed. The limits per address as they stand, 13 names: `ask_hour`, `confirm` (60 an hour), `download`, `entity` (600), `findings_state` (120), `pitchbook` (60), `play` (30), `play_top` (240), `subscribe` (5, and `subscribe_day`, 200 a day for everybody), `unlock` (10 wrong tries), `unsubscribe` (120), `usage` (600). Two things noted and not changed (rows 29 and 30): a download writes a cell as the source wrote it (no value of the public live set begins as a spreadsheet formula would, read on 13 November across 2.85 million rows), and a failed read answers with what failed.

**Session 5161, secrets and what a browser can fetch.** The tree as it stands holds no text shaped like a key (15,264 tracked text files against the scanner's ten patterns) and no file named like a key or an env file; the history was scanned again with this machine's own key values searched for exactly (the result is in session 5161's report). The nine workflows name 14 secrets, print none, and none runs on a stranger's request. One data file is imported by browser-side code and so is in a script any visitor can fetch: the license status, which is public words. What the site ships carries no advisory (`npm audit --omit=dev`: 0); the linter's 7 moderate findings and the four Python packages are as on the audit above, `certifi` no longer among them. `tests/test_session5161.py` holds the scan of what runs the warehouse, the list of the workflows' secrets and the list of browser-side data imports. One thing the pass met that is another window's: every file under `site/public` is served with no curtain, the held grids' price files among them (row 31; [`docs/reviews/held-public-files-2026-11-13.md`](reviews/held-public-files-2026-11-13.md), the licensing sweep's, with its ruling).

**Session 5162, the usage counts' method against the code.** The method note was read statement by statement against the code and the database's functions, and stands. It was corrected in three places where it said more or less than the code (an event no tool sends; four more cases in which nothing is counted; the site's own checks, row 32), and `tests/test_session5162.py` now holds each number and each list of the note to the line of code it describes. `/privacy` agrees with the code as it runs by default.

## What chain 247 read after the fresh pass, 13 November 2026 (sessions 5169 to 5174)

While landing row 23 and the owner's rulings were awaited, six more parts no pass had reached were read. `verify_rls.py --catalog` has nine steps since: the tables (1 to 5), the functions (6), the buckets (7), the API's reach and the scheduler (8), a signed-in user (9). None found a fault; each now has a standing test.

| Session | What was read | What holds it now |
|---|---|---|
| 5169 | The nine workflows (permissions, the actions they run, how an input reaches a command, their triggers); what a build offers (no server action, no source map, no setting that widens the image optimizer, no error page of the site's own) | `tests/test_session5169.py` |
| 5170 | Each of the 23 database functions the anon key may execute, from its newest definition in the migrations: the 19 that take a token check it and raise before any other statement; the subscription functions compare the signed token first; a thesis run's one-time key is compared before the run is written | `tests/test_session5170.py` |
| 5171 | Every redirect (each to a path the code names; none takes a destination from the address) and every file the site's server reads (sixteen files, each by a name the site holds or a bounded pattern) | `tests/test_session5171.py` |
| 5172 | The storage buckets: the archive of every table's rows and the thesis tool's files are private and refuse the anon key; one bucket is public by design; no policy opens the objects | `verify_rls.py --catalog`, step 7 (`EXPECTED_BUCKETS`); `tests/test_session5172.py` |
| 5173 | The scheduler and the API's reach: six scheduled jobs, each one call of the dispatcher, none holding a secret; the dispatcher, the vault and the scheduler's schema closed to the anon key; the REST API serves schema `public` alone; the GraphQL API is not enabled | `verify_rls.py --catalog`, step 8; `tests/test_session5173.py` |
| 5174 | A signed-in user (sign-ups are on, item 8 above): on the 31 relations of `public` the role `authenticated` holds no privilege `anon` lacks; no policy and no function is for it alone; no account has ever been made. Item 8's choice (b) said so since session 371; now it is proven | `verify_rls.py --catalog`, step 9; `tests/test_session5174.py` |
| 5175 | The repository at GitHub, through its API: public, one collaborator, no ruleset; Dependabot alerts are off (row 33 of the list, the owner's setting); what "public" means for a fault written down before its fix lands (row 34). The machine's token is a fine-grained one and is not shown the branch's protection or the security settings | the two rows; nothing a test can hold |

## The review of 20 November 2026 (chain 610, part B; sessions 9810 to 9815, the desktop's third window)

Everything the site gained since the fresh pass of 13 November, and what that pass left open, read as an attacker would: who may call each route and whether the server checks it; whether the internal cookie can be forged, replayed or skipped; whether a visitor can read what is held or internal; whether a write can be made without a right to it, or many times; whether an input can change a query, a path or the markup; whether a request can spend money without a ceiling; whether an error says too much. The ground, route by route, is [`docs/reviews/security-ground-2026-11-20.md`](reviews/security-ground-2026-11-20.md): 45 route handlers (four new) and 61 pages that read the request (eight new). Nothing was sent to the production site, to Supabase or to Vercel: every finding is shown by reading the code and by a test that runs against the code on the desktop.

**The rule for a finding of high severity** (the chain's): it is fixed on a branch whose commit says only "hardening", its landing is requested at once, and its detail is written here only after the fix has landed.

| # | Finding | Severity | State |
|---|---|---|---|
| H9811 | **Held grids' rows of a table that is not a series reached the pages** (held back until its fix landed; the detail is in the section "The finding held back, written after its fix landed" below) | high | **fixed and landed** on 21 November 2026 (`f675174b3` on `wip/9811-hardening`, row 7 of `docs/state/landing_request_desktop_w3.md`, reached `main` in the merge `0d1200daa`); `tests/test_session9811.py` |
| T1 | The eight doors that take the internal token (the old link, the form, `/internal/costs`, `/internal/ask`, `/internal/usage`, the two report drafts, the refund finder and its download) never refuse a right token, so the form's limit on wrong tries never slowed a guesser, and the old link and the five pages had no limit at all: the token's length was the only guard | low | fixed on `wip/9812-token-tries` (`1ab4a793c`), landing requested (row 8): every try that brings a token is counted, right or wrong, 30 an hour from one address (`TOKEN_TRIES` in `site/lib/guard.ts`); the internal cookie is never counted. `tests/test_session9812.py`. **For Samuel's ruling:** the number (30), or session 177's rule back (a right token always opens). Retiring the old link (H1) removes six of the eight doors |
| T2 | The chat takes a conversation's earlier turns from the browser and counts the numbers of an earlier answer as given (session 1129, `site/lib/chat/history.ts`; Ask ERCOT since session 121). A visitor who writes a false earlier answer can make the chat repeat its numbers past the number check, to that visitor alone: nothing is stored, nothing is shown to anyone else, no held figure is reached (the tools' holds do not read the history) | low | **open: a session**, after the key returns: the fix is a signature the server puts on each answer and checks when the turn comes back (`lib/chat/ask.ts`, the two cleaners, the two browser forms), and a change to what the chat sends the model is proven by the evaluation set, which calls the model (the owner's rule of 16 November: model spend USD 0) |
| T3 | The limits per address count an address; a visitor with many addresses (an IPv6 range) meets each limit once per address | low | **noted**: what stops spending is behind the limits, the chat's day and month ceilings in the database (fail closed) and the download's internal-only gate; nothing to change |

**What was read and found sound** (each with the test that holds it, all passing on `origin/main` at `26dfe42cc`):

- The four new route handlers (`/grid/boundaries`, `/grid/authority/[code]`, `/grid/prices-map`, `/map/lines/[name]`): made when the site is built, a path part only from the build's list, under a page so the curtain covers them, and every table in their files public (the held and paused grids in the prices map carry a state and a reason, no figure).
- The eight new pages read the address only to choose a view from files the site holds.
- `POST /internal/findings/state` and the findings page: the internal cookie, the same origin, a body of 500 characters, the audit's block before an approval, the database's own check of the token.
- The chat's new code (held rows, refusals, the window of a series, long text): no new input reaches a query, and the spend ceilings fail closed when the database cannot be asked.
- The headers (`site/next.config.ts`: only `outputFileTracingIncludes` changed) and the workflows (one change, the daily run's push rebases and runs its guard again; no new secret, no new trigger).
- The standing tests of 13 November (`tests/test_session5102.py`, `5153`, `5154`, `5159`, `5160`, `5161`, `5162`, `5169`, `5170`, `5171`, `177`): 128 passed.

**The repository's history** (session 9813). A search of every commit on every ref for text shaped like a key (Anthropic, AWS, GitHub, Slack, a private key, a signed token, Resend, Supabase, Google, Stripe, a database address with a password): one commit, `6ddef9609` (10 October 2026), `tests/test_session177.py`, where the match is a test's made-up database address (`postgres://user:<placeholder>@host/db`), no longer in the file. And every commit on every ref since 12 November (4,318) searched for the exact values of the eleven secrets this machine holds, read into memory and never printed: none found. **Nothing to rotate.**

**Dependencies** (session 9813), read from the lock files and the public advisory lists:

| Package | Where | Advisory | State |
|---|---|---|---|
| What the site ships (`npm audit --omit=dev`) | the site | none | 0 advisories |
| `typescript-eslint` and `@typescript-eslint/*` 8.70.1, with `minimatch` 10.2.6 under them (7 findings, one advisory) | the linter, a developer's machine only | GHSA-g3hv-75wg-m249, moderate | **open: Samuel** (L9). Since 13 November a fix exists without the major step back: `npm audit fix --package-lock-only` moves the linter's packages to 8.73.0 and `minimatch` to 11.0.9, all developer-only, and closes all seven (tried on a scratch copy of the lockfile, not kept). A minor version, so by the chain's rule it is listed, not branched |
| `pillow` 12.3.0 (42 advisories), `virtualenv` 20.39.1 (23, four more than on 13 November), `filelock` 3.32.7 (13), `soupsieve` 2.10 (3) | the machines' Python (`requirements-py314.txt`, 121 pins, `pip-audit` 2.10.1 installed apart under `runs/`) | each fixed only in a new major version | **open: Samuel** (M7), as on 13 November; the other 117 pins carry no advisory. `requirements.txt` still pins gridstatus 0.36.0 |

**What stands open, and why:** H1, L4, L5 (the internal token and the old link: the owner's choices, items 1, 2 and 6 above; row 8 bounds the guessing meanwhile), M6, L7, L8 (the database's defaults, the functions' `search_path`, sign-ups: items 4, 7 and 8), M7 and L9 (the dependencies above), T2 (needs the key), and the finding held back until its fix lands. (Session 9401, 26 November 2026: that finding's fix has landed; it is H9811 below, and it no longer stands open. Rows 8 to 13 of the same file have landed too, so T1 is fixed on `main` and its number, 30 an hour, waits only for Samuel's ruling.)

### The finding held back, written after its fix landed (session 9401, 26 November 2026)

Written by chain 610 on the old laptop under the chain's rule: the detail of a finding of high severity goes here only after its fix is on `main`. It was checked first: `f675174b3` is an ancestor of `origin/main`, `heldRowId` is in `site/lib/supabase.ts`, and `tests/test_session9811.py` passes on `main` (4 tests, the node run among them).

- **What it was.** A table whose publishers are all grid operators is held row by row, for the grids that have not given permission (ISO-NE, MISO and NYISO today): `restPaged` in `site/lib/supabase.ts` reads the table and drops each row whose grid is held (`licenseHeldRow` in `site/lib/license.ts`). The drop read only a row's `entity` column. A series row has one; a row of an entities table carries `entity_id` and a row of an events table `event_id`. For those rows the drop read an empty id, which names no grid, so it kept every row.
- **Where it showed.** `energy_projects`, the interconnection queue positions, is held by grid and is an entities table: the queue positions of ISO-NE, NYISO and MISO (ids such as `nyiso_queue:1630`) passed the hold and reached the grid page's "Building" section (`site/components/grid/YourGrid.tsx`) and any other page that read the table with no grid named. The chat was not open to it: its own hold (`site/lib/chat/heldrows.ts`) already read all three ids.
- **Who could see it.** Every page is in review, so a visitor sees the in-review page, never the figures. Only a holder of the internal cookie saw them. Hence high and not critical: it broke a license hold the owner set, not a secret, and nothing was published.
- **The fix.** `heldRowId` reads `entity`, then `entity_id`, then `event_id`, the same three the chat reads, and the drop uses it. The grid page draws a held grid's queue as "license needed" with the reason on hover, never as "not yet".
- **What holds it.** `tests/test_session9811.py` reads the source and runs `site/scripts/test-heldrow-ids.mjs` under node with `fetch` stubbed: rows of a held grid are dropped by each of the three ids, an open grid's rows and a row of no grid are kept. Nothing was asked of Supabase or of the production site.
- **Nothing for Samuel to rule.** The fix takes no choice: the hold is his ruling of 12 October and the fix only makes it hold for every shape of table.

### Part B again: what landed after the ground (session 9401, 26 November 2026)

Chain 610's part E reads again whatever landed after the ground of 20 November (`origin/main` at `26dfe42cc`). Compared with `origin/main` at `ce2355f26`:

- **No new route handler, page, middleware, header or workflow.** No file was added under `site/app/`; `site/proxy.ts`, `site/next.config.ts` and `.github/workflows/` are unchanged.
- **The three changed files that handle a request** (`site/app/internal/unlock/route.ts`, `site/app/severance/finder/download/route.ts`, `site/lib/guard.ts`) changed only in T1's fix (`1ab4a793c`, row 8), read on 20 November; `tests/test_session9812.py` passes on `main`.
- **The 13 changed pages** changed in layout, words or held drawing only (sessions 8470, 9001, 9601, 9602, 9812 and 9818). None reads anything new from the request, the cookie or the headers.
- **The changed library code** (`site/lib/countryfiles.ts`, `countrydemand.ts`, `countrytrade.ts`, `markdown.ts`, `maplayers.ts`, `tour.ts`, and the grid and country components) adds no file read by a name from the request, no markup from input and no new query; `markdown.ts` renders the repository's own notes, as before.
- **Run on `main`:** the 16 test files that read this document or hold the fixes (`tests/test_session177.py`, `301`, `371`, `421`, `48`, `5151`, `5152`, `5155`, `5156`, `5160`, `5163`, `5172`, `5174`, `57`, `9811`, `9812`): 132 passed, 3 skipped, 0 failed.
- **Nothing new found.** What stands open is the list above, less the finding now written as H9811.

Session 5169 also corrected a flaw in this chain's own tests: the way they dropped comments before scanning the source left 4,680 characters of three files unread. Read now, those parts hold nothing the tests forbid.