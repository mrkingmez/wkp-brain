# Starts the paper shadow with the two Alpaca data variables copied from the User scope into this process. Values are never printed.
# Usage:  powershell -File run_shadow.ps1 --run | --start | --pull-calibration | --demo
# The output of --run is appended to D:\WKP\Investing\shadow-regime\task-output.log
foreach ($n in 'APCA_API_KEY_ID','APCA_API_SECRET_KEY') {
    $v = [Environment]::GetEnvironmentVariable($n, 'User')
    if ($v) { [Environment]::SetEnvironmentVariable($n, $v, 'Process') }
}
$py = 'C:\Users\kingz\AppData\Local\Programs\Python\Python312\python.exe'
$out = 'D:\WKP\Investing\shadow-regime'
if ($args -contains '--run' -and (Test-Path $out)) {
    & $py -I -B (Join-Path $PSScriptRoot 'run.py') @args 2>&1 | ForEach-Object { "$_" } | Tee-Object -FilePath (Join-Path $out 'task-output.log') -Append
} else {
    & $py -I -B (Join-Path $PSScriptRoot 'run.py') @args
}
exit $LASTEXITCODE
