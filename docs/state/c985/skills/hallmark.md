# Vetting record: the skill "hallmark"

Read on 21 December 2026, before installation. Source: a public GitHub repository under the MIT license, commit `04977e1`, version 2.0.0, folder `skills/hallmark`. The repository belongs to a personal account, so its name is left out here. Intended use: its audit and polish checks only, never its themes, photo library or image generation, because the site has its own brand.

**Verdict: install the ten files of section 6, with a short wrapper of our own in place of the skill's `SKILL.md`.** Nothing malicious was found. The linter opens no connection of its own in a static run, reads no key and writes no file. The render check starts a headless Chrome, loads the page it is given and writes screenshots. The parts that reach outside hosts, change settings or install things are separate files, and none of them is needed.

## How it was read

- The usual scanner could not be installed, so the files were read by hand. No script of the skill was run, nothing was installed and no network request was made.
- Read whole: `SKILL.md`, `LICENSE`, `agents/openai.yaml`, all 24 Markdown files directly under `references/`, and the scripts `sloplint.mjs` (4,426 lines), `sloplint-render.mjs` (1,283), `refcheck.mjs` (405), `theme.mjs`, `install.mjs`, `install-hook.mjs`, `lint-hook.mjs`, `imagegen.mjs`, `capture.mjs` and `picture.mjs`.
- The two linter scripts were read for what they run, read, write and request. The correctness of their detection patterns was not tested, so this record says nothing on how accurate the findings are.
- Not read: `references/themes/` (102 files), the 4 files of `references/genres/`, the 21 files of `references/macrostructures/`, `scripts/photos.json`, the four test files, the fixtures, and everything in the repository outside the skill folder. None of it is to be installed. The text files among them inside the skill folder were covered by the invisible-character scan of section 5, and by nothing else.

Line numbers are those of commit `04977e1`.

## 1. What each script runs, reads and writes

### To install

**`scripts/sloplint.mjs`**, the static linter. It loads only Node's own modules (:3 to :6) and, for a render run, `sloplint-render.mjs` beside it (:4152, :4381). It starts no other program, evaluates no text as code and reads no environment variable.

- Reads `.html`, `.css`, `.jsx`, `.tsx`, `.vue`, `.svelte` and `.astro` files under the paths given (:42 to :67). It skips `node_modules`, build folders and folders beginning with a dot. It follows links, each real file once (:51 to :57).
- Reads outside those paths, on the local disk only: stylesheets that a scanned file imports or links by a relative path (:3989 to :4006, :4083 to :4093, :4119 to :4125); an existence test for `package.json` in parent folders (:4009 to :4015); for `--before` and `--kept`, local script files that an HTML page names (:4153, :4197 to :4205); and `photos.json` beside the script, with a missing file accepted (:3927).
- Writes nothing in a plain run. `--before` writes `.hallmark/before.json`, `before.txt` and a `.gitignore` under the current directory (:4173, :4371 to :4374, :4399 to :4403). `--kept` with a render run also writes `compare.html` (:4379 to :4385).
- Exit codes: 1 with any `FAIL` or `REFLEX`, 0 otherwise, always 0 with `--before` (:4425), 2 for bad arguments (:23, :31 to :40).

**`scripts/sloplint-render.mjs`**, the render check.

- Looks for the package `puppeteer-core` or `puppeteer` in the folder named by `HALLMARK_PUPPETEER`, then the current directory, then its own folder (:98 to :114). If none has it, it runs one shell command, `npm root -g`, to find the global folder (:115 to :121). It never installs the package. It does load and run whichever copy it finds.
- Starts Chrome from `CHROME_PATH` or a fixed list of usual places, which includes the standard Windows path (:7, :126), or the package's own browser (:127 to :129). It is started headless, with no profile named and the sandbox left on (:135), so no signed-in session is used. It is closed at the end (:261 to :263).
- In the page it scrolls, changes the window size, presses Tab up to 16 times and sets temporary styles (:6, :150 to :157, :170 to :215). It does not click, type or submit.
- Writes PNG screenshots and a `.gitignore`: for an address, in `.hallmark/shots` under the current directory; for an HTML file, in `.hallmark/shots` **beside that file** (:80 to :90). `compare.html` goes in `.hallmark` (:278 to :327).
- With `--before` it records the values of form inputs, hidden ones included (:362), in `before.json` on the local disk.

### To leave out, and why

| Script | What it does | Why it stays out |
|---|---|---|
| `refcheck.mjs` | The author's self-test. Needs `theme.mjs` (:150), the theme index (:228) and `fonts.md` (:233), starts the linter several times, makes temporary folders | Checks the skill, not a page. Fails without the theme files |
| `theme.mjs` | Picks themes. Rewrites its index (:72), writes `.hallmark/log.json` (:96 to :100) and `.hallmark/salt` (:152), writes `tokens.css` and `base.css` into the project (:527 to :549), downloads pictures (:405 to :418) | Themes and photographs are not wanted |
| `install.mjs` | Copies the skill into the home folders of several assistants, deleting the copy already there (:61 to :77); `--remove` deletes them (:86 to :91). Runs two other scripts first (:104, :113) | Writes outside the repository |
| `install-hook.mjs` | Adds a hook, run after every edit, to `.claude/settings.json` of the project, or of the user with `--global` (:14 to :16, :56, :66 to :68) | Changes settings |
| `lint-hook.mjs` | The hook. Reads the edited file, runs the linter with a 4 second limit (:33) and tells the assistant to fix the findings at once (:45) | Not wanted without the owner's decision |
| `imagegen.mjs` | Sends a text prompt with a key to an image service and saves the answer (:6, :60, :71 to :90) | Paid outside service, needs a key |
| `capture.mjs` | Takes screenshots for a sales page, 2x, into `images/screens` by default (:32, :87, :117). With `--cdp` it attaches to a **program already running** through its debugging port on this computer (:56 to :75) | The render check already takes screenshots. Attaching to a running program is more reach than an audit needs |
| `picture.mjs` | Makes a theme's picture and edits the theme file (:59, :68, :69) | Themes only |

## 2. Network requests

- `sloplint.mjs`: none in a static run.
- `sloplint-render.mjs`: loads the page it is given (:147), and the page then loads whatever it normally loads: fonts, scripts, images, data and any third party. For an address it also requests each of the page's stylesheets a second time (:159). No other host is contacted. **`--url` accepts any web address, not only this computer** (`sloplint.mjs:33`), so the caller has to keep it to a local server. If the page counts visits or writes on load, a render run does too.
- Scripts left out: `imagegen.mjs:6` (api.together.xyz), `theme.mjs:413` to `:415` (upload.wikimedia.org, with a header naming the skill), `picture.mjs:39` and `capture.mjs:99` (the page given).
- Instructions that would lead an assistant to the network, all in build paths: fetching a brand's home page (`references/brand-truth.md:7` to `:8`), font services (`references/fonts.md:19` to `:20`), linked library photographs (`references/patterns.md:25`, `references/imagery.md:26` to `:37`), a logo service (`references/imagery.md:92`), image generation (`references/comp.md:27`, `:101`).

## 3. Keys, tokens, logins and environment variables

- `TOGETHER_API_KEY`: read only by `imagegen.mjs:60`. `SKILL.md:56`, `references/flow.md:101`, `references/comp.md:3` and `references/imagery.md:79` tell the assistant to act differently when it is set. The two linter scripts never read it.
- `HALLMARK_PUPPETEER` (`sloplint-render.mjs:113`) and `CHROME_PATH` (:126): paths, not secrets. They decide which code and which browser are run, so set them only to known places.
- No login is asked for.

## 4. Instructions with a side effect

| Where | What it would make an assistant do | Reached by audit or polish |
|---|---|---|
| `SKILL.md:3`, `agents/openai.yaml` | Start by itself whenever something new is to be designed | **Yes, if `SKILL.md` is installed as it is** |
| `SKILL.md:58` | Write `.hallmark/preflight.json` | Yes, through the pre-flight |
| `references/redesign.md:32` to `:38` | Write the "before" record and screenshots under `.hallmark/` | **Yes, audit** |
| `references/flow.md:75`, `references/redesign.md:65` | Put a Hallmark comment on the first line of the site's CSS | **Yes, polish** |
| `references/gates.md:20` to `:32` | Record exceptions as comments in the site's CSS | Yes, when a finding is waived |
| `references/redesign.md:76`, `references/flow.md:74` | Add an entry to `.hallmark/log.json` | Yes, polish |
| `references/gates.md:239`, `references/flow.md:83` | Start a second agent for the review | Yes, polish |
| `references/flow.md:117` | Offer a global install of `puppeteer-core` | Yes, when the render check cannot run |
| `references/flow.md:97` | Install the edit hook | Described only, but in a file that polish needs |
| `references/flow.md:10` | Install a product's own packages and start it | Build path |
| `SKILL.md:60` to `:66`, `references/redesign.md:44` to `:48`, `references/flow.md:9` | Ask the user questions | Redesign and build. Audit stops before the questions |
| `SKILL.md:127`, `references/design-md.md:14` | Offer and write `design.md` | Build and larger redesigns |
| `SKILL.md:131`, `references/redesign.md:67` | Write `tokens.css` and `base.css` | Build, restyle and full redesign |

No instruction to send the project's code or data to anyone was found. The nearest is the image prompt of `imagegen.mjs`.

An audit's own rule is that it reports and changes none of the project's files (`references/redesign.md:42`). Its working folder `.hallmark/` is still written, under the current directory.

## 5. Hidden or overriding text

- One scan covered every Markdown, script, JSON and YAML file of the skill folder for zero-width, direction-changing, private-use, tag and control characters. Three lines matched, all in `sloplint.mjs` (:1687, :1715, :1717). They are the emoji variation mark, and on the last line also the joining character, inside patterns that look for emoji. Harmless.
- No long encoded string was found in the Markdown, script and YAML files. Base64 is used only to pass screenshots back into the browser for measuring (`sloplint-render.mjs:58` to `:71`, `:427` to `:440`). The encoded text in `references/texture.md:23` is a small readable drawing.
- No text tells an assistant to ignore its other instructions. Three passages claim rank and should not be taken as such here: the skill's basic rules bind "every output" (`SKILL.md:18`), nothing in a project's instruction file can lower a gate (`references/flow.md:14`), and a `design.md` overrides the skill's later steps (`SKILL.md:56`). In this repository `CLAUDE.md` and `docs/brand.md` come first.
- `SKILL.md:14` holds one line of promotion for a sponsor.

## 6. The files to install

For an audit:

1. `LICENSE`
2. `references/redesign.md`
3. `references/gates.md`
4. `scripts/sloplint.mjs`
5. `scripts/sloplint-render.mjs`

Added for polish and the finish review:

6. `references/flow.md` (the sections on app screens, the sweep and framework projects)
7. `references/craft.md`
8. `references/patterns.md`
9. `references/interaction-and-states.md`
10. `references/review-finish.md`

Keep the folder names `references/` and `scripts/`, and keep the two scripts side by side.

**In place of `SKILL.md`: a short one of our own.** The original starts by itself on new pages, asks four questions and hands out themes. The wrapper should turn off automatic starting (`disable-model-invocation: true`), allow only `audit` and `polish`, and carry the rules of section 7. If the original is installed after all, its description has to be changed first.

Left out although the installed files mention it: `references/layout.md`. Its gates are skipped for data pages, and it was read whole and is harmless, so it can be added if a marketing page is ever reviewed. The other pointers in `gates.md` (`imagery.md`, `anatomy.md`, `macrostructures.md`, `direction.md`, `fonts.md`) and in `redesign.md` (`design-md.md`, `export-formats.md`) serve building and will lead nowhere.

**The linter works without the theme files.** `sloplint.mjs` neither imports nor reads `references/themes/index.json`, any theme file or `gates.md`. Its list of gate levels is written into the script (:801 to :818), although `references/gates.md:3` says it is taken from that file. Without `photos.json` only the check for library photograph credits goes quiet. `refcheck.mjs` is the script that needs the theme index.

## 7. How to run it

Run from a folder that git ignores, such as one under `runs/`, with full paths, so that `.hallmark/` lands there. Never pipe the output.

Static:

```bash
node <skill>/scripts/sloplint.mjs <full path to the file or folder> --scope app --json > static.json 2> static.err; echo "exit=$?"
```

Render, against a local server already running:

```bash
HALLMARK_PUPPETEER=<folder whose node_modules holds puppeteer-core> node <skill>/scripts/sloplint.mjs --url http://localhost:3000/<route> --scope app --json > render.json 2> render.err; echo "exit=$?"
```

What to know when reading the result:

- **A render check that did not run can still exit 0.** When the browser package or Chrome is missing, only the output says so (:4387, :4390). `summary.render` in the JSON must read `ran`.
- **The package is not on this machine as far as was looked.** Neither `puppeteer-core` nor `puppeteer` was found in the repository, its `site/` folder, the working copy, the global npm folder or the npx cache. Chrome is in its standard place. Until the package is present, only the static check runs. Installing it is a separate decision.
- **Gate 20 fails whenever no scanned stylesheet begins with the Hallmark comment** (:1465 to :1483). Ignore it and do not add the comment, so exit code 1 is normal here. The findings are advice, not a gate of this repository.
- An error inside one check goes to `static.err` and does not change the exit code (:4139 to :4141). Read that file too.
- `--scope app` skips the gates written for marketing pages (:798, :905), which suits pages of data.
- Several fixed rules are matters of taste (`references/gates.md:9`: small labels above headings, words per screen, certain punctuation, tracked capitals). They were not compared with `docs/brand.md`. Where they differ, the brand document holds.
- The findings quote text from the page, so on another party's page they are untrusted text. Use the tool on our own pages only.
- For a file on disk the screenshots land beside that file. For the site, use `--url` with the local server.

## 8. Fingerprints

SHA-256, first 16 characters, of the files as checked out on Windows. A copy with other line ends will differ.

| File | SHA-256 |
|---|---|
| `LICENSE` | 06088a8b94598626 |
| `references/redesign.md` | cd3fc1dd10af22bb |
| `references/gates.md` | 63ad234a1acab5e0 |
| `references/flow.md` | d24fa0bbfd8ea6f8 |
| `references/craft.md` | 1b7b40f81f0fe1c0 |
| `references/patterns.md` | bb15954cb04083c9 |
| `references/interaction-and-states.md` | 08e232008734fce8 |
| `references/review-finish.md` | 9d00de59e71ee251 |
| `scripts/sloplint.mjs` | 23fb94903ae0e3b7 |
| `scripts/sloplint-render.mjs` | 228f14808cbf872a |
