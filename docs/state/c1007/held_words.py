"""Which of today's words do our tests and check scripts hold word for word? (Chain 1007.)

    <venv python> docs/state/c1007/held_words.py            the count, and the pages with the most
    <venv python> docs/state/c1007/held_words.py board      the words of these pages, each with the files that hold it

Whoever lands a page's new words must change those tests in the same commit. Reads origin/main's tests and site/scripts from git; writes nothing."""

import collections
import io
import json
import os
import re
import subprocess
import sys
import tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = os.environ.get("C1007_PAGES") or os.path.join(HERE, "pages")
LEAST = 14  # letters: a shorter word stands everywhere


def sources():
    raw = subprocess.run(["git", "archive", "origin/main", "tests", "site/scripts"], cwd=HERE, capture_output=True, check=False)
    top = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=HERE, capture_output=True, text=True, check=True).stdout.strip()
    if raw.returncode or not raw.stdout:
        raw = subprocess.run(["git", "archive", "origin/main", "tests", "site/scripts"], cwd=top, capture_output=True, check=True)
    with tarfile.open(fileobj=io.BytesIO(raw.stdout)) as t:
        return {m.name: t.extractfile(m).read().decode("utf-8", "replace") for m in t.getmembers() if m.isfile() and m.name.endswith((".py", ".mjs", ".ts", ".js"))}


def boxes(p):
    for k in ("title", "line", "first", "menu"):
        if isinstance(p.get(k), dict):
            yield p[k]
    yield from p["controls"]
    yield from p["messages"]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    files = sources()
    blob = "\n".join(files.values())
    asked = sys.argv[1:]
    held, total = collections.Counter(), 0
    for name in sorted(os.listdir(PAGES)):
        page = name[:-5]
        if asked and page not in asked:
            continue
        with open(os.path.join(PAGES, name), encoding="utf-8") as f:
            p = json.load(f)
        for c in boxes(p):
            was, new = str(c.get("today") or "").strip(), str(c.get("new") or "").strip()
            if len(was) < LEAST or was == new:
                continue
            total += 1
            piece = max(re.split(r"\{[^}]*\}", was), key=len).strip()
            if len(piece) >= LEAST and piece in blob:
                held[page] += 1
                if asked:
                    print(f"{page}: {piece[:100]!r}\n    {', '.join(k for k, v in files.items() if piece in v)}")
    print(f"held_words: {total} of today's words of {LEAST} letters or more change; {sum(held.values())} of them, on {len(held)} pages, are held word for word by a test or a check script")
    if not asked:
        print("   the most: " + ", ".join(f"{k} {v}" for k, v in held.most_common(12)))


if __name__ == "__main__":
    main()
