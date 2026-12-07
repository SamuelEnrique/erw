# Rules for a part D reader (chain 805, 7 December 2026 UTC)

You are helping with an internal review of the Energy Research Warehouse's automatic findings hunt. Read all of this first.

## What you may and may not do

- Work only in `C:\Users\Shared\Documents\erw-w2` (a git worktree). Write files ONLY under `C:\Users\Shared\Documents\erw-w2\runs\c805\partd\` (scripts, outputs, your report). Change no other file anywhere.
- Read warehouse tables from `C:\Users\Shared\Documents\erw\warehouse\output\` (CSV files). READ ONLY: never write, move or delete anything under `C:\Users\Shared\Documents\erw`, never run git there, never run a connector, the loader, the uploader, the daily run or the hunt's own writer there.
- No git command that changes anything (no add, commit, checkout, stash, pull, push). `git log` and `git show` to read are fine.
- No network request of any kind, no model or API call, no browser. Everything is on this disk.
- Never run `rm` with a wildcard. Never delete a file you did not create in `runs\c805\partd\`.
- Python is `C:\Users\Shared\Documents\erw\.venv\Scripts\python.exe` (full path, always). In Git Bash that is `/c/Users/Shared/Documents/erw/.venv/Scripts/python.exe`. Set `OPENBLAS_NUM_THREADS=1`, `ERW_LOCK_EXEMPT=1` and `PYTHONIOENCODING=utf-8` before running it.
- Write every script with the Write tool as a `.py` file in `runs\c805\partd\` and run the file. Do not put Python in a shell heredoc or a `-c` string when it holds a backslash or a regular expression: the shell mangles them.
- Inside Python use `C:/...` paths, never `/c/...`.
- A warehouse CSV starts with header lines that begin with `#`. Do NOT read with `pandas.read_csv(comment="#")`: it cuts data rows whose text holds `#`. Count the leading `#` lines and pass `skiprows=`.
- Large hourly tables are hundreds of MB: read only the columns and rows you need (`usecols`, chunks). Do not load everything at once.
- If a code path you import would write a file, send a request, or needs the data lock, do not call it: copy the pure function you need into your own script instead, and say so.

## How to report

- Real data only. Never estimate, fill in or invent a number. If something cannot be computed from what is on this disk, say exactly what is missing and stop on that item.
- Every number in your report names the file (and the column or variable) it came from, and the script in `runs\c805\partd\` that printed it.
- No em dashes and no en dashes anywhere in any file you write. Use commas, colons or "to". Sentence case headings. Write "USD 42 per MWh", "datacenter".
- State and compare; do not rank, recommend or pick. Say what you checked and what you could not check.
- Never state a figure of a grid that is held or paused for a license in a way meant for publication: ISO-NE, MISO, NYISO, SPP. If a finding rests on one, flag it as "held grid" and give no figure of it.
- Your final message: the path of your report, its main numbers in a short table, and anything you found wrong or could not do. Keep it under 500 words.

## Background

- The audit you are extending: `docs/reviews/analysis-model-audit-2026-11-26.md` (read its "In short", its findings 1, 3, 4, 6, 7, 10, "Not covered, or left open" and "Data requests").
- The hunt's code: `warehouse/analysis/findings/` (`hunt.py`, `hunt_measures.py`, `findings_common.py`, `findings_scanner.py`, `deep/builder.py`, `deep/rank.py`). The method note: `docs/methods/automated_analysis_findings.md`.
- The drafts: `docs/findings/<family>/<slug>.md` with `.csv` (the yearly series), `.reproduce.py`, `.reproduce.do`. The forty shortlisted: `docs/reviews/findings-shortlist-2026-11-19.md`. The audit of every draft: `docs/reviews/findings-audit-2026-11-19.md` and the folder beside it.
- The deep hunt's own run files: `runs/deep/2026-11-19/<family>/`. The weekly hunt's: `C:\Users\Shared\Documents\erw\runs\hunt\<day>\` and `C:\Users\Shared\Documents\erw\runs\weekly_hunt.log`. The daily scanner's: `C:\Users\Shared\Documents\erw\runs\scanner\<day>\` and `C:\Users\Shared\Documents\erw\runs\findings_worker.log`.
