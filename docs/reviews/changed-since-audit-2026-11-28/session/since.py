"""For each audit of 26 November: the commits on origin/main since the audit's
commit that touch the files its ground names, without the audit's own fix
branches. Read only. Writes since.json and since.out beside itself."""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
HERE = os.path.dirname(os.path.abspath(__file__))
EXT = (".tsx", ".ts", ".py", ".md", ".json", ".mjs", ".csv", ".do", ".js", ".txt")
SKIP_AUDITS = {"board", "congestion", "conditions"}


def git(*args):
    r = subprocess.run(["git", "-C", ROOT] + list(args), capture_output=True,
                       text=True, encoding="utf-8", errors="replace")
    return r.stdout


def tree_files():
    return set(git("ls-tree", "-r", "--name-only", "origin/main").splitlines())


def ground_paths(text, files):
    m = re.search(r"^## The ground.*?$(.*?)(?=^## )", text, re.S | re.M)
    if not m:
        m = re.search(r"^## (Ground|What was read).*?$(.*?)(?=^## )", text, re.S | re.M)
    block = m.group(m.lastindex) if m else ""
    out = set()
    for line in block.splitlines():
        last_dir = None
        for tok in re.findall(r"`([^`]+)`", line):
            tok = tok.strip().split(" ")[0].rstrip(",;:")
            if tok.startswith("/") and "." not in tok:
                route = tok.split("?")[0].split("#")[0].strip("/")
                if route:
                    d = "site/app/" + route + "/"
                    if any(f.startswith(d) for f in files):
                        out.add(d)
                continue
            if "/" in tok:
                p = tok.lstrip("./")
                if p.endswith("/"):
                    out.add(p)
                    last_dir = p
                    continue
                if "*" in p:
                    out.add(":(glob)" + p)
                    last_dir = p.rsplit("/", 1)[0] + "/"
                    continue
                out.add(p)
                last_dir = p.rsplit("/", 1)[0] + "/"
            elif tok.endswith(EXT) and last_dir:
                out.add(last_dir + tok)
    return sorted(out)


def main():
    files = tree_files()
    audits = sorted(f for f in os.listdir(os.path.join(ROOT, "docs", "reviews"))
                    if f.endswith("-model-audit-2026-11-26.md") or f == "small-pages-audit-2026-11-26.md")
    remote = git("branch", "-r", "--format=%(refname:short)").splitlines()
    res = {}
    lines = []
    for a in audits:
        slug = a.replace("-model-audit-2026-11-26.md", "").replace("-audit-2026-11-26.md", "")
        if slug in SKIP_AUDITS:
            continue
        path = "docs/reviews/" + a
        text = open(os.path.join(ROOT, path), encoding="utf-8").read()
        added = git("log", "--format=%H", "--diff-filter=A", "origin/main", "--", path).split()
        acommit = added[-1] if added else None
        adate = git("log", "-1", "--format=%cI", acommit).strip()
        slugs = set(re.findall(r"wip/audit-([a-z0-9]+(?:-[a-z0-9]+)*?)-(?:<n>|\d+|words)", text))
        slugs.add(slug)
        own = set()
        for b in remote:
            for s in slugs:
                if b.startswith("origin/wip/audit-" + s + "-"):
                    own.update(git("rev-list", acommit + ".." + b).split())
        paths = [p for p in ground_paths(text, files) if not p.startswith("docs/reviews")]
        if not paths:
            res[slug] = {"audit": path, "commit": acommit[:9], "paths": [], "commits": []}
            lines.append("== %s: NO GROUND PATHS" % slug)
            continue
        log = git("log", "--no-merges", "--format=%H|%cs|%s", acommit + "..origin/main", "--", *paths)
        commits = []
        for row in log.splitlines():
            h, d, s = row.split("|", 2)
            mine = h in own or any(("audit-" + x + "-") in s for x in slugs)
            ch = git("show", "--name-only", "--format=", h, "--", *paths).split()
            commits.append({"h": h[:9], "date": d, "subj": s[:160], "own": mine, "files": ch})
        res[slug] = {"audit": path, "commit": acommit[:9], "date": adate, "slugs": sorted(slugs),
                     "paths": paths, "commits": commits}
        other = [c for c in commits if not c["own"]]
        lines.append("== %s audit %s %s: %d commits, %d own fixes, %d other; %d paths"
                     % (slug, acommit[:9], adate[:16], len(commits), len(commits) - len(other),
                        len(other), len(paths)))
        for c in other:
            lines.append("   %s %s %s" % (c["h"], c["date"], c["subj"][:130]))
            lines.append("      " + ", ".join(c["files"][:8]) + (" ..." if len(c["files"]) > 8 else ""))
    json.dump(res, open(os.path.join(HERE, "since.json"), "w", encoding="utf-8"), indent=1)
    open(os.path.join(HERE, "since.out"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("audits:", len(res))


if __name__ == "__main__":
    sys.exit(main())
