---
name: hallmark
description: Hallmark's audit and polish checks for an ERW page, by name only (an audit of a page's code or of a local build, a finish check before a design is shown). Never for a new page, a theme, a photograph or a redesign.
disable-model-invocation: true
argument-hint: "audit <path> | polish <path>"
---

# Hallmark, audit and polish only

Written for the ERW (chain 985, 21 December 2026) in place of the skill's own SKILL.md, which starts by itself on new
pages, asks four questions and deals a theme. The files beside this one are from github.com/nutlope/hallmark at commit
04977e1 (MIT, LICENSE), read whole before they were copied (`docs/state/c985/skills/hallmark.md`).

**The brand wins.** `docs/brand.md` decides type, color, space, shape and the mark. Where a gate and the brand differ,
the brand stands and the gate is reported as waived by the brand. No theme, genre, photograph, generated image or font
of Hallmark's is used, and its scripts for them are not here.

## audit <path>

1. Static lint, from a folder under `runs/` that git ignores, never piped:
   `node .claude/skills/hallmark/scripts/sloplint.mjs <full path> --scope app --json > static.json 2> static.err; echo "exit=$?"`
   Exit 1 is findings. Gate 20 (Hallmark's stamp in the CSS) is always waived here.
2. Read the page's pictures at 1280 and 390 px against `references/gates.md` sections 1 to 4 and the audit part of
   `references/redesign.md`.
3. Report: the gate, the file and line or the place on the picture, what a reader loses, the mend. No edit.

## polish <path>

The same, then `references/review-finish.md` with `references/craft.md`, `references/patterns.md` and
`references/interaction-and-states.md`. A mend that changes no word, number, link or brand token may be made; anything
else is reported.

## Never

- No `.hallmark/` folder, `tokens.css`, `design.md` or stamp in the repository.
- No render lint of an address that is not localhost, and no claim of one unless `summary.render` says `ran` (it needs
  puppeteer-core, which this repository does not have).
- No question to the user from an unattended session, no invented figure, quote or logo.
