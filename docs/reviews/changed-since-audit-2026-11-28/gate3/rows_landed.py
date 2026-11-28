"""Session 11417: did landing rows 144 to 149 of docs/state/landing_request_oldlaptop.md land as requested?

For each row's branch head: is it an ancestor of origin/main; and is every line the branch added (against its merge
base with 8965d8b93, the main it was cut from or near) present in that file on origin/main, and every line it removed
absent (unless it occurs elsewhere in the file). Standard library only; run from the worktree root.
"""
import subprocess

ROWS = [
    (144, "wip/audit-gridviews-words-all", "5f5ea7ec0"),
    (145, "wip/audit-board2-1", "ec3d0d0cf"),
    (146, "wip/audit-board2-2", "bb6c941b0"),
    (147, "wip/audit-board2-3", "0e4650e09"),
    (148, "wip/audit-board2-4", "f1806c8c2"),
    (149, "wip/audit-board2-5", "86590b834"),
]
MAIN = "origin/main"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout


for row, br, head in ROWS:
    anc = subprocess.run(["git", "merge-base", "--is-ancestor", head, MAIN]).returncode == 0
    remote = git("rev-parse", "--short", f"origin/{br}").strip()
    base = git("merge-base", head, "8965d8b93").strip()
    files = [f for f in git("diff", "--name-only", base, head).split("\n") if f]
    missing, still = [], []
    for f in files:
        body = git("show", f"{MAIN}:{f}")
        lines = set(body.split("\n"))
        diff = git("diff", "-U0", base, head, "--", f).split("\n")
        for d in diff:
            if d.startswith("+") and not d.startswith("+++"):
                if d[1:].strip() and d[1:] not in lines:
                    missing.append((f, d[1:][:160]))
            elif d.startswith("-") and not d.startswith("---"):
                if d[1:].strip() and d[1:] in lines:
                    still.append((f, d[1:][:160]))
    print(f"row {row} {br} head {head} remote {remote} ancestor={anc} base={base[:9]} files={len(files)} "
          f"added-lines-missing={len(missing)} removed-lines-still={len(still)}")
    print("   files:", ", ".join(files))
    for m in missing[:8]:
        print("   MISSING", m)
    for s in still[:8]:
        print("   STILL", s)
