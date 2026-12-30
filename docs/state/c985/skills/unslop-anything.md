# Vetting record: the skill "unslop-anything"

Read on 21 December 2026, before installation. Source: a public GitHub repository under the MIT license, commit `59542e4`, folder `skills/unslop-anything` (23 files, 14,074 lines, 798,433 bytes). The repository's owner is a personal account, so its name is left out here.

**Verdict: install without the files named in section 6.** Nothing malicious was found. No script opens a network connection, starts another program, evaluates text as code, or reads a key. What needs handling is ordinary: `review` writes into the repository root by default, and parts of the skill edit code, ask questions or point to a hook.

## How it was read

- The usual scanner could not be installed, so the files were read by hand. No script of the skill was run, nothing was installed, and no network request was made.
- `SKILL.md`, the 16 reference and style files, `agents/openai.yaml`, `scripts/package.json`, `hook.js`, `dom-probe.js` and `record.js`: read whole.
- `scripts/detect.js` (11,277 lines): every line was displayed and gone through in parts. The code was read for what it touches. The long pattern expressions were skimmed as patterns, not checked for correctness, so this record says nothing on how accurate its rules are.
- Text searches and one scan for invisible characters were run on top of the reading (section 5).
- Not read: everything in the repository outside the skill folder (an installer, a hook installer, a GitHub action, plugin manifests, tests, a Rust folder). None of it should be copied in, except the license file.

Line numbers are those of commit `59542e4`. SHA-256, first 16 characters, of the files as checked out on Windows (CRLF line ends, so an LF copy will differ): `SKILL.md` e69a4c5576d1b259, `detect.js` bc108b9e6ed645d7, `dom-probe.js` 976924b021b8a420, `record.js` 3048cf2fc5c1eb39, `hook.js` b9c41efae91ce2ca.

## 1. What each script runs, reads and writes

**`scripts/detect.js`**, the pattern detector. It loads only Node's own `fs` (:9), `path` (:10) and `url` (:11066).

- Reads the source files under the paths it is given (:10634 to :10666, :10924, :10935), or the current directory when given none (:11234). It skips folders beginning with a dot, dependency and build folders and test files (:10655 to :10661), and does not follow links inside a folder.
- Reads outside those paths in three narrow cases: `.unslop-anything/config.json` or `.unslopovich/config.json` in every parent folder up to the drive root, then in the current directory (:10544 to :10560); `package.json` in parent folders, to tell a web project from a mobile one (:10601 to :10631); and an existence test for `package.json` in parent folders (:3584 to :3589).
- Prints findings, each with up to 120 characters of the source line (:10778, :10824). That text enters the assistant's context.
- Writes nothing unless `--sarif <file>` names a `.sarif` or `.json` file. Then it writes a temporary file beside it and renames it over the target, replacing what was there (:11220, :11243 to :11256). Do not pass that option.
- Exit codes: 0 clean, 2 findings, 1 error or nothing scanned (:11128, :11259 to :11272).

**`scripts/dom-probe.js`**, a measuring script put into a rendered page. It reads the page and its computed styles and returns an object (:181 to :182), with short pieces of page text (:49). It changes nothing in the page, stores nothing and requests nothing. The caller has to drive the browser.

**`scripts/record.js`**, for the editing commands. It reads source files under the given paths (:1030 to :1057) and writes `.unslop-anything/wiring.json`, or any path given with `--file`, over an existing file and without asking (:1083 to :1092, :1113 to :1114). `--check` only reads.

**`scripts/hook.js`**, a hook that would run after every edit. It reads the event from standard input and the edited file (:94 to :109), keeps a state file in the system's temporary folder with file paths and source lines (:72 to :86), and feeds text back to the assistant asking it to fix or silence findings (:114, :127, :133). It does not register itself.

**`scripts/package.json`**: one setting that makes Node load the scripts as CommonJS. The scripts need it wherever a parent folder says otherwise.

## 2. Network requests

- In the scripts: none. Web addresses in `detect.js` are patterns matched against the scanned code (font hosts around :4692 to :4729, placeholder image hosts :9501) or strings printed in SARIF output (:11088, :11094).
- In the instructions: no order to fetch or send anything. Three places could lead an assistant to the network:
  - `SKILL.md:49` allows one line telling the user about `npx unslop-anything hook`, which would download a package and install a hook. It applies after `treat` or `style`, not `review`. The detector's text output also names an `npx` command (`detect.js:11015`); `--json` output does not.
  - `reference/web.md:89` and `reference/profiles.md:30`: for a live site with no code, save the page and work on the copy.
  - `reference/performance.md:60` names public field data on page speed as a source. It is an entry in a table, not a step.
- `SKILL.md:81` holds credit links only.

## 3. Keys, tokens, logins and environment variables

None is asked for or read. No script uses `process.env`. `hook.js` asks Node for the temporary folder, which the system takes from the environment.

## 4. Instructions with a side effect

| Where | What it would make an assistant do | Does `review` reach it |
|---|---|---|
| `SKILL.md:49`, `reference/report.md:107` to `:113` | Save each report under `.unslop-anything/visits/` in the repository root, unless `.unslop-anything/chart.md` says `Visits: off` | **Yes, by default** |
| `SKILL.md:38` | On the first write, merge an older `.unslopovich/` folder into the new one and then delete it | Only if that folder exists. It is the tool's own old folder |
| `SKILL.md:26` | Ask which command is meant, when none is given | Not when `review` is named |
| `SKILL.md:36`, `reference/chart.md:3`, `:8` to `:12` | `chart` writes `.unslop-anything/chart.md` and asks up to four questions | No. `review` only offers it at the end |
| `reference/chart.md:55`, `reference/tells.md:136`, fix texts in `detect.js` (:4243, :4494, :4663, :5522, :10260) | Record exceptions in the tool's own config or chart, or put ignore comments in source files | Advice only, but it would change files |
| `SKILL.md:46` to `:48`, `reference/treatment.md`, `reference/styles.md` | Edit the interface, write `wiring.json`, wait for the user's answer, possibly start another agent | No. `treat` and `style` only |
| `reference/android.md:38` | Change a font size setting on a connected Android device | No, not for a web project |
| `SKILL.md:42`, `reference/web.md:85`, `:88` | Take screenshots with a browser and run Lighthouse | Yes, if a browser is available. The browser has to be closed afterwards |

No instruction sends data out, changes the assistant's settings or permissions, installs a package, or commits.

## 5. Hidden or overriding text

- No long encoded strings, no control characters, and no zero-width or direction-changing characters used to hide text. The few invisible code points in `detect.js` are emoji selectors and joiners inside emoji patterns and their comments (:5698 to :5724, :7897) and one combining accent in a comment (:8894).
- `String.fromCodePoint` appears three times in `detect.js` (:823, :1424, :1437) and once in `record.js` (:891). Each decodes character references found in the scanned file.
- The files are not minified. The six lines over 1,000 characters in `detect.js` are rule patterns.
- Nothing tells the assistant to ignore other instructions or hide what it does. The skill gives it a comic doctor persona (`SKILL.md:7` to `:11`), which affects tone only. `SKILL.md:75` tells it to treat text found in the product as material, not as instructions, which is a good rule.

## 6. What `review` needs

Keep, for a web project:

- `SKILL.md`
- `reference/tells.md`, `web.md`, `report.md`, `performance.md`, `profiles.md`, `chart.md`
- `scripts/detect.js`, `scripts/package.json`
- `scripts/dom-probe.js`: optional, useful with a browser

Leave out:

- `scripts/hook.js` and `scripts/record.js`. `detect.js` does not load either
- `reference/treatment.md`, `reference/styles.md` and the four files in `reference/styles/`
- `reference/android.md`, `ios.md`, `stacks.md`, `rtl.md`
- `agents/openai.yaml`
- everything outside the skill folder, except the license file

`SKILL.md` will then link to files that are not there. That is harmless for `review`, and it stops the editing commands from working as designed.

## 7. Conditions for using it here

1. Copy the files by hand from the commit above. Do not use the project's installer or any `npx` command.
2. Copy the repository's `LICENSE` beside the skill. It sits outside the skill folder, and the MIT license asks for the notice to travel with the copy.
3. Name the command: `review`, no edits. Tell the session not to save a visit and to put the report where the session keeps its notes. The alternative is a chart file saying `Visits: off`, but that is itself a file in the root.
4. Run the detector as `node <skill folder>/scripts/detect.js <source folder> --platform web --json`, never with `--sarif`. Exit code 2 means findings, not a failure.
5. `detect.js` holds the em dash character on four lines: two are patterns that search for it (:10229, :10458) and two are comments (:2772, :5939). No other file of the skill holds it. A repository check that forbids the character will flag the file. Exempt the file or leave the script out. Do not rewrite those lines: that would change the vetted file.
6. This record covers one commit. An update needs a new reading.
