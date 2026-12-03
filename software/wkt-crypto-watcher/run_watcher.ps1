# Starts the crypto paper watcher. No keys are needed or read: Phase A uses public Coinbase and Kraken data through a GET-only gate.
# Passes the git commit (a note only) in the WKT_COMMIT variable, because the Python code never starts other programs.
# Usage:  powershell -File run_watcher.ps1 --smoke
#         powershell -File run_watcher.ps1 --counted --loop
try { $c = (git -C $PSScriptRoot rev-parse --short HEAD) 2>$null; if ($c) { $env:WKT_COMMIT = $c } } catch { }
$py = 'C:\Users\kingz\AppData\Local\Programs\Python\Python312\python.exe'
& $py -I (Join-Path $PSScriptRoot 'run.py') @args
exit $LASTEXITCODE
