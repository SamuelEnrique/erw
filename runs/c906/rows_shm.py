"""Chain 906, session 22111: rows C906-1 and C906-2 brought to the heads after the seal's sixth relative (shared memory by
name). Edits each row in docs/state/landing_request_window1.md by exact replacement; fails if a text is not there once."""
import sys

P = "docs/state/landing_request_window1.md"
EDITS = {
    "| C906-1 ": [
        ("its code and method note as of `bb28bbaa8`,", "its code and method note as of `a83fbed8f`,"),
        ("(339 lines, 0 in common; `check` exit 0).",
         "(339 lines, 0 in common; `check` exit 0). At `a83fbed8f`, after the sixth relative below: 52 files, none frozen."),
        ("Fifth, `fcntl.ioctl`. The write sweep grows from 93 to 129 ways and the network sweep from 41 to 45, and the "
         "seal's file gains 6 tests.",
         "Fifth, `fcntl.ioctl`. Sixth (23:47 UTC): `_posixshmem.shm_open` and `shm_unlink` (Linux and macOS), as "
         "`multiprocessing.shared_memory` makes a block of shared memory by its name. On Linux the block is a file under "
         "`/dev/shm` that outlives the run, a write outside the workspace that no event of the hook names; the method note "
         "had said memory shared by name makes no file. Both are now refused while a seal is open, as `fork_exec` is "
         "(`PAST_THE_HOOK`). The write sweep grows from 93 to 129 ways and the network sweep from 41 to 45, the seal's "
         "file gains 6 tests and the sweep's 2 (shared memory)."),
        ("Not run either: the whole suite (the gate's to run), the Stata files (no Stata here)",
         "**After the sixth relative** (`a83fbed8f`): Python 3.14, 439 passed; 3.12, 427 passed; both exit 0. The "
         "shared memory test on a stand-in module runs on every system and fails without the mend. The note's six "
         "readers and 24003: 236 OK, the renderer run included. Its test of the real call (Linux and macOS) is another "
         "first for the gate's Linux; if it fails, the entry in `PAST_THE_HOOK` is what to mend, not the test. The whole "
         "suite was run on C906-2, which holds this branch (row C906-2). Not run: the Stata files (no Stata here)"),
    ],
    "| C906-2 ": [
        ("its code and method note as of `8e775818d`,",
         "its code and method note as of `5b12abe3d` (C906-1's sixth relative merged in, no conflict; Part C's own code "
         "as of `8e775818d`),"),
        ("Against main: 62 files, C906-1's and 19 more,", "Against main at `5b12abe3d`: 67 files, C906-1's and the large-load run's,"),
        ("**Not run:** Stata (none here) |",
         "That suite ran at the head before C906-1's sixth relative was merged. After it (`5b12abe3d`): Python 3.14, "
         "457 passed; 3.12, 445 passed; the note's readers 236 OK (renderer run included). **Not run:** Stata (none here) |"),
    ],
}

t = open(P, encoding="utf-8").read()
lines = t.split("\n")
for start, edits in EDITS.items():
    idx = [i for i, l in enumerate(lines) if l.startswith(start)]
    if len(idx) != 1:
        sys.exit(f"{start}: {len(idx)} rows")
    row = lines[idx[0]]
    for old, new in edits:
        if row.count(old) != 1:
            sys.exit(f"{start}: {row.count(old)} of {old[:70]!r}")
        row = row.replace(old, new)
    lines[idx[0]] = row
    print(start, row.count("|"))
t = "\n".join(lines)
open(P, "w", encoding="utf-8", newline="").write(t)
print(t.count(chr(0x2014)), t.count(chr(0x2013)))
