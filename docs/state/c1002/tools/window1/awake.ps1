# chain 1002: keeps this laptop awake while the session works; ends by itself at 07:10 UTC, 26 December 2026. Changes no setting.
Add-Type -Namespace W -Name P -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'
$end = [DateTime]::SpecifyKind([DateTime]'2026-12-26T07:10:00', 'Utc')
while ([DateTime]::UtcNow -lt $end) { [void][W.P]::SetThreadExecutionState([uint32]'0x80000003'); Start-Sleep -Seconds 50 }
