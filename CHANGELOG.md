# Changelog

## 4.1.4 — first-run Git remote fix

- Fixed a Windows PowerShell 5.1 first-run failure when `git remote get-url origin` was called before the `origin` remote existed.
- The publisher now lists configured remote names first and adds `origin` when absent; an existing remote is inspected and only changed after explicit confirmation.
- Hardened the optional Git-output helper so expected non-zero probes and native stderr cannot terminate the publisher under `$ErrorActionPreference = 'Stop'`.
- Added regression tests for missing-origin detection and PowerShell 5.1 stderr handling.
- Updated recovery instructions for users whose previous attempt already initialized `.git` but stopped before adding `origin`.

## 4.1.3 - Windows publisher validation fix

- Fixed Windows PowerShell 5.1 handling of native stderr output from Python's verbose unittest runner.
- The publisher now treats native stderr as non-terminating and checks the process exit code.
- Added a regression test for the exact validation failure reported during GitHub publishing.
- Added recovery guidance explaining that Git is initialized only after validation succeeds.

## 4.1.2 — publisher reliability fixes

- Fixed a recovery-instructions typo in the GitHub account/repository name.
- Improved Python selection: validates the interpreter selected by `py -3`, falls back to a valid `python` executable when available, and requires Python 3.10+.
- Added post-push remote commit verification so the publisher checks GitHub points to the exact commit produced locally.
- Updated publishing documentation and release version metadata.

## 4.1.1 — GitHub publishing and repository setup

- Added `PUBLISH_TO_GITHUB.bat` and a PowerShell publishing engine for `ujjawalkaushik1110/skillhub`.
- Added prerequisite detection, optional winget installation, browser-based GitHub CLI authentication, target repository verification, Git remote setup and author configuration.
- Added automatic GitHub repository description, homepage, topics and default-branch configuration.
- Added pre-publish Python compilation, offline tests, JSON validation and a heuristic secret-file/token scan.
- Added non-force-push synchronization that attempts to preserve existing remote history and stops on unresolved conflicts.
- Tightened `.gitignore` to exclude private/local skill imports, downloaded repository working trees, logs, registry snapshots, feedback, exports, generated integration snippets and credentials.
- Added GitHub Actions CI, security guidance, contributing instructions and repository metadata.
- Configured the self-updater to use this repository by default and added the publishing assets to its explicit update allowlist.

## 4.1.0 — expanded marketplace and plugin discovery

- Added Agent Plugins Directory, MetaHub, HOL Registry, KitScout, Skills Playground, Harness Hub, Ext Ops Panel, Vawe and additional directory references with explicit trust/compatibility caveats.
- Added Trail of Bits curated skills, K-Dense scientific skills, n-skills and additional official plugin repositories. Plugin-only repositories are disabled by default where appropriate.
- Expanded curated directory indexes, GitLab metadata discovery reporting, and the AI inventory with model API platforms, desktop chat clients, automation systems, code-review products skill package managers, and image/video/voice/music/design products. Added Sora lifecycle status based on OpenAI's discontinuation notice.
- Corrected Codex documentation references and updated Windows menu instructions.

## 4.0.0 — 2026-12-02

- Expanded inventory to 159 AI ecosystem entries across 14 categories: coding agents, desktop assistants, IDEs, app builders, browser agents, frameworks, runtimes, memory, MCP and evaluation tools.
- Expanded configured Git sources to 40 and curated/official discovery indexes to 48.
- Expanded MCP/plugin/extension/marketplace/workflow directories to 41 entries with explicit type separation.
- Added a documented registry catalogue, 23 integration records, and expanded compatibility matrix including Junie, Kiro, Hugging Face, Claude, Cursor, Gemini CLI and Copilot.
- Added skills.sh API snapshot sync (all-time/trending/hot) and official MCP Registry cursor sync.
- Added bounded skills.sh full-file snapshot downloading into quarantine with path and size checks.
- Added explicit per-skill review/promotion from quarantine into the active collection.
- Added shared ~/.agents/skills junction/symlink setup for compatible agents; dry-run by default and refuses to overwrite an existing directory.
- Added offline searchable HTML dashboard generated from local catalogues.
- Expanded GitHub repository metadata search terms for Agent Skills, Claude, Codex, OpenClaw and Gemini extension sources; added official Google and Hugging Face skill repositories and additional curated indexes.
- Added separate discovery strategy and security model documents; expanded audit coverage to incoming quarantine files.
- Added new commands: registry-sync, download-skill-snapshots, promote-incoming, shared-link and dashboard.
- All network downloads remain optional and are performed by the user on their computer; no third-party skill code is executed by SkillsHub.

## 3.0.0 — 2026-12-02

- Expanded source repositories and curated indexes for Claude, Codex, general Agent Skills, OpenClaw, Gemini CLI and Qwen Code ecosystems.
- Added a structured AI app inventory covering terminal agents, desktop apps, IDE extensions, local model runtimes and AI workflow builders, plus browsable Markdown catalogues.
- Added a dated snapshot of Vercel Skills CLI agent target IDs and a command to list them.
- Added selected-agent installation with agent-ID validation.
- Added AI app detection (`apps --installed-only`).
- Added Claude Desktop ZIP exports (one ZIP per skill; manual upload remains required).
- Added Qwen Code and OpenCode shared-directory configuration snippets.
- Added separate MCP/plugin/extension/workflow registries and guidance distinguishing them from skills.
- Added documentation on rules, prompts, commands, subagents, plugins, model runtimes and safety.
- Retained v2 download, de-duplication, provenance, security triage, scheduler, feedback recommendation and opt-in self-update features.

## 2.0.0

- Added skills.sh registry discovery, GitHub repository search, curated-index crawling, scheduled sync, local feedback ranking and opt-in self-update.

## 1.0.0

- Initial shared Agent Skills downloader and installer.
