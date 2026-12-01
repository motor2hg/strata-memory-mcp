# Установка — Windows 11 / Python 3.12

Базовая среда: Python 3.12.10, MCP SDK 1.27.2, Pydantic 2.13.4. Другие версии
Python и ОС не сертифицированы. При необходимости установите Python 3.12 из
доверенного источника. Распакуйте архив в новую обычную локальную папку
(без junction и символических ссылок среди родительских каталогов).
Не используйте рабочий vault для испытаний.

В PowerShell перейдите в распакованный каталог `strata-memory-mcp`. Изучите скрипты:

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

Bypass действует только в каждом новом процессе PowerShell, не меняет политику
постоянно. Альтернатива — команды вручную (не смешивайте оба способа установки):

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

`requirements.txt` фиксирует две прямые зависимости. Windows constraints содержит
все 30 версий, наблюдавшихся при чистой установке, но не является lock-файлом
с хешами колес. pip может
разрешить дополнительные зависимости. При ошибке не заменяйте версии молча.
Сверьте вывод `pip freeze` с наблюдавшимися версиями и при необходимости проверьте метаданные лицензий.
Установка не меняет глобальные Python-пакеты или действующую конфигурацию Strata.

Для первого теста клиента используйте `examples/vault` либо его временную копию.
Для пустого vault вручную создайте выбранный каталог и `90-Inbox`. Модуль запуска
не создаёт каталоги vault. Используйте абсолютный путь и настройте клиент согласно
[CONFIGURATION](CONFIGURATION.md). Не запускайте исходный сервер и новый launcher
одновременно на одном рабочем хранилище во время испытаний.
