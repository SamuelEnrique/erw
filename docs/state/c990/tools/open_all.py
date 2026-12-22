"""Energy Research Warehouse (ERW), chain 990: ready this worktree for the launch audit's local build.

    python docs/state/c990/tools/open_all.py <main checkout>

1. Writes site/.env.local (ignored by git) with the two keys a public read needs, SUPABASE_URL and SUPABASE_ANON_KEY,
   taken from the main checkout's .env. No model key, no service key and no internal token: the build can call no model,
   write nothing to the database, and draws each page as a visitor gets it.
2. Opens every page in this worktree's site/lib/release.ts and marks the file skip-worktree, so that git never commits
   it. `git update-index --no-skip-worktree site/lib/release.ts` and `git checkout -- site/lib/release.ts` undo it.

Prints names and counts, never a value.
"""
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
main = sys.argv[1]
keys = {}
with open(os.path.join(main, ".env"), encoding="utf-8") as f:
    for line in f:
        m = re.match(r"^([A-Z_]+)=(.*)$", line.rstrip("\r\n"))
        if m:
            keys[m[1]] = m[2].strip().strip('"')
url = re.sub(r"/rest/v1/?$", "", keys["SUPABASE_URL"])
out = os.path.join(ROOT, "site", ".env.local")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(f"SUPABASE_URL={url}\nSUPABASE_ANON_KEY={keys['SUPABASE_ANON_KEY']}\n")
print("site/.env.local: SUPABASE_URL, SUPABASE_ANON_KEY")

p = os.path.join(ROOT, "site", "lib", "release.ts")
with open(p, encoding="utf-8", newline="") as f:
    s = f.read()
s, a = re.subn(r'^(  "/[^"]*": )"review"', r'\1"live"', s, flags=re.M)
s, b = re.subn(r'if \(i <= 0\) return "review";', 'if (i <= 0) return "live";', s)
with open(p, "w", encoding="utf-8", newline="") as f:
    f.write(s)
subprocess.run(["git", "update-index", "--skip-worktree", "site/lib/release.ts"], cwd=ROOT, check=True)
print(f"release.ts: {a} lines opened, {b} default opened, skip-worktree set")
