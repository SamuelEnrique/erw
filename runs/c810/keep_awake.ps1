# Chain 810 (session 12600, portable-laptop): hold a keep-awake request while the chain's window works.
# It changes no power setting. The request lives only as long as this process: stop the process (or close the
# window) and the laptop's own sleep timer applies again at once.
# It ends by itself when the battery is at or under 15 percent and not on mains, or after 20 hours.
Add-Type -Namespace Erw -Name Power -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint esFlags);'
$CONTINUOUS = [uint32]2147483648   # 0x80000000
$SYSTEM = [uint32]1
$DISPLAY = [uint32]2
$stopAt = (Get-Date).AddHours(20)
"keep_awake started " + (Get-Date).ToUniversalTime().ToString("u") + " pid $PID"
while ((Get-Date) -lt $stopAt) {
    [void][Erw.Power]::SetThreadExecutionState($CONTINUOUS -bor $SYSTEM -bor $DISPLAY)
    $online = (Get-CimInstance -Namespace root\wmi -Class BatteryStatus -ErrorAction SilentlyContinue | Select-Object -First 1).PowerOnline
    $charge = (Get-CimInstance Win32_Battery -ErrorAction SilentlyContinue).EstimatedChargeRemaining
    if (-not $online -and $charge -ne $null -and $charge -le 15) {
        "keep_awake ends: battery at $charge percent, not on mains, " + (Get-Date).ToUniversalTime().ToString("u")
        break
    }
    Start-Sleep -Seconds 50
}
[void][Erw.Power]::SetThreadExecutionState($CONTINUOUS)
"keep_awake released " + (Get-Date).ToUniversalTime().ToString("u")
