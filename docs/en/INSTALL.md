# Installation — Windows 11 / Python 3.12

Baseline: Python 3.12.10, MCP SDK 1.27.2, Pydantic 2.13.4. Other Python
versions/OSes are not certified. Install Python 3.12 from a trusted source
if needed. Extract the archive to a new ordinary local directory (no junctions
or symlinks in its ancestors). Do not use an existing production vault.

In PowerShell, enter the extracted `strata-memory-mcp` folder. Review scripts first:

```powershell
cls
& {
    $ErrorActionPreference = "Stop"
    python --version
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\install.ps1
    if ($LASTEXITCODE -ne 0) { throw 'Installation failed' }
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\test.ps1
    if ($LASTEXITCODE -ne 0) { throw 'Tests failed' }
}
```

Bypass is scoped to each new PowerShell process, not a permanent policy change.
Alternatively use the manual commands below (do not mix both installation methods):

```powershell
cls
& {
    $ErrorActionPreference = "Stop"
    if (Test-Path .\.venv) { throw 'Use a fresh directory' }
    python -m venv .venv
    if ($LASTEXITCODE -ne 0) { throw 'venv failed' }
    $py = '.\.venv\Scripts\python.exe'
    & $py -m pip install -r requirements.txt -c constraints-windows-observed.txt
    if ($LASTEXITCODE -ne 0) { throw 'pip failed' }
    & $py -m pip check
    if ($LASTEXITCODE -ne 0) { throw 'pip check failed' }
    & $py -m unittest discover -s tests -p 'test_*.py' -v
    if ($LASTEXITCODE -ne 0) { throw 'Tests failed' }
}
```

`requirements.txt` pins the two directly imported packages. The Windows constraints
file records all 30 versions observed in the clean installation; it is not a wheel/hash lock.
pip may resolve additional dependencies. Do not silently replace versions on failure.
Compare the printed `pip freeze` with the observed constraints; review installed license metadata as needed.
Installation does not change the global Python packages or existing Strata settings.

For an initial host test use `examples/vault`, or make a separate disposable copy.
For a new empty vault create the chosen directory and `90-Inbox` manually. The
launcher never creates vault directories. Use an absolute path and configure the
host as described in [CONFIGURATION](CONFIGURATION.md). Do not run both the original
server and the new launcher against the same live vault during testing.
