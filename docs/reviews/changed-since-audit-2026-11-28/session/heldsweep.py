"""Every site/data and site/public file changed on origin/main since the first
audit of 26 November (outside the pages chain 770 audited today): the lines
the change added that name a held or paused grid beside a price word.
Read only. Writes heldsweep.out beside itself."""
import os
import re
import subprocess
from collections import defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "ff0653502"
SKIP = ("site/data/equities/", "site/data/predict/", "site/public/board/", "site/data/board.json",
        "site/data/forecast/", "site/data/conditions/", "site/public/equities/", "site/public/forecast/")
GRID = re.compile(r"(?i)\b(iso-?ne|isone|nyiso|miso)\b|(isone|nyiso|miso)[_-]")
PRICE = re.compile(r"(?i)lmp|price|usd_per_mwh|\$/mwh|per_mwh|spread|_da\b|_rt\b|hub")


def git(*a):
    return subprocess.run(["git", "-C", ROOT] + list(a), capture_output=True, text=True,
                          encoding="utf-8", errors="replace").stdout


def main():
    names = git("diff", "--name-only", BASE, "origin/main", "--", "site/data", "site/public").split()
    hits = defaultdict(list)
    checked = 0
    for n in names:
        if n.startswith(SKIP):
            continue
        checked += 1
        diff = git("diff", "-U0", BASE, "origin/main", "--", n)
        for line in diff.splitlines():
            if not line.startswith("+") or line.startswith("+++"):
                continue
            body = line[1:]
            for m in GRID.finditer(body):
                s = max(0, m.start() - 120)
                ctx = body[s:m.end() + 160]
                if PRICE.search(ctx):
                    hits[n].append(ctx.replace("\n", " "))
    out = ["files changed and checked: %d (of %d changed)" % (checked, len(names))]
    for n in sorted(hits):
        out.append("== %s: %d hits" % (n, len(hits[n])))
        for c in hits[n][:4]:
            out.append("   " + c[:300])
    open(os.path.join(HERE, "heldsweep.out"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(out[0], "files with hits:", len(hits))


if __name__ == "__main__":
    main()
