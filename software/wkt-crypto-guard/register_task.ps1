# Registers WKT-Crypto-Guard: every 5 minutes. Reads the watcher state, writes only Investing\crypto-guard\. No keys.
$py = 'C:\Users\kingz\AppData\Local\Programs\Python\Python312\pythonw.exe'
$a = New-ScheduledTaskAction -Execute $py -Argument '-E "D:\WKP\software\wkt-crypto-guard\guard.py"' -WorkingDirectory 'D:\WKP\software\wkt-crypto-guard'
$t = New-ScheduledTaskTrigger -Once -At ((Get-Date).AddMinutes(1)) -RepetitionInterval (New-TimeSpan -Minutes 5) -RepetitionDuration (New-TimeSpan -Days 3650)
$s = New-ScheduledTaskSettingsSet -MultipleInstances IgnoreNew -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 2)
Register-ScheduledTask -TaskName 'WKT-Crypto-Guard' -Action $a -Trigger $t -Settings $s -Force | Select-Object TaskName,State
