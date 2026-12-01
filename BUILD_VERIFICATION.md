# Build verification / Проверка сборки

Strata Memory MCP v0.3.0-rc1, packaging revision 3, 2026-12-02.
Local publication candidate; not yet published. Copyright (c) 2026 motor2hg, MIT.

## Windows clean installation and Revision 2 verification

- Operator-reported Windows 11 / Python 3.12.10, isolated virtual environment,
  MCP SDK 1.27.2, Pydantic 2.13.4, Pydantic Settings 2.15.0.
- Revision 1: initial 14 pass, 1 failure, 1 skip. Pagination test used text-mode
  newline conversion, unlike the server's binary read. Corrected to
  `read_bytes().decode("utf-8-sig")`; no server code change.
- Patched Revision 1: 15 pass, 0 failures/errors, 1 skip (1.359 s).
  `pip check` passed; `pip freeze` recorded 30 packages (version constraints,
  not a wheel/hash lock).
- Revision 2 ZIP SHA-256:
  `f7c8370e4f93ccbda8f57b620f48fcc9c64d91ca29cb5f5f3d5cbb17bedf1a6a`.
  Extracted separately; 35 manifest entries and original source hashes passed.
  With the previously installed environment: 15 pass, 0 failures/errors,
  1 skip (1.350 s), including both real SDK STDIO tests.
- Windows symlink creation raised OSError, so that rejection test was skipped.
  No security settings changed. FastMCP Settings `lifespan` warning persists
  with pydantic-settings 2.15.0; upstream SDK issue #3294 describes an analogous
  case: https://github.com/modelcontextprotocol/python-sdk/issues/3294.
  No suppression or workaround applied. Not evidence of universal safety.

## Strata integration smoke test (Revision 2, 2026-12-02)

- Tested on one Windows 11 computer, Strata Terminal 0.2.22 / Engine 0.1.69
  (previously recorded host versions), IQ3_S model, MTP, context 131072.
  Temporary host configuration: only Memory MCP, max_rounds 24; explicit
  disposable synthetic vault via run_memory.py and isolated Python environment.
- Startup log: one MCP server, seven tools discovered. Read task: six requested
  tasks met, 11 successful MCP calls (1 info, 1 stats, 2 list, 3 search, 4 read),
  no write call. Model correctly reported 73 mm active ATLAS-42 v2, 70 mm
  superseded v1, BOREAL-73 draft with no measurements, 3 visible / 4 total notes.
- Filesystem check after reading: four original SHA-256 values unchanged,
  zero new files, four total. Checks final vault file state, not all side effects.
- Explicitly authorized write task: model reported zero duplicates/related
  candidates and check/create/read/stats sequence. Separate raw MCP write log
  not supplied; tool sequence is model-reported, not independently traced.
- Filesystem after writing: exactly one new draft, `90-Inbox/Demo-Cygnus-Smoke.md`;
  all four original hashes unchanged. YAML project DEMO-CYGNUS, level project,
  type test, version 1, status draft, source synthetic smoke test. Synthetic
  CYGNUS-91, 86.25 mm, PETG-CF, no fabrication or measurements. New note SHA-256:
  `95e8e23bf0c8749950191136d10a517b436c8d9e3225e15d36ea88d6c83960b7`.
  Model-reported stats: 4 to 5 notes, 1488 to 2039 bytes, unreadable 0,
  active 2, draft 2, superseded 1 after write. No test-generated note is bundled.

## Revision 3 packaging scope

Only the license, documentation and checksum manifest were changed from the
verified Revision 2. All executable files, examples and dependencies remain
byte-identical. Revision 3 packaging checks: ZIP integrity, exact manifest
coverage, original source hashes, Python/JSON syntax and local Markdown links.
No new Windows execution or clean installation of Revision 3 is claimed.
The package is unsigned; hashes detect changes, not independent authenticity.
Only synthetic examples are included. No production vault, private logs,
third-party libraries or models are bundled. Dependency notices are based on
metadata and selected upstream licenses, not an exhaustive SBOM, wheel review
or vulnerability audit. No independent authorization of writes, guaranteed
concurrency protection, security certification, large-vault scalability,
other-host compatibility or multi-user isolation has been established.
Maintainer approval and separate publication action are required.

## RU — результаты и ограничения

Чистая установка Revision 1 в отдельном окружении Windows: первоначально
14 PASS, 1 FAIL (CRLF/LF в тесте), 1 SKIP; после исправления теста — 15 PASS,
0 FAIL, 1 SKIP, 1,359 с. pip check PASS, 30 пакетов в pip freeze. Revision 2
распакована отдельно и проверена: 35 хешей манифеста, хеши исходников PASS;
15 PASS, 0 FAIL, 1 SKIP, 1,350 с, включая 2 реальных STDIO-теста. Использована
прежняя изолированная среда, а не новая установка. Тест символьных ссылок
пропущен (OSError); предупреждение lifespan сохранено без подавления.

02.12.2026: Strata IQ3_S/MTP, отдельный синтетический vault, только Memory MCP.
Обнаружены 7 инструментов. Чтение: 6 заданий, 11 успешных вызовов, 73 мм
актуальная версия ATLAS-42, 70 мм историческая, BOREAL-73 не утверждён;
3 видимых заметки из 4. После чтения — 4 исходных SHA-256 совпали, новых файлов 0.
Запись: по отчёту модели проверены дубликаты/связанные записи (0/0), создан draft,
выполнены чтение и статистика; отдельного сырого лога вызовов записи нет.
На диске подтверждены одна новая заметка CYGNUS-91 (86.25 мм, PETG-CF, данные
вымышлены, испытаний нет), правильный YAML и неизменность всех четырёх исходников.
Всего 5 файлов, статусы 2 active / 2 draft / 1 superseded по отчёту модели.
Созданный в испытании черновик не включён в архив.

Revision 3: изменены только LICENSE, документация и манифест; код, тесты,
примеры и зависимости побайтово совпадают с Revision 2. Нового запуска Windows
для Revision 3 не было. Архив не подписан. Один физический компьютер, нет
независимого аудита безопасности, проверки уязвимостей зависимостей, доказанной
масштабируемости, изоляции пользователей, независимой авторизации записи
или гарантий от гонок. Публичный выпуск ещё не произведён.
