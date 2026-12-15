"""Chain 906: put the progress file's and the review page's time stamps on the commit times (the clock, not my sense
of it). Each old text must occur once."""
import sys

FIXES = {
    "docs/state/progress_c906.md": [
        ("- 21:45 A mistake caught:", "- 21:40 A mistake caught:"),
        ("- 21:48 Row C906-1 for chain 900", "- 21:45 Row C906-1 for chain 900"),
        ("- 21:50 The review page for Samuel begun", "- 21:45 The review page for Samuel begun"),
        ("- 21:55 `wip/c906-private-ready` brought up", "- 21:49 `wip/c906-private-ready` brought up"),
        ("`runs/c906` only. From here, documents go on `wip/c906-private-ready` alone; `wip/c915-private-data` stays at\n"
         "  `b91a445a7`.",
         "`runs/c906` only. `wip/c915-private-data` stays at `b91a445a7`. From 21:53 the documents go on\n"
         "  `wip/c906-large-load`, which carries the ready branch."),
        ("- 22:05 Part C, session 22105, begun", "- 21:53 Part C, session 22105, begun"),
    ],
    "docs/reviews/review-2026-12-14-window2-private.md": [
        ("## Where it stands (21:52 UTC)", "## Where it stands (21:53 UTC)"),
    ],
}

bad = 0
for path, pairs in FIXES.items():
    text = open(path, encoding="utf-8").read()
    for old, new in pairs:
        n = text.count(old)
        if n != 1:
            print(f"{path}: {n} of {old[:50]!r}")
            bad += 1
            continue
        text = text.replace(old, new)
    open(path, "w", encoding="utf-8", newline="").write(text)
print("bad", bad)
sys.exit(1 if bad else 0)
