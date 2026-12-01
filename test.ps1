cls
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$py = Join-Path $root '.venv\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $py -PathType Leaf)) { throw 'Run install.ps1 first.' }
& $py -m unittest discover -s (Join-Path $root 'tests') -p 'test_*.py' -v
if ($LASTEXITCODE -ne 0) { throw 'TEST FAIL. Preserve the synthetic test output for diagnosis.' }
Write-Host 'TEST PASS' -ForegroundColor Green
