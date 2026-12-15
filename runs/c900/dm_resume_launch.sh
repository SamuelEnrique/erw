#!/usr/bin/env bash
# Chain 900, session 21037: the 15 December data machine run resumed at dm_predict_ahead, the way the scheduled task
# starts the whole run (scripts/register_data_machine_daily.ps1), under the data lock, into the same log.
cd /c/Users/Shared/Documents/erw || exit 9
echo "== chain 900 (session 21037): the run of 15 December resumed at dm_predict_ahead, $(date -u +%FT%TZ) (it stopped at 10:13 UTC with no process left)" >> runs/data_machine_daily.out
GCM_INTERACTIVE=never GIT_TERMINAL_PROMPT=0 /c/Users/Shared/Documents/erw/.venv/Scripts/python.exe warehouse/lock.py run --task 'data machine daily (resumed by chain 900)' --wait 60 -- bash runs/c900/dm_resume.sh >> runs/data_machine_daily.out 2>&1
echo "== resumed run ended exit=$? $(date -u +%FT%TZ)" >> runs/data_machine_daily.out
