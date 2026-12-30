"""Energy Research Warehouse (ERW), chain 985 (session 33000): the cleared skills, copied into .claude/skills.

    python docs/state/c985/tools/install_skills.py <folder of the four clones>

Copies only the files the three reads cleared (docs/state/c985/skills/*.md), adds each repository's own license file,
and replaces the em dash (the repository's rule 2): in Markdown by a comma or a colon, in code by its escape, so that a
pattern still matches what it matched. Nothing of a skill is run. Hallmark's own SKILL.md is not copied: the wrapper
written here allows its audit and its polish check and nothing else.
"""
import re
import shutil
import sys
from pathlib import Path

SRC = Path(sys.argv[1])
ROOT = Path(__file__).resolve().parents[4]
DST = ROOT / ".claude" / "skills"
DASH, EN = chr(0x2014), chr(0x2013)

HALLMARK = SRC / "nutlope_hallmark" / "skills" / "hallmark"
UNSLOP = SRC / "erkamyaman_unslop-anything"
EMIL = SRC / "emilkowalski_skills"
GSAP = SRC / "greensock_gsap-skills"

PLAN = []  # (source file, target relative to .claude/skills)
for r in ("LICENSE", "references/redesign.md", "references/gates.md", "references/flow.md", "references/craft.md", "references/patterns.md",
          "references/interaction-and-states.md", "references/review-finish.md", "scripts/sloplint.mjs", "scripts/sloplint-render.mjs"):
    PLAN.append((HALLMARK / r, f"hallmark/{r}"))
PLAN.append((UNSLOP / "LICENSE", "unslop-anything/LICENSE"))
for r in ("SKILL.md", "reference/tells.md", "reference/web.md", "reference/report.md", "reference/performance.md", "reference/profiles.md",
          "reference/chart.md", "scripts/detect.js", "scripts/dom-probe.js", "scripts/package.json"):
    PLAN.append((UNSLOP / "skills" / "unslop-anything" / r, f"unslop-anything/{r}"))
for s in ("animate", "animation-performance", "choreograph", "review-animations"):
    PLAN.append((EMIL / "LICENSE", f"{s}/LICENSE"))
    PLAN += [(f, f"{s}/{f.relative_to(EMIL / 'skills' / s).as_posix()}") for f in sorted((EMIL / "skills" / s).rglob("*")) if f.is_file()]
for s in ("gsap-core", "gsap-react", "gsap-performance", "gsap-timeline"):
    PLAN.append((GSAP / "LICENSE", f"{s}/LICENSE"))
    PLAN += [(f, f"{s}/{f.relative_to(GSAP / 'skills' / s).as_posix()}") for f in sorted((GSAP / "skills" / s).rglob("*")) if f.is_file()]

WRAPPER = """---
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
"""


def clean(text, code):
    if code:
        return text.replace(DASH, "\\u2014")
    text = re.sub(r"[ \t]*" + DASH + r"[ \t]*(?=\n|$)", ":", text)      # at the end of a line
    text = re.sub(r"(?m)^([ \t]*[-*] )?" + DASH + r"[ \t]*", r"\1", text)  # at the start of one
    return re.sub(r"[ \t]*" + DASH + r"[ \t]*", ", ", text)


n = dashes = 0
for src, rel in PLAN:
    t = DST / rel
    if t.exists():
        sys.exit(f"{rel} exists already: nothing is overwritten")
    t.parent.mkdir(parents=True, exist_ok=True)
    s = src.read_text(encoding="utf-8")
    dashes += s.count(DASH)
    out = clean(s, t.suffix in (".js", ".mjs", ".ts", ".tsx", ".json"))
    assert DASH not in out, rel
    t.write_text(out, encoding="utf-8", newline="\n")
    n += 1
w = DST / "hallmark" / "SKILL.md"
assert not w.exists() and DASH not in WRAPPER
w.write_text(WRAPPER, encoding="utf-8", newline="\n")
print(f"{n} files copied, 1 wrapper written, {dashes} em dashes replaced")
