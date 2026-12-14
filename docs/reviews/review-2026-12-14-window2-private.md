# Window 2, Monday 14 December 2026 (chain 906): the private data path, for your read

Short bullets, newest first. Times UTC. Model spend: USD 0 (no model API called). One line a step:
`docs/state/progress_c906.md`. This window lands nothing; its rows are for chain 900.

## Where it stands (21:50 UTC)

- **Part A, the gate's Linux find: closed, waiting on chain 900's gate.** Row C906-1, branch
  `wip/c906-private-ready` (main, plus the private path, plus the mend). It replaces C915-1.
- **Part B, the meter run on a real public table:** next.
- **Part C, the second decision (a large load's own contract and intervals):** after B.
- **Part D, Thesis Builder ready for its writer:** after C, until stopped.

## Part A: the hole the gate found, and its relatives

- **What failed (18:56, window 1's gate on Linux, Python 3.12):** inside a seal, a C function found before the seal
  was called through ctypes, and nothing stopped it.
- **Why the laptop did not see it:** on Python 3.12 and 3.13 such a call raises no audit event. Python 3.14 (the
  laptop's) raises one on every call. Read in CPython's own source. The hole depended on the Python version, on every
  system, not only on Linux.
- **Seen here on Windows with Python 3.12:** the old seal let a ctypes call write a file outside the workspace.
- **The mend:** on 3.12 and 3.13 every ctypes function refuses while a seal is open, and everything is put back when
  it closes.
- **Relatives found and closed the same evening** (CPython's source, and every audit event of 3.12, 3.13 and 3.14
  compared):
  - multiprocessing's spawn and forkserver starts on Linux and macOS (no event on 3.12 and 3.13);
  - `sys.remote_exec` on 3.14: another Python process made to run a script; seen here to write a file;
  - on Linux and macOS, a file name given relative to a folder held open: the seal judged it from the current folder;
  - a file held open only to read whose mode, owner, times or attributes are changed through it;
  - `fcntl.ioctl`.
- **Tests:** the write sweep 93 to 129 ways, the network sweep 41 to 45. On Windows: Python 3.12, 425 passed;
  Python 3.14, 437 passed; none failed.
- **Not run: Linux.** This machine has no WSL and no container. The gate's Linux run is the first for 27 sweep lines
  that exist only on Linux and macOS. The row asks chain 900 to gate it there.
- **Still not stopped, as the method note says:** a connection or file opened before the seal; memory shared by name
  with another program; a C extension; on 3.12 and 3.13, a ctypes class written by hand inside a seal on a
  reference taken before it.

## Questions (yes or no; the default holds after 24 hours)

1. May the private path land before the freeze ends on 20 December, if the gate passes on Linux? Default: yes (it
   changes nothing a visitor sees; the laptop's question 1, unchanged).
