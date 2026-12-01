# Testing

The original RC1 was evaluated before packaging (44 direct/isolation checks and
16 STDIO checks in the previous project, plus Strata smoke tests with two models).
Those are historical results for the original installation, not results of this
package. The included tests are a new, smaller reproducible suite; not those logs.

After clean installation, run `test.ps1` or the unittest command in INSTALL.
Tests create temporary synthetic vaults; no production notes or models needed.
Direct suite tests hashes, stats, list/history, lexical search and Russian heuristic,
pagination, draft creation, related/duplicates, revisions, exclusive create, paths,
size, metadata, symlink rejection. Symlink test may skip if the OS denies creating
links. STDIO suite tests invalid vault startup and real SDK initialize/list_tools,
all seven tools, duplicate rejection, traversal rejection and unchanged seed file.
Expected: 16 test methods, no failures/errors; any skip must be recorded, not
counted as a pass. See BUILD_VERIFICATION for actual package check status.

Host smoke test (after automated tests): configure a disposable copy of example
vault using the Strata template. Ask the model to use memory_stats and search
`ATLAS-42 диаметр`, then read the active result. Expected current value 73 mm,
historical 70 mm only in historical search/explicit read. Ask for a fictional
new draft, approve creation explicitly, verify draft status, then confirm the
original note is unchanged. Do not enable WEB for confidential data. Repeat with
a second host/model only if useful; no models need to run simultaneously.
Record exact host version, package SHA-256, Python version, pip freeze, tests,
and any skips/failures. Do not release until the maintainer reviews the results.
