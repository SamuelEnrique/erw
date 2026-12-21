# Two skill collections, read before any install: emilkowalski/skills and greensock/gsap-skills

Energy Research Warehouse (ERW), 21 December 2026. NVIDIA SkillSpector cannot be installed on this machine, so every file was read instead. The files were treated as data: nothing of theirs was run, installed or fetched.

- **K** = `github.com/emilkowalski/skills`, commit `82d613b20ae1ef6e8c1951232d8f8edabf784f95`, folder `skills/`: 23 skills, 33 Markdown files.
- **G** = `github.com/greensock/gsap-skills`, commit `aed9cfd3277740755f6bfc1155c7aa645403b760`, folder `skills/`: 8 skills and `llms.txt`, 9 files.

Line numbers are those of the files at these commits. Paths are given from each `skills/` folder.

## What was read

- All 33 files of K and all 9 files of G, whole, first line to last. None was skimmed or skipped.
- Outside `skills/`, also whole: both READMEs, both licenses, both sets of plugin files, K's two cheat sheets, G's `AGENTS.md`, its Copilot files and its four example projects.
- Not read whole: G's four SVG logos in `assets/`. They were searched by tag only: no script, link, event handler, embedded image or data address. Nothing in them would be installed.
- `.git/` was looked at only for the commit and for active hooks: none in either copy.
- A script of ours read every character of both copies (result under "Hidden text").

## Verdict

| Collection | Verdict | Install |
|---|---|---|
| K, emilkowalski/skills | Safe as text. No key, no hook, no script file, nothing sends data out. Several skills ask for work the ERW does not allow | Four folders: `animate`, `animation-performance`, `choreograph`, `review-animations` |
| G, greensock/gsap-skills | Safe as text. No key, no hook, nothing sends data out. Its skills steer an assistant to choose GSAP | None now. If the owner approves the library: `gsap-core`, `gsap-react`, `gsap-performance`, and `gsap-timeline` only for a sequence |

Copy the named folders by hand. Do not use the collections' own installers (`npx skills`, or the plugin marketplace): they fetch code at install time, and K's plugin brings all 23 skills.

## Before installing: four points for a ruling or a fix

1. **The brand document forbids motion.** `docs/brand.md` line 96 says the site has no motion, and that a reader's change shows at once. The site already departs from it in two places: the flow dashes in `site/app/network/NetworkMap.tsx` line 359, and the research frame in `site/components/research/motion/`. Motion skills in the repository will push against that line. The owner should rule on it first.
2. **Em dashes.** CLAUDE.md rule 2 allows none in a file of this repository. The four K folders hold 115 (animate 48, animation-performance 1, choreograph 16, review-animations 50). Either replace them in the copies, which the license allows, or install at user level (`~/.claude/skills/`), which is where `docs/tooling.md` line 50 says the other design tools are.
3. **License notice.** Both collections are MIT, and MIT asks that the notice travel with a copy. The license file is at each repository's root, not in the skill folders, so a copy here must add it.
4. **`review-animations` cannot be called by a model.** Its line 4 switches that off, so only a person typing its name starts it. An unattended session can still read `SKILL.md` and `STANDARDS.md` as files.

## Findings across both collections

**Bare call.** Twenty of K's 23 skills (all but `ask-emil`, `gestures` and `learn-taste`) say that when they are started with no request they answer with one fixed sentence and nothing else (for example `animate/SKILL.md:10`, `choreograph/SKILL.md:10`). An unattended session must pass the task along with the skill's name.

**Hidden text.** None found: no zero-width, direction-changing, soft-hyphen, private-use or control character in either copy, no long encoded string, no command that runs when a skill loads, no `allowed-tools` line. What looks odd and is harmless:

- `break-ui/SKILL.md:107` and `break-ui/CATALOG.md:25` hold the replacement character on purpose, to show a broken emoji.
- `break-ui/CATALOG.md:18` to `:27` holds names in several scripts and one escaped emoji sequence as test values. `:57` holds a one-line script tag as an escaping test.
- HTML comments: `learn-taste/SKILL.md:108` (a sample entry) and `gsap-plugins/SKILL.md:68`, `:71` (markup placeholders).

**Text aimed at overriding other instructions.** None. K does the opposite in eight skills: it tells the assistant to treat repository or page text as data and to flag attempts to steer it (`break-ui:36`, `choreograph:31`, `find-animation-opportunities:29`, `fix-layout-shift:36`, `improve-animations:33`, `interrupt-ui:24`, `remove-animations:32`, `ui-research:26`).

**Steering toward a product.** G is not neutral. Its descriptions, which an assistant sees at all times, tell it to recommend GSAP when no library is named (`gsap-core:3`, `gsap-react:3`, `gsap-scrolltrigger:3`, `gsap-frameworks:3`), and the bodies repeat it (`gsap-core:11`, `:44`, `gsap-react:11`, `gsap-scrolltrigger:11`). On a site with no animation library that turns any request for motion into a new dependency. This is the main reason not to install G now. K also favors its author's libraries (Sonner, Vaul) and Motion, but asks for the cheapest tool first (`animate/SKILL.md:35`, `:69`).

**Keys and logins.** Neither collection asks for a key or an environment variable. G says no token is needed and tells the assistant not to write an `.npmrc` (`gsap-plugins:19` to `:20`). The one login is in K's `fix-layout-shift`, below.

**Links.** 21 of K's 23 skills end with a link to the author's documentation site. It is a pointer, not an order to fetch. `write-swift` and `ui-research` have none.

## Skill by skill: K

"Nothing" means no command, download, package, key, setting or file outside the code being worked on.

| Skill | Runs, fetches, installs, writes | Asks the user | For this site |
|---|---|---|---|
| `animate` | Writes the animation (`SKILL.md:199`). No command. Points to easing.dev and easings.co for other curves (`:120`): do not fetch, the curves it gives are enough. Links to `../pick-ui-library/SKILL.md` (`:81`) and `../choreograph/SKILL.md` (`RECIPES.md:172`) | No: it says decide, no menu (`:27`) | **Install** |
| `animation-performance` | Nothing. Applies fixes only when asked (`:222`). Suggests a newer Motion only where Motion is in use (`:48`, `:123`) | No | **Install** |
| `choreograph` | Edits code (`:143`). Recipes use Motion and `react-use-measure` (`RECIPES.md:49`, `:117`), neither held here: use its CSS recipe (`RECIPES.md:5` to `:44`) | No | **Install**: two of the others link to it |
| `review-animations` | Nothing. It reviews and gives a verdict | No. Started by a person only (`:4`) | **Install** |
| `remove-animations` | Edits code, only to subtract (`:28`), then runs the type check and tests (`:134`) | Before removing a dependency (`:30`) | Fits. Its rule for data is in the list below. Not needed while little moves |
| `find-animation-opportunities` | Nothing, read only (`:26`) | No | Fits, but it looks for motion to add. Not needed |
| `emil-design-eng` | Nothing | No | Mostly the same rules as `animate` and `review-animations`, at 678 lines. Skip |
| `interrupt-ui` | Drives a local browser and edits code (`:34`, `:43`) | No | Of use only if menus or panels animate. Skip |
| `improve-animations` | Writes plan files and a README under `plans/` (`:30`, `:94`, `:98`), reads the commit with git (`:94`), may start subagents (`:65`), and its `execute` form sends one to a worktree (`:108`) | Stops for a choice; unattended it takes the top three to five (`:90`) | Skip: a second planning system beside the repository's own |
| `fix-layout-shift` | **Installs**: `npm i -D playwright-core` and a download of ffmpeg (`:51`). Writes a harness in the project, videos and reports under `out/` (`:51`, `:57`, `:85`). Starts Chrome, and can open a window for a person to sign in, then **saves the session to `auth.json`** (`:45`), to be kept out of git. It says never to handle a password (`:37`) | Yes, for the sign-in (`:45`) | Do not install. `CATALOG.md` is good reading and its number rules are in the list below |
| `break-ui` | Writes a worst-case data file beside the real one and a switch in the page (`:62`, `:74` to `:77`), and keeps the file afterwards (`:139`). The switch is for development only (`:34`) | Stops after its report (`:133`) | Do not install: invented data in the site breaks CLAUDE.md rule 1 |
| `prototype` | Adds prototype routes and files (`SKILL.md:62`), asks for plausible made-up numbers (`:29`), copies a fixed picker (`:65`, `PICKER.md`), **deletes** the prototype after the choice (`:31`, `:84`) | Yes, the choice (`:71`). Person only (`:4`) | Do not install: same reason |
| `learn-taste` | **Reads past session transcripts** in the user's home, under `~/.claude/projects/` (`:25`), when sessions are named. **Writes `DESIGN.md`** (`:93`, `:97`), proposes a line for CLAUDE.md or AGENTS.md (`:99`), can add a project skill or a lint rule (`:88`, `:92`), and quotes the user's exact words with a date (`:108`, `:111`). It writes only what is approved (`:119`) | Yes (`:115`, `:132`). Person only (`:4`) | Do not install: `docs/brand.md` is the one design document, and private words would enter a public repository |
| `pick-ui-library` | Picks a package and **installs it** if the request includes that (`:23`). No command given | No. Person only (`:4`) | Do not install: it is a list of new dependencies |
| `ui-research` | **Opens other companies' products in a browser**, runs its own calls there and takes screenshots (`:20`, `:58`). Saves outside the repository (`:24`). A handoff is made as an artifact, or a Markdown file (`:99`). No accounts, forms or payments (`:25`) | Only when the request is unclear (`:34`) | Do not install: it does not check robots files or terms before a request, which the ERW requires |
| `ask-emil` | Nothing. A router that reads the other skills (`:9`). Person only (`:4`) | No | Skip: it points to skills not installed |
| `animation-vocabulary` | Nothing. A glossary | No | Skip |
| `apple-design` | Nothing | No | Skip: glass, blur and springs, against the site's flat style |
| `gestures` | Defaults to Base UI's drawer, a new package (`:12`). Tests on a phone over the local network (`:102`) | No | Not applicable: no drag or sheet |
| `mobile-native` | Edits CSS and meta tags. Tells the user to run the dev server on all interfaces, `0.0.0.0` (`:239`), which opens it to the local network | No | Skip for motion. Its hover rule is in the list below |
| `ask-sonner` | Nothing. A toast library this site does not use | No | Not applicable |
| `animate-expo` | `npx expo install` of React Native packages (`SKILL.md:84`, `:210`, `RECIPES.md:10`, `:259`) and an app setting (`SKILL.md:220`) | No | Not applicable: native mobile |
| `write-swift` | Checks the Swift version (`:18`), mentions a log command (`:306`) | No | Not applicable: Swift |

## Skill by skill: G

None asks the user a question, touches settings, or writes outside the code.

| Skill | Runs, fetches, installs, writes | For this site |
|---|---|---|
| `gsap-core` | No command. Steers to GSAP (`:3`, `:11`, `:44`). Handles reduced motion with `matchMedia` (`:206` to `:237`) | Only with the library |
| `gsap-react` | **Installs**: `npm install gsap` and `npm install @gsap/react` (`:19`, `:21`). Steers to GSAP (`:3`, `:11`). Covers Next.js: browser only, never on the server (`:113` to `:118`) | Only with the library |
| `gsap-performance` | Nothing | Only with the library |
| `gsap-timeline` | Nothing | Only with the library, for a sequence |
| `gsap-plugins` | **Installs**: `npm install gsap` (`:19`). Says development tools must not ship (`:400`, `:429`) | Only MotionPath (`:303`) and DrawSVG (`:237`) touch grid flows. CSS can do both |
| `gsap-scrolltrigger` | Nothing. Steers to GSAP (`:3`, `:11`) | No: pinned and scroll-driven pages do not suit a data site |
| `gsap-utils` | Nothing. Small math helpers | No |
| `gsap-frameworks` | Nothing. Vue, Nuxt and Svelte | Not applicable |
| `llms.txt` | An index that repeats the steer and the install line (`:5`, `:10`, `:18`, `:30`) | No |

Outside `skills/`, and not to be copied: `.github/copilot-instructions.md:3` repeats the steer, `examples/vanilla/main.js:5` loads GSAP from a public content network, and `examples/nuxt/package.json:10` has a script that runs at install.

**Mistakes noticed in G**, so its code should not be copied unread:

- `gsap-scrolltrigger:235` writes `Max.max` for `Math.max`, and that example leaves out the `scrub` its own step 3 (`:228`) asks for.
- `gsap-plugins:331` registers a name that `:333` does not use.
- `examples/nuxt/app/pages/index.vue:29` runs its cleanup when the page mounts, not when it unmounts.

## GSAP itself: license and dependency

- **What the files say.** The skills are MIT (each file's line 4, and the root `LICENSE`). For the library they say only that it and every plugin are free, commercial use included, with no membership or token, since Webflow acquired GSAP (`gsap-plugins:17` to `:20`, `llms.txt:5`, README line 25).
- **What they do not say.** No file names the license of the `gsap` or `@gsap/react` packages or gives its text. The MIT notice covers the skills, not the library.
- **Not from the files:** as we recall, the library is under GreenSock's own no-charge license, which is not MIT and not an open source license, and which limits use in some competing tools. Read the current text at gsap.com before any install.
- **It would be a new dependency.** `site/package.json` holds no animation library. The examples ask for `gsap` 3.15.0 and `@gsap/react` 2.1.2. K also notes that GSAP always animates on the main thread, where a busy page can make it stutter, while CSS and the browser's own animation interface can run off it (`animation-performance:102` to `:110`).
- **Recommendation.** Do not add it now. Flows, highlights and value changes on this site need only CSS or `element.animate()`.

## Working list for the site

In our own words, with the file each comes from. `docs/brand.md` still governs, so this list applies only where the owner allows motion.

**When not to animate**

- Data a reader is reading or acting on does not move for style (`animate/SKILL.md:65`). K's own example of a rejected idea is a chart line that draws itself (`find-animation-opportunities/SKILL.md:129`).
- A chart does not redraw from zero on load or refresh, a number does not count up on load, and table rows do not slide in (`remove-animations/SKILL.md:93` to `:95`).
- A number may move only for a real change from an old value to a new one, after the reader's action (`remove-animations/SKILL.md:46`).
- Nothing started from the keyboard moves (`animate/SKILL.md:43`, `:48`).
- Name the purpose first: feedback, place, state, avoiding a jolt, or explanation. No name, no motion (`animate/SKILL.md:54` to `:63`).

**What to animate, and how**

- Use `transform` and `opacity`. Never width, height, top, left, margin or `transition: all` (`animate/SKILL.md:85`, `:183`; `gsap-performance:17` to `:20`).
- Cheapest tool first: CSS transition, then CSS animation, then `element.animate()`, and a library last (`animate/SKILL.md:69` to `:77`).
- For a state a reader can change twice quickly, use a transition, not keyframes: it turns around from where it is (`animate/SKILL.md:145`).
- Never delay a click or hold back a control for an animation (`interrupt-ui/SKILL.md:21`; `choreograph/SKILL.md:29`).

**Durations and easing**

- Under 300 ms for interface motion: 100 to 160 for a press, 125 to 200 for a tooltip, 150 to 250 for a menu (`animate/SKILL.md:124` to `:132`).
- Appearing or leaving: ease-out, `cubic-bezier(0.23, 1, 0.32, 1)`. Moving on screen: ease-in-out, `cubic-bezier(0.77, 0, 0.175, 1)`. Never ease-in (`animate/SKILL.md:102` to `:118`).
- Constant motion, such as power flowing along a line: linear (`animate/SKILL.md:107`). No bounce on a data page (`review-animations/STANDARDS.md:73`, `:188`).
- Group entrances, if any: 30 to 80 ms apart, under about 300 ms in all, and one entrance per container (`choreograph/SKILL.md:26`, `:74`).

**Numbers**

- Digits of equal width (`tabular-nums`), and a minimum width for the longest likely value, so a change moves nothing beside it (`fix-layout-shift/CATALOG.md:78` to `:79`).

**SVG, maps and many elements**

- Animating a stroke's dash offset is the usual way to draw or run a line (`choreograph/RECIPES.md:193` to `:210`; `gsap-plugins:239`). It is not among the properties K lists as reliably off the main thread (`animation-performance:112`), so measure a map with many lines on a slow phone.
- Set the moving value on the element itself, not through a CSS variable on a parent: that recalculates every child (`animation-performance:146` to `:156`).
- In React, do not set state on every frame; write to the element's style (`animation-performance:127` to `:140`).
- Animate only what is visible, and stop what is off screen (`gsap-performance:39`, `:64`).
- Turn SVG parts around one shared point in the drawing's own coordinates (`gsap-core:87`).
- `will-change` only after a shift or dropped frames are seen, on the moving element alone (`animation-performance:170`). G advises it more freely (`gsap-performance:26`): follow K.

**Scroll**

- No scroll reveals on working pages (`animate/RECIPES.md:240`; `remove-animations/SKILL.md:87`). If one is ever allowed, it plays once (`animate/RECIPES.md:253`).

**Reduced motion and touch**

- Every animation ships with its `prefers-reduced-motion` form (`animate/SKILL.md:34`, `:150` to `:171`). K keeps a gentle fade and drops movement; G shows a zero duration (`gsap-core:228`). For flows here: stop the movement and show direction with a still arrow, so nothing is lost.
- Hover effects only where a real pointer exists, `(hover: hover) and (pointer: fine)` (`mobile-native/SKILL.md:57` to `:70`).

**Where K's review is too strict for this site:** it flags a plain fade with no change of size (`review-animations/SKILL.md:54`). On a flat data page a plain fade is fine.

**The site today:** the flow dashes run linear, 1.2 s, without end, and stop under reduced motion (`site/app/network/NetworkMap.tsx:359`). That follows the easing and reduced-motion rules above. The cost of the dashes on a slow phone was not measured here.
