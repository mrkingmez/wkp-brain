# Registers WKT-Trend-Exits: every 1 minute, exits only (open trades' stop/trail/time checks). Public GET, no keys.
$py = 'C:\Users\kingz\AppData\Local\Programs\Python\Python312\pythonw.exe'
$a = New-ScheduledTaskAction -Execute $py -Argument '-E "D:\WKP\software\wkt-trend-ledger\ledger.py" --exits-only' -WorkingDirectory 'D:\WKP\software\wkt-trend-ledger'
$start = (Get-Date).Date.AddMinutes((Get-Date).TimeOfDay.TotalMinutes + 1)
$t = New-ScheduledTaskTrigger -Once -At $start -RepetitionInterval (New-TimeSpan -Minutes 1) -RepetitionDuration (New-TimeSpan -Days 3650)
$s = New-ScheduledTaskSettingsSet -MultipleInstances IgnoreNew -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 2)
Register-ScheduledTask -TaskName 'WKT-Trend-Exits' -Action $a -Trigger $t -Settings $s -Force | Select-Object TaskName,State
