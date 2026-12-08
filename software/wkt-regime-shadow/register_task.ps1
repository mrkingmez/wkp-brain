# Registers the ONE new task WKT-Regime-Shadow: daily 6:30 PM local (Eastern), same user and logon style as the WKT tasks.
$name = 'WKT-Regime-Shadow'
$script = Join-Path $PSScriptRoot 'run_shadow.ps1'
$action = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument "-NoProfile -File $script --run"
$trigger = New-ScheduledTaskTrigger -Daily -At '18:30'
$principal = New-ScheduledTaskPrincipal -UserId 'kingz' -LogonType Interactive -RunLevel Limited
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Minutes 30) -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
Register-ScheduledTask -TaskName $name -Action $action -Trigger $trigger -Principal $principal -Settings $settings -Description 'Paper-only regime shadow. No orders. Runs once and exits.' | Out-Null
Get-ScheduledTask -TaskName $name | Select-Object TaskName, State
