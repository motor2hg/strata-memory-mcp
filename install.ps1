cls
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$venv = Join-Path $root '.venv'
if (Test-Path -LiteralPath $venv) { throw 'Existing .venv found. Use a fresh extracted copy or inspect it manually.' }
& python -c "import sys; print(sys.version); assert sys.version_info[:2] == (3,12), 'Python 3.12 is required for this installation procedure'"
if ($LASTEXITCODE -ne 0) { throw 'Python 3.12 check failed.' }
& python (Join-Path $root 'verify_package.py')
if ($LASTEXITCODE -ne 0) { throw 'Package integrity check failed.' }
& python -m venv $venv
if ($LASTEXITCODE -ne 0) { throw 'venv creation failed.' }
$py = Join-Path $venv 'Scripts\python.exe'
& $py -m pip install -r (Join-Path $root 'requirements.txt') -c (Join-Path $root 'constraints-windows-observed.txt')
if ($LASTEXITCODE -ne 0) { throw 'Dependency installation failed. Do not modify the working Strata environment.' }
& $py -m pip check
if ($LASTEXITCODE -ne 0) { throw 'pip check failed.' }
& $py -m pip freeze
if ($LASTEXITCODE -ne 0) { throw 'pip freeze failed.' }
Write-Host 'INSTALL PASS (tests are separate)' -ForegroundColor Green
