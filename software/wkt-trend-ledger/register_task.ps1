# Registers WKT-Trend-Ledger: every 15 minutes, no window, no keys.
$py = 'C:\Users\kingz\AppData\Local\Programs\Python\Python312\pythonw.exe'
$a = New-ScheduledTaskAction -Execute $py -Argument '-E "D:\WKP\software\wkt-trend-ledger\ledger.py"' -WorkingDirectory 'D:\WKP\software\wkt-trend-ledger'
$start = (Get-Date).Date.AddMinutes(7)
$t = New-ScheduledTaskTrigger -Once -At $start -RepetitionInterval (New-TimeSpan -Minutes 15) -RepetitionDuration (New-TimeSpan -Days 3650)
$s = New-ScheduledTaskSettingsSet -MultipleInstances IgnoreNew -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 5)
Register-ScheduledTask -TaskName 'WKT-Trend-Ledger' -Action $a -Trigger $t -Settings $s -Force | Select-Object TaskName,State
