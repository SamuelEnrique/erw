# the production compile, at low priority, stopped if the machine's commit room falls under 0.8 GB or after 9 minutes
$env:NODE_OPTIONS = '--max-old-space-size=2600'; $env:NEXT_TELEMETRY_DISABLED = '1'
$p = Start-Process -FilePath 'node.exe' -ArgumentList 'node_modules/next/dist/bin/next','build','--experimental-build-mode','compile' -WorkingDirectory 'C:\Users\lossa\Documents\erw-c1002\site' -NoNewWindow -PassThru -RedirectStandardOutput 'C:\Users\lossa\Documents\erw-c1002\runs\c1002\build.out' -RedirectStandardError 'C:\Users\lossa\Documents\erw-c1002\runs\c1002\build.err'
$h = $p.Handle; $p.PriorityClass = 'BelowNormal'; $t = Get-Date; $low = 99
while (-not $p.HasExited) { Start-Sleep 3; $v = (Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory / 1MB; if ($v -lt $low) { $low = $v }
  if ($v -lt 0.8 -or ((Get-Date) - $t).TotalMinutes -gt 9) { taskkill /PID $p.Id /T /F | Out-Null; "stopped by the guard: free commit $([math]::Round($v,2)) GB"; exit 3 } }
"exit=$($p.ExitCode) seconds=$([int]((Get-Date) - $t).TotalSeconds) lowest free commit=$([math]::Round($low,2)) GB"; exit $p.ExitCode
