# Holds a sleep lock while running (changes no system settings). Ends itself after 11 hours.
Add-Type -Name P -Namespace W -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'
$end=(Get-Date).AddHours(11)
while((Get-Date) -lt $end){ [W.P]::SetThreadExecutionState([uint32]"0x80000001") | Out-Null; Start-Sleep -Seconds 50 }
