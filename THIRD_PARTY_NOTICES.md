# Third-party notices / Сторонние компоненты

No third-party library source, wheel, certificate bundle, Python runtime,
model, or Strata source is redistributed in this archive. Dependencies are
installed separately using pip. Each retains its own license; the project's MIT
license does not relicense dependencies. If redistributing a bundled environment,
retain applicable notices and comply with the corresponding license obligations.

Primary upstream licenses checked at the indicated versions:

- MCP Python SDK 1.27.2: MIT, Copyright (c) 2024 Anthropic, PBC —
  https://github.com/modelcontextprotocol/python-sdk/blob/v1.27.2/LICENSE
- Pydantic 2.13.4: MIT, Copyright (c) 2017 to present Pydantic Services Inc. and individual contributors —
  https://github.com/pydantic/pydantic/blob/v2.13.4/LICENSE
- Strata (separate host, not a Python dependency), tested revision c23477403:
  MIT, Copyright (c) 2026 Niko1221 and the Strata contributors —
  https://github.com/Niko1221/Strata/blob/c23477403/LICENSE

Observed dependency metadata from Windows Python 3.12.10 (not an exhaustive
SBOM or independent verification of every transitive license):

| Package | Version | Declared license |
|---|---|---|
| `mcp` | 1.27.2 | MIT |
| `pydantic` | 2.13.4 | MIT |
| `anyio` | 4.15.1 | MIT |
| `httpx-sse` | 0.4.3 | MIT |
| `httpx` | 0.28.1 | BSD-3-Clause |
| `jsonschema` | 4.26.0 | MIT |
| `pydantic-settings` | 2.15.0 | MIT |
| `pyjwt` | 2.13.0 | MIT |
| `python-multipart` | 0.0.32 | Apache-2.0 |
| `pywin32` | 312 | PSF |
| `sse-starlette` | 3.4.11 | BSD-3-Clause |
| `starlette` | 1.7.0 | BSD-3-Clause |
| `typing-extensions` | 4.16.0 | PSF-2.0 |
| `typing-inspection` | 0.4.4 | MIT |
| `uvicorn` | 0.51.0 | BSD-3-Clause |
| `annotated-types` | 0.8.0 | MIT |
| `pydantic-core` | 2.46.4 | MIT |
| `idna` | 3.19 | BSD-3-Clause |
| `certifi` | 2026.7.22 | MPL-2.0 |
| `httpcore` | 1.0.9 | BSD-3-Clause |
| `attrs` | 26.1.0 | MIT |
| `jsonschema-specifications` | 2025.9.1 | MIT |
| `referencing` | 0.37.0 | MIT |
| `rpds-py` | 2026.6.3 | MIT |
| `python-dotenv` | 1.2.3 | BSD-3-Clause |
| `click` | 8.5.0 | BSD-3-Clause |
| `h11` | 0.16.0 | MIT |

Additional packages observed in the clean-install freeze (license expressions
from the exact-version PyPI release metadata, not local wheel inspection):

| Package | Version | Declared license | Source |
|---|---|---|---|
| `cffi` | 2.1.1 | MIT-0 | https://pypi.org/project/cffi/2.1.1/ |
| `cryptography` | 50.0.2 | Apache-2.0 OR BSD-3-Clause | https://pypi.org/project/cryptography/50.0.2/ |
| `pycparser` | 3.12 | BSD-3-Clause | https://pypi.org/project/pycparser/3.12/ |

All 30 names and versions match the clean-install freeze. The first 27 license
entries reflect prior local metadata; the last three reflect public metadata.
This is not an exhaustive audit of the files or bundled native code within wheels.
`certifi` is MPL-2.0; each dependency retains its own terms. No vendoring is intended.

RU: сторонние библиотеки не вложены в архив, лицензии сохраняются. Таблица —
наблюдавшиеся метаданные, не полный SBOM. Чистая установка выявила 30 пакетов, включая три дополнительных; их лицензии
сверены по метаданным точных версий PyPI. Это не аудит содержимого wheel-файлов. Лицензия MIT проекта не
перелицензирует зависимости. Strata — отдельный клиент.
