foreach ($n in 'APCA_API_KEY_ID','APCA_API_SECRET_KEY') { $v=[Environment]::GetEnvironmentVariable($n,'User'); if ($v) { [Environment]::SetEnvironmentVariable($n,$v,'Process') } }
& 'C:\Users\kingz\AppData\Local\Programs\Python\Python312\python.exe' -I -B (Join-Path $PSScriptRoot 'pull_data.py') @args
