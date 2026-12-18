"""Session 14100 (chain 800, part E; Samuel's word of 6 December 2026): the reviewer pages' freeze until 20 December 2026.

Energy Research Warehouse (ERW). The Stanford Climate Ventures committee reviews the pages a reviewer link opens
(site/lib/reviewer.ts, REVIEWER_PAGES). From 6 December 2026 21:00 PST until the end of 20 December 2026 (UTC) no landing
may change a reviewer page's markup or behaviour, data refreshes excepted, unless Samuel says so in words.

What a reviewer page is made of, here: every code file (.ts, .tsx, .js, .mjs, .css) the reviewer pages' own files import,
followed import by import ("@/..." and relative), and the API routes those files call ("/api/<name>"). Data files (.json,
.csv, .md and pictures) are left out: a data refresh rewrites them and the scheduled data commits touch no code file.
The battery and seller tabs under /cost-of-power are not reviewer pages and are left out as entries.

    .venv\\Scripts\\python.exe scripts\\scv_freeze.py files            # the files the freeze covers, one a line
    .venv\\Scripts\\python.exe scripts\\scv_freeze.py check            # compare with the manifest (exit 1 on a change)
    .venv\\Scripts\\python.exe scripts\\scv_freeze.py write            # write docs/reviews/scv-freeze-manifest.json

A change Samuel allows in words is a row of docs/reviews/scv-freeze-waivers.md: the file's path, his words in quotes
and the date he said them; tests/test_session14100_scv_freeze.py then passes that file. Writing the manifest again is
the other way, and only on his word too.

Exit codes: 0 done (or no change), 1 a covered file changed without a waiver, 2 bad input.

The freeze ended early, on Samuel's word of 18 December 2026, 02:42 PST (chain 900, session 21037): "We were not selected to SCV. We do not need the freeze anymore. We can land everything we've built. The links that we sent to the review committee should become obsolete (stop working)."
Its last day is 17 December (END below). `check` still compares files with the manifest, as a record; no landing runs
it any more, and tests/test_session14100_scv_freeze.py no longer refuses a change.
"""

import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
MANIFEST = os.path.join(ROOT, "docs", "reviews", "scv-freeze-manifest.json")
WAIVERS = os.path.join(ROOT, "docs", "reviews", "scv-freeze-waivers.md")
START = "2026-12-07T05:00:00Z"   # 6 December 2026, 21:00 PST
END = "2026-12-17"               # the last day of the freeze, UTC, included: ended on Samuel's word of 18 December 2026
CODE = (".ts", ".tsx", ".js", ".mjs", ".css")

# The reviewer pages' own folders under site/app (REVIEWER_PAGES), the in-review page every other address answers, and
# the files every page is drawn through
PAGE_DIRS = ["start", "grid", "cost-of-power", "ask", "research", "thesis", "about", "data", "terms", "privacy", "in-review"]
NOT_REVIEWER = [os.path.join("cost-of-power", "battery"), os.path.join("cost-of-power", "seller")]
ROOT_FILES = ["app/layout.tsx", "app/not-found.tsx", "app/globals.css", "app/tokens.css", "proxy.ts", "next.config.ts"]

IMPORT = re.compile(r"""(?:import|export)\s[^;]*?from\s*["']([^"']+)["']|import\s*\(\s*["']([^"']+)["']\s*\)|import\s+["']([^"']+)["']|@import\s+["']([^"']+)["']""")
API = re.compile(r"""["'`]/api/([a-z0-9_-]+)""")


def rel(p):
    return os.path.relpath(p, ROOT).replace(os.sep, "/")


def resolve(spec, here):
    if spec.startswith("@/"):
        base = os.path.join(SITE, spec[2:])
    elif spec.startswith("."):
        base = os.path.normpath(os.path.join(os.path.dirname(here), spec))
    else:
        return None
    cands = [base] + [base + e for e in CODE] + [os.path.join(base, "index" + e) for e in CODE]
    for c in cands:
        if os.path.isfile(c) and c.endswith(CODE):
            return os.path.normpath(c)
    return None


def entries():
    out = []
    app = os.path.join(SITE, "app")
    for d in PAGE_DIRS:
        top = os.path.join(app, d)
        for dirpath, dirnames, filenames in os.walk(top):
            r = os.path.relpath(dirpath, app)
            if any(r == n or r.startswith(n + os.sep) for n in NOT_REVIEWER):
                dirnames[:] = []
                continue
            out += [os.path.join(dirpath, f) for f in filenames if f.endswith(CODE)]
    out += [os.path.join(SITE, *f.split("/")) for f in ROOT_FILES if os.path.isfile(os.path.join(SITE, *f.split("/")))]
    return [os.path.normpath(p) for p in out]


def api_files(name):
    top = os.path.join(SITE, "app", "api", name)
    out = []
    for dirpath, _, filenames in os.walk(top):
        out += [os.path.normpath(os.path.join(dirpath, f)) for f in filenames if f.endswith(CODE)]
    return out


def covered():
    seen, todo, apis = set(), list(entries()), set()
    while todo:
        p = todo.pop()
        if p in seen:
            continue
        seen.add(p)
        with open(p, encoding="utf-8", errors="replace") as f:
            text = f.read()
        for m in IMPORT.finditer(text):
            spec = next(g for g in m.groups() if g)
            q = resolve(spec, p)
            if q and q not in seen:
                todo.append(q)
        for name in API.findall(text):
            if name not in apis:
                apis.add(name)
                todo += api_files(name)
    return sorted(rel(p) for p in seen)


def digest(path):
    with open(os.path.join(ROOT, path), "rb") as f:
        return hashlib.sha256(f.read().replace(b"\r\n", b"\n")).hexdigest()


def current():
    return {p: digest(p) for p in covered()}


def waived():
    """The paths docs/reviews/scv-freeze-waivers.md allows: a table row whose first cell is the path in backticks, with
    Samuel's words in quotes in a later cell."""
    if not os.path.isfile(WAIVERS):
        return set()
    out = set()
    with open(WAIVERS, encoding="utf-8") as f:
        for line in f:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 3 and re.fullmatch(r"`[^`]+`", cells[0]) and re.search(r"\"[^\"]{8,}\"", " ".join(cells[1:])):
                out.add(cells[0].strip("`"))
    return out


def differences():
    with open(MANIFEST, encoding="utf-8") as f:
        held = json.load(f)["files"]
    now = current()
    changed = sorted(p for p in set(held) | set(now) if held.get(p) != now.get(p))
    allowed = waived()
    return [p for p in changed if p not in allowed], [p for p in changed if p in allowed]


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ["files"]:
        for p in covered():
            print(p)
        return 0
    if argv[:1] == ["write"]:
        doc = {"note": "Session 14100: the files a reviewer page is made of, as they stood when the freeze began "
                       "(scripts/scv_freeze.py). Rewritten only on Samuel's word.",
               "start": START, "end": END, "files": current()}
        with open(MANIFEST, "w", encoding="utf-8", newline="\n") as f:
            json.dump(doc, f, indent=1, sort_keys=True)
            f.write("\n")
        print(f"{len(doc['files'])} files written to {rel(MANIFEST)}")
        return 0
    if argv[:1] == ["check"]:
        bad, ok = differences()
        for p in ok:
            print(f"waived: {p}")
        for p in bad:
            print(f"changed: {p}")
        return 1 if bad else 0
    print(__doc__.splitlines()[0], file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
