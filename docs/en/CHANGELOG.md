# Changelog

## v0.3.0-rc1 — packaging candidate (not a new engine version)

Original RC1 adds three memory levels, statuses, history filtering, lexical AND
search, limited Russian inflection heuristic, metadata-aware reading/pagination,
duplicate and related checks, proposed supersedes/version and controlled drafts.
Original modules unchanged in this package. Packaging additions: explicit vault
launcher, Windows isolated setup, observed version constraints, RU/EN docs,
synthetic examples, direct and STDIO test suite, source/package hash manifest.
No new approve/edit/delete tool. Independent human approval, improved history
diagnostics, stronger concurrency protections and indexing remain future work.
Publication requires fresh installation and review; no v0.4.0 development here.

### Packaging revision 2 (2026-12-01)

Correct pagination test for Windows CRLF; original modules and launcher unchanged.
Record clean-install 15 pass / 0 fail / 1 skip, pin all 30 observed versions,
update notices and known warning, and regenerate the manifest. Host smoke test
and review remain required.

### Packaging revision 3 (2026-12-02)

Finalize MIT copyright attribution to motor2hg, update RU/EN documentation and
record Revision 2 integrity verification and Strata read/write smoke results.
No code, dependencies, configuration examples or tests changed since Revision 2.
The archive is ready for maintainer review; publication remains a separate action.
