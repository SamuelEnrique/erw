#!/usr/bin/env python3
"""Chain 1007: one step sent: the log line, the checks, the commit, the push of wip/c1007-words. Nothing else is ever pushed.

    <venv python> docs/state/c1007/send.py "<commit subject>" "<log line>"

It stops, and says why, when: a changed path stands outside docs/; a changed file holds an em dash; a file was deleted; the branch is not
wip/c1007-words; main's held_public finds something new in docs/ (held.py, whose own exit code is read). Exit 0 only once the push is made.
"""

import os
import subprocess
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
TREE = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
NOTE = os.path.join(TREE, "docs", "state", "progress_c1007.md")
BRANCH = "wip/c1007-words"
EM = chr(0x2014)


def git(*a, check=True):
    r = subprocess.run(["git", *a], cwd=TREE, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check and r.returncode:
        sys.exit(f"send: git {' '.join(a[:3])} exit {r.returncode}: {r.stderr.strip()[:600]}")
    return r


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 3:
        sys.exit("send: a commit subject and a log line, please")
    subject, line = sys.argv[1:]
    on = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    if on != BRANCH:
        sys.exit(f"send: on {on}, not {BRANCH}")
    now = datetime.now(timezone.utc)
    with open(NOTE, encoding="utf-8", newline="") as f:
        note = f.read()
    end = "\r\n" if "\r\n" in note else "\n"
    with open(NOTE, "w", encoding="utf-8", newline="") as f:
        f.write(note.rstrip("\r\n") + f"{end}- {now:%H:%M} UTC {now.day} December: {line}{end}")
    changed = [x for x in git("status", "--porcelain", "-uall", "-z").stdout.split("\0") if x]
    outside = [x for x in changed if not x[3:].startswith("docs/")]
    gone = [x for x in changed if "D" in x[:2]]
    if outside or gone:
        sys.exit(f"send: outside docs/: {outside}; deleted: {gone}")
    for x in changed:
        with open(os.path.join(TREE, x[3:]), encoding="utf-8", errors="replace") as f:
            n = f.read().count(EM)
        if n:
            sys.exit(f"send: {n} em dash(es) in {x[3:]}")
    held = subprocess.run([sys.executable, os.path.join(HERE, "held.py")], cwd=TREE, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("held_public over docs/: exit", held.returncode, "|", (held.stdout.strip().splitlines() or ["(no output)"])[-1][:200])
    if held.returncode:
        print(held.stdout[-4000:], held.stderr[-2000:])
        sys.exit("send: held_public did not pass; nothing committed")
    git("add", "--", "docs")
    git("commit", "-q", "-m", subject, "-m", "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>")
    sha = git("rev-parse", "--short=10", "HEAD").stdout.strip()
    git("push", "-q", "origin", f"HEAD:refs/heads/{BRANCH}")
    there = git("ls-remote", "origin", f"refs/heads/{BRANCH}").stdout.split()
    whole = git("rev-parse", "HEAD").stdout.strip()
    if not there or there[0] != whole:
        sys.exit(f"send: the branch on GitHub is at {there[:1]}, not {whole}")
    print(f"sent {sha}: {len(changed)} files, and GitHub has it")


if __name__ == "__main__":
    main()
