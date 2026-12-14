# Chain 906 (lab-desktop, window 2): progress, one line a step

Energy Research Warehouse (ERW). Sessions 22100 to 22999 (each checked free on origin/main and every branch first).
Started 21:09 UTC on 14 December 2026. Model spend: USD 0 (no model API called). Folder `erw-w2` and worktrees beside
it; nothing checked out, pulled or edited in `erw`. This window lands nothing: its rows go to
`docs/state/landing_request_window1.md` for chain 900. For Samuel in short bullets:
`docs/reviews/review-2026-12-14-window2-private.md`.

The branch: `wip/c915-private-data`, taken over from the personal laptop (chain 915, off), worked in the sparse
worktree `erw-w2-c906`.

## Steps (times UTC)

- 21:09 Session 22100. Read the chain's rules (840, 820, 800), the laptop's note
  `docs/state/note_2026-12-14_portable_c915.md`, row C915-1 on the branch and on main, and window 1's finding of 18:56
  (`docs/reviews/review-2026-12-14-window1.md`). Sessions 22100 to 22105 checked free. Drive C: 7.6 GB free.
- 21:12 No WSL and no container on this machine (`wsl.exe` says it is not installed; no docker, no podman). The
  package's tests cannot run on Linux here: the row asks chain 900's gate to run them.
- 21:15 The gate's job log read (run 49361650288, job 151910105679, Python 3.12.16 on Linux): the test fails at its
  first try, a `ctypes` function found before the seal and called inside it.
- 21:17 Cause found in CPython's own source (`Modules/_ctypes/callproc.c`, branches 3.12, 3.13, 3.14): on Python 3.12
  and 3.13 a call of a foreign function raises no audit event (`ctypes.call_function` is raised there only by
  `_ctypes.call_function`, a function kept for debugging); Python 3.14 raises it on every call. The laptop ran 3.14,
  the gate 3.12. The hole is the version's, on every system, not Linux's.
- 21:19 Two more of its kind in the same source: `_posixsubprocess.fork_exec` (how `multiprocessing` starts a process
  by its spawn and forkserver methods on Linux and macOS, and its resource tracker) raises no event on 3.12 and 3.13
  and an event the seal did not list on 3.14; and `os.open` with `dir_fd` raises an `open` event that does not carry
  the `dir_fd`.
- 21:21 Python 3.12.10 unpacked from python.org's NuGet package into the session's scratch folder (no install), with
  pandas 2.3.3, numpy 2.5.5, pytest 9.2.0 in a venv there. The gate's failure reproduced on Windows on 3.12: the nine
  package files, 1 failed (the same test), 407 passed, 18 skipped.
