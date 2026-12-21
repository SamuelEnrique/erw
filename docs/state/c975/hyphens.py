#!/usr/bin/env python3
"""Chain 975: a plain hyphen for each long dash in this chain's own JSON and Markdown (fills, sheets, marks, answers) and in the
store. A quoted passage keeps standing in its page: read_page.flat reads every dash as one. INTERNAL."""
import glob
import re

n = 0
for pat in ("docs/state/c975/**/*.json", "docs/state/c975/**/*.md", "warehouse/thesis/lists/store/**/*.json"):
    for p in glob.glob(pat, recursive=True):
        t = open(p, encoding="utf-8", newline="").read()
        u = re.sub("[\u2014\u2015]", "-", t)
        if u != t:
            open(p, "w", encoding="utf-8", newline="").write(u)
            n += 1
print(n, "files given plain hyphens")
