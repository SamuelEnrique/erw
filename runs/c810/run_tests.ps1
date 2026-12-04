# Chain 810 (session 12600): run a list of test files with the repository's interpreter; the exit code is pytest's.
#   powershell -File runs\c810\run_tests.ps1 <out file> <list file with one test path a line>
param([string]$Out, [string]$List)
$env:ERW_LOCK_EXEMPT = "1"
$env:ERW_SPEND_CAP_USD = "0"
$files = Get-Content $List | Where-Object { $_.Trim() -ne "" }
& .venv\Scripts\python.exe -m pytest -q -p no:cacheprovider $files > $Out 2>&1
"exit=$LASTEXITCODE"
