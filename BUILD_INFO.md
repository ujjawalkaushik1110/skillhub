# SkillsHub Autonomous v4.1.4 — Build information

Release date: 2026-12-02
Package version: 4.1.4

## Catalog counts
- **AI ecosystem entries:** 209
- **AI ecosystem categories:** 20
- **configured Git repositories:** 51
- **discovery/index records:** 58
- **registry/marketplace directory records:** 56
- **MCP/plugin/workflow directory records:** 46
- **integration records:** 23
- **Vercel Skills CLI agent IDs (snapshot):** 79

Counts describe local catalog entries, not unique verified skills or guaranteed compatible applications. Entries may overlap across categories and marketplaces.

## Validation
- Python syntax compilation: passed.
- Offline regression tests: 23 passed.
- Offline searchable dashboard: rebuilt.
- Live upstream Git clones are intentionally not bundled; run discovery/sync on your connected PC.

## Network and trust notes
- skills.sh and the official MCP Registry have bounded metadata adapters.
- GitHub and GitLab repository discovery searches metadata/curated links, not every source file on those hosting services.
- Other directories are catalog links unless a dedicated, documented adapter is present.
- Downloaded skill instructions and scripts are untrusted until reviewed. SkillsHub does not execute third-party skills during collection.
- App inventory includes model providers and creative products that do not load Agent Skills; check integration capability labels.

## GitHub publishing additions
- Added `PUBLISH_TO_GITHUB.bat` and `scripts/publish_to_github.ps1` for the target repository `ujjawalkaushik1110/skillhub`.
- Added GitHub repository metadata setup, browser-based CLI authentication, pre-publish validation, heuristic secret checks and non-force-push synchronization.
- Added GitHub Actions CI workflow, `SECURITY.md`, `CONTRIBUTING.md`, `.gitattributes` and repository metadata.
- The publisher does not upload local downloaded sources, imported third-party skills, logs, feedback, exports, integrations, credentials or runtime snapshots by default.
- v4.1.2 validates the actual selected Python interpreter as Python 3.10+ and falls back from an older `py -3` interpreter to a suitable `python` executable.
- v4.1.3 fixes Windows PowerShell 5.1 handling of native stderr from Python and other command-line tools; regression test covers the reported failure.
- v4.1.4 fixes first-run Git remote detection: `origin` is checked before its URL is queried, and expected Git stderr is handled safely under Windows PowerShell 5.1. Adds regression tests for a new repository with no remotes and for idempotent publisher retries.
- The publisher verifies the remote branch commit hash after pushing.
- The publisher was statically inspected in this Linux build environment; Windows PowerShell, GitHub CLI authentication and a live push must be completed on the user's Windows PC.

