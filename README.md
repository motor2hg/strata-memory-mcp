# Strata Memory MCP — v0.3.0-rc1

[Русский](README.ru.md) · [MIT](LICENSE)

Local persistent Markdown memory for LLMs via MCP, with human-reviewed drafts,
lexical search and optional Obsidian integration. An independent project designed
for use with Strata, not an official Strata component.

**Local publication candidate, not a released or security-certified product.**
Original RC1 was exercised in Strata on Windows 11 / Python 3.12.10. A clean Windows installation and real SDK STDIO tests passed after a pagination
test correction (15 pass, 1 skip). Revision 2 was verified and passed a Strata
IQ3_S read/write smoke test using an isolated synthetic vault on 2026-12-02.
See [build verification](BUILD_VERIFICATION.md) for revision-specific limitations.
No claim of scalability, multi-user isolation, or cross-platform certification.

## Architecture

MCP host → STDIO JSON-RPC → `run_memory.py` → `memory_mcp_v030_rc1.py`
→ `memory_mcp.py` → Markdown vault. The launcher sets `base.ROOT` explicitly;
the two original modules are unchanged. Obsidian or another text editor is
optional for human review. No database, embedding model, GPU or PyYAML required.

Seven tools: `memory_info`, `memory_stats`, `list_notes`, `search_notes`,
`read_note`, `check_note`, `create_note`. Only the last writes; new notes are
drafts, existing files are not edited or deleted through MCP.

## Quick start (Windows)

Read [INSTALL](docs/en/INSTALL.md), then run `install.ps1` and `test.ps1` in a
fresh extracted directory. Use an explicitly selected synthetic vault first.
The two scripts create/use only the package-local `.venv`; tests use temporary
vaults. Installation needs access to a trusted Python package index.

## Documentation

- [Installation](docs/en/INSTALL.md)
- [Configuration and tool reference](docs/en/CONFIGURATION.md)
- [Testing](docs/en/TESTING.md)
- [Troubleshooting](docs/en/TROUBLESHOOTING.md)
- [Security and limitations](docs/en/SECURITY.md)
- [Changelog](docs/en/CHANGELOG.md)
- [Third-party notices](THIRD_PARTY_NOTICES.md)
- [Build verification](BUILD_VERIFICATION.md)

## Provenance

Developed by motor2hg with ChatGPT assistance; human technical direction,
hands-on evaluation and engineering decisions by motor2hg. The two original modules are preserved
byte-for-byte. The package adds a launcher, documentation, examples and tests.
Source and package checksums are in `SHA256SUMS.txt`. Only synthetic data is
supplied. No models, real vault, private logs, or Strata source are bundled.
