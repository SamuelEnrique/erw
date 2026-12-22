# Chain 970: start the gate of landing N detached, and remove the folder of my own finished gate (Old: its first 8 characters) once no junction is in it.
param([int]$N, [string]$Old = "")
$m = (Resolve-Path "$PSScriptRoot\..\..").Path; $d = Split-Path $m -Parent
$u = '/' + $m.Substring(0, 1).ToLower() + ($m.Substring(2) -replace '\\', '/')
if (-not (Select-String -Path "$m\runs\c970\push$N.out" -Pattern 'push=0' -Quiet)) { "landing $N is not pushed clean: no gate"; exit 1 }
if (Test-Path "$m\runs\c970\gate$N.log") { "gate$N.log is there already: move it first"; exit 1 }
$env:WT = "${u}-c970b"; $env:JOBS = '4'
Start-Process 'C:\Program Files\Git\bin\bash.exe' -WindowStyle Hidden -ArgumentList '-lc', "`"cd $u && bash runs/c970/aside/gate.sh wip/c970-land$N c970-land-$N $(4930+$N) c970-l$N $u/runs/c970/gate$N > runs/c970/gate$N.log 2>&1`""
if ($Old -match '^[0-9a-f]{8}$') {
  $r = "$d\erw-land-$Old"
  $mine = Select-String -Path "$m\runs\c970\gate*.log" -Pattern "sha=$Old" -Quiet
  if ((Test-Path $r) -and $mine) {
    $j = cmd /c "dir /AL /S /B `"$r`" 2>nul"
    if ($j) { "a junction in ${r}: left as it is" } else { Start-Process robocopy -WindowStyle Hidden -ArgumentList "$m\runs\c970\empty", $r, '/MIR', '/MT:4', '/XJ', '/NFL', '/NDL', '/NJH', '/R:1', '/W:1'; "removing $r" }
  } else { "$r is not there or not mine" }
}
Start-Sleep 25; Get-Content "$m\runs\c970\gate$N.log" -Tail 3
$o = Get-CimInstance Win32_OperatingSystem; "commit left GB {0:N1} | disk GB {1:N1}" -f ($o.FreeVirtualMemory/1MB), ((Get-PSDrive C).Free/1GB)
exit 0
