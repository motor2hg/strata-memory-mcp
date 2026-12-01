# Troubleshooting

| Symptom | Action |
|---|---|
| Python/venv missing | Check `python --version`, use Python 3.12 and fresh folder |
| Package version unavailable / resolution conflict | Inspect trusted index, keep exact versions, report error; do not alter global Python |
| Vault validation failed | Absolute ordinary directory, existing `90-Inbox`, no reparse/symlink ancestors |
| No tools visible | Verify host's STDIO schema, command, args, cwd; use `.venv` interpreter; restart test host; inspect stderr |
| Matches: 0 | Shorten query, use exact ID, include history if relevant, inspect list/read; lexical search is not semantic |
| Note absent from list | Check history flag, format, UTF-8, size, path rules, stats unreadable count |
| Related notes found | Review candidate paths with human; use `allow_related=true` only for explicitly approved distinct note |
| Exact duplicate refused | Read existing note; do not bypass by editing content trivially |
| File exists | Choose new filename only for distinct approved draft; do not overwrite |
| Truncated read | Use reported Next offset; maximum 12000 characters/page |
| Large note rejected | Keep final UTF-8 file under/equal 64 KiB including metadata |
| Model stops calling tools | Review host tool-round limit; previous Strata test used 24; not a server setting |

Do not share private logs/configuration. Use synthetic reproduction and redact
user paths/credentials before sending diagnostics. Preserve the production setup.

## Known dependency warning

With MCP SDK 1.27.2 and pydantic-settings 2.15.0 the Windows test emitted
`IncompleteFieldDefinitionWarning` for `lifespan`. This warning is also
described for the SDK 1.x line in [upstream issue #3294](https://github.com/modelcontextprotocol/python-sdk/issues/3294).
All executed tests passed after the separate pagination test fix. Keep stderr
visible, do not treat every warning as harmless, and check the actual exit code.
No workaround or version change has been applied to this candidate.
