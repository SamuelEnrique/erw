"""Chain 970: held_public's own check over docs/ and runs/ (both published with the repository) and the site's folders, in parts.

Only files git tracks are read. A file's reading (its runs of figures, its row ids, its header) is kept in a cache by the
file's git blob, so a second check reads only what changed; every held table is read every time, the tables shared among
the processes. Usage: held_shards.py <checkout> <tables folder> <processes> <cache folder> [<prefix>,...]
Exit 0 nothing new; 1 new finds; 2 a part failed or is not finished (run it again: what was read is kept)."""
import os
import pickle
import subprocess
import sys
import time

os.environ["OPENBLAS_NUM_THREADS"] = "1"
repo, tables, n, cache = os.path.abspath(sys.argv[1]), sys.argv[2], int(sys.argv[3]), sys.argv[4]
tops = sys.argv[5].split(",") if len(sys.argv) > 5 else ["docs", "runs"]
part = sys.argv[6] if len(sys.argv) > 6 else None      # "read:<k>" or "scan:<k>"
READ_SECS = float(os.environ.get("HELD_READ_SECS", "50"))
os.makedirs(cache, exist_ok=True)


def spawn(kind):
    ps = [subprocess.Popen([sys.executable, __file__, repo, tables, str(n), cache, ",".join(tops), f"{kind}:{k}"],
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8") for k in range(n)]
    out = [p.communicate()[0] for p in ps]
    print("".join(out), end="", flush=True)
    return [p.returncode for p in ps]


sys.path.insert(0, os.path.join(repo, "warehouse"))
if part is None:
    t0 = time.time()
    codes = spawn("read")
    if any(codes):
        print("held_shards: reading not finished, run again", codes, f"{time.time() - t0:.0f} s")
        sys.exit(2)
    codes = spawn("scan")
    print("held_shards:", "a part failed" if any(c not in (0, 1) for c in codes) else "NEW FINDS" if 1 in codes else "nothing new", codes, f"{time.time() - t0:.0f} s")
    sys.exit(2 if any(c not in (0, 1) for c in codes) else max(codes))

import numpy as np  # noqa: E402
import held_public as h  # noqa: E402

kind, k = part.split(":")
k = int(k)
files = []                                              # (blob, path), in the order of the paths
for line in subprocess.run(["git", "ls-files", "-s", "-z", "--", *tops], cwd=repo, capture_output=True, check=True).stdout.decode("utf-8").split("\0"):
    if line:
        meta, p = line.split("\t", 1)
        if p.lower().endswith(h.DOC_EXT):
            files.append((meta.split()[1], p))
known = {}
for f in sorted(os.listdir(cache)):
    if f.endswith(".pkl"):
        with open(os.path.join(cache, f), "rb") as fh:
            known.update(pickle.load(fh))

if kind == "read":
    todo = sorted({b: p for b, p in files if b not in known}.items())[k::n]
    todo.sort(key=lambda x: os.path.getsize(os.path.join(repo, x[1])))
    got, t0, left = {}, time.time(), 0
    for i, (blob, p) in enumerate(todo):
        if time.time() - t0 > READ_SECS:
            left = len(todo) - i
            break
        h.public_files = lambda root=None, only=None, p=p: iter([p])
        x = h.Public(repo)
        got[blob] = ({name[len(p):]: head for name, head in x.headers.items()}, sorted(x.words), {d: np.unique(r[0]) for d, r in x.runs.items() if len(r[0])})
    if got:
        with open(os.path.join(cache, f"{int(time.time())}_{k}.pkl"), "wb") as fh:
            pickle.dump(got, fh, protocol=5)
    print(f"part {k}: {len(got)} files read, {left} left")
    sys.exit(3 if left else 0)


class Kept:
    """held_public's Public, put together from the cache."""

    def __init__(self, root=None, only=None):
        self.words, self.headers, self.paths = {}, {}, [p for _, p in files]
        got = {d: ([], []) for d in (0, 1, 2, 3, 4)}
        for no, (blob, p) in enumerate(files):
            heads, words, runs = known[blob]
            for tail, head in heads.items():
                self.headers[p + tail] = head
            for w in words:
                self.words.setdefault(w, set()).add(p)
            for d, hs in runs.items():
                got[d][0].append(hs)
                got[d][1].append(np.full(len(hs), no, np.int32))
        self.files, self.runs = len(files), {}
        for d, (hs, ns) in got.items():
            a = np.concatenate(hs) if hs else np.empty(0, np.uint64)
            b = np.concatenate(ns) if ns else np.empty(0, np.int32)
            o = np.argsort(a, kind="stable")
            self.runs[d] = (a[o], b[o])


size = lambda t: os.path.getsize(q) if os.path.exists(q := os.path.join(tables, t + ".csv")) else 0  # noqa: E731
every, load, mine = h.held_tables(repo), [0] * n, [{} for _ in range(n)]
for t in sorted(every, key=size, reverse=True):         # the largest first, each to the lightest part
    j = load.index(min(load))
    load[j] += size(t) + 10**6
    mine[j][t] = every[t]
h.held_tables = lambda root=None, *a, **kw: mine[k]
h.Public = Kept
if k:      # the tables of analysis_internal/ (session 30008) are read by the first part alone
    h.glob = type("G", (), {"glob": staticmethod(lambda *a, **kw: [])})
bad = h.new_finds(h.check(repo, tables, None, live=False), repo)
for f in bad:
    print("NEW", f["where"], "|", f["table"], f"({f['held']})", "|", f["how"], f["figures"], "|", f["example"][:120])
sys.exit(1 if bad else 0)
